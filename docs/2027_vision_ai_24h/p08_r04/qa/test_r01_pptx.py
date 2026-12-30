"""Structural verification of the new candidate. Does not mean classroom/PowerPoint PASS."""
import unittest,csv,json,zipfile,hashlib,re
from pathlib import Path
from xml.etree import ElementTree as ET
R=Path(__file__).resolve().parents[1]
L=R/'student/lectures'
N={'a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
def txt(z,i):return [x.text or '' for x in ET.fromstring(z.read(f'ppt/slides/slide{i}.xml')).findall('.//a:t',N)]
class R01Candidate(unittest.TestCase):
 def test_package_and_daily_match(self):
  with zipfile.ZipFile(L/'P08_R04_24_PERIODS_KO.pptx') as a:
   self.assertIsNone(a.testzip())
   self.assertEqual(sum(bool(re.fullmatch(r'ppt/slides/slide\d+\.xml',x)) for x in a.namelist()),145)
   for day in range(1,4):
    with zipfile.ZipFile(L/f'P08_R04_DAY{day}_KO.pptx') as b:
     self.assertIsNone(b.testzip())
     self.assertEqual(sum(bool(re.fullmatch(r'ppt/slides/slide\d+\.xml',x)) for x in b.namelist()),49)
     for i in range(2,50):self.assertEqual(txt(a,(day-1)*48+i),txt(b,i))
 def test_manifest_and_history(self):
  rows=json.loads((L/'slide_manifest.json').read_text());self.assertEqual(len(rows),144)
  self.assertEqual(len({x['slide_id'] for x in rows}),144)
  self.assertEqual(sum(x['content_delta'] for x in rows),96)
  ev=json.loads((R/'qa/r01/pptx_verification.json').read_text())
  self.assertEqual(ev['acceptance'],'HOLD');self.assertEqual(ev['full_size_all'],'NOT_RUN')
  for x in ev['files']:self.assertEqual(hashlib.sha256((L/x['file']).read_bytes()).hexdigest(),x['sha256'])
  self.assertEqual(json.loads((R/'qa/gate_register.json').read_text())['inherited'],json.loads((R/'R04_BASELINE_EVIDENCE.json').read_text())['gates'])
 def test_score_arithmetic(self):
  weights=dict(zip('accuracy mechanism causality beginner visual lab debug repro assessment'.split(),[15,15,15,10,10,10,10,10,5]))
  with (R/'audit/r01/slide_quality_scores.csv').open() as f:rows=list(csv.DictReader(f))
  self.assertEqual(len(rows),290)
  for r in rows:
   if r['slide_id']=='COVER':self.assertEqual(r['score'],'N/A');continue
   w=sum(w for k,w in weights.items() if r[k]!='N/A')
   self.assertEqual(w,int(r['applicable_weight']))
   self.assertAlmostEqual(float(r['score']),round(100*sum(w*int(r[k])/5 for k,w in weights.items() if r[k]!='N/A')/w,2))
