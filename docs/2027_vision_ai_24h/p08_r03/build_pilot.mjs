import fs from 'node:fs/promises';
import path from 'node:path';
import {Presentation,PresentationFile} from '@oai/artifact-tool';
const here=path.dirname(new URL(import.meta.url).pathname);
const rows=JSON.parse(await fs.readFile(path.join(here,'pilot_content.json'),'utf8'));
const output=process.argv[2] || here;
const p=Presentation.create({slideSize:{width:1280,height:720}});
const F='Noto Sans CJK KR', N='#142B42', T='#007F85', I='#18354C', P='#EAF4F3', G='#456177', W='#FFFFFF', R='#A33737', L='#F1F4F7';
function b(s,n,t,x,y,w,h,size=20,fill='none',color=I,bold=false){let a=s.shapes.add({name:n,geometry:'rect',position:{left:x,top:y,width:w,height:h},fill,line:{style:'solid',fill:'none',width:0}});if(t){a.text=t;a.text.style={fontFamily:F,fontSize:size+'pt',color,bold};}return a;}
function slide(){let s=p.slides.add();s.background.fill=W;return s}
function item(s,n,x,y,w,h,a,body,extra){b(s,n+' heading',a,x,y,w,55,22,T,W,true);b(s,n+' content',body,x,y+55,w,h-55,20,P,I);if(extra)b(s,n+' note',extra,x,y+h+12,w,65,18,'none',G)}
function tray(s,x,y,kind){b(s,'tray',null,x,y,224,95,18,L);for(let j=0;j<3;j++){b(s,'part '+j,null,x+16+j*72,y+23,53,49,18,'#879CAA');}
if(kind===0){b(s,'label','NG',x+160,y+1,64,28,15,R,W,true)}
if(kind===1){for(let j=0;j<3;j++){s.shapes.add({name:'Bounding box '+j,geometry:'rect',position:{left:x+12+j*72,top:y+20,width:61,height:55},fill:'none',line:{style:'solid',fill:j===2?R:T,width:3}});b(s,'bbox score',j===2?'NG':'part',x+14+j*72,y+1,62,22,12,j===2?R:T,W,true)}}
if(kind===2){b(s,'anomaly region',null,x+164,y+38,28,18,18,'#ED976C')}
if(kind===3){b(s,'mask region',null,x+163,y+41,31,12,18,R)}}
let s=slide();s.background.fill=N;
b(s,'Title','비전 AI 검사 모델 구현',65,125,1150,105,44,'none',W,true);
b(s,'Subtitle','P01 · P05 · P17 대표 파일럿',68,240,1100,75,28,'none','#B5E7E2');
b(s,'Date','2027.09.07 ~ 09.09 / 24교시 과정',68,385,1100,60,22,'none',W);
b(s,'Status','조건부 초안: 자체 가상 및 합성 자료 기반',68,560,1150,52,18,'none','#B5E7E2');
s.speakerNotes.text='출처: P04/P07/P08 R01, P08-R03 제작 워크플로우. 제조 학습/기관 평가 승인 별도.';
for(let r of rows)for(let [idx,z] of r.slides.entries()){
 s=slide();let id=r.period+'-S'+String(idx+1).padStart(2,'0');
 b(s,'Kicker','DAY '+r.day+' / '+id,58,30,1150,36,15,'none',T,true);
 b(s,'Title',z.title,58,75,1164,67,32,'none',N,true);
 b(s,'Subtitle',z.subtitle,58,145,1164,70,19,'none',G);
 if(z.type==='compare'||z.type==='three'||z.type==='check'){
   for(let [j,a] of z.items.entries())item(s,'Group '+j,65+j*390,228,368,200,a[0],a[1],a[2]);
 }else if(z.type==='four'){
   for(let [j,a] of z.items.entries()){let x=65+j*292;b(s,'Model '+j,a[0],x,224,270,50,20,T,W,true);tray(s,x+23,287,j);b(s,'Output '+j,a[1],x,401,270,75,18,P,I,true);b(s,'Meaning '+j,a[2],x,480,270,54,16,'none',G)}
 }else if(z.type==='flow'){
   for(let [j,a] of z.items.entries()){let x=65+j*292;item(s,'Step '+j,x,236,260,150,a[0],a[1]);if(j<3)b(s,'Arrow '+j,'›',x+262,280,30,55,30,'none',T,true)} 
 }else if(z.type==='code'){
   b(s,'Code',z.code,65,221,763,300,19,N,W);
   for(let [j,a] of z.side.entries())b(s,'Meaning '+j,a,855,221+j*100,360,90,18,P,I);
 }else if(z.type==='lab'){
   b(s,'Panel heading','기본 학습·실습',65,221,715,45,22,'none',T,true);
   b(s,'Basic steps',z.basic.map((v,i)=>(i+1)+'. '+v).join('\n\n'),65,273,715,242,19,P,I);
   b(s,'Panel heading','선택 심화',807,221,405,45,22,'none',T,true);
   b(s,'Advanced',z.deep.map((v,i)=>(i+1)+'. '+v).join('\n\n'),807,273,405,242,19,L,I);
 }else if(z.type==='matrix'){
   let xs=[65,290,515],ys=[221,292,391];
   b(s,'Matrix heading','정답 / 예측',xs[0],ys[0],215,66,20,N,W,true);b(s,'Pred OK','OK',xs[1],ys[0],215,66,20,N,W,true);b(s,'Pred NG','NG',xs[2],ys[0],215,66,20,N,W,true);
   b(s,'True OK','OK',xs[0],ys[1],215,90,21,L,I,true);b(s,'TN','TN = 1',xs[1],ys[1],215,90,24,P,T,true);b(s,'FP','FP = 1',xs[2],ys[1],215,90,24,'#F8E5E5',R,true);
   b(s,'True NG','NG',xs[0],ys[2],215,90,21,L,I,true);b(s,'FN','FN = 1',xs[1],ys[2],215,90,24,'#F8E5E5',R,true);b(s,'TP','TP = 1',xs[2],ys[2],215,90,24,P,T,true);
   b(s,'Excluded','별도 집계',790,221,418,55,22,T,W,true);b(s,'Review','REVIEW = 1',790,291,418,90,23,L,I,true);b(s,'Error','ERROR = 1',790,391,418,90,23,L,I,true);
 }else if(z.type==='formula'){
   for(let [j,a] of z.items.entries()){let y=220+j*73;b(s,'Metric '+j,a[0],65,y,232,61,20,T,W,true);b(s,'Formula '+j,a[1],309,y,898,61,21,P,I)}
 }
 b(s,'Takeaway',z.take,65,550,1145,92,18,P,N,true);
 b(s,'Footer','2027 비전 AI 검사 모델 구현  /  '+r.evidence+'  /  P08-R03 파일럿',58,666,1170,30,12,'none',G);
 s.speakerNotes.text='Sources: '+r.source+' / '+r.period+'; P08-R03 workflow. '+(r.period==='P05'?'P05_EXECUTION_EVIDENCE_KO.md; p05_lab/train.py.':r.period==='P17'?'p07_lab/cpu_workshop.py; p05_lab/core.py.':'가상 자체 제작 도식.');
}
await fs.mkdir(output,{recursive:true});await fs.mkdir(path.join(output,'renders'),{recursive:true});
const file=await PresentationFile.exportPptx(p);await file.save(path.join(output,'P08_R03_PILOT_KO.pptx'));
for(let i=0;i<p.slides.items.length;i++){let b=await p.export({slide:p.slides.items[i],format:'png',scale:1});await fs.writeFile(path.join(output,'renders',String(i+1).padStart(2,'0')+'.png'),new Uint8Array(await b.arrayBuffer()))}
console.log(p.slides.items.length);
