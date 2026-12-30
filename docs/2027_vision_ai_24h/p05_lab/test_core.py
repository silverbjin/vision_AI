import unittest,tempfile,csv
from pathlib import Path
from PIL import Image
from core import *
class TestCore(unittest.TestCase):
    def test_boundary(self):
        self.assertEqual([decision(p,.4,.6) for p in [.39,.4,.6,float('nan'),-1]],['OK','REVIEW','NG','ERROR','ERROR'])
    def test_metrics(self):
        m=metrics([('NG','NG'),('OK','NG'),('NG','OK'),('OK','OK'),('NG','REVIEW'),('OK','ERROR')])
        self.assertEqual((m['TP'],m['TN'],m['FP'],m['FN'],m['review'],m['error']),(1,1,1,1,1,1)); self.assertEqual(m['coverage'],4/6)
        self.assertIsNone(metrics([])['recall'])
    def test_bbox(self):
        d=[('Bolt',.9,(0,0,10,10)),('Nut',.8,(20,0,30,10))]
        self.assertEqual(bbox_rule(d,{'Bolt':1,'Nut':1})[0],'OK'); self.assertEqual(bbox_rule(d+d[:1],{'Bolt':1,'Nut':1})[0],'NG')
    def test_file(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'a.png'; Image.new('RGB',(8,8)).save(p)
            self.assertEqual(inspect_file(p,lambda im:.2,.4,.6)['decision'],'OK')
            self.assertEqual(inspect_file(p,lambda im:1/0,.4,.6)['decision'],'ERROR')
            self.assertEqual(inspect_file(p.with_name('missing.png'),lambda im:.1,.4,.6)['decision'],'ERROR')
    def test_manifest(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t); rows=[]
            for i,s in enumerate(('train','val','test')):
                for j,l in enumerate(('OK','NG')):
                    p=root/f'{s}{l}.png'; Image.new('RGB',(8,8),(i*2+j,0,0)).save(p)
                    rows.append(dict(relative_path=p.name,label=l,group_id=f'{s}{l}',split=s,sha256=sha(p)))
            def write():
                p=root/'m.csv'
                with p.open('w',newline='') as f:
                    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
                return p
            a=manifest(write(),root); fixed_test(a,a)
            rows[-1]['group_id']=rows[0]['group_id']
            with self.assertRaises(ValueError): manifest(write(),root)
            with self.assertRaises(ValueError): fixed_test(a,rows)
if __name__=='__main__': unittest.main()
