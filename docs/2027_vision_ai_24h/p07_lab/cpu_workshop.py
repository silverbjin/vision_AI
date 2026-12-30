"""P07 original synthetic CPU exercise. No actual dataset, pretrained model or camera."""
import csv, json, sys, tempfile
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'p05_lab'))
from core import manifest, fixed_test, sha, decision, metrics, bbox_rule, inspect_file

def exercise():
    # Unique, tiny generated fixtures; labels are made-up, not real products.
    with tempfile.TemporaryDirectory() as td:
        root=Path(td); rows=[]
        for i,split in enumerate(('train','val','test')):
            for j,label in enumerate(('OK','NG')):
                path=root/f'{split}_{label}.png'
                Image.new('RGB',(32+i,24),(30+i*30+j*100,20,30)).save(path)
                rows.append(dict(relative_path=path.name,label=label,group_id=f'g{i}{j}',split=split,sha256=sha(path)))
        def write_csv(data):
            file=root/'manifest.csv'
            with file.open('w',newline='',encoding='utf-8') as f:
                w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(data)
            return file
        approved=manifest(write_csv(rows),root)
        assert len(approved)==6
        leak=[dict(r) for r in rows]; leak[-1]['group_id']=leak[0]['group_id']
        try: manifest(write_csv(leak),root)
        except ValueError as err: assert 'group leakage' in str(err)
        else: raise AssertionError('leak not detected')
        changed=[dict(r) for r in rows]; changed[-1]['label']='OK'
        try: fixed_test(approved,changed)
        except ValueError: pass
        else: raise AssertionError('changed test not detected')
        fixed_test(approved,approved)
        with Image.open(root/rows[0]['relative_path']) as im:
            shape=[im.mode,im.size,im.resize((224,224)).size]
        scores=[decision(p,.4,.6) for p in (.1,.4,.6,float('nan'))]
        assert scores==['OK','REVIEW','NG','ERROR']
        pairs=[('OK','OK'),('NG','NG'),('OK','NG'),('NG','OK'),('NG','REVIEW'),('OK','ERROR')]
        m=metrics(pairs); assert m['coverage']==4/6 and m['precision']==.5 and m['recall']==.5
        detections=[('Bolt',.9,(0,0,10,10)),('Nut',.8,(20,0,30,10))]
        boxes=[bbox_rule(d,{'Bolt':1,'Nut':1})[0] for d in (detections,detections[:1],detections+detections[:1])]
        assert boxes==['OK','NG','NG']
        # Mock scores only; explicitly not neural inference.
        path=root/rows[0]['relative_path']
        preds=[inspect_file(path,lambda _:p,.4,.6)['decision'] for p in (.2,.5,.8)]
        preds.append(inspect_file(root/'missing.png',lambda _:0,.4,.6)['decision'])
        corrupt=root/'corrupt.png'; corrupt.write_text('not an image')
        preds.append(inspect_file(corrupt,lambda _:0,.4,.6)['decision'])
        assert preds==['OK','REVIEW','NG','ERROR','ERROR']
        return dict(scope='SYNTHETIC_FIXTURES_AND_MOCK_SCORES_ONLY',manifest_rows=len(approved),group_leak='REJECTED',fixed_test='PASS',changed_test='REJECTED',image=shape,boundaries=scores,metrics=m,bbox=boxes,file=preds)

if __name__=='__main__': print(json.dumps(exercise(),ensure_ascii=False,indent=2))
