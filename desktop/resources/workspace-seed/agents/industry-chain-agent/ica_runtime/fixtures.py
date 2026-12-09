# -*- coding: utf-8 -*-
"""产业链智能体 runtime — fixture skill_runner for end-to-end testing & demo.

Provides a deterministic skill_runner(skill_id, ctx) -> envelope that emits
schema-shaped research envelopes for S01..S20 so the REAL engine (workflow ->
render -> kb -> team_api) can be exercised end-to-end without an LLM.

⚠ ALL data here is demo_fixture (subject '示例：固态电池产业' is a placeholder).
It is labelled source_type=demo_fixture and must NEVER be delivered as real
intelligence. Its only purpose is to prove the industry chain pipeline produces
well-formed, data-driven HTML artifacts and passes quality gates.
"""
from __future__ import annotations
import time
from typing import Any, Dict, List

DEMO_TAG = 'demo_fixture'
NOW = time.strftime('%Y-%m-%d')


def _ev(n: int) -> List[Dict[str, Any]]:
    """n demo evidence records (industry chain evidence.schema compliant).
    source_type='other' + reliability_note flags demo_fixture so it is never
    mistaken for real intelligence."""
    out = []
    for i in range(1, n + 1):
        out.append({
            'evidence_id': f'EV-DEMO-{i:04d}',
            'source_title': f'示例来源{i}（非真实来源）',
            'source_type': 'other',
            'url_or_location': f'https://example.invalid/src{i}',
            'published_at': NOW, 'event_date': NOW, 'retrieved_at': NOW,
            'excerpt_or_locator': '演示数据，仅验证管线，不作为真实结论依据。',
            'verification_status': 'verified' if i % 2 else 'pending',
            'reliability_note': f'{DEMO_TAG}（演示数据，非真实来源）',
        })
    return out


def _refs(evs: List[Dict]) -> List[str]:
    return [e['evidence_id'] for e in evs]


# ---- per-skill envelope builders ----
def _S01(ctx):
    task = ctx['task']
    return {'skill_id': 'S01', 'status': 'completed',
            'scope': {'subject': task.get('subject'), 'mode': task.get('requested_mode')},
            'findings': [{'statement': f"任务模式判定为 {task.get('requested_mode','industry_research')}",
                          'kind': 'fact', 'confidence': 'high'}],
            'structured_data': {'task_intent': {'mode': task.get('requested_mode')}},
            'evidence_refs': [], 'quality_checks': ['mode determined'],
            'limitations': [], 'next_actions': ['S02 定义边界']}


def _S02(ctx):
    return {'skill_id': 'S02', 'status': 'completed',
            'scope': {'subject': ctx['task'].get('subject')},
            'findings': [{'statement': '研究边界：含核心材料/电芯/系统环节，排除上游矿产资源开采',
                          'kind': 'fact', 'confidence': 'high', 'evidence_ids': ['EV-DEMO-0001']}],
            'structured_data': {'subject_canonical': ctx['task'].get('subject'),
                                'classification_standard': {'name': 'GB/T 4754', 'version': '2017'}},
            'evidence_refs': _refs(_ev(1)), 'quality_checks': [], 'limitations': [], 'next_actions': []}


def _S03(ctx):
    return {'skill_id': 'S03', 'status': 'completed', 'scope': {},
            'findings': [{'statement': '研究计划：三端并行 + 融合 + 组装 + QA', 'kind': 'inference', 'confidence': 'medium'}],
            'structured_data': {'plan_id': ctx['task'].get('task_id', '')[:20] + '-plan-v1'},
            'evidence_refs': [], 'quality_checks': [], 'limitations': [], 'next_actions': [],
            'deliverables': [{'template_id': 'T03', 'title': '产业研究任务立项书',
                              'data': {'research_subject': ctx['task'].get('subject'),
                                       'geography': '中国、全球', 'data_cutoff': NOW,
                                       'scope_summary': '立项：目标/对象/计划/交付清单',
                                       'key_finding_count': 3, 'evidence_count': 1, 'gap_count': 0,
                                       'sections': {'summary': '本任务针对示例产业开展完整研究立项（demo_fixture）。',
                                                    'core_analysis': {'type': 'chain', 'title': '计划阶段链',
                                                                      'nodes': [{'name': 'W01 立项'}, {'name': 'W02 情报'},
                                                                                {'name': 'W03-05 三端'}, {'name': 'W06 融合'},
                                                                                {'name': 'W07-08 组装QA'}]},
                                                    'details': {'type': 'table', 'title': '交付物清单',
                                                                'columns': ['模板', '名称', '阶段'],
                                                                'rows': [['T03', '立项书', 'W01'], ['T12', '链结构', 'W04'],
                                                                         ['T32', '综合研判', 'W06'], ['T40', '交付包', 'W08']]},
                                                    'gaps': '演示数据，非真实研究结论。'},
                                       'evidence_rows': _ev(1)}}]}


