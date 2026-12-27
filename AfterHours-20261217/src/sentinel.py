"""Video relay for The Second Guest."""
import numpy as np, cv2 as cv, math
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFilter
@lru_cache(3)
def sensor(w,h):
 y,x=np.mgrid[-1:1:h*1j,-1:1:w*1j].astype('float32')
 r=x*x*.306+y*y
 factor=.948+.045*r
 u=(1+x*factor)*(.5*(w-1))
 v=(1+y*factor)*(.5*(h-1))
 roll=np.arange(h,dtype='float32')*(2*np.pi/(3.001*w/1080))
 return (u,v,(1.-np.clip((r-.793)*.741,0,.49)).astype('float32'),(1.-.024+.021*np.cos(roll) if w>=900 else 1.+.012*np.cos(roll*.547)))
@lru_cache(100)
def num(fontheight,text,w,colour):
 h=168;stride=116
 n=sum(stride if c!=':'else 59 for c in text)
 im=Image.new('RGBA',(n+140,298))
 d=ImageDraw.Draw(im)
 pts=[(22,6,78,6),(88,17,88,70),(88,93,88,146),(22,157,78,157),(12,93,12,146),(12,17,12,70),(22,81,78,81)]
 lex=['abcdef','bc','abged','abgcd','fgbc','afgcd','afgecd','abc','abcdefg','agbfcd']
 x=76
 for c in text:
  if c==':':
   for y in [49,114]:d.ellipse((x+7,y+53,x+26,y+72),fill=colour)
   x+=59
   continue
  for i,k in enumerate('abcdefg'):
   x1,y1,x2,y2=pts[i]
   s,t=(0,9)if x1==x2 else (9,0)
   poly=[(x1-s,y1-t),(x1+t,y1+s),(x2+t,y2+s),(x2+s,y2+t),(x2-t,y2-s),(x1-t,y1-s)]
   if k in lex[int(c)]:d.polygon([(x+X,67+Y) for X,Y in poly],fill=colour)
  x+=stride
 dark=Image.new('RGBA',im.size,'black')
 dark.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(15)).point(lambda p:min(255,p*3.51)))
 dark.alpha_composite(im)
 x=fontheight/168*w/1080
 dark=dark.resize((max(1,round(dark.width*x)),max(1,round(dark.height*x))),Image.Resampling.LANCZOS)
 data=np.asarray(dark).astype('float32')/255.
 return data[:,:,2::-1].copy(),data[:,:,3:4].copy()
def apply(e):
 from finish import dec,fade,ease
 w,h=e.w,e.h
 t=e.t;frame=e.f
 entry=frame<134;monitor=frame<301
 a,b,edge,rows=sensor(w,h)
 if monitor:
  x=cv.remap(e.v,a,b,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
  # Silver cyan lows with the warm leather and brass retained.
  e.v=cv.transform(x,np.array([[.773,.212,.084,.033],[.038,.853,.121,.019],[.061,.213,.723,-.009]],np.float32))
  e.v*=edge[:,:,None]
  e.v*=rows[:,None,None]
  e.v[:,:,0]=np.roll(e.v[:,:,0],-max(1,round(w*.0017)),axis=1)
  e.v+=e.rng.standard_normal((h,w,1),dtype=np.float32)*.0084
  e.v+=e.rng.standard_normal((h,1,1),dtype=np.float32)*.0036
 else:
  e.v=cv.transform(e.v,np.array([[.956,.082,.013,.008],[.02,1.,.03,.004],[.018,.045,.948,.0]],np.float32))
  e.v*=1.-.137*(1.-ease(10.035,10.633,t))
 if getattr(e,'clean_plate',False):return
 soft='#d9f4ed'
 if monitor:
  e.grad(.243,False,.589,.094)
  e.line('CAM  01' if entry else 'CAM  02',.119,41,'bold',soft,space=3.7,x=.209)
  e.line('ENTRANCE' if entry else 'CARD ROOM',.149,28,'label',soft,space=3.1,x=.209)
  e.paste(num(38,'02:00:'+f'{int(t):02d}',w,soft),.723,.122,.936)
  pulse=.553+.447*math.cos(t*math.pi)**2
  cv.circle(e.v,(round(w*.599),round(h*.152)),round(.009*w),(0.201,0.261,1.*pulse),-1,cv.LINE_AA)
  e.line('REC',.152,31,'bold',soft,space=4,x=.678)
  for sign in [1,-1]:
   for top in [1,-1]:
    x=round(w*(.466+sign*.406));y=round(h*(.444+top*.364))
    for L in [(x-round(sign*w*.046),y),(x,y-round(top*w*.046))]:
     cv.line(e.v,(x,y),L,(.8,.79,.693),max(1,round(w*.0024)),cv.LINE_AA)
 elif t>11.251:
  e.grad(.331,False,.736*dec(t,11.211,11.821),.144)
  e.brand(.143,429,dec(t,11.314,11.944))
  e.line('You’re the second guest.',.217,75,'italic','#fff2d6',alpha=dec(t,11.619,12.127),maxw=819,stroke=.57)
 e.grad(.342,True,.623,.189)
 stamp=6.733 if t<10.36 else 10.36
 number=0 if t<6.733 else 1 if t<10.36 else 2
 x=.224 if monitor else .491
 e.line('GUESTS',.706,34,'bold',soft,space=8,x=x+.009)
 jump=(1.-dec(t,stamp,stamp+.152)) if t>=stamp else 0.
 e.paste(num(82,'0'+str(number),w,soft if number==0 else '#ffc981' if number==1 else '#ff987d'),x,.756-.009*jump,1.-.244*jump)
