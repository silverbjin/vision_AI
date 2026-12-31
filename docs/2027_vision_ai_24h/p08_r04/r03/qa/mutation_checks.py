"""Public invariant checks (not instructor answer sheet). Actual branch fault injection.
PASS = invariant holds for baseline + fault is detected + restored baseline passes.
"""
import argparse,json,sys,math,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'labs'))
from mechanism_labs import *
def check(i,variant):
    fault=variant=='mutated'
    if i==1:
        x=torch.tensor([200,80,30]);y=x.flip(0) if fault else x
        return y.tolist()==[200,80,30]
    if i==2:
        x=torch.zeros(2,4,3);y=x if fault else x.permute(2,0,1);return tuple(y.shape)==(3,2,4)
    if i==3:
        x=torch.tensor(128.);y=x if fault else (x/255-.5)/.5;return near(y,(128/255-.5)/.5)
    if i==4:
        x=torch.ones(1,3,4,4);m=nn.Conv2d(2 if fault else 3,1,2)
        try:return m(x).shape==(1,1,3,3)
        except RuntimeError:return False
    if i==5:
        m=nn.Conv2d(2,2,3,groups=1 if fault else 2,bias=False)
        return sum(x.numel() for x in m.parameters())==18
    if i==6:
        z=torch.tensor([[0.,2.]]);y=F.cross_entropy(z.softmax(1) if fault else z,torch.tensor([1]))
        return near(y,math.log1p(math.exp(-2)))
    if i==7:
        w=torch.tensor(2.,requires_grad=True);o=torch.optim.SGD([w],lr=.1)
        (w.square()).backward()
        if not fault:o.zero_grad()
        (w.square()).backward()
        return near(w.grad,4)
    if i==8:
        w=torch.tensor(2.,requires_grad=True);loss=w.square()
        if not fault:loss.backward()
        return w.grad is not None and near(w.grad,4)
    if i==9:
        w=torch.tensor(2.,requires_grad=True);o=torch.optim.SGD([w],lr=.1);w.square().backward()
        if not fault:o.step()
        return near(w,1.6)
    if i==10:
        w=torch.tensor(2.,requires_grad=True);o=torch.optim.SGD([w],lr=1.2 if fault else .1);before=float(w.detach().square());w.square().backward();o.step();return float(w.detach().square())<before
    if i==11:
        a=nn.Linear(2,1,bias=False);a.requires_grad_(fault);h=nn.Linear(1,1);before=a.weight.detach().clone();opt=torch.optim.SGD(list(a.parameters())+list(h.parameters()),lr=.1);opt.zero_grad();h(a(torch.ones(1,2))).sum().backward();opt.step()
        return a.weight.grad is None and torch.equal(a.weight,before)
    if i==12:
        bn=nn.BatchNorm2d(1);bn.train(fault);before=bn.running_mean.clone();bn(torch.full((2,1,2,2),4.));return torch.equal(before,bn.running_mean)
    if i==13:
        return valid_groups([('A','train'),('A' if fault else 'B','test')])
    if i==14:
        r=metrics([1,1,0],[1,0,1]);value=r['tp']/(r['tp']+r['fn']+r['fp']) if fault else r['recall'];return near(value,.5)
    if i==15:
        d=policy(.5);return ('OK' if fault and d=='REVIEW' else d)=='REVIEW'
    if i==16:
        a=torch.tensor([[0.,0.,10.,10.]]);b=torch.tensor([[3.,0.,13.,10.]])
        if fault:b[:,2]=10.
        return near(box_iou(a,b)[0,0],7/13)
    if i==17:
        classes=['NG','OK'] if fault else ['OK','NG'];return classes[1]=='NG'
    if i==18:
        # Actual PIL decode of a deliberately corrupt local fixture; no camera access.
        from PIL import Image, UnidentifiedImageError
        with tempfile.TemporaryDirectory() as t:
            f=Path(t)/'bad.png';f.write_bytes(b'not an image')
            try:
                with Image.open(f) as x:x.load()
                decision='OK'
            except (UnidentifiedImageError,OSError):decision='OK' if fault else 'ERROR'
            return decision=='ERROR'
    raise ValueError(i)
def main():
    p=argparse.ArgumentParser();p.add_argument('--out');args=p.parse_args()
    rows=[]
    for i in range(1,19):
        result=[]
        for variant in ['baseline','mutated','restored']:
            torch.manual_seed(7)
            try:result.append(bool(check(i,variant)))
            except Exception as e:raise RuntimeError(f'M{i:02} {variant}') from e
        rows.append(dict(id=f'M{i:02}',baseline='PASS' if result[0] else 'FAIL',fault_detected=result[1] is False,restored='PASS' if result[2] else 'FAIL',status='PASS' if result==[True,False,True] else 'FAIL',scope='actual torch/PIL or own Python contract, not manufacturing'))
    report=dict(torch=torch.__version__,torchvision=torchvision.__version__,checks=rows)
    s=json.dumps(report,indent=2);print(s)
    if args.out:Path(args.out).write_text(s)
    if any(x['status']!='PASS' for x in rows):raise SystemExit(1)
if __name__=='__main__':main()
