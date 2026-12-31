import fs from 'node:fs';import vm from 'node:vm';import assert from 'node:assert/strict';
const f=new URL('../student/simulations/Vision_AI_Interactive_Lab_KO_R02.html',import.meta.url);
assert.ok(fs.existsSync(f),'HTML missing');
const html=fs.readFileSync(f,'utf8'); const context=vm.createContext({});
vm.runInContext(html.match(/<script id="model">([\s\S]*?)<\/script>/)[1],context);
const cases=[
['SIM01',{r:10,g:20,b:30,swap:1},'chw',[30,20,10]],['SIM02',{pixel:255,mean:.5,std:.5},'normalized',1],['SIM03',{stride:1,kernel:1},'output',[[12,16],[24,28]]],
['SIM04',{a:1,b:2,c:3,d:4,mode:0},'pooled',4],['SIM05',{x:2,y:3,wx:2,wy:1,p:1,q:2},'output',10],['SIM06',{x:-1,kind:0},'gradient',0],
['SIM07',{p:1,y:1},'loss',0],['SIM08',{x:4,lr:.5,n:1},'x',0],['SIM09',{w:2,g:3,lr:.5,freeze:1},'updated',2],['SIM10',{epoch:4},'train',.2],['SIM11',{leak:1},'valid',false],['SIM12',{x:1,width:5,flip:1},'output',3],
['SIM13',{tp:0,tn:0,fp:0,fn:0,review:16,error:0},'recall',null],['SIM14',{score:.6,lo:.4,hi:.6,invalid:0},'decision','NG'],['SIM15',{dx:0},'iou',1],['SIM16',{threshold:.3,shift:0},'kept',['A']],['SIM17',{score:.2,valid:0},'decision','ERROR'],['SIM18',{shift:0,noise:0},'scores',[.1,.2,.8,.9]]];
for(const [i,p,k,w] of cases){const a=context.simulate(i,p);assert.deepEqual(JSON.parse(JSON.stringify(a[k])),w,i)}
for(const [id,p] of [['SIM15',{dx:1,width:0}],['SIM14',{score:.5,lo:.8,hi:.2,invalid:0}],['SIM02',{pixel:1,mean:0,std:0}],['SIM03',{stride:0,kernel:1}],['SIM14',{score:NaN,lo:.4,hi:.6,invalid:0}]])assert.equal(context.simulate(id,p).status,'ERROR',id);
assert.equal(context.simulate('SIM15',{dx:10}).iou,0);
assert.deepEqual(JSON.parse(JSON.stringify(context.simulate('SIM16',{threshold:.3,shift:0}).kept)),['A']);
assert.ok(!/<script[^>]+src=|<link[^>]+href=|https?:\/\//i.test(html),'external dependency');
console.log('18 literal checks + 5 invalid inputs + disjoint IoU + deterministic NMS + static external dependency check PASS');