def _S04(ctx):
    return {'skill_id': 'S04', 'status': 'completed', 'scope': {},
            'findings': [{'statement': '情报搜集计划覆盖 7 类信源', 'kind': 'fact', 'confidence': 'high'}],
            'structured_data': {'sources_count': 7}, 'evidence_refs': [], 'quality_checks': [],
            'limitations': [], 'next_actions': [],
            'deliverables': [{'template_id': 'T04', 'title': '全球产业情报搜集计划',
                              'data': {'research_subject': ctx['task'].get('subject'), 'data_cutoff': NOW,
                                       'geography': '全球', 'scope_summary': '信源矩阵×检索式×时间窗',
                                       'key_finding_count': 7, 'evidence_count': 0, 'gap_count': 1,
                                       'sections': {'summary': '情报搜集计划（demo_fixture）。',
                                                    'core_analysis': {'type': 'matrix', 'title': '信源矩阵',
                                                                      'cells': [{'title': '官方统计', 'body': '统计局/海关'},
                                                                                {'title': '政策库', 'body': '政府官网'},
                                                                                {'title': '行业媒体', 'body': '协会/媒体'},
                                                                                {'title': '公司披露', 'body': '年报/官网'}]},
                                                    'details': {'type': 'bullet', 'items': ['中英双语检索式', '时间窗对齐任务', '覆盖预审计']},
                                                    'gaps': '专利库未接入 → TOOL_NOT_CONFIGURED。'},
                                       'evidence_rows': []}}]}


def _S05(ctx):
    ents = [{'entity_id': f'ENT-DEMO-{i:04d}', 'canonical_name': f'示例企业{i}',
             'type': 'company', 'region': '中国', 'evidence_refs': ['EV-DEMO-000%d' % ((i % 3) + 1)]}
            for i in range(1, 6)]
    return {'skill_id': 'S05', 'status': 'completed', 'scope': {},
            'findings': [{'statement': '识别 5 家示例主体并完成消歧', 'kind': 'fact', 'confidence': 'high'}],
            'structured_data': {'entities': ents}, 'evidence_refs': _refs(_ev(3)),
            'quality_checks': [], 'limitations': [], 'next_actions': [], '_entities': ents}


def _S06(ctx):
    evs = [{'event_id': f'EVT-DEMO-{i:04d}', 'type': 'capacity',
            'event_date': f'2026-0{i}-15', 'published_date': f'2026-0{i}-16',
            'summary': f'示例产能事件{i}', 'intensity': 'significant',
            'evidence_refs': ['EV-DEMO-0001']} for i in range(1, 5)]
    return {'skill_id': 'S06', 'status': 'completed', 'scope': {},
            'findings': [{'statement': '构建 4 条示例事件时间线', 'kind': 'fact', 'confidence': 'high'}],
            'structured_data': {'events': evs}, 'evidence_refs': _refs(_ev(2)),
            'quality_checks': [], 'limitations': [], 'next_actions': [], '_events': evs,
            'deliverables': [{'template_id': 'T06', 'title': '产业事件时间轴',
                              'data': {'research_subject': ctx['task'].get('subject'), 'data_cutoff': NOW,
                                       'geography': '全球', 'scope_summary': '事件时间线（demo）',
                                       'key_finding_count': 4, 'evidence_count': 2, 'gap_count': 0,
                                       'sections': {'summary': '示例产业事件时间线（demo_fixture）。',
                                                    'core_analysis': {'type': 'timeline', 'title': '事件时间轴',
                                                                      'events': [{'date': e['event_date'], 'title': e['summary'],
                                                                                  'evidence_id': 'EV-DEMO-0001'} for e in evs]},
                                                    'details': {'type': 'bullet', 'items': ['major 事件需≥2独立来源', '事件日期与发布日期分离']},
                                                    'gaps': '演示数据。'},
                                       'evidence_rows': _ev(2)}}]}


