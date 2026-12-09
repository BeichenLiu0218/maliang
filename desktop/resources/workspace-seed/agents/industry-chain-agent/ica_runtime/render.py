# -*- coding: utf-8 -*-
"""产业链智能体 runtime — HTML5 template renderer (出版级模板契约).

模板契约（04_templates v4.0，2026-11-23 用户优化版）:
  * T02–T39（38 套）共享同一通用渲染 JS：数据位于页面底部
    <script id="report-data" type="application/json">{...}</script>，
    schema = {meta, hero, telemetry, bands:[{layout, blocks:[类型化区块...]}]}。
    16 种区块：network/gantt/heatmap/quadrant/radar/area/bar/grouped_bar/
    world_hubs/chain_flow/harvey_table/filter_table/cards/bars/scope_split/timeline。
  * T01 为独立契约（entity/telemetry/scurve/momentum/value_chain/route_matrix/
    tech_stack/regions/motives/boundary），JS 全空值防御。
  * T40 为静态交互式交付门户（无数据块，链接全套 40 模板）。

render() 保持旧 API：render(template_id, data, ica_dir, out_path=None)
  * 原生模式：data['report_data'] = 完整 v4 payload → 原样注入（仅补 meta 默认值）。
  * 兼容模式：旧平铺数据（research_subject/sections/evidence_rows...）自动映射为
    通用 schema，旧调用方/fixtures 无需改动。
  * 证据纪律：v4 模板取消了统一证据区，运行时在 </body> 前**追加**标准化
    「证据索引与口径局限」附录（复用模板自身设计体系，纯增量、不改模板结构/JS）。
  * 诚实门禁 Q08：缺数据图表 → 显式「数据缺口」卡片，绝不造假图；
    hero.score 未提供时置 0 并标注未评级（不用模板 JS 的 85 默认值冒充评分）。
"""
from __future__ import annotations
import copy
import html as _html
import json
import os
import re
import time
from typing import Any, Dict, List

PLACEHOLDER_KEYS = ['research_subject', 'geography', 'data_cutoff', 'status',
                    'version', 'generated_at', 'scope_summary',
                    'key_finding_count', 'evidence_count', 'gap_count']

_DATA_BLOCK = re.compile(
    r'(<script id="report-data" type="application/json">)(.*?)(</script>)', re.S)


def esc(x: Any) -> str:
    return _html.escape('' if x is None else str(x))


def _gap_text(msg: str) -> str:
    return f'数据缺口：{msg}（ICA 不以模拟数据填充，见质量门禁 Q08）'


def _registry_meta(ica_dir: str, tid: str) -> Dict[str, str]:
    try:
        reg = json.load(open(os.path.join(ica_dir, '04_templates',
                                          'template_registry.json'), encoding='utf-8'))
        for t in reg.get('templates', []):
            if t.get('id') == tid:
                return {'name': t.get('name', tid), 'module': t.get('category', '') + '模块'}
    except Exception:
        pass
    return {'name': tid, 'module': ''}


# ---------- 兼容模式：旧区块 spec → v4 类型化区块 ----------
def _cols_of(spec: Dict[str, Any], rows: List[Any]) -> List[Dict[str, str]]:
    cols = spec.get('columns') or []
    if not cols and rows and isinstance(rows[0], dict):
        cols = list(rows[0].keys())
    out = []
    for i, c in enumerate(cols):
        if isinstance(c, dict):
            out.append({'key': c.get('key', f'c{i}'), 'label': c.get('label', c.get('key', f'c{i}'))})
        else:
            out.append({'key': str(c), 'label': str(c)})
    return out


def _rows_of(spec: Dict[str, Any], cols: List[Dict[str, str]]) -> List[Dict[str, Any]]:
    rows = spec.get('rows') or []
    out = []
    for r in rows:
        if isinstance(r, dict):
            out.append({c['key']: r.get(c['key'], r.get(c['label'], '')) for c in cols})
        elif isinstance(r, (list, tuple)):
            out.append({c['key']: (r[i] if i < len(r) else '') for i, c in enumerate(cols)})
    return out


