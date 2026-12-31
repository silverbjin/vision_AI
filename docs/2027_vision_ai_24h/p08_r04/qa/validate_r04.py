"""R04 public candidate checks — strict acceptance deliberately separated."""
import argparse,csv,hashlib,json,math
from pathlib import Path,PurePosixPath
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def require(ok,message):
 if not ok: raise ValueError(message)
def validate_sessions(rows):
 require(len(rows)==24,'24 periods required')
 for i,r in enumerate(rows,1):
  require(r['period']==f'P{i:02}' and r['evidence']==f'E{i:02}' and r['day']==(i-1)//8+1 and sum(r['minutes'])+r.get('exam_proposal',0)==50,'period/time mismatch')
def validate_ids(ids):
 require(len(ids)==144 and set(ids)=={f'P{i:02}-S{j:02}' for i in range(1,25) for j in range(1,7)},'slide identity mismatch')
def validate_history(old,new):
 require(old==new,'inherited history changed')
def validate_paths(paths):
 for p in paths:
  q=PurePosixPath(p)
  require(not q.is_absolute() and '..' not in q.parts and not any(t in p.lower() for t in ('private','solution','instructor_24','exam_bank','secret')) and q.suffix in ('.md','.csv','.json','.py','.html','.ipynb','.yml','.txt','.pptx','.mjs'),'forbidden path: '+p)
def decision(p,lo,hi):
 require(0<=lo<=hi<=1,'threshold order')
 if not isinstance(p,(int,float)) or isinstance(p,bool) or not math.isfinite(p) or not 0<=p<=1:return 'ERROR'
 return 'OK' if p<lo else 'NG' if p>=hi else 'REVIEW'
def metrics(pairs):
 c=Counter(pairs);require(all(y in ('NG','OK') and p in ('NG','OK','REVIEW','ERROR') for y,p in pairs),'unknown label')
 tp,tn,fp,fn=(c['NG','NG'],c['OK','OK'],c['OK','NG'],c['NG','OK'])
 div=lambda a,b:a/b if b else None
 return dict(TP=tp,TN=tn,FP=fp,FN=fn,review=sum(c[y,'REVIEW'] for y in ('OK','NG')),error=sum(c[y,'ERROR'] for y in ('OK','NG')),coverage=div(tp+tn+fp+fn,len(pairs)),precision=div(tp,tp+fp),recall=div(tp,tp+fn),f1=div(2*tp,2*tp+fp+fn))
def validate_fixed_test(v0,v1):
 for rows in (v0,v1):
  groups={}
  for r in rows: require(groups.setdefault(r['group'],r['split'])==r['split'],'group leakage')
 def test(rows):return sorted(json.dumps(r,sort_keys=True) for r in rows if r['split']=='test')
 require(test(v0)==test(v1),'test changed')
def validate(stage,strict=False):
 root=ROOT; base=json.loads((root/'R04_BASELINE_EVIDENCE.json').read_text())
 sessions=json.loads((root/'audit/session_map.json').read_text());validate_sessions(sessions)
 rows=list(csv.DictReader((root/'audit/slide_quality_matrix.csv').open()))
 require(len(rows)==145,'145 audit rows required');validate_ids([r['slide_id'] for r in rows if r['slide_id']!='COVER'])
 if (root/'qa/gate_register.json').exists():
  g=json.loads((root/'qa/gate_register.json').read_text());validate_history(base['gates'],g['inherited'])
  if strict:require(all(s=='PASS' for k,s in g['current'].items() if k not in ('G7',)),'release blocked by incomplete gate')
 elif strict:raise ValueError('missing gates')
 if stage in 'BCDEFGHI' and (root/'audit/instructor_coverage.json').exists():
  require(len(json.loads((root/'audit/instructor_coverage.json').read_text()))==24,'instructor coverage')
 if stage in 'DEFGHI':require(len(list((root/'student/lab_guides').glob('P*_LAB_KO.md')))==24,'lab coverage')
 if stage in 'HI':require(len(json.loads((root/'rehearsal/period_matrix.json').read_text()))==24,'rehearsal coverage')
 if (root/'release_manifest.json').exists():
  entries=json.loads((root/'release_manifest.json').read_text())['files'];validate_paths([x['path'] for x in entries])
  for x in entries:
   require(hashlib.sha256((root/x['path']).read_bytes()).hexdigest()==x['sha256'],'hash mismatch: '+x['path'])
 print('PASS: candidate record/structure checks (not execution, pedagogy or release acceptance)',stage)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--stage',choices=list('ABCDEFGHI'),required=True);p.add_argument('--strict-release',action='store_true');a=p.parse_args();validate(a.stage,a.strict_release)
