# -*- coding: utf-8 -*-
"""ICA 2.0 runtime — schema validation (self-contained, no external deps).

Supports the JSON-Schema draft-2020-12 subset used by the ICA role package:
type / required / properties / enum / const / items / additionalProperties /
minimum / maximum / pattern. Enough to validate entity, relationship, event,
metric, policy, evidence, product, qa_report, common_result, team_input,
team_output and collaboration_contract schemas shipped in ica/.
"""
from __future__ import annotations
import json, os, re
from typing import Any, List, Dict

_TYPES = {
    'object': dict, 'array': list, 'string': str,
    'integer': int, 'number': (int, float), 'boolean': bool, 'null': type(None),
}


class ValidationError(Exception):
    def __init__(self, errors: List[str]):
        self.errors = errors
        super().__init__('; '.join(errors))


def _type_ok(value: Any, t: str) -> bool:
    if t == 'integer':
        return isinstance(value, int) and not isinstance(value, bool)
    if t == 'number':
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if t == 'boolean':
        return isinstance(value, bool)
    py = _TYPES.get(t)
    return py is not None and isinstance(value, py)


def validate(instance: Any, schema: Dict[str, Any], path: str = '$') -> List[str]:
    """Return a list of human-readable validation errors (empty == valid)."""
    errs: List[str] = []
    if not isinstance(schema, dict):
        return errs

    # type (may be a list of types)
    if 'type' in schema:
        t = schema['type']
        types = t if isinstance(t, list) else [t]
        if not any(_type_ok(instance, x) for x in types):
            errs.append(f'{path}: expected type {types}, got {type(instance).__name__}')
            return errs  # further checks meaningless

    # const
    if 'const' in schema and instance != schema['const']:
        errs.append(f'{path}: expected const {schema["const"]!r}, got {instance!r}')

    # enum
    if 'enum' in schema and instance not in schema['enum']:
        errs.append(f'{path}: value {instance!r} not in enum {schema["enum"]}')

    # string pattern / length
    if isinstance(instance, str):
        if 'pattern' in schema and not re.search(schema['pattern'], instance):
            errs.append(f'{path}: {instance!r} does not match pattern {schema["pattern"]!r}')

    # numeric bounds
    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if 'minimum' in schema and instance < schema['minimum']:
            errs.append(f'{path}: {instance} < minimum {schema["minimum"]}')
        if 'maximum' in schema and instance > schema['maximum']:
            errs.append(f'{path}: {instance} > maximum {schema["maximum"]}')

    # object
    if isinstance(instance, dict):
        for r in schema.get('required', []):
            if r not in instance:
                errs.append(f'{path}: missing required property {r!r}')
        props = schema.get('properties', {})
        for k, v in instance.items():
            if k in props:
                errs.extend(validate(v, props[k], f'{path}.{k}'))
            elif schema.get('additionalProperties') is False:
                errs.append(f'{path}: additional property {k!r} not allowed')

    # array
    if isinstance(instance, list):
        items = schema.get('items')
        if isinstance(items, dict):
            for i, v in enumerate(instance):
                errs.extend(validate(v, items, f'{path}[{i}]'))

    return errs


def is_valid(instance: Any, schema: Dict[str, Any]) -> bool:
    return not validate(instance, schema)


class SchemaStore:
    """Loads and caches the ICA schemas from ica/05_schemas and ica/interfaces."""

    def __init__(self, ica_dir: str):
        self.dirs = [os.path.join(ica_dir, '05_schemas'),
                     os.path.join(ica_dir, 'interfaces')]
        self._cache: Dict[str, Dict] = {}

    def _find(self, name: str):
        if name in self._cache:
            return self._cache[name]
        targets = {name, name + '.schema.json', name.replace('_', '-')}
        for d in self.dirs:
            if not os.path.isdir(d):
                continue
            for f in os.listdir(d):
                base = f[:-5] if f.endswith('.json') else f
                base2 = base.replace('.schema', '')
                if f in targets or base in targets or base2 in targets or base2 == name:
                    sch = json.load(open(os.path.join(d, f), encoding='utf-8'))
                    self._cache[name] = sch
                    return sch
        return None

    def validate(self, instance: Any, schema_name: str) -> List[str]:
        sch = self._find(schema_name)
        if sch is None:
            return [f'schema {schema_name!r} not found in ica']
        return validate(instance, sch)

    def names(self) -> List[str]:
        out = []
        for d in self.dirs:
            if os.path.isdir(d):
                out += [f for f in os.listdir(d) if f.endswith('.json')]
        return sorted(out)
