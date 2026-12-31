"""R02 immutable manifest, time/trace, PPTX text, rubric, inherited gates. No release assertion."""
from pathlib import Path
import csv,json,hashlib,re,zipfile,statistics
from xml.etree import ElementTree as ET
R=Path(__file__).resolve().parents[1]
def read(s):return json.loads((R/s).read_text())
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def txt(z,i):return [x.text or '' for x in ET.fromstring(z.read(f'ppt/slides/slide{i}.xml')).findall('.//{http://schemas.openxmlformats.org/drawingml/2006/main}t')]
def main():
 manifest=read('audit/R02_P08_RELEASE_MANIFEST.json')
 for x in manifest['files']:
  assert not any(t in x['path'].lower() for t in ('private','solution','exam_bank','secret','__pycache__'))
  assert sha(R/x['path'])==x['sha256']
 rows=read('student/lectures/lecture_content_r02.json');cases=read('cases.json')
 assert len(rows)==len(cases)==24
 assert all(sum(x['minutes'])+x['exam_proposal']==50 for x in rows)
 assert [x['period'] for x in rows]==[f'P{i:02}' for i in range(1,25)]
 assert len(list((R/'student/lab_guides').glob('P*_LAB_KO.md')))==24
 assert len(read('audit/R02_P05_SLIDE_MANIFEST.json'))==144
 assert len(list(csv.DictReader((R/'audit/R02_P05_TRACEABILITY_MATRIX.csv').open())))==144
 g=read('audit/R02_P08_GATE_REGISTER.json');old=read('audit/R02_P00_GATE_SNAPSHOT.json')['gate_register']
 assert old==g['inherited_snapshot'] and g['acceptance']=='HOLD'
 if (R.parent/'qa/gate_register.json').exists():assert json.loads((R.parent/'qa/gate_register.json').read_text())==old
 L=R/'student/lectures'
 with zipfile.ZipFile(L/'P08_R04_R02_24_PERIODS_KO.pptx') as a:
  assert a.testzip() is None and sum(bool(re.fullmatch(r'ppt/slides/slide\d+\.xml',x)) for x in a.namelist())==145
  for day in range(1,4):
   with zipfile.ZipFile(L/f'P08_R04_R02_DAY{day}_KO.pptx') as b:
    assert b.testzip() is None and sum(bool(re.fullmatch(r'ppt/slides/slide\d+\.xml',x)) for x in b.namelist())==49
    for i in range(2,50):assert txt(a,(day-1)*48+i)==txt(b,i)
 weights=dict(zip('accuracy mechanism causality beginner visual lab debug repro assessment'.split(),[15,15,15,10,10,10,10,10,5]))
 scores=list(csv.DictReader((R/'qa/R02_P06_SLIDE_QUALITY_SCORES.csv').open()));assert len(scores)==144
 for r in scores:
  w=sum(v for k,v in weights.items() if r[k]!='N/A')
  assert w==int(r['applicable_weight'])
  assert float(r['score'])==round(100*sum(v*int(r[k])/5 for k,v in weights.items() if r[k]!='N/A')/w,2)
 assert round(statistics.mean(float(r['score']) for r in scores),2)==72.19
 print('R02 candidate allowlist, 24 periods, 144 trace, PPTX and rubric, inherited gates PASS; final HOLD')
if __name__=='__main__':main()
