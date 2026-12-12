"""Download only exact public source URLs in the provided index, for authorized local study."""
import argparse,hashlib,urllib.request,sys
import yaml
from pathlib import Path
ROOT=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--id',dest='ids',action='append',help='challenge_id (repeatable); default lists all without downloading')
p.add_argument('--all',action='store_true',help='download all verified public-source files')
a=p.parse_args()
field_directories=('analog-mixed-signal','digital','rf','silicon-photonics')
paths=sorted(path for directory in field_directories for path in (ROOT/directory).glob('*/*/spec.yaml'))
index=[{'challenge_id':t['challenge_id'],'full_text_status':t['source']['full_text_status'],'path':p.parent.relative_to(ROOT).as_posix()} for p in paths for t in [yaml.safe_load(p.read_text())]]
selected=[r for r in index if a.all or r['challenge_id'] in (a.ids or [])]
if not selected:
 for row in index:print(row['challenge_id'],row['full_text_status'])
 sys.exit(0)
for row in selected:
 base=ROOT/row['path'];s=yaml.safe_load((base/'spec.yaml').read_text())['source']
 path=base/s['local_material_path'];url=s.get('full_text_url');expected=s.get('verified_pdf_sha256')
 if path.exists():
  print(('OK existing' if expected and hashlib.sha256(path.read_bytes()).hexdigest()==expected else 'REVIEW existing PDF version; not overwritten'),row['challenge_id']);continue
 if not url or not expected:print('LOCAL COPY REQUIRED: obtain full text through authorized access',row['challenge_id']);continue
 try:
  path.parent.mkdir(parents=True,exist_ok=True)
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; research reference acquisition)'})
  with urllib.request.urlopen(req,timeout=40) as resp: content=resp.read(40*1024*1024+1)
  if len(content)>40*1024*1024 or not content.startswith(b'%PDF-'):print('BLOCKED: not a verified PDF',row['challenge_id']);continue
  if hashlib.sha256(content).hexdigest()!=expected:
   candidate=path.with_name('paper.unverified.pdf')
   if not candidate.exists():candidate.write_bytes(content)
   print('REVIEW: bytes differ from verified copy. Saved separate paper.unverified.pdf; check DOI, version, full text, permission before promotion.',row['challenge_id']);continue
  path.write_bytes(content);print('OK',row['challenge_id'],len(content))
 except Exception as e:print('BLOCKED/UNAVAILABLE',row['challenge_id'],type(e).__name__,str(e)[:150])
