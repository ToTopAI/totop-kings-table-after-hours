"""Spot checks for the full-size riffle, using the same analytic transforms as the character rig."""
import numpy as np,math
from math import pi,sin,cos,exp
from scipy.spatial.transform import Rotation
from pathlib import Path
def clamp(x,a=0.,b=1.):return min(b,max(a,x))
def sm(a,b,x):
 q=clamp((x-a)/(b-a));return q*q*(3.-2.*q)
def mix(a,b,m):return a+(b-a)*m
def fn():
 s=(Path(__file__).parent/'city.py').read_text(encoding='utf8')
 exec(s[s.index('W=10.28'):s.index('def reverse')],globals())
fn()
def pointarray(t,i,v):
 (x,y,z),rot,dp,e,theta=position(t,i)
 pos=arcpos(v,dp,e,theta)
 pos[:,2]-=HGT*.5
 return Rotation.from_euler('xyz',rot).apply(pos)+np.array([x,y,z])
def bounds(t):
 v=np.array([(x,y,z) for x in (-W/2,W/2) for y in [-.514,TH] for z in np.linspace(0,HGT,17)])
 return [pointarray(t,i,v) for i in range(14)]
def report():
 for j in range(63):
  t=j*.2
  a=bounds(t)
  p=np.array(a)
  p0=p.min(axis=1);p1=p.max(axis=1)
  # Neighboring Z extents in the interleaved zone at x=0.
  print(round(t,2),'%5.2f'%p0[:,2].min(),'%6.2f'%p1[:,2].max(),'%6.2f'%(p[:, :,1].max()-p[:,:,1].min()),'%5.2f'%(-p1[0,0]),'%5.2f'%(p1[0,2]-p0[0,2]),'%5.2f'%np.ptp(p[:,0,2]))
if __name__=='__main__':report()

def collides(t,matrix):
 (x,y,z),rot,dp,e,theta=t
 a=(matrix-np.array([x,y,z]))@Rotation.from_euler('xyz',rot).as_matrix()
 a[:,2]+=HGT*.5
 xx,yy,zz=a.T;d=np.maximum(0.,e-zz)
 R=e/max(.0001,theta)
 r=np.hypot(yy+R,d)-R
 orig=zz+d-R*np.arctan2(d,yy+R)
 return np.sum((np.abs(xx)<W/2-.021)&(r<dp*(TH-.013))&(r>-.191*dp)&(orig>0)&(orig<HGT))
def survey(start=0,stop=367):
 vv=np.array([(x,y,z) for x in (-W/2,-W*.397,-W*.07,0.,W*.07,W*.397,W/2) for y in (-.137,TH*.5,TH) for z in np.linspace(0,HGT,39)])
 check={};fdy={};sinking=[]
 for tick in range(start,stop):
  t=tick/30
  mapping=[position(t,i) for i in range(14)]
  poses=np.array([pointarray(t,i,vv) for i in range(14)])
  bb0,bb1=poses.min(axis=1),poses.max(axis=1)
  top=bb1[:,:,None];bot=bb0[:,:,None]
  candidates=np.all(np.minimum(top,top.T.transpose(0,1,2))-np.maximum(bot,bot.T)>0,axis=1)
  np.fill_diagonal(candidates,False)
  for i,j in zip(*np.where(candidates)):
   count=collides(mapping[i],poses[j])
   if count:check.setdefault((min(int(i),int(j)),max(int(i),int(j))),[]).append((round(t,3),int(count)))
  if float(bb0[:,2].min())<-.011:sinking.append((tick,round(float(bb0[:,2].min()),3)))
  for i in range(14):
   contact=(np.abs(poses[i,:,0])<SPREAD-3.643+.196)&(poses[i,:,2]<3.346)
   if contact.any():fdy.setdefault(i,[]).append(tick)
 for x,m in check.items():print(x,m[0][0],m[-1][0],len(m),max(c for t,c in m))
 print('posts',[(k,min(v),max(v)) for k,v in fdy.items()])
 print('floor',len(sinking),sinking[:4])
