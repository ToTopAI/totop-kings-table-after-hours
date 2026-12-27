"""World-space diffuse transfer for The Last Turn.
Indoor first-order diffuse spherical harmonics per colour and a contact pass for the floor.
The input is the identical set of triangles, placements, normals and lamps seen by the running game.
"""
import numpy as np, cv2 as cv
from pathlib import Path
import json,sys,time,struct
from embreex.mesh_construction import TriangleMesh
from embreex.rtcore_scene import EmbreeScene
from scipy import ndimage
ROOT=Path(__file__).resolve().parent.parent
PLAY=ROOT/'play/source'
MODELS=PLAY/'models'
def move(a,xf):
 mat=np.asarray(xf,'f4').reshape(4,3)
 return (a@mat[:3])+mat[-1]
def pieces(name):
 doc=json.loads((MODELS/(name+'.json')).read_text(encoding='utf8'))
 data=np.memmap(MODELS/(name+'.ktm'),dtype='f4',mode='r')
 chart=np.array(doc['materials'],dtype='f4')
 saved={}
 for p in doc['parts']:
  n=p['vertices'];i=p['at']//4
  co=data[i:i+3*n].reshape(-1,3)
  tr=data[i+10*n:i+10*n+p['indices']].view(np.int32).reshape(-1,3)
  material=data[i+8*n:i+10*n:2].astype('i4')
  label=p['id']
  saved[label]=co,tr,chart[material[tr[:,0]]]
  yield label,move(co,p['transform'])[tr],saved[label][2]
 for label,xf in doc['instances']:
  co,tr,ms=saved[label]
  yield label,move(co,xf)[tr],ms
def solid(names):
 soup=[];paint=[]
 for k in names:
  for name,pts,col in pieces(k):
   if name in ['LeafL','LeafR']:continue
   if name=='Saloon':
    # Light under shelves. A warmer background is reflected by the wood and metalwork.
    col=col.copy()
    col[:,4:7]*=np.array([.677,.519,.344],dtype='f4')
   soup.append(pts);paint.append(col)
 geom=np.ascontiguousarray(np.concatenate(soup,axis=0))
 mat=np.concatenate(paint,axis=0)
 print('BVH',len(geom),'triangles',flush=True)
 s=EmbreeScene()
 item=TriangleMesh(s,geom)
 reflect=mat[:,:3]*np.array([.119,.09,.065],dtype='f4')
 reflect*=np.clip(1.-mat[:,7:8]*.47,.0,1.)
 energy=np.minimum(mat[:,4:7],6.)+reflect
 energy=np.vstack([energy,np.array([[.021,.042,.118]],'f4')])
 return s,item,energy
def sunflower(n,hemisphere=False):
 i=np.arange(n);f=(i+.5)/n
 a=i*2.39996323
 if hemisphere:
  y=np.sqrt(1.-f)
  h=np.sqrt(f)
 else:
  y=2*f-1.;h=np.sqrt(1.-y*y)
 return np.column_stack([np.cos(a)*h,y,np.sin(a)*h]).astype('f4')
def ao(s,scale=36,n=64):
 # The top points of the floorboards, runners and entrance rug are used to trace a short penumbra.
 X=22*scale;Z=14*scale
 ox=5.0;oz=-7.
 x=ox+(np.arange(X)+.5)/scale;z=oz+(np.arange(Z)+.5)/scale
 xx,zz=np.meshgrid(x,z,indexing='xy')
 yy=np.where(xx<10.518,.1152,.144)
 xx,yy,zz=xx.ravel(),yy.ravel(),zz.ravel()
 yy[(np.abs(zz)<1.691)&(xx>9.278)&(xx<10.526)]=.142
 yy[(np.abs(zz+4.038)<2.162)&(np.abs(xx-15.564)<2.96)]=.1568
 origin=np.stack([xx,yy,zz],axis=1).astype('f4')
 lights=sunflower(n,True)
 batch=6144
 out=[]
 t=time.time()
 for j in range(0,len(origin),batch):
  p=origin[j:j+batch]
  source=np.repeat(p,n,axis=0)
  dirs=np.tile(lights,(len(p),1))
  d=s.run(source,dirs,query='DISTANCE')
  d=np.clip(d,0.,2.75).reshape(len(p),n)
  # A binder and a wider lobe retain individual stool feet in a dark room.
  local=np.mean(np.exp(-d*7.13),axis=1)
  global1=np.mean(np.exp(-d*1.918),axis=1)
  wider=np.mean(np.exp(-d*.915),axis=1)
  out.append(np.stack([local,global1,wider],axis=-1))
  if j%(batch*20)==0:print('Contact',j,'/',len(origin),round(time.time()-t,2),'s',flush=True)
 ar=np.concatenate(out).reshape(Z,X,3)
 ar=cv.GaussianBlur(ar,(3,3),.474)
 p=PLAY/'film/contact.png'
 cv.imwrite(str(p),np.clip(np.round(255.*ar[:,:,::-1]),0,255).astype('u1'))
 print(p,X,Z,'mean',ar.mean((0,1)),round(time.time()-t,2),'s',flush=True)
def grid(s,energy,n=228,res=(130,32,98)):
 # Centre samples of an XYZ grid. Vector order in file is X, Z, Y, plane.
 X,Y,Z=res
 unit=lambda n:(np.arange(n)+.5)/n
 yy,zz,xx=np.meshgrid(.013+unit(Y)*4.357,-6.86+unit(Z)*13.72,7.82+unit(X)*18.451,indexing='ij')
 origin=np.stack([xx,yy,zz],axis=-1).reshape(-1,3).astype('f4')
 lights=sunflower(n)
 t=time.time()
 co=np.column_stack([np.ones(n,dtype='f4'),lights*2.])/n
 blocks=[]
 batch=1792
 for j in range(0,len(origin),batch):
  p=origin[j:j+batch]
  result=s.run(np.repeat(p,n,axis=0),np.tile(lights,(len(p),1)),query='INTERSECT',output=1)
  d=result['tfar'];idx=result['primID']
  k=np.clip(1.-np.minimum(d,50.)*.011,.261,1.)
  # Each ray contributes once. Sky and external practicals are excluded from the local diffuse response.
  k[idx==-1]=.317
  L=energy[idx]*k[:,None]
  blocks.append((L.reshape(-1,n,3).transpose(0,2,1)@co))
  if j%(batch*20)==0:print('Volume',j,'/',len(origin),round(time.time()-t,2),'s',flush=True)
 ar=np.concatenate(blocks).reshape(Y,Z,X,3,4)
 ar=ndimage.gaussian_filter(ar,(.683,.673,.697,.0,.0))
 # Plane format: z-slices after packing, each containing successive RGBA16F rows.
 Q=np.ascontiguousarray(ar.transpose(3,0,1,2,4),dtype='<f2')
 p=PLAY/'film/indirect.ktl'
 with p.open('wb') as stream:
  stream.write(struct.pack('<3I',X,Z,Y))
  stream.write(memoryview(Q))
 print(p,Q.shape,'mean',ar.mean((0,1,2)),'peak',ar.max(),round(time.time()-t,2),'s',flush=True)
if __name__=='__main__':
 s,m,e=solid(['door','inn'])
 if 'draft' in sys.argv:
  ao(s,22,46)
  grid(s,e,124,(94,22,68))
 else:
  if 'lights' not in sys.argv:ao(s,51,128)
  if 'contact' not in sys.argv:grid(s,e,432,(154,39,112))