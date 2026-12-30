"""Independent manifest and inspection rules; no external asset bundled."""
import csv, hashlib, math
from pathlib import Path
from collections import Counter

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def manifest(path, root):
    root=Path(root).resolve()
    with open(path, encoding='utf-8-sig', newline='') as f:
        rows=list(csv.DictReader(f))
    if not rows: raise ValueError('empty manifest')
    hashes, groups, paths = {}, {}, set()
    for r in rows:
        rel=r['relative_path']; p=(root/rel).resolve()
        if not p.is_relative_to(root) or Path(rel).is_absolute(): raise ValueError('unsafe path')
        if r['label'] not in ('OK','NG') or r['split'] not in ('train','val','test') or not r['group_id'].strip(): raise ValueError('invalid row')
        if p in paths: raise ValueError('duplicate file')
        paths.add(p)
        h=sha(p)
        if h != r['sha256']: raise ValueError('hash mismatch')
        if h in hashes: raise ValueError('duplicate content')
        hashes[h]=r['split']
        if groups.setdefault(r['group_id'],r['split']) != r['split']: raise ValueError('group leakage')
    for s in ('train','val','test'):
        if {r['label'] for r in rows if r['split']==s} != {'OK','NG'}: raise ValueError('missing class: '+s)
    return rows

def fixed_test(v0,v1):
    def test(rows): return sorted(tuple(sorted(r.items())) for r in rows if r['split']=='test')
    if test(v0)!=test(v1): raise ValueError('test changed')

def decision(p,lo,hi):
    if not 0<=lo<hi<=1: raise ValueError('threshold')
    if not isinstance(p,(int,float)) or not math.isfinite(p) or not 0<=p<=1: return 'ERROR'
    return 'OK' if p<lo else 'NG' if p>=hi else 'REVIEW'

def metrics(pairs):
    pairs=list(pairs)
    if any(y not in ('OK','NG') or p not in ('OK','NG','REVIEW','ERROR') for y,p in pairs): raise ValueError('invalid prediction')
    c=Counter(pairs); tp,tn,fp,fn=c['NG','NG'],c['OK','OK'],c['OK','NG'],c['NG','OK']
    div=lambda a,b:a/b if b else None
    return dict(TP=tp,TN=tn,FP=fp,FN=fn,review=sum(c[y,'REVIEW'] for y in ('OK','NG')),error=sum(c[y,'ERROR'] for y in ('OK','NG')),coverage=div(tp+tn+fp+fn,len(pairs)),precision=div(tp,tp+fp),recall=div(tp,tp+fn),f1=div(2*tp,2*tp+fp+fn),miss_rate=div(fn,tp+fn),false_alarm_rate=div(fp,tn+fp))

def inspect_file(path, predict, lo, hi):
    from PIL import Image
    try:
        with Image.open(path) as im: p=float(predict(im.convert('RGB')))
        return dict(decision=decision(p,lo,hi),score=p if math.isfinite(p) else None)
    except Exception as e: return dict(decision='ERROR',score=None,error=type(e).__name__)

def bbox_rule(detections, required, confidence=.5):
    """Own synthetic detection-output example; no YOLO inference asserted."""
    if not 0<=confidence<=1 or any(not isinstance(n,int) or n<0 for n in required.values()): raise ValueError('invalid policy')
    counts=Counter()
    for name,score,box in detections:
        if not math.isfinite(score) or not 0<=score<=1 or len(box)!=4 or not all(math.isfinite(v) for v in box) or box[0]>=box[2] or box[1]>=box[3]: return 'ERROR',dict(counts)
        if score>=confidence: counts[name]+=1
    return ('OK' if counts==Counter(required) else 'NG'),dict(counts)
