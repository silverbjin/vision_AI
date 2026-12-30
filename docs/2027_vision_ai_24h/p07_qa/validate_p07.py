"""Static course contract: not a manufacturing benchmark or a rights audit."""
import ast,json,re,sys
from pathlib import Path
base=Path(__file__).resolve().parents[1]
rows=json.loads((base/'p07_qa/session_map.json').read_text())
assert [r['period'] for r in rows]==[f'P{i:02}' for i in range(1,25)]
assert [r['evidence'] for r in rows]==[f'E{i:02}' for i in range(1,25)]
assert [r['day'] for r in rows]==[1]*8+[2]*8+[3]*8
assert [r['ncs'] for r in rows]==['N1','N2','N2','N3','N4','N4','N3','N4','N4','N4']+['-']*14
assert [r['exam_proposal'] for r in rows]==[20 if i in (10,24) else 0 for i in range(1,25)]
assert all(len(r['minutes'])==5 and sum(r['minutes'])+r['exam_proposal']==50 for r in rows)
assert sum(sum(r['minutes'])+r['exam_proposal'] for r in rows)==1200
for day in range(1,4):
    s=(base/f'P07_DAY{day}_LECTURE_KO.md').read_text()
    ids=re.findall(r'^## (P\d{2}) —',s,re.M)
    assert ids==[r['period'] for r in rows if r['day']==day]
    for heading in ('### 핵심 개념','### 기본 학습·실습','### 선택 심화','### 확인 및 제출'):
        assert s.count(heading)==8,(day,heading)
notebooks=[base/'p05_lab/student/synthetic_colab.ipynb',base/'p05_lab/student/actual_colab.ipynb',base/'p07_lab/cpu_workshop_colab.ipynb']
for p in notebooks:
    data=json.loads(p.read_text()); assert data['nbformat']==4
    for i,c in enumerate(data['cells']):
        if c['cell_type']=='code':
            assert c.get('execution_count') is None and not c.get('outputs')
            ast.parse(''.join(c['source']),filename=f'{p.name}:{i}')
# No binary training assets in P07 lab/QA. Filename check only; manual rights review still required.
for folder in ('p07_lab','p07_qa'):
    for p in (base/folder).rglob('*'):
        if p.is_file() and '__pycache__' not in p.parts:
            assert p.suffix in ('.py','.ipynb','.json','.md'),p
print('P07 STATIC PASS: 24 periods / 24 evidence IDs / 1200 minutes / NCS 10+14 / 3 notebooks parse')