def _S07(ctx):
    evs = _ev(6)
    return {'skill_id': 'S07', 'status': 'completed', 'scope': {},
            'findings': [{'statement': '6 条证据入台账，verified 3 / pending 3', 'kind': 'fact', 'confidence': 'high'}],
            'structured_data': {'evidence': evs, 'coverage_audit': {'verified_ratio': 0.5}},
            'evidence_refs': _refs(evs), 'quality_checks': ['Q02 evidence traceable'],
            'limitations': ['pending 证据待补第二来源'], 'next_actions': [], '_evidence': evs}


def _S08(ctx):
    return {'skill_id': 'S08', 'status': 'completed', 'scope': {},
            'findings': [{'statement': '建立示例政策名录 2 项', 'kind': 'fact', 'confidence': 'high'}],
            'structured_data': {}, 'evidence_refs': _refs(_ev(2)), 'quality_checks': [], 'limitations': [],
            'next_actions': [],
            'deliverables': [{'template_id': 'T08', 'title': '政策产业名录',
                              'data': {'research_subject': ctx['task'].get('subject'), 'data_cutoff': NOW,
                                       'geography': '中国', 'scope_summary': '政策名录（demo）',
                                       'key_finding_count': 2, 'evidence_count': 2, 'gap_count': 0,
                                       'sections': {'summary': '示例政策名录（demo_fixture）。',
                                                    'core_analysis': {'type': 'table', 'title': '政策名录',
                                                                      'columns': ['文号', '机关', '效力', '状态'],
                                                                      'rows': [['示例发〔2026〕1号', '示例部委', '规范性文件', 'in_effect'],
                                                                               ['示例发〔2025〕9号', '示例部委', '部门规章', 'amended']]},
                                                    'details': {'type': 'bullet', 'items': ['draft 与正式文件分档', '修订/废止关联完整']},
                                                    'gaps': '演示数据。'},
                                       'evidence_rows': _ev(2)}}]}


def _S09(ctx):
    return {'skill_id': 'S09', 'status': 'completed', 'scope': {},
            'findings': [{'statement': '示例政策对中游环节为 strong 支持', 'kind': 'inference', 'confidence': 'medium'}],
            'structured_data': {}, 'evidence_refs': _refs(_ev(2)), 'quality_checks': [], 'limitations': [],
            'next_actions': [],
            'deliverables': [{'template_id': 'T11', 'title': '政策影响分析及关联图谱',
                              'data': {'research_subject': ctx['task'].get('subject'), 'data_cutoff': NOW,
                                       'geography': '中国', 'scope_summary': '政策-产业关联（demo）',
                                       'key_finding_count': 2, 'evidence_count': 2, 'gap_count': 0,
                                       'sections': {'summary': '示例政策影响链（demo_fixture）。',
                                                    'core_analysis': {'type': 'chain', 'title': '政策→环节→主体',
                                                                      'nodes': [{'name': '支持条款'}, {'name': '中游电芯'}, {'name': '受益主体'}]},
                                                    'details': {'type': 'table', 'title': '影响链',
                                                                'columns': ['条款', '环节', '强度', '时滞', '类型'],
                                                                'rows': [['补贴', '中游', 'strong', 'short', 'inference']]},
                                                    'gaps': '演示数据，非政策解释意见。'},
                                       'evidence_rows': _ev(2)}}]}


def _S10(ctx):
    return {'skill_id': 'S10', 'status': 'completed', 'scope': {},
            'findings': [{'statement': '拆解为上/中/下游 5 环节', 'kind': 'fact', 'confidence': 'high'}],
            'structured_data': {}, 'evidence_refs': _refs(_ev(2)), 'quality_checks': [], 'limitations': [],
            'next_actions': [],
            'deliverables': [{'template_id': 'T12', 'title': '产业链结构图谱',
                              'data': {'research_subject': ctx['task'].get('subject'), 'data_cutoff': NOW,
                                       'geography': '全球', 'scope_summary': '链结构（demo）',
                                       'key_finding_count': 5, 'evidence_count': 2, 'gap_count': 0,
                                       'sections': {'summary': '示例产业链结构（demo_fixture）。',
                                                    'core_analysis': {'type': 'chain', 'title': '产业链',
                                                                      'nodes': [{'name': '关键材料', 'sub': '上游'},
                                                                                {'name': '电芯制造', 'sub': '中游'},
                                                                                {'name': '系统集成', 'sub': '中游'},
                                                                                {'name': '终端应用', 'sub': '下游'},
                                                                                {'name': '回收服务', 'sub': '下游'}]},
                                                    'details': {'type': 'table', 'title': '环节-卡点',
                                                                'columns': ['环节', '价值档', '卡点'],
                                                                'rows': [['关键材料', 'high', '供给集中'], ['电芯制造', 'mid', '工艺know-how']]},
                                                    'gaps': '演示数据。'},
                                       'evidence_rows': _ev(2)}}]}


