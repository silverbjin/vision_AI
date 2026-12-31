"""Deterministic CPU education labs. No real inspection data, weights or camera.
LAB01..14,16,17 use actual torch/torchvision. LAB15/18 system contracts.
"""
import argparse, json, math, platform, tempfile, time
from pathlib import Path
import torch
from torch import nn
import torch.nn.functional as F
import torchvision
from torchvision import transforms
from torchvision.ops import box_iou,nms
from torchvision.models import mobilenet_v3_small
torch.manual_seed(7)
torch.set_num_threads(1)

def near(a,b,tol=1e-6):
    return math.isclose(float(a),float(b),rel_tol=tol,abs_tol=tol)

def lab01():
    rgb=torch.tensor([[[200,80,30],[10,20,30]]],dtype=torch.uint8)
    chw=rgb.permute(2,0,1).contiguous()
    assert chw.shape==(3,1,2) and chw[:,0,0].tolist()==[200,80,30]
    return dict(hwc=list(rgb.shape),chw=list(chw.shape),dtype=str(chw.dtype),pixel=chw[:,0,0].tolist())
def lab02():
    x=torch.full((3,2,2),128,dtype=torch.uint8)
    y=transforms.Resize((4,4),antialias=True)(x).float()/255
    z=transforms.Normalize([.5]*3,[.5]*3)(y)
    want=(128/255-.5)/.5
    assert z.shape==(3,4,4) and near(z[0,0,0],want)
    return dict(shape=list(z.shape),scaled=float(y[0,0,0]),normalized=float(z[0,0,0]))
def conv(stride=1,padding=0):
    x=torch.arange(1,10,dtype=torch.float32).reshape(1,1,3,3)
    layer=nn.Conv2d(1,1,2,stride=stride,padding=padding,bias=False)
    with torch.no_grad():layer.weight.fill_(1)
    return layer(x).detach()[0,0]
def lab03():
    out=conv();assert out.tolist()==[[12,16],[24,28]]
    return dict(input=[[1,2,3],[4,5,6],[7,8,9]],kernel=[[1,1],[1,1]],feature=out.tolist())
def lab04():
    a,b,c=conv(1),conv(2),conv(1,1)
    assert a.shape==(2,2) and b.shape==(1,1) and c.shape==(4,4)
    assert b.item()==12 and c[0,0].item()==1
    return dict(stride1=list(a.shape),stride2=list(b.shape),pad1=list(c.shape),corner=float(c[0,0]))
def lab05():
    a=nn.Conv2d(2,4,3,bias=False);d=nn.Conv2d(2,2,3,groups=2,bias=False);p=nn.Conv2d(2,4,1,bias=False)
    x=torch.ones(1,2,5,5);cnt=lambda m:sum(v.numel() for v in m.parameters())
    assert (cnt(a),cnt(d),cnt(p))==(72,18,8)
    assert a(x).shape==p(d(x)).shape==(1,4,3,3)
    return dict(standard=cnt(a),depthwise=cnt(d),pointwise=cnt(p),shape=list(p(d(x)).shape))
def lab06():
    model=mobilenet_v3_small(weights=None,num_classes=2).eval()
    seen=[]
    hooks=[layer.register_forward_hook(lambda m,i,o,k=k:seen.append(dict(block=k,shape=list(o.shape)))) for k,layer in enumerate(model.features)]
    with torch.inference_mode():out=model(torch.zeros(1,3,64,64))
    for h in hooks:h.remove()
    assert list(out.shape)==[1,2] and len(seen)==len(model.features) and torch.isfinite(out).all()
    return dict(weights='None',input=[1,3,64,64],features=seen,output_shape=list(out.shape),params=sum(p.numel() for p in model.parameters()))
def lab07():
    x=torch.tensor([-4.,-2.,0.,3.,4.],requires_grad=True);z=nn.Hardswish()(x);z.sum().backward()
    assert near(z[1],-1/3) and near(z[3],3) and near(x.grad[2],.5)
    return dict(input=x.tolist(),output=z.detach().tolist(),gradient=x.grad.tolist())
def lab08():
    # Own tiny SE-like gate: pooled values, hard sigmoid, multiplication; not actual block weights.
    x=torch.tensor([[[[1.,3.]],[[2.,4.]]]])
    avg=x.mean((2,3),keepdim=True);gate=F.hardsigmoid(avg-2)
    z=x*gate;res=x+z
    assert near(gate[0,0,0,0],.5) and near(gate[0,1,0,0],2/3)
    assert near(res[0,0,0,1],4.5)
    return dict(pooled=avg.flatten().tolist(),gate=gate.flatten().tolist(),scaled=z.flatten().tolist(),residual=res.flatten().tolist())
def lab09():
    w=torch.tensor(2.,requires_grad=True);z=w*3;z.retain_grad();loss=z.square();loss.backward()
    assert near(z,6) and near(z.grad,12) and near(w.grad,36)
    return dict(z=float(z.detach()),loss=float(loss.detach()),dz=float(z.grad),dw=float(w.grad))
def logits(w):return torch.stack([w*0,w*2]).reshape(1,2)
def lab10():
    w=torch.tensor(0.,requires_grad=True);out=logits(w);p=out.softmax(dim=1);loss=F.cross_entropy(out,torch.tensor([1]))
    loss.backward();assert near(loss,math.log(2)) and near(w.grad,-1)
    return dict(logits=out.detach().tolist(),prob=p.detach().tolist(),loss=float(loss.detach()),gradient=float(w.grad))
