"""Draft consistency checks; not a deployment approval."""
import json,re,zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
b=Path(__file__).resolve().parents[1]
rows=json.loads((b/'p07_qa/session_map.json').read_text())
vis=json.loads((b/'p08_slides/visual_map.json').read_text())
assert len(rows)==len(vis)==24
assert all(sum(r['minutes'])+r['exam_proposal']==50 for r in rows)
assert sum(r['ncs']!='-' for r in rows)==10
for d in (1,2,3):
 s=(b/f'P08_DAY{d}_LECTURE_KO.md').read_text()
 assert re.findall(r'^## (P\d{2}) —',s,re.M)==[r['period'] for r in rows if r['day']==d]
 for h in ('핵심 개념','기본 학습·실습','선택 심화','확인 및 제출'):
  assert s.count('### '+h)==8
for i,v in enumerate(vis):
 assert v['period']==rows[i]['period'] and v['concept_slide']==2*i+2 and v['lab_slide']==2*i+3
with zipfile.ZipFile(b/'p08_slides/P08_VISION_AI_24_PERIODS_KO_R01.pptx') as z:
 assert z.testzip() is None
 ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
 names=[n for n in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml',n)]
 assert len(names)==49
 for i,r in enumerate(rows):
  for n in (2*i+2,2*i+3):
   txt=' '.join(t.text or '' for t in ET.fromstring(z.read(f'ppt/slides/slide{n}.xml')).findall('.//a:t',ns))
   assert r['period'] in txt
   if n%2==1: assert r['evidence'] in txt and '기본 학습·실습' in txt and '선택 심화' in txt
assert 'HOLD' in (b/'P08_RELEASE_POLICY_KO.md').read_text() or 'NOT_RUN' in (b/'P08_RELEASE_POLICY_KO.md').read_text()
print('P08 DRAFT PASS: 24 periods, 49 slides, 24 diagrams, 1200 minutes, NCS 10+14; final release HOLD')
