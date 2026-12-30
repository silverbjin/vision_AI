"""P08-R03, student-candidate static checks (not runtime evidence)."""
import hashlib, json, re, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
from collections import Counter
here=Path(__file__).resolve().parent
base=here.parent.parent
def load(p): return json.loads(p.read_text(encoding='utf-8'))
def hashfile(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def blob(p):
 b=p.read_bytes();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
c=load(here/'lecture_content.json'); s=load(here/'slide_manifest.json'); v=load(here/'visual_ledger.json')
assert [r['period'] for r in c]==[f'P{i:02}' for i in range(1,25)]
assert [r['evidence'] for r in c]==[f'E{i:02}' for i in range(1,25)]
assert Counter(r['day'] for r in c)=={1:8,2:8,3:8}
assert all(sum(r['minutes'])+r['exam_proposal']==50 for r in c)
assert sum(sum(r['minutes'])+r['exam_proposal'] for r in c)==1200
assert Counter(r['ncs'] for r in c if r['ncs'] in ('N1','N2','N3','N4'))=={'N1':1,'N2':2,'N3':2,'N4':5}
assert len(s)==len(v)==144 and len({x['slide_id'] for x in s})==144 and len({x['visual_id'] for x in v})==144
orig=load(base/'p07_qa/session_map.json')
for r,o in zip(c,orig):
 for k in ('period','day','ncs','evidence','minutes','exam_proposal','route'): assert r[k]==o[k],(r['period'],k)
 assert len(r['slides'])==6
 m=here/(r['period']+'_STUDENT_KO.md'); assert m.exists()
 content=m.read_text()
 assert '기본' in content and '심화' in content and r['evidence'] in content
 for link in re.findall(r'\]\(([^)]+)\)',content):
  if '://' not in link: assert (m.parent/link.split('#')[0]).exists(),(m,link)
for i,x in enumerate(s):
 r=c[i//6]; z=r['slides'][i%6]
 assert x['slide_id']==f"{r['period']}-S{i%6+1:02}" and x['slide_number']==i+2
 assert x['title']==z['title'] and v[i]['slide_id']==x['slide_id']
 assert v[i]['source_sha256']==hashfile(here/'lecture_content.json')
 assert v[i]['public_candidate'] and v[i]['rights'].startswith('own content')
ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
def read_deck(p,n):
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None
  root=ET.fromstring(z.read('ppt/presentation.xml'))
  assert len(root.find('p:sldIdLst',ns))==n
  size=root.find('p:sldSz',ns); assert int(size.attrib['cx'])*9==int(size.attrib['cy'])*16
  assert not any(i.startswith('ppt/media/') for i in z.namelist()),'unexpected embedded media'
  result=[]
  for i in range(1,n+1):
   x=ET.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
   result.append([t.text for t in x.findall('.//a:t',ns)])
   assert f'ppt/notesSlides/notesSlide{i}.xml' in z.namelist()
  return result
a=read_deck(here/'P08_R03_24_PERIODS_KO.pptx',145)
for d in range(1,4):
 b=read_deck(here/f'P08_R03_DAY{d}_KO.pptx',49)
 assert b[1:]==a[1+(d-1)*48:1+d*48]
for i,x in enumerate(s):
 assert x['title'] in a[i+1],(i,x['title'])
manifest=load(here/'source_manifest.json')
for p,h in manifest['source_git_blob_sha'].items(): assert blob(base/p)==h,(p,'source changed')
for p,h in manifest['candidate_sha256'].items(): assert hashfile(here/p)==h,(p,'candidate changed')
assert set(manifest['candidate_sha256'])=={str(p.relative_to(here)) for p in here.rglob('*') if p.is_file() and p.name!='source_manifest.json'},'candidate allowlist mismatch'
cpu=load(here/'qa/colab_cpu_rehearsal.json'); local=load(here/'qa/local_cpu_regression.json')
assert cpu['observed']==local['observed'] and cpu['status']=='PASS' and cpu['manufacturing']=='NOT_RUN'
gpu=load(here/'qa/colab_gpu_rehearsal.json')
assert gpu['execution']=='PASS' and gpu['inspection_effectiveness']=='FAIL' and gpu['completed_marker']=='SYNTHETIC_SMOKE_DONE'
assert all(x['coverage']==0 and x['review']==16 and x['precision'] is None for x in gpu['test'].values())
assert gpu['manufacturing']=='NOT_RUN' and gpu['file']['missing']=='ERROR'
assert not any('INSTRUCTOR' in p.name.upper() for p in here.rglob('*') if p.is_file())
print('PASS: 24 sessions / 144 body slides / 145+3x49 / 144 visuals; source, mapping, links, notes, binary and public scope')
