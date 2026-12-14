"""Validate the library, export its catalog, or print a level-specific work plan.

Requires jsonschema and PyYAML. Does not run EDA tools or grade submissions.
"""
import argparse
import json
import re
from collections import Counter
from pathlib import Path

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parent
FIELDS = ('analog-mixed-signal', 'digital', 'rf', 'silicon-photonics')
BASE_ROLES = {
    'netlist', 'testbench', 'measurement_code', 'raw_evidence', 'manifest_json',
    'result_json', 'replay_instructions', 'design_report',
}


def load_levels(field=None):
    """Resolve incremental requirements once so clients need not infer inheritance."""
    definitions = json.loads((ROOT / 'levels.json').read_text(encoding='utf-8'))
    levels = {}
    stages, roles, criteria = [], [], []
    for level in ('L1', 'L2', 'L3'):
        entry = definitions[level]
        overrides = entry.get(field, {})
        stages.append(entry['stage'])
        roles.extend(entry['additional_roles'])
        roles.extend(overrides.get('additional_roles', []))
        criteria.extend(overrides.get('criteria', entry['criteria']))
        if len(set(roles) | BASE_ROLES) != len(roles) + len(BASE_ROLES):
            raise ValueError(f'{level}: duplicate deliverable role')
        levels[level] = {
            'name': overrides.get('name', entry['name']), 'stages': stages.copy(),
            'required_roles': sorted(BASE_ROLES) + roles, 'criteria': criteria.copy(),
        }
        if level == 'L3':
            levels[level]['drc_requirements'] = entry['drc_requirements']
    return levels


def validate_task(t, path, text, levels):
    d = path.parent
    assert all(x in text for x in (
        '## 数据安全、脱敏与免责声明', '## 设计报告（必交）', 'REPORT.md', '不得上传至平台网站',
        '性能指标对比表', '参与打榜须知与合规声明', '2026-12-11-v1', '不公开',
        'challenge_level', 'LEVELS.md',
    )), path
    assert d.parent.name == t['challenge_id'] and d.name == t['task_version'], path
    assert d.parent.parent.name == t['field'].replace('_', '-'), path
    assert t['levels'] == list(levels), path
    assert all(f'**{level} ·' in text for level in t['levels']), path
    assert set(t['deliverables']['required_roles']) == BASE_ROLES, path

    if t['field'] == 'digital':
        cases = t['digital_verification']['test_cases']
        if len({case['id'] for case in cases}) != len(cases):
            raise ValueError(f'{path}: duplicate digital test case ID')

    condition_ids = {c['id'] for c in t['conditions']}
    metric_ids = {m['id'] for m in t['metrics']}
    assert len(condition_ids) == len(t['conditions']), path
    assert len(metric_ids) == len(t['metrics']), path
    missing = set(t['scope']['comparison_metric_ids']) - metric_ids
    if missing:
        raise ValueError(f'{path}: unknown comparison metrics: {sorted(missing)}')
    for c in t['conditions']:
        assert c.get('source') and c['label'], path
        assert len({p['id'] for p in c['parameters']}) == len(c['parameters']), path
    for m in t['metrics']:
        assert m['condition_id'] in condition_ids and m['paper_reference'].get('source'), path
        a = m['acceptance']
        assert a['required'] is False, path
        op = a.get('op')
        if op is not None:
            assert op in ('>=', '<=', '>', '<', '==', 'within'), path
            if op == 'within':
                assert isinstance(a['lower'], (int, float)) and isinstance(a['upper'], (int, float)), path
                assert a['lower'] <= a['upper'], path
            else:
                assert isinstance(a['value'], (int, float, bool)), path

    if t['environment']['node_nm'] < 28:
        assert t.get('track') == 'advanced_process' and t['trial_readiness'] == 'scope_review_required', path
    source = t['source']
    if source['full_text_status'] in ('verified_user_supplied', 'verified_download'):
        if source['full_text_status'] == 'verified_user_supplied':
            assert source['full_text_url'] is None, path
        else:
            assert source['full_text_url'].startswith('https://'), path
        assert re.fullmatch('[0-9a-f]{64}', source['verified_pdf_sha256']), path
        assert source['expected_pdf_pages'] >= 2, path
    else:
        assert t['trial_readiness'] == 'blocked_fulltext' and source['full_text_url'] is None, path
    assert not source['bundled'], path


