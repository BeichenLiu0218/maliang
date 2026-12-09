# -*- coding: utf-8 -*-
"""ICA 2.0 runtime — knowledge base manager.

Persists structured research assets under ica/knowledge_base/ with schema
validation and stable ID assignment. Datasets:
entities, relationships, events, metrics, policies, evidence, products.
Plus deliverables_index.json for artifact tracking.
"""
from __future__ import annotations
import json, os, time
from typing import Any, Dict, List
try:
    from .schema import SchemaStore, validate
except ImportError:  # allow running as a script
    from schema import SchemaStore, validate

KB_SUBDIRS = {
    'entities': 'entity',
    'relationships': 'relationship',
    'events': 'event',
    'metrics': 'metric',
    'policies': 'policy',
    'evidence': 'evidence',
    'products': 'product',
}


class KnowledgeBase:
    def __init__(self, ica_dir: str):
        self.root = os.path.join(ica_dir, 'knowledge_base')
        self.schemas = SchemaStore(ica_dir)
        for sub in KB_SUBDIRS:
            os.makedirs(os.path.join(self.root, sub), exist_ok=True)
        os.makedirs(self.root, exist_ok=True)

    # ---- low-level json ----
    def _path(self, dataset: str, rec_id: str) -> str:
        safe = ''.join(c if (c.isalnum() or c in '-_.') else '_' for c in rec_id)
        return os.path.join(self.root, dataset, safe + '.json')

    def put(self, dataset: str, record: Dict[str, Any], id_field: str,
            validate_schema: bool = True) -> Dict[str, Any]:
        """Write one record. Returns {status, id, errors?}."""
        if dataset not in KB_SUBDIRS:
            return {'status': 'error', 'error': f'unknown dataset {dataset}'}
        rec_id = record.get(id_field)
        if not rec_id:
            return {'status': 'error', 'error': f'missing id field {id_field}'}
        errs: List[str] = []
        if validate_schema:
            errs = self.schemas.validate(record, KB_SUBDIRS[dataset])
        if errs:
            return {'status': 'rejected', 'id': rec_id, 'errors': errs}
        record = dict(record)
        record.setdefault('updated_at', time.strftime('%Y-%m-%dT%H:%M:%S'))
        p = self._path(dataset, str(rec_id))
        existed = os.path.exists(p)
        tmp = p + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(record, f, ensure_ascii=False, indent=2)
        os.replace(tmp, p)
        return {'status': 'updated' if existed else 'created', 'id': rec_id,
                'path': os.path.relpath(p, self.root)}

    def get(self, dataset: str, rec_id: str) -> Dict[str, Any] | None:
        p = self._path(dataset, str(rec_id))
        if not os.path.exists(p):
            return None
        return json.load(open(p, encoding='utf-8'))

    def list(self, dataset: str) -> List[Dict[str, Any]]:
        d = os.path.join(self.root, dataset)
        out = []
        if os.path.isdir(d):
            for f in sorted(os.listdir(d)):
                if f.endswith('.json'):
                    out.append(json.load(open(os.path.join(d, f), encoding='utf-8')))
        return out

    def count(self, dataset: str) -> int:
        d = os.path.join(self.root, dataset)
        return len([f for f in os.listdir(d) if f.endswith('.json')]) if os.path.isdir(d) else 0

    # ---- deliverables index ----
    def _index_path(self) -> str:
        return os.path.join(self.root, 'deliverables_index.json')

    def load_index(self) -> Dict[str, Any]:
        p = self._index_path()
        if os.path.exists(p):
            return json.load(open(p, encoding='utf-8'))
        return {'version': '1.0', 'deliverables': []}

    def record_deliverable(self, task_id: str, template_id: str, title: str,
                           path: str, fmt: str = 'HTML5', version: str = 'v1',
                           status: str = 'completed') -> Dict[str, Any]:
        idx = self.load_index()
        entry = {'task_id': task_id, 'template_id': template_id, 'title': title,
                 'path': path, 'format': fmt, 'version': version, 'status': status,
                 'recorded_at': time.strftime('%Y-%m-%dT%H:%M:%S')}
        # upsert by (task_id, template_id, version)
        key = (task_id, template_id, version)
        idx['deliverables'] = [d for d in idx['deliverables']
                               if (d.get('task_id'), d.get('template_id'), d.get('version')) != key]
        idx['deliverables'].append(entry)
        tmp = self._index_path() + '.tmp'
        json.dump(idx, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        os.replace(tmp, self._index_path())
        return entry

    # ---- export ----
    def export_csv(self, dataset: str, out_dir: str) -> str | None:
        import csv
        rows = self.list(dataset)
        if not rows:
            return None
        os.makedirs(out_dir, exist_ok=True)
        cols = sorted({k for r in rows for k in r.keys()})
        p = os.path.join(out_dir, f'{dataset}.csv')
        with open(p, 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore')
            w.writeheader()
            for r in rows:
                w.writerow({c: (json.dumps(r[c], ensure_ascii=False)
                                if isinstance(r.get(c), (dict, list)) else r.get(c, ''))
                            for c in cols})
        return p
