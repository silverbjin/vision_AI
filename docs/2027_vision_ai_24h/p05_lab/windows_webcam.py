"""Windows design only; actual execution excluded from P05."""
import argparse
from core import decision
def run(checkpoint,lo,hi,index):
    import cv2, torch
    from PIL import Image
    from torchvision import models, transforms
    from torch import nn
    m=models.mobilenet_v3_small(weights=None)
    m.classifier[-1]=nn.Linear(m.classifier[-1].in_features,2)
    m.load_state_dict(torch.load(checkpoint,map_location='cpu',weights_only=True)); m.eval()
    device='cuda' if torch.cuda.is_available() else 'cpu'; m.to(device)
    tf=transforms.Compose([transforms.Resize((224,224)),transforms.ToTensor(),transforms.Normalize([.485,.456,.406],[.229,.224,.225])])
    decision(.5,lo,hi)
    cap=cv2.VideoCapture(index)
    try:
        if not cap.isOpened(): raise RuntimeError('ERROR: camera unavailable')
        cap.set(cv2.CAP_PROP_FRAME_WIDTH,640); cap.set(cv2.CAP_PROP_FRAME_HEIGHT,480)
        while True:
            ok,frame=cap.read()
            if not ok or frame is None: raise RuntimeError('ERROR: camera read failed')
            try:
                img=Image.fromarray(cv2.cvtColor(frame,cv2.COLOR_BGR2RGB))
                with torch.inference_mode(): p=float(m(tf(img).unsqueeze(0).to(device)).softmax(1)[0,1])
                status=decision(p,lo,hi)
            except Exception: status='ERROR'
            cv2.putText(frame,status,(15,40),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0) if status=='OK' else (0,0,255),2)
            cv2.imshow('P05 inspection',frame)
            if cv2.waitKey(1)&255==ord('q'): break
    finally: cap.release(); cv2.destroyAllWindows()
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('checkpoint'); p.add_argument('--lo',type=float,required=True); p.add_argument('--hi',type=float,required=True); p.add_argument('--index',type=int,default=0)
    a=p.parse_args(); run(a.checkpoint,a.lo,a.hi,a.index)
