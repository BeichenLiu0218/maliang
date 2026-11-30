"""Pluggable vector storage contract for memory retrieval."""

from __future__ import annotations

import json
import math
import sqlite3
import struct
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Sequence

try:
    import numpy as np

    _HAS_NUMPY = True
except ImportError:
    _HAS_NUMPY = False
    np = None  # type: ignore[assignment]


@dataclass
class VectorRecord:
    """A vector and the metadata needed to reconstruct a memory result."""

    id: str
    embedding: Optional[List[float]]
    metadata: Dict[str, Any]


@dataclass
class VectorMatch:
    """A scored vector match returned by a backend."""

    id: str
    score: float
    metadata: Dict[str, Any]


class VectorBackend(ABC):
    """Storage-independent vector operations used by memory."""

    @abstractmethod
    def upsert(self, records: Sequence[VectorRecord]) -> None:
        """Insert or update vector records."""

    @abstractmethod
    def delete(
        self,
        ids: Optional[Sequence[str]] = None,
        metadata_filter: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Delete vectors by IDs and/or metadata."""

    @abstractmethod
    def search(
        self,
        query_embedding: Sequence[float],
        limit: int = 10,
        metadata_filter: Optional[Dict[str, Any]] = None,
    ) -> List[VectorMatch]:
        """Return the highest-scoring matches satisfying the filter."""


class SQLiteVectorBackend(VectorBackend):
    """Vector backend backed by the existing ``chunks.embedding`` column.

    The owning ``MemoryStorage`` controls locking and transaction boundaries,
    so writes intentionally do not commit here.
    """

    _FILTER_COLUMNS = {"id", "user_id", "scope", "source", "path"}

    def __init__(self, connection: sqlite3.Connection):
        self.connection = connection

    def upsert(self, records: Sequence[VectorRecord]) -> None:
        self.connection.executemany(
            "UPDATE chunks SET embedding = ? WHERE id = ?",
            [
                (self._encode_embedding(record.embedding), record.id)
                for record in records
            ],
        )

    def delete(
        self,
        ids: Optional[Sequence[str]] = None,
        metadata_filter: Optional[Dict[str, Any]] = None,
    ) -> None:
        clauses, params = self._build_filter(metadata_filter)
        if ids is not None:
            if not ids:
                return
            clauses.append("id IN ({})".format(",".join("?" for _ in ids)))
            params.extend(ids)
        if not clauses:
            raise ValueError("Vector deletion requires IDs or a metadata filter")
        self.connection.execute(
            "UPDATE chunks SET embedding = NULL WHERE " + " AND ".join(clauses),
            params,
        )

    # Columns _match() needs, fetched only for the surviving top-N rows.
    _MATCH_COLUMNS = (
        "id", "user_id", "scope", "source", "path",
        "start_line", "end_line", "text", "metadata",
    )

    def _search_contiguous(
        self,
        where: str,
        params: Sequence[Any],
        query_embedding: Sequence[float],
        limit: int,
    ) -> Optional[List[VectorMatch]]:
        """Score every candidate in one matrix product.

        Returns ``None`` when the fast path does not apply, so the caller falls
        back to the per-row loop and its diagnostics: embeddings that are not
        ``bytes`` (legacy JSON rows), a mixed set of dimensions, or a dimension
        that disagrees with the query all take that route.

        Two-stage on purpose. Stage 1 reads only ``(rowid, embedding)`` — the
        ``text`` and ``metadata`` columns dwarf the vectors for long chunks, so
        pulling them for every candidate dominated the query time. Stage 2
        re-reads the full row for just the surviving ``limit`` rows.
        """
        rows = self.connection.execute(
            "SELECT rowid, embedding FROM chunks WHERE " + where, params
        ).fetchall()
        if not rows:
            return []

        query = np.asarray(query_embedding, dtype=np.float32)
        if query.ndim != 1 or query.size == 0:
            return None
        dim = int(query.size)

        # Vectors land in a pre-allocated buffer row by row rather than through
        # one concatenated bytes object: same C-level memcpy per row, without
        # holding a second full copy of the index alive.
        matrix = np.empty((len(rows), dim), dtype=np.float32)
        rowids = []
        expected_bytes = dim * 4
        for row in rows:
            raw = row["embedding"]
            if not isinstance(raw, (bytes, bytearray)) or len(raw) != expected_bytes:
                return None
            rowids.append(row["rowid"])
            matrix[len(rowids) - 1] = np.frombuffer(raw, dtype=np.float32)

        scores = self._numpy_scores(matrix, query_embedding)
        if not np.all(np.isfinite(scores)):
            # A non-finite embedding would poison the ranking for everyone;
            # hand the batch to the generic path, which skips the row by id.
            return None

        positive = scores > 0
        count = int(min(limit, int(positive.sum())))
        if count <= 0:
            return []
        top = np.argpartition(scores, -count)[-count:]
        top = top[np.argsort(scores[top])[::-1]]

        placeholders = ",".join("?" for _ in top)
        columns = ", ".join(self._MATCH_COLUMNS)
        by_rowid = {
            fetched["rowid"]: fetched
            for fetched in self.connection.execute(
                f"SELECT rowid, {columns} FROM chunks WHERE rowid IN ({placeholders})",
                [rowids[index] for index in top],
            ).fetchall()
        }
        return [
            self._match(by_rowid[rowids[index]], float(scores[index]))
            for index in top
            if rowids[index] in by_rowid
        ]

    def search(
        self,
        query_embedding: Sequence[float],
        limit: int = 10,
        metadata_filter: Optional[Dict[str, Any]] = None,
    ) -> List[VectorMatch]:
        if limit <= 0 or not query_embedding:
            return []

        clauses, params = self._build_filter(
            metadata_filter,
            shared_visible_to_user=True,
        )
        clauses.append("embedding IS NOT NULL")
        where = " AND ".join(clauses)

        # Fast path: one matrix product over the whole candidate set instead of
        # one Python float conversion per dimension. Falls through to the
        # generic path below whenever the stored vectors are not the canonical
        # float32 blobs of the query's own dimension, so corrupt, mixed-dim or
        # JSON-encoded rows keep their existing skip-and-warn behaviour.
        if _HAS_NUMPY:
            fast = self._search_contiguous(where, params, query_embedding, limit)
            if fast is not None:
                return fast

        rows = self.connection.execute(
            "SELECT * FROM chunks WHERE " + where,
            params,
        ).fetchall()
        if not rows:
            return []

        expected_dim = len(query_embedding)
        valid_rows = []
        vectors = []
        for row in rows:
            try:
                decoded = self._decode_embedding(row["embedding"])
                vector = [float(value) for value in decoded] if decoded else []
                if not all(math.isfinite(value) for value in vector):
                    raise ValueError("embedding contains nonfinite values")
            except (ValueError, TypeError, OverflowError, struct.error) as exc:
                from common.log import logger

                logger.warning("[SQLiteVectorBackend] Skipping malformed embedding for chunk %s: %s", row["id"], exc)
                continue
            if not vector:
                continue
            if len(vector) != expected_dim:
                from common.log import logger

                logger.warning(
                    "[SQLiteVectorBackend] Skipping chunk %s: "
                    "embedding dim %d != query dim %d",
                    row["id"],
                    len(vector),
                    expected_dim,
                )
                continue
            valid_rows.append(row)
            vectors.append(vector)

        if not vectors:
            return []

        if _HAS_NUMPY:
            scores = self._numpy_scores(vectors, query_embedding)
            count = min(limit, len(valid_rows))
            top_indices = np.argpartition(scores, -count)[-count:]
            top_indices = top_indices[np.argsort(scores[top_indices])[::-1]]
            return [
                self._match(valid_rows[index], float(scores[index]))
                for index in top_indices
                if scores[index] > 0
            ]

        query_norm = math.sqrt(sum(value * value for value in query_embedding)) or 1e-10
        scored = []
        for row, vector in zip(valid_rows, vectors):
            dot = sum(left * right for left, right in zip(vector, query_embedding))
            vector_norm = math.sqrt(sum(value * value for value in vector)) or 1e-10
            score = dot / (vector_norm * query_norm)
            if score > 0:
                scored.append((score, row))
        scored.sort(key=lambda item: item[0], reverse=True)
        return [self._match(row, score) for score, row in scored[:limit]]

    @staticmethod
    def _numpy_scores(vectors, query_embedding):
        # asarray, not array: the contiguous fast path already hands in a
        # float32 matrix, and copying it again would double peak memory on
        # large indexes. List input still converts exactly as before.
        matrix = np.asarray(vectors, dtype=np.float32)
        query = np.asarray(query_embedding, dtype=np.float32)
        dots = matrix @ query
        denominators = np.linalg.norm(matrix, axis=1) * float(np.linalg.norm(query))
        np.maximum(denominators, 1e-10, out=denominators)
        return dots / denominators

    @classmethod
    def _build_filter(cls, metadata_filter, shared_visible_to_user=False):
        clauses = []
        params = []
        metadata_filter = metadata_filter or {}

        scopes = metadata_filter.get("scopes")
        if scopes is not None:
            if not scopes:
                clauses.append("0")
            else:
                clauses.append(
                    "scope IN ({})".format(",".join("?" for _ in scopes))
                )
                params.extend(scopes)

        user_id = metadata_filter.get("user_id")
        if shared_visible_to_user and user_id:
            clauses.append("(scope = 'shared' OR user_id = ?)")
            params.append(user_id)

        for key, value in metadata_filter.items():
            if key == "scopes" or (
                key == "user_id" and shared_visible_to_user
            ) or value is None:
                continue
            if key not in cls._FILTER_COLUMNS:
                raise ValueError("Unsupported vector metadata filter: {}".format(key))
            clauses.append("{} = ?".format(key))
            params.append(value)
        return clauses, params

    @staticmethod
    def _match(row, score: float) -> VectorMatch:
        return VectorMatch(
            id=row["id"],
            score=score,
            metadata={
                "user_id": row["user_id"],
                "scope": row["scope"],
                "source": row["source"],
                "path": row["path"],
                "start_line": row["start_line"],
                "end_line": row["end_line"],
                "text": row["text"],
                "metadata": json.loads(row["metadata"]) if row["metadata"] else None,
            },
        )

    @staticmethod
    def _encode_embedding(embedding: Optional[Sequence[float]]) -> Optional[bytes]:
        if embedding is None:
            return None
        if _HAS_NUMPY:
            return np.array(embedding, dtype=np.float32).tobytes()
        return struct.pack("{}f".format(len(embedding)), *embedding)

    @staticmethod
    def _decode_embedding(raw) -> Optional[List[float]]:
        if raw is None:
            return None
        if isinstance(raw, (bytes, bytearray)):
            if _HAS_NUMPY:
                return np.frombuffer(raw, dtype=np.float32).tolist()
            count = len(raw) // 4
            return list(struct.unpack("{}f".format(count), raw))
        return json.loads(raw)