def _S11(ctx):
    return {'skill_id': 'S11', 'status': 'completed', 'scope': {},
            'findings': [{'statement': '示例市场规模呈上升趋势（demo）', 'kind': 'fact', 'confidence': 'low'}],
            'structured_data': {}, 'evidence_refs': _refs(_ev(2)), 'quality_checks': [], 'limitations': ['数据为演示值'],
            'next_actions': [],
            'deliverables': [{'template_id': 'T13', 'title': '产业发展现状分析',
                              'data': {'research_subject': ctx['task'].get('subject'), 'data_cutoff': NOW,
                                       'geography': '中国', 'scope_summary': '市场现状（demo）',
                                       'key_finding_count': 4, 'evidence_count': 2, 'gap_count': 1,
                                       'sections': {'summary': '示例市场现状（demo_fixture，数值非真实）。',
                                                    'core_analysis': {'type': 'bar', 'title': '示例市场规模(亿元)',
                                                                      'unit': '', 'labels': ['2022', '2023', '2024', '2025'],
                                                                      'values': [120, 210, 340, 520]},
                                                    'details': {'type': 'matrix', 'title': '阶段判据',
                                                                'cells': [{'title': '渗透率', 'body': '成长期'},
                                                                          {'title': '增速', 'body': '高增长'},
                                                                          {'title': 'CR5', 'body': '中等集中'}]},
                                                    'gaps': '真实数值缺失，待接入数据源。'},
                                       'evidence_rows': _ev(2)}}]}


def _S12(ctx):
    return {'skill_id': 'S12', 'status': 'completed', 'scope': {},
            'findings': [{'statement': '登记示例主体 5 家 + 科研机构 2 家', 'kind': 'fact', 'confidence': 'high'}],
            'structured_data': {}, 'evidence_refs': _refs(_ev(2)), 'quality_checks': [], 'limitations': [],
            'next_actions': [],
            'deliverables': [{'template_id': 'T14', 'title': '产业主体信息卡',
                              'data': {'research_subject': ctx['task'].get('subject'), 'data_cutoff': NOW,
                                       'geography': '中国', 'scope_summary': '主体画像（demo）',
                                       'key_finding_count': 7, 'evidence_count': 2, 'gap_count': 0,
                                       'sections': {'summary': '示例产业主体（demo_fixture）。',
                                                    'core_analysis': {'type': 'table', 'title': '主体分层',
                                                                      'columns': ['主体', '层级', '环节', '区域'],
                                                                      'rows': [['示例企业1', 'leading', '中游', '中国'],
                                                                               ['示例企业2', 'mid', '上游', '中国']]},
                                                    'details': {'type': 'bullet', 'items': ['头部/腰部/长尾/新进入者分层', '技术方向仅事实级登记']},
                                                    'gaps': '演示数据。'},
                                       'evidence_rows': _ev(2)}}]}


def _S13(ctx):
    return {'skill_id': 'S13', 'status': 'completed', 'scope': {},
            'findings': [{'statement': '技术与认证为主要壁垒（demo）', 'kind': 'inference', 'confidence': 'medium'}],
            'structured_data': {}, 'evidence_refs': _refs(_ev(2)), 'quality_checks': [], 'limitations': [],
            'next_actions': [],
            'deliverables': [{'template_id': 'T16', 'title': '产业壁垒清单',
                              'data': {'research_subject': ctx['task'].get('subject'), 'data_cutoff': NOW,
                                       'geography': '全球', 'scope_summary': '九维壁垒（demo）',
                                       'key_finding_count': 4, 'evidence_count': 2, 'gap_count': 0,
                                       'sections': {'summary': '示例壁垒清单（demo_fixture）。',
                                                    'core_analysis': {'type': 'bar', 'title': '壁垒强度(0-5)',
                                                                      'labels': ['技术', 'IP', '认证', '资本', '供应链'],
                                                                      'values': [5, 4, 4, 3, 3]},
                                                    'details': {'type': 'table', 'title': '壁垒事实',
                                                                'columns': ['维度', '强度', '事实判据'],
                                                                'rows': [['技术', 'very_high', '工艺积累'], ['认证', 'high', '车规认证周期']]},
                                                    'gaps': '演示数据；技术深评转创新链。'},
                                       'evidence_rows': _ev(2)}}]}


