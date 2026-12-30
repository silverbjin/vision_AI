"""Reconstruct only R03 train/val own synthetic pixels; never independent test."""
import random,hashlib,json
from PIL import Image,ImageDraw
from collections import defaultdict
def audit():
 raw=defaultdict(list);unmarked=defaultdict(list);rows=[]
 for split,n in [('train',64),('val',16)]:
  for i in range(n):
   idx=len(rows);rng=random.Random(42+idx);y=i%2
   img=Image.new('RGB',(224,224),(rng.randrange(20,70),)*3)
   d=ImageDraw.Draw(img);x=rng.randrange(50,86);d.rounded_rectangle((x,25,x+90,200),12,fill=(220,210,170))
   if y:d.line((x+10,60,x+75,150),fill=(30,30,30),width=12)
   key=f'{split}-{i}';unmarked[hashlib.sha256(img.tobytes()).hexdigest()].append(key)
   d.point((0,0),fill=(idx,0,0));raw[hashlib.sha256(img.tobytes()).hexdigest()].append(key);rows.append(key)
 return {'scope':'Recreated R03 own synthetic train/val generator only, CPU PIL; no test reconstruction or tuning','source_blob':'1894539b8bacd0cb9dfafa3e225b4a67bc2091e1','samples':len(rows),'raw_pixel_duplicate_groups':[v for v in raw.values() if len(v)>1],'unmarked_pixel_duplicate_groups':[v for v in unmarked.values() if len(v)>1],'cross_split_unmarked_groups':[v for v in unmarked.values() if any(x.startswith('train') for x in v) and any(x.startswith('val') for x in v)],'interpretation':'Unique single pixel markers make exact pixel hashes distinct, but duplicate scene exists; this is one possible confounder, not established cause of R03 FAIL.'}
if __name__=='__main__':
 r=audit();assert r['samples']==80;assert r['unmarked_pixel_duplicate_groups']==[['train-2','train-50']];print(json.dumps(r,ensure_ascii=False,indent=2))
