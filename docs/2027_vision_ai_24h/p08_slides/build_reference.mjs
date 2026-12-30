import fs from 'node:fs/promises';
import {Presentation,PresentationFile} from '@oai/artifact-tool';
const root='../';
const rows=JSON.parse(await fs.readFile(root+'p07_qa/session_map.json','utf8'));
const design=JSON.parse(await fs.readFile('design.json','utf8'));
const source=[];
for(let d=1;d<=3;d++){
 const md=await fs.readFile(root+'P07_DAY'+d+'_LECTURE_KO.md','utf8');
 for(const part of md.split(/^## P\d{2} — /m).slice(1)){
 const take=h=>part.split('### '+h+'\n')[1]?.split('\n### ')[0].trim()||'';
 source.push({concept:take('핵심 개념'),basic:take('기본 학습·실습'),deep:take('선택 심화'),out:take('확인 및 제출')});
 }
}
if(source.length!==24)throw Error('source count');
const p=Presentation.create({slideSize:{width:1280,height:720}});
const font='Noto Sans CJK KR', navy='#142B42', teal='#007F85', ink='#18354C', pale='#EAF4F3', gray='#456177', white='#FFFFFF';
function box(s,n,t,x,y,w,h,size=20,fill='none',color=ink,bold=false){
 const a=s.shapes.add({name:n,geometry:'rect',position:{left:x,top:y,width:w,height:h},fill,line:{style:'solid',fill:'none',width:0}});
 a.text=t;a.text.style={fontFamily:font,fontSize:size+'pt',color,bold};return a;
}
function slide(){let s=p.slides.add();s.background.fill=white;return s;}
function header(s,r,t,kind){box(s,'Kicker','DAY '+r.day+'  /  '+r.period+'  /  '+kind,58,30,1150,36,15,'none',teal,true);box(s,'Title',t,58,75,1164,70,32,'none',navy,true);}
function footer(s,r){box(s,'Footer','2027 비전 AI 검사 모델 구현  |  '+r.period+'  '+r.evidence+'  |  P08 R01 조건부 초안',58,666,1170,30,12,'none',gray);}
let s=slide();s.background.fill=navy;
box(s,'Title','비전 AI 검사 모델 구현',65,125,1150,105,44,'none',white,true);
box(s,'Subtitle','제조 검사 모델 학습과 검증',68,240,1100,75,28,'none','#B5E7E2');
box(s,'Date','2027.09.07 ~ 09.09  /  24교시',68,390,1100,54,22,'none',white);
box(s,'Draft status','P08 R01 조건부 강의록  ·  제조 학습 및 공식 평가 미확정',68,560,1150,52,18,'none','#B5E7E2');
for(let i=0;i<24;i++){
 const r=rows[i],d=design[i],z=source[i];
 s=slide();header(s,r,d[0],'개념');
 for(let k=0;k<3;k++){box(s,'Stage '+k,d[k+1],65+k*410,180,370,105,22,k===1?teal:pale,k===1?white:navy,true);if(k<2 && ![0,5,8,16,17].includes(i))box(s,'Connector '+k,'›',439+k*410,204,35,60,30,'none',teal,true);}
 for(let k=0;k<3;k++)box(s,'Key '+k,d[k+4],65+k*410,315,370,80,18,'none',gray);
 box(s,'Question','생각해 보기: '+d[7],65,430,1150,130,22,pale,navy,true);
 footer(s,r);s.speakerNotes.text='핵심 개념: '+z.concept+'\n질문을 먼저 제시하고 팀의 설명을 확인한다.\n출처: '+r.lecture+' / '+r.period+' (P07 기준)';
 s=slide();header(s,r,r.title,'실습');
 box(s,'Panel heading','기본 학습·실습',65,160,735,45,22,'none',teal,true);box(s,'Core activity',z.basic,65,212,735,240,20,pale,ink);
 box(s,'Panel heading','선택 심화',830,160,385,45,22,'none',teal,true);box(s,'Advanced activity',z.deep,830,212,385,240,19,'#F1F4F7',ink);
 box(s,'Submission','제출: '+r.evidence+' / '+z.out.split(r.evidence+' 제출.')[0].replace(/\.$/,'')+'\n실행·합성·가정을 구분해 기록',65,480,1150,105,19,'none',navy);
 box(s,'Timing','50분: '+r.minutes.join(' / ')+(r.exam_proposal?' / 평가 제안 '+r.exam_proposal+'분(기관 HOLD)':'')+'  (단위: 분; 예측 / 개념 / 시연 / 실습 / 피드백)',65,598,1150,45,14,'none',gray);
 footer(s,r);s.speakerNotes.text='기본: '+z.basic+'\n심화: '+z.deep+'\n확인: '+z.out+'\n출처: '+r.lecture+' / '+r.period;
}
await fs.mkdir('renders',{recursive:true});
const ppt=await PresentationFile.exportPptx(p);await ppt.save('./P08_VISION_AI_24_PERIODS_KO_R01.rebuilt.pptx');
for(let i=0;i<p.slides.items.length;i++){let b=await p.export({slide:p.slides.items[i],format:'png',scale:1});await fs.writeFile('renders/'+String(i+1).padStart(2,'0')+'.png',new Uint8Array(await b.arrayBuffer()));}
console.log('slides',p.slides.items.length);