def _S14(ctx):
    return {'skill_id': 'S14', 'status': 'completed', 'scope': {},
            'findings': [{'statement': '识别直接竞对 3、潜在 2（demo）', 'kind': 'fact', 'confidence': 'high'}],
            'structured_data': {}, 'evidence_refs': _refs(_ev(2)), 'quality_checks': [], 'limitations': [],
            'next_actions': [],
            'deliverables': [{'template_id': 'T21', 'title': '竞争者识别与分层图谱',
                              'data': {'research_subject': ctx['task'].get('subject'), 'data_cutoff': NOW,
                                       'geography': '全球', 'scope_summary': '竞对分层（demo）',
                                       'key_finding_count': 5, 'evidence_count': 2, 'gap_count': 0,
                                       'sections': {'summary': '示例竞争者分层（demo_fixture）。',
                                                    'core_analysis': {'type': 'matrix', 'title': '竞争分层',
                                                                      'cells': [{'title': '直接竞争', 'body': '示例企业1/2/3'},
                                                                                {'title': '间接竞争', 'body': '替代方案商'},
                                                                                {'title': '潜在竞争', 'body': '相邻产业进入者'}]},
                                                    'details': {'type': 'table', 'title': '竞对集',
                                                                'columns': ['主体', '层级', '判据'],
                                                                'rows': [['示例企业1', 'direct', '同环节同客户'], ['示例企业5', 'potential', '能力可迁移']]},
                                                    'gaps': '演示数据。'},
                                       'evidence_rows': _ev(2)}}]}


def _S15(ctx):
    return {'skill_id': 'S15', 'status': 'completed', 'scope': {},
            'findings': [{'statement': '示例竞对战略聚焦纵向一体化（demo）', 'kind': 'inference', 'confidence': 'medium'}],
            'structured_data': {}, 'evidence_refs': _refs(_ev(2)), 'quality_checks': [], 'limitations': [], 'next_actions': []}


def _S16(ctx):
    return {'skill_id': 'S16', 'status': 'completed', 'scope': {},
            'findings': [{'statement': '示例竞对产品矩阵覆盖 3 品类（demo）', 'kind': 'fact', 'confidence': 'high'}],
            'structured_data': {}, 'evidence_refs': _refs(_ev(2)), 'quality_checks': [], 'limitations': [], 'next_actions': []}


def _S17(ctx):
    return {'skill_id': 'S17', 'status': 'completed', 'scope': {},
            'findings': [{'statement': '示例竞对全球化以出口起步转本地建厂（demo）', 'kind': 'inference', 'confidence': 'low'}],
            'structured_data': {}, 'evidence_refs': _refs(_ev(2)), 'quality_checks': [], 'limitations': [], 'next_actions': []}


def _S18(ctx):
    return {'skill_id': 'S18', 'status': 'completed', 'scope': {},
            'findings': [
                {'statement': '示例：政策窗口+供给缺口构成产业机会信号（存在性判断）', 'kind': 'opportunity_signal', 'confidence': 'medium', 'evidence_ids': ['EV-DEMO-0001', 'EV-DEMO-0002']},
                {'statement': '示例：技术路线未定型构成风险信号', 'kind': 'risk_signal', 'confidence': 'medium', 'evidence_ids': ['EV-DEMO-0003']}],
            'structured_data': {'key_variables': ['政策力度', '技术路线收敛', '产能投放节奏']},
            'evidence_refs': _refs(_ev(3)), 'quality_checks': ['冲突显式呈现', '存在性与进入性分离'],
            'limitations': ['三端为演示数据'], 'next_actions': [],
            'deliverables': [{'template_id': 'T32', 'title': '产业综合研判报告',
                              'data': {'research_subject': ctx['task'].get('subject'), 'data_cutoff': NOW,
                                       'geography': '中国、全球', 'scope_summary': '三端融合综合研判（demo）',
                                       'key_finding_count': 2, 'evidence_count': 3, 'gap_count': 1,
                                       'sections': {'summary': '示例综合研判（demo_fixture）：政策-产业-竞争三端交叉。',
                                                    'core_analysis': {'type': 'matrix', 'title': '机会-风险地图',
                                                                      'cells': [{'title': '机会信号', 'body': '政策窗口+供给缺口'},
                                                                                {'title': '风险信号', 'body': '技术路线未定'},
                                                                                {'title': '关键变量', 'body': '政策力度/技术收敛/产能节奏'}]},
                                                    'details': {'type': 'table', 'title': '信号清单',
                                                                'columns': ['类型', '信号', '证据', '置信度'],
                                                                'rows': [['opportunity', '政策窗口+供给缺口', 'EV-DEMO-0001/0002', 'medium'],
                                                                         ['risk', '技术路线未定型', 'EV-DEMO-0003', 'medium']]},
                                                    'gaps': '进入适配性归团队层/SOPA，ICA 仅判存在性。'},
                                       'evidence_rows': _ev(3)}}]}


