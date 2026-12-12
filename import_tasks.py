"""Structural checks only; requires jsonschema and PyYAML (pip install jsonschema pyyaml)."""
import json,collections,re,argparse
from pathlib import Path
import yaml,jsonschema
root=Path(__file__).resolve().parent
field_directories=('analog-mixed-signal','digital','rf','silicon-photonics')
paths=sorted(path for directory in field_directories for path in (root/directory).glob('*/*/spec.yaml'))
assert paths, 'No task specifications found'
schema=json.loads((root/'task.schema.json').read_text())
total_m=total_c=total_proposed=0;doi=set();states=collections.Counter();index=[];tasks=[]
seen=set()
for path in paths:
 d=path.parent; t=yaml.safe_load(path.read_text(encoding='utf-8'))
 jsonschema.validate(t,schema)
 assert (d/'TASK.md').is_file()
 task_text=(d/'TASK.md').read_text(encoding='utf-8')
 assert all(x in task_text for x in ('## 数据安全、脱敏与免责声明','## 设计报告（必交）','REPORT.md','不得上传至平台网站','性能指标对比表','参与打榜须知与合规声明','2026-12-11-v1','不公开'))
 assert d.parent.name==t['challenge_id'] and d.name==t['task_version']
 assert d.parent.parent.name==t['field'].replace('_','-'), f'Field/directory mismatch: {path}'
 key=(t['challenge_id'],t['task_version'])
 assert key not in seen;seen.add(key)
 assert t['source']['doi'] not in doi;doi.add(t['source']['doi'])
 src=t['source']; env=t['environment']
 row={'challenge_id':t['challenge_id'],'display_id':t['display_id'],'task_version':t['task_version'],'status':t['status'],'challenge_status':'candidate','published':False,'legacy_id':t.get('legacy_id'),'title':t['title'],'field':t['field'],'year':src['year'],'venue':src['venue'],'node_nm':env['node_nm'],'track':t.get('track','planar_mature'),'foundry':env['foundry'],'trial_readiness':t['trial_readiness'],'difficulty':t.get('difficulty'),'metric_count':len(t['metrics']),'condition_count':len(t['conditions']),'proposed_numeric_targets':sum(m['acceptance'].get('op') is not None for m in t['metrics']),'full_text_status':src['full_text_status'],'source_url':src.get('full_text_url') or src['doi_url'],'path':d.relative_to(root).as_posix()}
 index.append(row);tasks.append({'spec':t,'task_markdown':(d/'TASK.md').read_text(encoding='utf-8')})
 assert len({c['id'] for c in t['conditions']})==len(t['conditions'])
 assert len({m['id'] for m in t['metrics']})==len(t['metrics'])
 ids={c['id'] for c in t['conditions']}
 for c in t['conditions']:
  assert c.get('source') and c['label']
  assert len({p['id'] for p in c['parameters']})==len(c['parameters'])
 for m in t['metrics']:
  assert m['condition_id'] in ids and m['paper_reference'].get('source')
  a=m['acceptance'];op=a.get('op')
  assert a['required'] is False
  if op is not None:
   assert op in ['>=','<=','>','<','==','within']
   if op=='within':assert isinstance(a['lower'],(int,float)) and isinstance(a['upper'],(int,float)) and a['lower']<=a['upper']
   else:assert isinstance(a['value'],(int,float,bool))
   total_proposed+=1
 if env['node_nm']<28: assert t.get('track')=='advanced_process' and t['trial_readiness']=='scope_review_required'
 if t['source']['full_text_status']=='verified_user_supplied':
  assert t['source']['full_text_url'] is None and re.fullmatch('[0-9a-f]{64}',t['source']['verified_pdf_sha256'])
  assert t['source']['expected_pdf_pages']>=2
 elif t['source']['full_text_status']=='verified_download':
  assert t['source']['full_text_url'].startswith('https://') and re.fullmatch('[0-9a-f]{64}',t['source']['verified_pdf_sha256'])
  assert t['source']['expected_pdf_pages']>=2
 else:assert t['trial_readiness']=='blocked_fulltext' and t['source']['full_text_url'] is None
 states[t['trial_readiness']]+=1;total_m+=len(t['metrics']);total_c+=len(t['conditions'])
 assert not t['source']['bundled']
 # Role completeness, deliberately no pre-written EDA scripts/testbench.
 assert set(['netlist','testbench','measurement_code','raw_evidence','manifest_json','result_json','replay_instructions','design_report'])==set(t['deliverables']['required_roles'])
parser=argparse.ArgumentParser(description='Validate source YAML and optionally export website-import JSON.')
parser.add_argument('--export', type=Path, help='Output combined JSON file; default validates only')
args=parser.parse_args()
if args.export:
 args.export.parent.mkdir(parents=True,exist_ok=True)
 args.export.write_text(json.dumps({'schema_version':'0.2','index':index,'tasks':tasks},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'tasks':len(index),'fields':dict(collections.Counter(row['field'] for row in index)),'unique_dois':len(doi),'conditions':total_c,'metrics':total_m,'proposed_unfrozen_targets':total_proposed,'readiness':dict(states),'yaml_schema_and_references':'PASS','electrical_simulation':'NOT_RUN'},ensure_ascii=False,indent=2))