def _legacy_block(spec: Any, title: str, kicker: str = '') -> Dict[str, Any] | None:
    """旧 render_section spec → v4 block；缺数据 → 缺口卡片（Q08）。"""
    base = {'title': title, 'kicker': kicker}
    if spec is None:
        return dict(base, type='cards', items=[{'title': '本节无输入数据',
                    'desc': _gap_text('本节无输入数据'), 'tone': 'amber', 'badge': '缺口', 'badge_tone': 'pill-amber'}])
    if isinstance(spec, str):
        if spec.strip().startswith('<'):
            text = re.sub(r'<[^>]+>', ' ', spec)
            text = re.sub(r'\s+', ' ', text).strip()
        else:
            text = spec
        if not text.strip():
            return dict(base, type='cards', items=[{'title': '本节无输入数据',
                        'desc': _gap_text('空文本'), 'tone': 'amber', 'badge': '缺口', 'badge_tone': 'pill-amber'}])
        paras = [p.strip() for p in text.split('\n') if p.strip()]
        return dict(base, type='cards', items=[{'title': title, 'desc': p} for p in paras])
    if isinstance(spec, list):
        items = [{'title': str(i.get('text', i)) if isinstance(i, dict) else str(i)} for i in spec]
        if not items:
            return dict(base, type='cards', items=[{'title': '无条目数据', 'desc': _gap_text('无条目数据'),
                        'tone': 'amber', 'badge': '缺口', 'badge_tone': 'pill-amber'}])
        return dict(base, type='cards', cols=2, items=items)
    if not isinstance(spec, dict):
        return dict(base, type='cards', items=[{'title': '无法识别的区块数据类型',
                    'desc': _gap_text('无法识别的区块数据类型'), 'tone': 'amber'}])
    t = spec.get('type', 'auto')
    if t == 'auto':
        for key, guess in [('rows', 'table'), ('columns', 'table'), ('values', 'bar'),
                           ('events', 'timeline'), ('nodes', 'chain'), ('cells', 'matrix'),
                           ('items', 'bullet'), ('bullets', 'bullet')]:
            if key in spec:
                t = guess
                break
        else:
            t = 'text'
    if t == 'html':
        return _legacy_block(spec.get('html', ''), title, kicker)
    if t == 'text':
        return _legacy_block(spec.get('text', ''), title, kicker)
    if t == 'table':
        cols = _cols_of(spec, spec.get('rows') or [])
        rows = _rows_of(spec, cols)
        if not cols:
            return dict(base, type='cards', items=[{'title': '表格无列定义',
                        'desc': _gap_text('表格无列定义'), 'tone': 'amber', 'badge': '缺口', 'badge_tone': 'pill-amber'}])
        blk = dict(base, type='filter_table', columns=cols, rows=rows,
                   filter_key=cols[0]['key'])
        if spec.get('title'):
            blk['title'] = spec['title']
        return blk
    if t == 'bar':
        labels, values = spec.get('labels') or [], spec.get('values') or []
        if not labels or not values:
            return dict(base, type='cards', items=[{'title': '柱状图缺少 labels/values 数据',
                        'desc': _gap_text('柱状图缺少 labels/values 数据'), 'tone': 'amber',
                        'badge': '缺口', 'badge_tone': 'pill-amber'}])
        items = [{'label': str(l), 'val': v} for l, v in zip(labels, values)]
        blk = dict(base, type='bar', items=items, unit=spec.get('unit', ''))
        if spec.get('title'):
            blk['title'] = spec['title']
        return blk
    if t == 'timeline':
        events = spec.get('events') or []
        if not events:
            return dict(base, type='cards', items=[{'title': '时间轴无事件数据',
                        'desc': _gap_text('时间轴无事件数据'), 'tone': 'amber', 'badge': '缺口', 'badge_tone': 'pill-amber'}])
        items = []
        for e in events:
            ev = e.get('evidence_id') or ''
            if not ev and isinstance(e.get('evidence_refs'), list) and e['evidence_refs']:
                ev = e['evidence_refs'][0]
            items.append({'date': e.get('date') or e.get('event_date') or '',
                          'title': e.get('title') or e.get('summary') or '',
                          'desc': e.get('note') or '', 'tag': ev})
        blk = dict(base, type='timeline', items=items)
        if spec.get('title'):
            blk['title'] = spec['title']
        return blk
    if t in ('chain', 'flow', 'network'):
        nodes = spec.get('nodes') or []
        if not nodes:
            return dict(base, type='cards', items=[{'title': '链结构无节点数据',
                        'desc': _gap_text('链结构无节点数据'), 'tone': 'amber', 'badge': '缺口', 'badge_tone': 'pill-amber'}])
        stages = [{'title': n.get('name') or n.get('title') or '',
                   'nodes': [{'name': n.get('name') or n.get('title') or '',
                              'sub': n.get('note') or n.get('sub') or ''}]} for n in nodes]
        blk = dict(base, type='chain_flow', stages=stages)
        if spec.get('title'):
            blk['title'] = spec['title']
        return blk
    if t in ('matrix', 'grid', 'cards'):
        cells = spec.get('cells') or []
        if not cells:
            return dict(base, type='cards', items=[{'title': '矩阵无单元数据',
                        'desc': _gap_text('矩阵无单元数据'), 'tone': 'amber', 'badge': '缺口', 'badge_tone': 'pill-amber'}])
        items = [{'title': c.get('title') or c.get('h') or '',
                  'desc': c.get('body') or c.get('b') or ''} for c in cells]
        blk = dict(base, type='cards', cols=3 if len(items) >= 3 else 2, items=items)
        if spec.get('title'):
            blk['title'] = spec['title']
        return blk
    if t in ('bullet', 'list'):
        return _legacy_block(spec.get('items') or spec.get('bullets') or [], title, kicker)
    return _legacy_block(spec.get('text') or spec.get('html') or '', title, kicker)