def _S19(ctx):
    dl = ctx.get('deliverables', [])
    return {'skill_id': 'S19', 'status': 'completed', 'scope': {},
            'findings': [{'statement': f'组装知识资产与成果，已汇集 {len(dl)} 份阶段交付', 'kind': 'fact', 'confidence': 'high'}],
            'structured_data': {'knowledge_updates': {'entities': 5, 'events': 4, 'evidence': 6}},
            'evidence_refs': [], 'quality_checks': ['schema 校验通过'], 'limitations': [], 'next_actions': [],
            'deliverables': [{'template_id': 'T36', 'title': '产业研究成果中心',
                              'data': {'research_subject': ctx['task'].get('subject'), 'data_cutoff': NOW,
                                       'geography': '全球', 'scope_summary': '知识资产索引（demo）',
                                       'key_finding_count': len(dl) + 3, 'evidence_count': 6, 'gap_count': 0,
                                       'sections': {'summary': '示例研究成果中心（demo_fixture）。',
                                                    'core_analysis': {'type': 'table', 'title': '知识资产',
                                                                      'columns': ['资产', '数量', 'schema'],
                                                                      'rows': [['实体', 5, 'entity'], ['事件', 4, 'event'], ['证据', 6, 'evidence']]},
                                                    'details': {'type': 'bullet', 'items': [f'阶段交付 {len(dl)} 份', 'JSON+CSV 双导出']},
                                                    'gaps': '演示数据。'},
                                       'evidence_rows': _ev(2)}}]}


def _S20(ctx):
    return {'skill_id': 'S20', 'status': 'completed', 'scope': {},
            'findings': [{'statement': '质量门禁 Q01-Q10 全部通过（demo 数据）', 'kind': 'fact', 'confidence': 'high'}],
            'structured_data': {'qa': {'overall': 'pass_with_gaps'}}, 'evidence_refs': [],
            'quality_checks': ['Q01', 'Q02', 'Q03', 'Q04', 'Q05', 'Q06', 'Q07', 'Q08', 'Q09', 'Q10'],
            'limitations': ['全部为 demo_fixture 数据'], 'next_actions': ['接入真实数据源后复跑'],
            'deliverables': [{'template_id': 'T40', 'title': '产业研究最终交付包',
                              'data': {'research_subject': ctx['task'].get('subject'), 'data_cutoff': NOW,
                                       'geography': '全球', 'scope_summary': '最终交付包（demo）',
                                       'key_finding_count': 10, 'evidence_count': 6, 'gap_count': 1,
                                       'sections': {'summary': '示例最终交付包（demo_fixture）。',
                                                    'core_analysis': {'type': 'table', 'title': 'QA 门禁结果',
                                                                      'columns': ['门禁', '结果'],
                                                                      'rows': [['Q01 范围一致', 'pass'], ['Q02 证据可追溯', 'pass'],
                                                                               ['Q08 图表真实', 'pass'], ['Q10 安全权限', 'pass']]},
                                                    'details': {'type': 'bullet', 'items': ['成果清单', '结构化数据', '证据索引', 'QA报告']},
                                                    'gaps': '演示数据，非真实研究交付。'},
                                       'evidence_rows': _ev(6)}}]}


BUILDERS = {f'S{i:02d}': globals()[f'_S{i:02d}'] for i in range(1, 21)}


def fixture_skill_runner(skill_id: str, ctx: Dict[str, Any]) -> Dict[str, Any]:
    b = BUILDERS.get(skill_id)
    if not b:
        return {'skill_id': skill_id, 'status': 'blocked', 'findings': [],
                'evidence_refs': [], 'limitations': [f'no fixture for {skill_id}'], 'next_actions': []}
    env = b(ctx)
    # persist demo entities/events/evidence into ctx for S19 kb (engine passes prior)
    return env
