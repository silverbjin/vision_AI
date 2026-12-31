import fs from 'node:fs/promises';
import path from 'node:path';
import {Presentation,PresentationFile,FileBlob} from '@oai/artifact-tool';
const here=path.dirname(new URL(import.meta.url).pathname);
const rows=JSON.parse(await fs.readFile(path.join(here,'lecture_content_r01.json'),'utf8'));
const output=process.argv[2] || here;
let p;
const F='Noto Sans CJK KR', N='#142B42', T='#007F85', I='#18354C', P='#EAF4F3', G='#456177', W='#FFFFFF', R='#A33737', L='#F1F4F7';
function b(s,n,t,x,y,w,h,size=20,fill='none',color=I,bold=false){let a=s.shapes.add({name:n,geometry:'rect',position:{left:x,top:y,width:w,height:h},fill,line:{style:'solid',fill:'none',width:0}});if(t){a.text=t;a.text.style={fontFamily:F,fontSize:size+'pt',color,bold};}return a;}
function slide(){let s=p.slides.add();s.background.fill=W;return s}
function item(s,n,x,y,w,h,a,body,extra){b(s,n+' heading',a,x,y,w,55,22,T,W,true);b(s,n+' content',body,x,y+55,w,h-55,20,P,I);if(extra)b(s,n+' note',extra,x,y+h+12,w,65,18,'none',G)}
function tray(s,x,y,kind){b(s,'tray',null,x,y,224,95,18,L);for(let j=0;j<3;j++){b(s,'part '+j,null,x+16+j*72,y+23,53,49,18,'#879CAA');}
if(kind===0){b(s,'label','NG',x+160,y+1,64,28,15,R,W,true)}
if(kind===1){for(let j=0;j<3;j++){s.shapes.add({name:'Bounding box '+j,geometry:'rect',position:{left:x+12+j*72,top:y+20,width:61,height:55},fill:'none',line:{style:'solid',fill:j===2?R:T,width:3}});b(s,'bbox score',j===2?'NG':'part',x+14+j*72,y+1,62,22,12,j===2?R:T,W,true)}}
if(kind===2){b(s,'anomaly region',null,x+164,y+38,28,18,18,'#ED976C')}
if(kind===3){b(s,'mask region',null,x+163,y+41,31,12,18,R)}}
function makeDeck(day){p=Presentation.create({slideSize:{width:1280,height:720}});let s=slide();s.background.fill=N;
b(s,'Title','비전 AI 검사 모델 구현',65,125,1150,105,44,'none',W,true);
b(s,'Subtitle',day?'DAY '+day+' / 8교시':'24교시 상세 강의록',68,240,1100,75,28,'none','#B5E7E2');
b(s,'Date',day?'2027.09.0'+(6+day)+' / 8교시':'2027.09.07 ~ 09.09 / 24교시 과정',68,385,1100,60,22,'none',W);
b(s,'Status','R04-R01 교육 개선 후보 · 자체 가상 및 합성 자료 기반',68,560,1150,52,18,'none','#B5E7E2');
s.speakerNotes.text='출처: P04/P07/P08 R01, P08-R03 제작 워크플로우. 제조 학습/기관 평가 승인 별도.';
for(let r of rows.filter(r=>!day||r.day===day))for(let [idx,z] of r.slides.entries()){
 s=slide();let id=r.period+'-S'+String(idx+1).padStart(2,'0');
 b(s,'Kicker','DAY '+r.day+' / '+id,58,30,1150,36,15,'none',T,true);
 b(s,'Title',z.title,58,75,1164,67,32,'none',N,true);
 b(s,'Subtitle',z.subtitle,58,145,1164,70,19,'none',G);
 if(z.type==='compare'||z.type==='three'||z.type==='check'){
   for(let [j,a] of z.items.entries())item(s,'Group '+j,65+j*390,228,368,200,a[0],a[1],a[2]);
 }else if(z.type==='four'){
   for(let [j,a] of z.items.entries()){let x=65+j*292;b(s,'Model '+j,a[0],x,224,270,50,20,T,W,true);tray(s,x+23,287,j);b(s,'Output '+j,a[1],x,401,270,75,18,P,I,true);b(s,'Meaning '+j,a[2],x,480,270,54,16,'none',G)}
 }else if(z.type==='flow'){
   for(let [j,a] of z.items.entries()){let x=65+j*292;item(s,'Step '+j,x,236,260,150,a[0],a[1]);if(j<3)b(s,'Arrow '+j,'›',x+262,280,30,55,30,'none',T,true)} if(z.trace){b(s,'Trace label',z.trace[0],65,412,250,82,18,T,W,true);b(s,'Trace example',z.trace[1],315,412,895,82,20,L,N,true)} 
 }else if(z.type==='curve'){
  const vals=[[.8,.5,.3,.2],[.6,.7,.6,.5]]; const colors=[R,T]; 
  b(s,'Axis Y','1.0',65,230,65,35,16);b(s,'Axis Y','0.0',65,473,65,35,16);
  for(let j=0;j<4;j++)b(s,'Epoch '+j,String(j+1),145+j*185,483,80,35,16);
  for(let j=0;j<2;j++){for(let i=0;i<4;i++){let x=159+i*185,y=477-240*vals[j][i];b(s,'Point '+j+' '+i,null,x,y,15,15,15,colors[j]);b(s,'Value '+j+' '+i,String(vals[j][i]),x+12,y-30,75,34,15,'none',colors[j],true);if(i<3){let nx=x+185,ny=477-240*vals[j][i+1];for(let k=1;k<18;k++)b(s,'Line segment '+j+' '+i+' '+k,null,x+185*k/18,y+(ny-y)*k/18,7,7,15,colors[j]);}}}
  b(s,'Legend 1','Train loss',875,245,320,55,21,R,W,true);b(s,'Legend 2','Val accuracy',875,315,320,55,21,T,W,true);b(s,'Caption','가상 4 epoch 예시',875,392,320,65,18,L);
}else if(z.type==='surface'||z.type==='augment'||z.type==='boxes'||z.type==='aspect'||z.type==='threshold'){
  for(let [j,a] of z.items.entries()){
    let x=65+j*292; b(s,'Diagram heading '+j,a[0],x,224,270,51,20,T,W,true);
    if(z.type==='aspect'){let ww=j===0?168:177,hh=j===0?126:j===2?133:177,yy=281+(177-hh)/2;b(s,'Image '+j,null,x+45,yy,ww,hh,15,'#879CAA');if(j===2){b(s,'Letterbox boundary',null,x+45,281,177,22,15,N);b(s,'Letterbox boundary',null,x+45,436,177,22,15,N)} if(j===3)b(s,'Input contract','RGB',x+70,340,140,50,20,T,W,true);}
    else if(z.type==='threshold'){b(s,'Threshold region',null,x+15,306,235,110,15,[P,'#F9EAD3','#F8E5E5',L][j]);b(s,'Threshold label',['RGB','p(NG)','lo / hi','Log'][j],x+28,339,214,43,22,'none',N,true);}
    else if(z.type==='surface'){
      b(s,'Surface',null,x+45,295,180,140,18,j===3?L:'#879CAA');
      if(j===1)b(s,'Scratch',null,x+92,355,95,7,16,R);
      if(j===2)b(s,'Glare',null,x+66,325,138,55,16,'#D9E9EF');
      if(j===3)b(s,'No image','NO IMAGE',x+55,340,160,48,18,'none',R,true);
    }else if(z.type==='augment'){
      b(s,'Surface',null,x+45,295,180,140,18,'#879CAA');
      let q=b(s,'Retained scratch',null,x+88,355,95,7,16,R);
      if(j>0)q.rotation=12;
      if(j===3)b(s,'Accepted','채택',x+99,402,76,27,15,T,W,true);
    }else if(z.type==='boxes'){
      b(s,'Scene',null,x+23,298,224,115,18,L);
      if(j<2){for(let k=0;k<2;k++){if(j===1&&k===1)continue;b(s,'Part',null,x+39+k*72,331,47,46,15,'#879CAA');s.shapes.add({name:'BBox',geometry:'rect',position:{left:x+35+k*72,top:327,width:55,height:54},fill:'none',line:{fill:T,width:3,style:'solid'}});}}
      else b(s,'Result',j===2?'Bolt 1 / Nut 0':'필요 2 / 검출 1',x+31,334,208,48,20,'none',N,true);
    }
    b(s,'Diagram label '+j,a[1],x,460,270,75,18,P,I,true);
  }
}else if(z.type==='code'){
   b(s,'Code',z.code,65,221,763,300,['P01','P05','P17'].includes(r.period)?19:17,N,W);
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
 b(s,'Footer','2027 비전 AI 검사 모델 구현  /  '+r.evidence+'  /  P08-R04 R01',58,666,1170,30,12,'none',G);
 s.speakerNotes.text='Sources: '+r.source_links.join('; ')+' / '+r.period+' / '+id+'; 자체 개념 도식. R04 학생용 lab_guides/'+r.period+'_LAB_KO.md 및 simulations/Vision_AI_Interactive_Lab_KO_R01.html 참조. '+(r.exam_proposal?'공식 평가 HOLD, 20분 일반 복습.':'');
}
return p;}
await fs.mkdir(output,{recursive:true});await fs.mkdir(path.join(output,'renders'),{recursive:true});
for (let day of [0,1,2,3]){
 const deck=makeDeck(day);const fname=day?'P08_R04_DAY'+day+'_KO.pptx':'P08_R04_24_PERIODS_KO.pptx';
 const file=await PresentationFile.exportPptx(deck);await file.save(path.join(output,fname));
 const count=deck.slides.items.length;
 if(count!==(day?49:145))throw Error('count '+count);
 for(let i=0;i<count;i++){let b=await deck.export({slide:deck.slides.items[i],format:'png',scale:1});await fs.writeFile(path.join(output,'renders',day?'day'+day+'-'+String(i+1).padStart(2,'0')+'.png':String(i+1).padStart(3,'0')+'.png'),new Uint8Array(await b.arrayBuffer()));}
 console.log(fname,count);
}