def _telemetry_cells(data: Dict[str, Any], ev_count: int) -> List[Dict[str, str]]:
    cells = []
    if data.get('key_finding_count') not in (None, ''):
        cells.append({'label': '关键发现', 'value': str(data['key_finding_count']), 'sub': '本次研究产出'})
    cells.append({'label': '证据条目', 'value': str(data.get('evidence_count', ev_count)), 'sub': '详见文末证据索引'})
    if data.get('gap_count') not in (None, ''):
        cells.append({'label': '数据缺口', 'value': str(data['gap_count']),
                      'delta': '如实披露', 'sub': '不以模拟数据填充'})
    if data.get('data_cutoff'):
        cells.append({'label': '数据截止', 'value': str(data['data_cutoff']), 'sub': '口径时点'})
    if data.get('status'):
        cells.append({'label': '任务状态', 'value': str(data['status']), 'sub': 'ICA 状态词表'})
    return cells


def _compat_payload(tid: str, data: Dict[str, Any], meta: Dict[str, str]) -> Dict[str, Any]:
    """旧平铺数据 → 通用 v4 payload（T02–T39）。"""
    ev_rows = data.get('evidence_rows') or data.get('evidence') or []
    geo = data.get('geography')
    geo_list = geo if isinstance(geo, list) else ([geo] if geo else [])
    sections = data.get('sections')
    if isinstance(sections, dict):
        order = [('摘要', sections.get('summary')),
                 ('核心分析', sections.get('core_analysis') or sections.get('core')),
                 ('详细结果', sections.get('details')),
                 ('口径与局限', sections.get('gaps') or sections.get('limitations'))]
    elif isinstance(sections, list):
        names = ['摘要', '核心分析', '详细结果', '口径与局限']
        order = [(names[i] if i < 4 else f'补充 {i+1}', s) for i, s in enumerate(sections)]
    else:
        order = [('摘要', data.get('summary')),
                 ('核心分析', data.get('core_analysis')),
                 ('详细结果', data.get('details')),
                 ('口径与局限', data.get('gaps') or data.get('limitations'))]
    blocks = []
    for name, spec in order:
        if name == '口径与局限' and (spec is None or spec == '' or spec == '无'):
            continue  # 无局限声明时不造空节；附录仍会披露缺口
        blk = _legacy_block(spec, name, 'ICA COMPAT RENDER')
        if blk:
            blocks.append(blk)
    score = data.get('score')
    payload = {
        'meta': meta,
        'hero': {
            'title': data.get('research_subject') or meta['name'],
            'en_title': data.get('en_title', ''),
            'subtitle': data.get('scope_summary') or '',
            'tags': geo_list + ([data['status']] if data.get('status') else []),
            'chips': ([f"数据截止 {data['data_cutoff']}"] if data.get('data_cutoff') else []),
            'score': score if isinstance(score, (int, float)) else 0,
            'score_label': data.get('score_label', 'ICA INDEX'),
            'grade': data.get('grade') or '—',
            'grade_sub': data.get('grade_sub') or ('未评级（缺数据）' if not isinstance(score, (int, float)) else ''),
        },
        'telemetry': _telemetry_cells(data, len(ev_rows)),
        'bands': [{'layout': 'band-100', 'blocks': blocks}] if blocks else [],
    }
    return payload