def lab11(lr=.1):
    w=torch.tensor(0.,requires_grad=True);o=torch.optim.SGD([w],lr=lr);o.zero_grad();loss=F.cross_entropy(logits(w),torch.tensor([1]));loss.backward();g=float(w.grad);o.step()
    new=F.cross_entropy(logits(w),torch.tensor([1]))
    assert near(g,-1) and near(w,lr) and near(new,math.log1p(math.exp(-2*lr)))
    return dict(initial_loss=float(loss.detach()),gradient=g,w=float(w.detach()),new_loss=float(new.detach()),lr=lr)
def lab12():
    back=nn.Linear(2,2,bias=False);head=nn.Linear(2,1,bias=False);back.requires_grad_(False)
    before=back.weight.detach().clone();h=head.weight.detach().clone();opt=torch.optim.SGD(head.parameters(),lr=.1)
    opt.zero_grad();head(back(torch.ones(1,2))).sum().backward();opt.step()
    assert back.weight.grad is None and torch.equal(back.weight,before) and not torch.equal(head.weight,h)
    return dict(back_grad_none=True,back_unchanged=True,head_changed=True)
def lab13():
    bn=nn.BatchNorm2d(1,momentum=.1);x=torch.full((2,1,2,2),4.)
    bn.requires_grad_(False);bn.train();bn(x);a=bn.running_mean.clone();bn.eval();bn(x);b=bn.running_mean.clone()
    assert near(a.item(),.4) and torch.equal(a,b)
    return dict(frozen_affine=True,train_mean=a.tolist(),eval_mean=b.tolist())
def lab14():
    a=nn.Linear(2,1);x=torch.tensor([[1.,2.]])
    with tempfile.TemporaryDirectory() as t:
        path=Path(t)/'own_state.pt';torch.save(a.state_dict(),path);b=nn.Linear(2,1);b.load_state_dict(torch.load(path,weights_only=True))
        assert torch.equal(a(x),b(x))
        return dict(keys=list(a.state_dict()),same_output=True,temporary=True)
def valid_groups(rows):
    owners={}
    for group,split in rows:
        if group in owners and owners[group]!=split:return False
        owners[group]=split
    return True
def lab15():
    groups=[('A','train'),('B','val'),('C','test')];assert valid_groups(groups) and not valid_groups(groups+[('A','test')])
    return dict(groups=groups,independent_by_declared_group=True,scope='toy group identifiers; no physical group proof')
def metrics(y,p):
    a=torch.tensor(y);b=torch.tensor(p);tp=int(((a==1)&(b==1)).sum());tn=int(((a==0)&(b==0)).sum());fp=int(((a==0)&(b==1)).sum());fn=int(((a==1)&(b==0)).sum())
    review=int((b==2).sum());error=int((b==3).sum());div=lambda n,d:n/d if d else None
    return dict(tp=tp,tn=tn,fp=fp,fn=fn,review=review,error=error,precision=div(tp,tp+fp),recall=div(tp,tp+fn),coverage=div(tp+tn+fp+fn,len(y)))
def lab16():
    r=metrics([0,0,1,1,1,0],[0,1,0,1,2,3]);assert all(r[k]==1 for k in ('tp','tn','fp','fn','review','error')) and near(r['coverage'],2/3)
    assert metrics([1],[2])['recall'] is None
    return r
def lab17():
    boxes=torch.tensor([[0.,0.,10.,10.],[3.,0.,13.,10.]]);scores=torch.tensor([.9,.8])
    iou=box_iou(boxes,boxes)[0,1];keep=nms(boxes,scores,.5)
    assert near(iou,7/13) and keep.tolist()==[0]
    return dict(boxes=boxes.tolist(),iou=float(iou),keep=keep.tolist(),scope='torchvision NMS synthetic same-class; NOT YOLO')
def policy(score,valid=True,lo=.4,hi=.6):
    if not valid or score is None or not math.isfinite(score) or not 0<=score<=1:return 'ERROR'
    return 'OK' if score<lo else 'NG' if score>=hi else 'REVIEW'
def lab18():
    r=[policy(.2),policy(.5),policy(.8),policy(None,False)];assert r==['OK','REVIEW','NG','ERROR']
    return dict(decisions=r,serial_ms=100,estimated_fps=10,scope='own mock input; no camera timing')

LABS={f'LAB{i:02}':globals()[f'lab{i:02}'] for i in range(1,19)}
def main():
    p=argparse.ArgumentParser();p.add_argument('--lab',choices=list(LABS)+['all','pilot'],default='all');p.add_argument('--out');args=p.parse_args()
    selected=list(LABS) if args.lab=='all' else ['LAB03','LAB05','LAB06','LAB10','LAB11','LAB16','LAB17'] if args.lab=='pilot' else [args.lab]
    report=dict(environment=dict(python=platform.python_version(),torch=torch.__version__,torchvision=torchvision.__version__,device='CPU',seed=7,threads=1),scope='educational self-generated inputs only; no actual manufacturer data/weights',checks=[])
    for k in selected:
        t=time.perf_counter()
        try:
            torch.manual_seed(7);r=LABS[k]();entry=dict(id=k,status='PASS',observed=r)
        except Exception as e:entry=dict(id=k,status='FAIL',error=f'{type(e).__name__}: {e}')
        entry['elapsed_ms']=round(1000*(time.perf_counter()-t),3);report['checks'].append(entry)
    s=json.dumps(report,ensure_ascii=False,indent=2)
    if args.out:Path(args.out).write_text(s,encoding='utf-8')
    print(s)
    if any(x['status']!='PASS' for x in report['checks']):raise SystemExit(1)
if __name__=='__main__':main()
