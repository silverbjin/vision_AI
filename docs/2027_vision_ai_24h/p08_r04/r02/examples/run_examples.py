"""Self-contained conceptual CPU math, no neural framework, images, weights or network."""
import argparse,json,math
from pathlib import Path
CASES=json.loads((Path(__file__).resolve().parents[1]/'cases.json').read_text(encoding='utf-8'))
def require(cond,msg='입력 계약 위반'):
    if not cond: raise ValueError(msg)
def div(a,b): return a/b if b else None
def unit(x):return 0<=x<=1
def policy(s,lo,hi,invalid=False):
    require(0<=lo<=hi<=1)
    return 'ERROR' if invalid or not unit(s) else 'OK' if s<lo else 'NG' if s>=hi else 'REVIEW'
def compute(sim,p):
    try:
        require(all(isinstance(v,(int,float)) and math.isfinite(v) for v in p.values()))
        if sim=='SIM01':
            rgb=[p[k] for k in ('r','g','b')];require(all(0<=v<=255 for v in rgb) and p['swap'] in (0,1))
            r=dict(input=rgb,chw=rgb[::-1] if p['swap'] else rgb,shape=[3,1,1])
        elif sim=='SIM02':
            require(0<=p['pixel']<=255 and p['std']>0); q=p['pixel']/255
            r=dict(scaled=q,normalized=(q-p['mean'])/p['std'])
        elif sim=='SIM03':
            stride=p['stride'];require(stride in (1,2));stride=int(stride)
            a=[[1,2,3],[4,5,6],[7,8,9]]
            r=dict(input=a,output=[[sum(a[y+dy][x+dx]*p['kernel'] for dy in (0,1) for dx in (0,1)) for x in range(0,2,stride)] for y in range(0,2,stride)])
        elif sim=='SIM08':
            n=p['n'];require(int(n)==n and 0<=n<=20 and 0<=p['lr']<=2);x=p['x'];tr=[x]
            for _ in range(int(n)):x-=p['lr']*2*x;tr.append(x)
            r=dict(x=x,loss=x*x,trajectory=tr)
        elif sim=='SIM09':
            require(p['freeze'] in (0,1) and 0<=p['lr']<=2);delta=0 if p['freeze'] else -p['lr']*p['g']
            r=dict(updated=p['w']+delta,delta=delta)
        elif sim=='SIM10':
            e=p['epoch'];require(int(e)==e and 0<=e<=20)
            r=dict(train=1/(e+1),val=.25+abs(e-4)*.06,scope='가상 곡선')
        elif sim=='SIM11':
            require(p['leak'] in (0,1));g=[['A','train'],['A' if p['leak'] else 'B','val'],['C','test']]
            r=dict(groups=g,valid=len({x[0] for x in g})==len(g))
        elif sim=='SIM12':
            x,w,flip=p['x'],p['width'],p['flip'];require(int(w)==w and int(x)==x and 0<=x<w and flip in (0,1))
            r=dict(output=w-1-x if flip else x,scope='수평 반전 좌표')
        elif sim=='SIM13':
            tp,tn,fp,fn,review,error=(p[k] for k in ('tp','tn','fp','fn','review','error'));require(all(int(x)==x and x>=0 for x in (tp,tn,fp,fn,review,error)))
            a=tp+tn+fp+fn;r=dict(counts=[[tn,fp],[fn,tp]],coverage=div(a,a+review+error),precision=div(tp,tp+fp),recall=div(tp,tp+fn),f1=div(2*tp,2*tp+fp+fn),review=review,error=error)
        elif sim=='SIM14':
            require(p['invalid'] in (0,1));r=dict(decision=policy(p['score'],p['lo'],p['hi'],p['invalid']),score=p['score'],lo=p['lo'],hi=p['hi'],scope='R04 가상 정책; P05는 lo<hi')
        elif sim=='SIM17':
            require(p['valid'] in (0,1));r=dict(pipeline=['decode','preprocess','score','policy'],decision=policy(p['score'],.4,.6,not p['valid']))
        elif sim=='SIM18':
            require(-1<=p['shift']<=1 and unit(p['noise']))
            r=dict(scores=[max(0,min(1,x+p['shift']+(p['noise'] if i%2 else -p['noise']))) for i,x in enumerate([.1,.2,.8,.9])],scope='가상 점수, 모델 추론 아님')
        elif sim=='SIM19':
            x,w,y,lr=(p[k] for k in ('x','w','y','lr'));require(y in (0,1) and 0<=lr<=2 and abs(x)<=20 and abs(w)<=20)
            z=w*x;prob=1/(1+math.exp(-z));loss=max(z,0)-y*z+math.log1p(math.exp(-abs(z)));g=(prob-y)*x;new=w-lr*g;z2=new*x
            r=dict(logits=[0,z],probability=prob,loss=loss,gradient=g,w_next=new,loss_next=max(z2,0)-y*z2+math.log1p(math.exp(-abs(z2))))
        elif sim=='SIM20':
            require(all(unit(p[k]) for k in ('bolt','nut','threshold')))
            b,n=[int(p[k]>=p['threshold']) for k in ('bolt','nut')]
            r=dict(observed=[b,n],required=[1,1],decision='OK' if [b,n]==[1,1] else 'NG')
        elif sim=='SIM21':
            require(p['valid'] in (0,1));st=[p[k] for k in ('capture','pre','infer','post','display')];require(all(x>=0 for x in st) and sum(st)>0)
            r=dict(stages_ms=st,total_ms=sum(st),fps=1000/sum(st) if p['valid'] else None,decision='REVIEW' if p['valid'] else 'ERROR')
        elif sim=='SIM22':
            require(p['target'] in (0,1) and p['map_swap'] in (0,1));labels=['NG','OK'] if p['map_swap'] else ['OK','NG'];r=dict(class_map=labels,decoded=labels[int(p['target'])],contract_valid=not bool(p['map_swap']))
        elif sim=='SIM23':
            require(p['test_change'] in (0,1));a=['T1','groupT','NG','hash_demo_1'];b=a.copy()
            if p['test_change']:b[2]='OK'
            r=dict(v0=a,v1=b,valid=a==b)
        else: raise ValueError('unknown SIM')
        return {'status':'ERROR' if r.get('decision')=='ERROR' else 'PASS',**r}
    except (ValueError,KeyError,OverflowError) as e:return {'status':'ERROR','message':str(e)}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('period',choices=[r['period'] for r in CASES]);ap.add_argument('--set',action='append',default=[],metavar='KEY=VALUE');args=ap.parse_args()
    case=next(r for r in CASES if r['period']==args.period);p=case['params'].copy()
    for x in args.set:
        k,v=x.split('=',1);require(k in p,'unknown key');p[k]=float(v)
    print(json.dumps({'period':case['period'],'case':case['case'],'evidence':case['evidence'],'scope':case['scope'],'params':p,'result':compute(case['sim'],p)},ensure_ascii=False,indent=2,allow_nan=False))
if __name__=='__main__':main()