def _compat_payload_t01(data: Dict[str, Any], meta: Dict[str, str]) -> Dict[str, Any]:
    """旧平铺数据 → T01 独立契约（其余字段缺省，模板 JS 空值防御渲染为空）。"""
    ev_rows = data.get('evidence_rows') or data.get('evidence') or []
    geo = data.get('geography')
    geo_list = geo if isinstance(geo, list) else ([geo] if geo else [])
    sections = data.get('sections') or {}
    summary = sections.get('summary') if isinstance(sections, dict) else data.get('summary')
    score = data.get('score')
    return {
        'meta': meta,
        'entity': {
            'name': data.get('research_subject') or meta['name'],
            'en_name': data.get('en_title', ''),
            'one_liner': data.get('scope_summary') or (summary if isinstance(summary, str) else ''),
            'classifications': geo_list, 'aliases': [],
            'momentum_score': score if isinstance(score, (int, float)) else 0,
            'grade': data.get('grade') or '—',
            'grade_sub': data.get('grade_sub') or '未评级（缺数据）',
        },
        'telemetry': _telemetry_cells(data, len(ev_rows)),
    }


# ---------- 证据附录（运行时追加，纯增量，不改模板结构） ----------
def _evidence_appendix(data: Dict[str, Any], ev_rows: List[Dict[str, Any]],
                       next_num: int, extra_blocks: List[Dict[str, Any]] | None = None) -> str:
    rows_html = ''
    if ev_rows:
        for e in ev_rows:
            eid = e.get('evidence_id') or e.get('id') or ''
            src = e.get('source_title') or e.get('source') or e.get('url_or_location') or ''
            date = e.get('published_at') or e.get('date') or ''
            st = e.get('verification_status') or e.get('status') or ''
            rel = e.get('linked_conclusion') or e.get('reliability') or ''
            rows_html += (f'<tr><td class="metric-mono">{esc(eid)}</td><td>{esc(src)}</td>'
                          f'<td>{esc(date)}</td><td><span class="pill pill-blue">{esc(st)}</span></td>'
                          f'<td>{esc(rel)}</td></tr>')
    else:
        rows_html = ('<tr><td colspan="5" style="color:#64748B">本次成果未关联证据条目'
                     '（若为立项/计划类模板属正常；若为结论类模板则违反 Q02，须补齐）</td></tr>')
    gaps = data.get('gaps_list') or []
    if isinstance(gaps, str):
        gaps = [gaps]
    gap_html = ''
    if gaps:
        gap_html = ('<div class="card-grid-2" style="margin-top:12px">' + ''.join(
            f'<div class="item-card amber"><div class="ic-head"><span class="ic-title">数据缺口</span>'
            f'<span class="pill pill-amber">Q08</span></div><div class="ic-desc">{esc(g)}</div></div>'
            for g in gaps) + '</div>')
    extra_html = ''
    if extra_blocks:
        # T01 兼容模式：旧 sections 以卡片形式补入附录（模板本体无 bands 容器）
        cards = []
        for b in extra_blocks:
            for it in b.get('items', []):
                cards.append(f'<div class="item-card"><div class="ic-head"><span class="ic-title">'
                             f'{esc(it.get("title",""))}</span></div><div class="ic-desc">{esc(it.get("desc",""))}</div></div>')
        if cards:
            extra_html = ('<div class="sec-head" style="margin-top:18px"><h2 class="sec-title">'
                          f'<span class="sec-num">{next_num:02d}</span>补充分析（兼容渲染）</h2>'
                          '<span class="sec-kicker">COMPAT SECTIONS</span></div>'
                          f'<div class="card-grid-2">{"".join(cards)}</div>')
            next_num += 1
    cap = (f'<div class="chart-caption"><span>研究对象：{esc(data.get("research_subject","—"))}'
           f' ｜ 地理范围：{esc(data.get("geography","—")) if not isinstance(data.get("geography"), list) else esc("、".join(data["geography"]))}'
           f' ｜ 数据截止：{esc(data.get("data_cutoff","—"))}</span>'
           f'<span>状态：{esc(data.get("status","—"))} ｜ 生成：{esc(data.get("generated_at",""))}</span></div>')
    return (f'<section class="grid-band band-100" id="ica-evidence-appendix" style="border-bottom:none;">'
            f'<div class="cell">'
            f'<div class="sec-head"><h2 class="sec-title"><span class="sec-num">{next_num:02d}</span>'
            f'证据索引与口径局限</h2>'
            f'<span class="sec-kicker">EVIDENCE INDEX &amp; LIMITATIONS · ICA 运行时附加</span></div>'
            f'<div class="matrix-wrap"><table class="mck-table"><thead><tr>'
            f'<th>证据ID</th><th>来源</th><th>发布日期</th><th>核验状态</th><th>关联结论</th>'
            f'</tr></thead><tbody>{rows_html}</tbody></table></div>'
            f'{gap_html}{extra_html}{cap}'
            f'</div></section>')


def _inject_data_block(t: str, payload: Dict[str, Any]) -> str:
    js = json.dumps(payload, ensure_ascii=False, separators=(',', ':'))
    js = js.replace('</', '<\\/')  # 防止 </script> 截断
    return _DATA_BLOCK.sub(lambda m: m.group(1) + '\n' + js + '\n' + m.group(3), t, count=1)


