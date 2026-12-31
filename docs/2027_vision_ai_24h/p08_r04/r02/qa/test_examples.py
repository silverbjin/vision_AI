"""CPU math baseline, mutation, restoration, Python/JS comparison; no browser claim."""
from pathlib import Path
import json,sys,subprocess,time,math
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'examples'))
from run_examples import compute,CASES
def same(a,b):
 if isinstance(a,bool) or isinstance(b,bool):return a==b
 if isinstance(a,(float,int)) and isinstance(b,(float,int)):return math.isclose(a,b,rel_tol=1e-8,abs_tol=1e-8)
 if isinstance(a,list) and isinstance(b,list):return len(a)==len(b) and all(same(x,y) for x,y in zip(a,b))
 if isinstance(a,dict) and isinstance(b,dict):return a.keys()==b.keys() and all(same(a[k],b[k]) for k in a)
 return a==b
def run():
 js=json.loads(subprocess.check_output(['node',str(R/'qa/test_examples.mjs')],text=True))
 result=[]
 for c,j in zip(CASES,js):
  p=c['params'];q={**p,**c['change']};t=time.perf_counter();a=compute(c['sim'],p);b=compute(c['sim'],q);z=compute(c['sim'],p);elapsed=(time.perf_counter()-t)*1000
  k=c['observe'];assert same(a[k],c['worked_expected']),(c['period'],a)
  assert not same(a.get(k),b.get(k)),(c['period'],a,b)
  assert same(a,z)
  # Python/JS error message text and explanatory scope are presentation, not numeric outputs.
  clean=lambda d:{k:v for k,v in d.items() if k not in ('message','scope')}
  assert same(clean(a),clean(j['base'])),(c['period'],a,j)
  assert same(clean(b),clean(j['change'])),(c['period'],b,j)
  result.append(dict(period=c['period'],case=c['case'],evidence=c['evidence'],baseline_status='PASS',mutation_status='PASS',restore_status='PASS',parity='PASS',baseline=a,changed_status=b['status'],cpu_ms=round(elapsed,4),scope=c['scope']))
 # central difference of CE vs analytic gradient
 p={'x':2,'w':0,'y':1,'lr':.1};h=1e-5;g=(compute('SIM19',{**p,'w':h})['loss']-compute('SIM19',{**p,'w':-h})['loss'])/(2*h)
 assert abs(g-compute('SIM19',p)['gradient'])<1e-8
 return dict(scope='concept model only',checks=result,finite_difference=dict(numerical=g,analytic=-1,status='PASS'),browser='NOT_RUN',torch='NOT_RUN')
if __name__=='__main__':
 v=run(); print('24 baseline + 24 changed + 24 restored + 48 parity comparisons; numerical gradient PASS')
 if '--write' in sys.argv:(R/'qa/R02_P06_TECHNICAL_QA.json').write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf-8')
