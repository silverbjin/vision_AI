"""Rights-gated Colab experiments. Data and initial weights must be locally authorized."""
import argparse, json, random, time, platform
from pathlib import Path
from datetime import datetime, timezone
from core import manifest, fixed_test, metrics, decision, sha, inspect_file

def run(root,v0,v1,out,weight,rights):
    import torch, torchvision
    from torch import nn
    from torch.utils.data import Dataset, DataLoader
    from torchvision import models, transforms
    from PIL import Image
    assert rights and rights.strip(), 'HOLD: rights approval reference required'
    root=Path(root); out=Path(out); out.mkdir(parents=True,exist_ok=False)
    r0=manifest(v0,root); r1=manifest(v1,root) if v1 else None
    if r1: fixed_test(r0,r1)
    seed=42; device=torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    if device.type!='cuda': raise RuntimeError('GPU unavailable; no GPU benchmark')
    tf=transforms.Compose([transforms.Resize((224,224)),transforms.ToTensor(),transforms.Normalize([.485,.456,.406],[.229,.224,.225])])
    def init():
        torch.manual_seed(seed); random.seed(seed)
        m=models.mobilenet_v3_small(weights=None)
        m.load_state_dict(torch.load(weight,map_location='cpu',weights_only=True))
        m.classifier[-1]=nn.Linear(m.classifier[-1].in_features,2)
        for p in m.features.parameters(): p.requires_grad=False
        return m
    class DS(Dataset):
        def __init__(self,rows,split): self.rows=[r for r in rows if r['split']==split]
        def __len__(self): return len(self.rows)
        def __getitem__(self,i):
            r=self.rows[i]
            with Image.open(root/r['relative_path']) as im: return tf(im.convert('RGB')),int(r['label']=='NG')
    def scores(m,rows,split):
        m.eval()
        with torch.inference_mode():
            return [('NG' if int(y) else 'OK',float(p)) for x,ys in DataLoader(DS(rows,split),batch_size=32) for y,p in zip(ys,m(x.to(device)).softmax(1)[:,1].cpu())]
    def report(s,lo,hi): return metrics((y,decision(p,lo,hi)) for y,p in s)
    def now(): return datetime.now(timezone.utc).isoformat()
    initial=out/'initial.pt'; torch.save(init().state_dict(),initial)
    evidence=dict(device=torch.cuda.get_device_name(0),python=platform.python_version(),torch=torch.__version__,torchvision=torchvision.__version__,seed=seed,batch=32,epochs=5,weight_sha=sha(weight),initial_sha=sha(initial),v0_sha=sha(v0),v1_sha=sha(v1) if v1 else None,rights_reference=rights,runs=[])
    for name,lr,rows in [('M0',.001,r0),('M1',.0003,r0)]+([('M2',.0003,r1)] if r1 else []):
        m=init(); m.load_state_dict(torch.load(initial,weights_only=True)); m.to(device)
        opt=torch.optim.AdamW(filter(lambda p:p.requires_grad,m.parameters()),lr=lr)
        loader=DataLoader(DS(rows,'train'),batch_size=32,shuffle=True,generator=torch.Generator().manual_seed(seed))
        best=-1; history=[]; ck=out/(name+'.pt'); torch.cuda.synchronize(); start=time.perf_counter(); started=now()
        for epoch in range(5):
            m.train(); m.features.eval(); loss_sum=0
            for x,y in loader:
                opt.zero_grad(); loss=nn.functional.cross_entropy(m(x.to(device)),y.to(device)); loss.backward(); opt.step(); loss_sum+=float(loss.detach())
            v=scores(m,rows,'val'); acc=sum((p>=.5)==(y=='NG') for y,p in v)/len(v)
            history.append(dict(loss=loss_sum/len(loader),val_accuracy=acc))
            if acc>best: best=acc; torch.save(m.state_dict(),ck)
        torch.cuda.synchronize(); seconds=time.perf_counter()-start
        m.load_state_dict(torch.load(ck,weights_only=True)); v=scores(m,rows,'val')
        t=max([.1,.2,.3,.4,.5,.6,.7,.8,.9],key=lambda t:(sum((p>=t)==(y=='NG') for y,p in v),-abs(t-.5)))
        lo,hi=round(t-.05,3),round(t+.05,3)
        evidence['runs'].append(dict(name=name,lr=lr,manifest_sha=sha(v1 if name=='M2' else v0),checkpoint_sha=sha(ck),started_utc=started,ended_utc=now(),seconds=seconds,history=history,threshold=[lo,hi],val=report(v,lo,hi),time_status='PASS' if seconds<=(1200 if name=='M0' else 900) else 'FAIL'))
        print(json.dumps(evidence['runs'][-1]),flush=True)
    # Select on validation only before test access. Test fixed across experiments.
    selected=max(evidence['runs'],key=lambda r:(r['val']['f1'] or 0,r['val']['coverage'] or 0))
    evidence['selected']=selected['name']
    (out/'frozen.json').write_text(json.dumps(evidence,indent=2))
    for rec in evidence['runs']:
        m=init().to(device); m.load_state_dict(torch.load(out/(rec['name']+'.pt'),weights_only=True))
        rec['test']=report(scores(m,r0,'test'),*rec['threshold'])
    m=init().to(device); m.load_state_dict(torch.load(out/(selected['name']+'.pt'),weights_only=True)); m.eval()
    def predict(im):
        with torch.inference_mode(): return float(m(tf(im).unsqueeze(0).to(device)).softmax(1)[0,1])
    torch.cuda.synchronize(); tick=time.perf_counter()
    files=[inspect_file(root/r['relative_path'],predict,*selected['threshold']) for r in r0 if r['split']=='test']
    torch.cuda.synchronize(); evidence['file_seconds']=time.perf_counter()-tick; evidence['file_results']=files
    evidence['missing_file']=inspect_file(out/'missing.png',predict,*selected['threshold'])
    (out/'evidence.json').write_text(json.dumps(evidence,indent=2)); print(json.dumps(evidence),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--root',required=True); p.add_argument('--v0',required=True); p.add_argument('--v1'); p.add_argument('--out',required=True); p.add_argument('--weight',required=True); p.add_argument('--rights-reference',required=True)
    a=p.parse_args(); run(a.root,a.v0,a.v1,a.out,a.weight,a.rights_reference)
