"""Image continuity QC. First-order temporal residual per shot and a transient defect check. No network calls."""
from pathlib import Path
import cv2 as cv
import numpy as np
import json,sys,hashlib
from finish import ROOT,slug,shots,frames,FPS
def inspect(tag,preview=False,file=None,sections=None):
 name=slug(tag) if file is None else file.stem;f=file if file is not None else ROOT/('previews' if preview else 'release')/(name+'.mp4')
 if sections is None:sections=shots(tag)
 cap=cv.VideoCapture(str(f))
 assert cap.isOpened(),str(f)
 h,w=(480,270)if cap.get(cv.CAP_PROP_FRAME_WIDTH)<cap.get(cv.CAP_PROP_FRAME_HEIGHT)else(270,480)
 report={'source':str(f.relative_to(ROOT)).replace(chr(92),'/'),'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'shots':[]}
 suspects=[]
 for s,count in sections:
  prev=None;pp=None;d1=[];peak=[];lgt=[];var=[];black=[]
  for j in range(count):
   ok,raw=cap.read()
   if not ok:raise ValueError((s,j,'failed decode'))
   v=cv.resize(raw,(w,h),interpolation=cv.INTER_AREA)
   m=cv.cvtColor(v,cv.COLOR_BGR2GRAY);b=cv.GaussianBlur(m,(5,5),.89)
   lgt.append(round(float(m.mean()),2));var.append(round(float(m.std()),2))
   if m.std()<2.4 or m.mean()<3.1:black.append(j+1)
   if prev is not None:
    delta=cv.absdiff(b,prev)
    d1.append(float(delta.mean()))
   if pp is not None:
    # Clear-to-dark-to-clear, within 3 frames. Spatially pool to suppress single pixels / noise.
    q=cv.subtract(cv.min(delta,cv.absdiff(prev,pp)),cv.absdiff(b,pp))
    q=cv.resize(q,(18,32) if h>w else (32,18),interpolation=cv.INTER_AREA)
    peak.append((int(q.max()),j,int(np.sum(q>47)),round(float(q.mean()),3)))
   pp,prev=prev,b
  normalized=[float(x) for x in d1]
  jumps=[]
  for j,y in enumerate(d1):
   a=d1[max(0,j-4):j+5]
   if y>max(11.,float(np.median(a))*3.45):jumps.append((j+2,round(y,3)))
  hi=sorted(peak,key=lambda k:k[0]+k[2]*.55+k[3],reverse=True)[:3]
  flashes=[i for i in peak if i[0]>105 and (i[2]>3 or i[0]>148) or i[2]>=45 or i[3]>13.]
  entry=dict(shot=s,n=count,luma=[min(lgt),max(lgt)],blank=black,mean_change=round(float(np.mean(normalized)),3),largest_change=[int(np.argmax(normalized))+2,round(max(normalized),3)],unusual_changes=jumps,strongest_residuals=hi,flashes=flashes)
  report['shots'].append(entry)
  if jumps or black or flashes:suspects.append((s,jumps,black[:3],flashes[:9]))
 ok,_=cap.read()
 if ok:raise ValueError('more frames than expected')
 cap.release()
 report['frame_count']=sum(n for k,n in sections)
 (ROOT/'proof'/(name+('-preview' if preview else '')+'-continuity.json')).write_text(json.dumps(report,indent=2),encoding='utf-8')
 print(name,'preview' if preview else 'final',sum(n for k,n in sections),'frames',len(suspects),'shots to review',suspects,flush=True)
if __name__=='__main__':
 cv.setNumThreads(4)
 for tag in sys.argv[1:]:
  if tag.startswith('--'):continue
  inspect(tag,'--preview' in sys.argv)
