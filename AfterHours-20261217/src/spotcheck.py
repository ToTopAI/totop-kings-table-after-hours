from pathlib import Path
import json,sys,os,cv2 as cv,numpy as np
from slate import ROOT,NAMES
os.chdir(ROOT)
cv.setNumThreads(2)
def run(tag,width=139,limit=8):
 name={**NAMES,'trailer':'00-After-Hours','queens':'12-The-Fifth-King-Rematch'}.get(tag,tag)
 data=json.loads(Path('proof',name+'-continuity.json').read_bytes())
 spots=[];f=0
 for shot in data['shots']:
  times=sorted([j for j,d in shot['unusual_changes']]+shot['blank']+[j for p,j,n,a in shot['flashes']])
  for j in times:
   if spots and spots[-1][0]==shot['shot'] and f+j-spots[-1][1]<5:continue
   spots.append((shot['shot'],f+j))
  f+=shot['n']
 print(name,'groups',len(spots),'centers',spots[:limit],flush=True)
 if not spots:return
 spots=spots[:limit]
 idxs=[[min(data['frame_count']-1,max(fr+i-1,0)) for i in range(-3,4)]for s,fr in spots]
 cap=cv.VideoCapture(str(data['source']),cv.CAP_FFMPEG,[cv.CAP_PROP_N_THREADS,2])
 assert cap.isOpened()
 w=width;h=round(w*cap.get(cv.CAP_PROP_FRAME_HEIGHT)/cap.get(cv.CAP_PROP_FRAME_WIDTH))
 z={}
 for j in sorted(set(k for rng in idxs for k in rng)):
  curr=int(cap.get(cv.CAP_PROP_POS_FRAMES))
  if j-curr>=55:cap.set(cv.CAP_PROP_POS_FRAMES,j)
  else:
   while curr<j:cap.grab();curr+=1
  ok,b=cap.read();assert ok
  im=cv.resize(b,(w,h),interpolation=cv.INTER_AREA)
  tile=cv.copyMakeBorder(im,0,18,0,1,cv.BORDER_CONSTANT,value=(14,14,14))
  cv.putText(tile,str(j+1),(6,h+13),cv.FONT_HERSHEY_SIMPLEX,.36,(210,210,210),1,cv.LINE_AA)
  z[j]=tile
 cap.release()
 img=np.vstack([np.hstack([z[j]for j in row])for row in idxs])
 cv.imwrite('proof/'+name+'-review-flags.jpg',img,[cv.IMWRITE_JPEG_QUALITY,91])
 print('proof/'+name+'-review-flags.jpg')
if __name__=='__main__':run(sys.argv[1],int(sys.argv[2])if len(sys.argv)>2 else 134,int(sys.argv[3])if len(sys.argv)>3 else 6)
