"""Phone framing proof with generous allowances for an account line, caption, audio bar, and engagement stack.
These masks are a stress test, not a distribution standard."""
import json,sys,os,numpy as np,cv2 as cv
from finish import Edit,props,ROOT
def panel(tag,f,creator=False,mask=False,w=254,edclass=Edit):
 os.environ['KT_CREATOR_CUT']=str(int(creator));os.environ.pop('KT_CREATOR_PRINT',None)
 shot,n=props(tag)[f]
 raw=cv.imread(str(ROOT/'previews'/shot/f'f{n:04d}.png'),cv.IMREAD_UNCHANGED)
 assert raw is not None
 ed=edclass(720,1280,tag)
 img=(ed.set(cv.resize(raw,(720,1280),interpolation=cv.INTER_LINEAR),f)>>8).astype('uint8')
 if mask:
  for lo,hi in ((.0,.087),(.796,1)):
   q=img[round(1280*lo):round(1280*hi)]
   q[:]=(q*.12+np.array([20,15,16])).astype(np.uint8)
  for y in [.426,.505,.584,.663,.742]:
   cv.circle(img,(667,int(1280*y)),26,(228,227,219),-1,cv.LINE_AA)
  for a,b,p in [(.825,276,13),(.869,533,9),(.90,428,9),(.942,270,8)]:
   cv.line(img,(40,round(1280*a)),(b,round(1280*a)),(144,144,147),p,cv.LINE_AA)
 return cv.resize(img,(w,round(w*16/9)),interpolation=cv.INTER_AREA)
def board(name,items,cols,mask=False,w=220,edclass=Edit):
 frames=[panel(*item,mask=mask,w=w,edclass=edclass) for item in items]
 while len(frames)%cols:frames.append(frames[-1]*0)
 result=np.vstack([np.hstack(frames[j:j+cols])for j in range(0,len(frames),cols)])
 cv.imwrite(str(ROOT/'proof'/(name+'.jpg')),result,[cv.IMWRITE_JPEG_QUALITY,96])
if __name__=='__main__':
 board('referral-phone',[('house',200),('house',365),('house',431),('house',690),('invite',30,True),('invite',240,True),('invite',482,True),('invite',461)],4,True,213)
 board('stories-phone',[('kings',183),('kings',418),('idle',360),('encore',400),('demand',319),('quick',254),('nope',215),('escape',376)],4,True,213)