def index_entry(t, directory):
    src, env = t['source'], t['environment']
    return {
        'challenge_id': t['challenge_id'], 'display_id': t['display_id'],
        'task_version': t['task_version'], 'levels': t['levels'],
        'status': t['status'], 'challenge_status': 'candidate', 'published': False,
        'legacy_id': t.get('legacy_id'), 'title': t['title'], 'field': t['field'],
        'year': src['year'], 'venue': src['venue'], 'node_nm': env['node_nm'],
        'track': t.get('track', 'planar_mature'), 'foundry': env['foundry'],
        'trial_readiness': t['trial_readiness'], 'difficulty': t.get('difficulty'),
        'metric_count': len(t['metrics']), 'condition_count': len(t['conditions']),
        'proposed_numeric_targets': sum(m['acceptance'].get('op') is not None for m in t['metrics']),
        'full_text_status': src['full_text_status'], 'source_url': src.get('full_text_url') or src['doi_url'],
        'path': directory.relative_to(ROOT).as_posix(),
    }


def build_catalog():
    levels = load_levels()
    schema = json.loads((ROOT / 'task.schema.json').read_text(encoding='utf-8'))
    jsonschema.Draft202012Validator.check_schema(schema)
    validator = jsonschema.Draft202012Validator(schema)
    index, tasks = [], []
    seen, dois = set(), set()
    paths = sorted(p for field in FIELDS for p in (ROOT / field).glob('*/*/spec.yaml'))
    if not paths:
        raise ValueError('No task specifications found')
    for path in paths:
        t = yaml.safe_load(path.read_text(encoding='utf-8'))
        validator.validate(t)
        text = (path.parent / 'TASK.md').read_text(encoding='utf-8')
        validate_task(t, path, text, levels)
        key = (t['challenge_id'], t['task_version'])
        if key in seen or t['source']['doi'] in dois:
            raise ValueError(f'{path}: duplicate task/version or DOI')
        seen.add(key)
        dois.add(t['source']['doi'])
        index.append(index_entry(t, path.parent))
        tasks.append({'spec': t, 'task_markdown': text})
    return {'schema_version': schema['properties']['schema_version']['const'],
            'levels': levels, 'levels_by_field': {'digital': load_levels('digital')},
            'index': index, 'tasks': tasks}


def work_plan(catalog, challenge_id, level):
    matches = [(row, task['spec']) for row, task in zip(catalog['index'], catalog['tasks'])
               if row['challenge_id'] == challenge_id]
    if len(matches) != 1:
        raise ValueError(f'Expected one task for {challenge_id}, found {len(matches)}')
    row, spec = matches[0]
    if level not in row['levels']:
        raise ValueError(f'Unsupported level: {level}')
    levels = catalog['levels_by_field'].get(row['field'], catalog['levels'])
    plan = {
        'challenge_id': challenge_id, 'task_version': row['task_version'],
        'challenge_level': level, 'path': row['path'], 'target_dut': spec['scope']['target_dut'],
        'trial_readiness': spec['trial_readiness'], 'acceptance_status': spec['review']['acceptance_status'],
        'local_only_by_default': spec['deliverables']['local_only_by_default'],
        **levels[level],
    }
    if row['field'] == 'digital':
        plan['digital_verification'] = spec['digital_verification']
    if 'post_layout' in plan['stages']:
        plan['layout_focus'] = spec['scope']['layout_focus']
        plan['comparison_metric_ids'] = spec['scope']['comparison_metric_ids']
    return plan


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--export', type=Path, help='Write the complete website catalog as JSON')
    parser.add_argument('--challenge', help='Challenge ID for a local work plan')
    parser.add_argument('--level', choices=('L1', 'L2', 'L3'), help='Target level for the work plan')
    args = parser.parse_args()
    if (args.challenge is None) != (args.level is None):
        parser.error('--challenge and --level must be used together')
    if args.export and args.level:
        parser.error('Use --export for the full catalog or --challenge/--level for one work plan')
    catalog = build_catalog()
    if args.level:
        try:
            plan = work_plan(catalog, args.challenge, args.level)
        except ValueError as exc:
            parser.error(str(exc))
        print(json.dumps(plan, ensure_ascii=False, indent=2))
        return
    if args.export:
        args.export.parent.mkdir(parents=True, exist_ok=True)
        args.export.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    rows = catalog['index']
    print(json.dumps({
        'tasks': len(rows), 'fields': Counter(row['field'] for row in rows),
        'levels': Counter(level for row in rows for level in row['levels']),
        'unique_dois': len({task['spec']['source']['doi'] for task in catalog['tasks']}),
        'conditions': sum(row['condition_count'] for row in rows),
        'metrics': sum(row['metric_count'] for row in rows),
        'proposed_unfrozen_targets': sum(row['proposed_numeric_targets'] for row in rows),
        'readiness': Counter(row['trial_readiness'] for row in rows),
        'yaml_schema_and_references': 'PASS', 'electrical_simulation': 'NOT_RUN', 'drc': 'NOT_RUN',
    }, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