def render(template_id: str, data: Dict[str, Any], ica_dir: str,
           out_path: str | None = None) -> Dict[str, Any]:
    """Render a v4 template with data. Returns {status, path, html, validation}."""
    tpl_path = os.path.join(ica_dir, '04_templates', 'html', f'{template_id}.html')
    if not os.path.exists(tpl_path):
        return {'status': 'error', 'error': f'template {template_id} not found', 'path': tpl_path}
    t = open(tpl_path, encoding='utf-8').read()
    data = dict(data or {})
    data.setdefault('generated_at', time.strftime('%Y-%m-%d %H:%M'))
    data.setdefault('status', 'draft')
    reg_meta = _registry_meta(ica_dir, template_id)
    meta = {'code': template_id, 'name': reg_meta['name'], 'module': reg_meta['module'],
            'updated_at': str(data.get('data_cutoff') or time.strftime('%Y-%m-%d'))}
    ev_rows = data.get('evidence_rows') or data.get('evidence') or []

    native = data.get('report_data')
    if native is None and any(k in data for k in ('bands', 'hero', 'entity')):
        native = {k: v for k, v in data.items() if k not in PLACEHOLDER_KEYS + ['evidence_rows', 'evidence', 'sections']}
    extra_blocks = None
    has_block = bool(_DATA_BLOCK.search(t))

    if has_block:
        if isinstance(native, dict):
            payload = copy.deepcopy(native)
            pm = dict(payload.get('meta') or {})
            for k, v in meta.items():
                pm.setdefault(k, v)
            payload['meta'] = pm
            # 诚实门禁：未评级不得沿用模板 JS 的 85 默认分
            hero = payload.get('hero')
            if isinstance(hero, dict) and hero.get('score') is None:
                hero['score'] = 0
                hero.setdefault('grade', '—')
                hero.setdefault('grade_sub', '未评级（缺数据）')
            ent = payload.get('entity')
            if isinstance(ent, dict) and ent.get('momentum_score') is None:
                ent['momentum_score'] = 0
                ent.setdefault('grade', '—')
                ent.setdefault('grade_sub', '未评级（缺数据）')
            mode = 'native'
        elif template_id == 'T01':
            payload = _compat_payload_t01(data, meta)
            mode = 'compat-t01'
            sections = data.get('sections')
            if isinstance(sections, dict):
                extra_blocks = [_legacy_block(sections.get(k), n) for n, k in
                                [('核心分析', 'core_analysis'), ('详细结果', 'details')]]
                extra_blocks = [b for b in extra_blocks if b and b.get('type') == 'cards']
        else:
            payload = _compat_payload(template_id, data, meta)
            mode = 'compat'
        t = _inject_data_block(t, payload)
        n_blocks = sum(len(b.get('blocks', [])) for b in payload.get('bands', []))
        contract = 'bespoke-T01' if template_id == 'T01' else 'universal-v4'
    else:
        # T40 静态交付门户：无数据块，原样保留（导航/筛选 JS 自足）
        payload = None
        n_blocks = 0
        mode = 'portal-passthrough'
        contract = 'portal-T40'

    # 证据附录（所有成果页统一追加；门户页同样需要证据索引）
    appendix = _evidence_appendix(data, ev_rows, n_blocks + 1, extra_blocks)
    t = t.replace('</body>', appendix + '\n</body>', 1)

    filled = [k for k in PLACEHOLDER_KEYS if data.get(k) not in (None, '')]
    missing = [k for k in PLACEHOLDER_KEYS if data.get(k) in (None, '')]
    validation = {
        'template_contract': contract,
        'inject_mode': mode,
        'report_data_injected': has_block,
        'placeholders_filled': len(filled),
        'placeholders_missing': missing,
        'leftover_placeholders': sorted(set(re.findall(r'{{[a-zA-Z0-9_]+}}', t))),
        'sections_rendered': n_blocks,
        'evidence_rows': len(ev_rows),
        'has_evidence_table': 'ica-evidence-appendix' in t and '<tbody>' in t,
        'responsive': '@media' in t,
        'print_ready': '@media print' in t,
        'charts_data_driven': True,  # v4 图表全部由注入 JSON 驱动；缺数据渲染缺口卡
    }
    result = {'status': 'ok', 'template_id': template_id, 'html': t, 'validation': validation}
    if out_path:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(t)
        result['path'] = out_path
        result['bytes'] = len(t.encode('utf-8'))
    return result