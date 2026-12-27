"""Hand-cut ice, condensation, a meniscus and loose drops for the hero glass."""
from atelier import *
import house as J
import numpy as np
def chilled(name='Glacier',fog=.224):
 g=Shader(name,'e4f9ff',.023,.083,.219,'a6dfff',.039,.967,1.312)
 v=g.coord('Generated')
 n=g.noise(v,3.627,6,.623)
 grain=g.noise(v,17.031,3,.743)
 frost=g.noise(g.vec('MULTIPLY',v,(1.,2.3,1.)),7.83,4,.791)
 zone=g.remap(g.add(n,g.mul(.264,frost)),.612,.871,0.,1.,True)
 g.p('Roughness',g.add(.019,g.add(g.mul(zone,fog*.619),g.mul(grain,.037))))
 g.p('Transmission Weight',g.remap(zone,.0,1.,.979,1.-fog))
 g.p('Base Color',g.mix(zone,'e4faff','cae9ff'))
 g.p('Emission Strength',g.add(.011,g.mul(zone,.077)))
 g.p('Coat Roughness',.064)
 g.bump(g.add(n,g.mul(grain,.051)),.122,.021)
 g.m.cycles.emission_sampling='NONE'
 return g.m
def sculpture(loc,size=.48,parent=None,seed=1341,N=12,holes=38,fog=.266,detail=False):
 # Distinct rounded facets with a few small planar chips. Small air inclusions follow branching freezes.
 m=chilled('Hand-cut clear ice',fog);unit=.5*size
 rng=random.Random(seed)
 inc=surface('Bubbles in ice','d9f8ff',.05,.141,.178,'acd8ff',.178,.472,1.112)
 pts=[];fs=[];memo={}
 normals=[]
 for i in range(12):
  vec=Vector((rng.choice([-1,1])*rng.uniform(.52,1.),rng.choice([-1,1])*rng.uniform(.51,1.),rng.choice([-1,1])*rng.uniform(.56,1.)))
  normals.append((vec.normalized(),rng.uniform(1.33,1.594)))
 phase=rng.uniform(-4.,4.)
 def corner(x,y,z):
  key=(int(x),int(y),int(z))
  if key in memo:return memo[key]
  a,b,c=x/N,y/N,z/N
  v=Vector((a,b,c))
  l=Vector([clamp(q,-.812,.812) for q in v]);d=v-l
  p=l+d.normalized()*.18
  for nv,dist in normals:
   k=p.dot(nv)
   if k>dist:p-=(k-dist)*nv
  p*=1.-.028*(sin(a*3.+b*2.+phase)*cos(b*3.-c*1.1))**2-.0033*abs(sin(c*32.+a*b*2.+b*7.))
  ij=len(pts);memo[key]=ij;pts.append(tuple(p*unit))
  return ij
 for s in (-1,1):
  for j in range(3):
   for b in range(-N,N):
    for a in range(-N,N):
     face=[]
     for x,y in [(a,b),(a+1,b),(a+1,b+1),(a,b+1)]:
      if j==0:face.append(corner(s*N,x,y))
      elif j==1:face.append(corner(y,s*N,x))
      else:face.append(corner(x,y,s*N))
     fs.append(tuple(face[::s]))
 ice=mesh('Cut ice • submerged and melting',pts,fs,m,loc=loc,parent=parent,smooth=True)
 for _ in range(holes):
  a=rng.uniform(-.74,.74);b=rng.uniform(-.814,.815);c=rng.uniform(-.823,.821)
  r=(.0041+rng.random()**3*.024)*unit
  oval('Ice speck',(a*unit,b*unit,c*unit),(r,r,r*rng.uniform(1.,2.115)),inc,ice,res=10)
 if detail:
  for j in range(7):
   x,y,z=rng.uniform(-.76,.76),rng.choice([-1,1])*rng.uniform(.681,.813),rng.uniform(-.59,.59)
   for n in range(15):
    r=rng.uniform(.0014,.0091)*unit
    oval('Trapped bubbles',((x+.047*cos(n*.524))*unit,y*unit,(z+.013*n)*unit),(r,r,r*1.206),inc,ice,res=10)
 return ice
def sweat(root,n=74,seed=124):
 rng=random.Random(seed)
 mat=surface('Drops in reflection','c7eeff',.019,.046,.56,'ffe9b1',.004,.927,1.324)
 q=[]
 for i in range(n):
  a=rng.uniform(-2.03,2.158)-pi*.5
  z=rng.uniform(.421,.823)
  r=(.485+.021*z)
  scale=.0029+.0119*rng.random()**3
  x=oval('Condensation',(r*cos(a),r*sin(a),z),(scale*.75,scale*.697,scale*(1.053+scale*24)),mat,root,res=10)
  q.append((x,a,z,scale))
 return q
def optics(root,level=.706):
 area('Orange refraction',(.127,.978,.281),(.007,.094,.433),12.41,'ffad49',.573,.367,par=root).visible_camera=False
 area('White strip',(-1.212,.137,.924),(.021,-.007,level),14.19,'ffefcf',.064,1.131,par=root)
 area('Blue strip',(1.117,.013,.733),(.053,.026,level),13.19,'a4d3ff',.097,1.211,par=root)
 area('Raking edge',(-.739,.759,1.332),(-.138,.0,.317),13.481,'FFCC82',.717,.071,par=root)
def reserve(place,dur,scale=.539,hit=3.1,amount=.546,mark=True,cubes=True,parent=None):
 before=set(P.objects)
 J.decor();J.cellar()
 rest=J.coaster((0,0,.047),stamp=False,r=.649)
 cup=J.tumbler((0,0,.088),label=False)
 bead=sweat(cup,78)
 if mark:
  # A small gold monogram applied to the glass.
  ring('Rim mark',(0,-.499,.627),.139,.0065,J.brassline,cup,(pi/2,0,0),res=48)
  text3('K',(0,-.502,.626),.239,J.buff,'cinzel',cup,deep=.0032,b=.0006)
  for j in (-1,1):
   block('Diamonds',(j*.207,-.459,.626),(.037,.005,.037),J.brass,.0011,(0,pi/4,j*.387),cup)
 def move_wave(t):return .02+.369*math.exp(-3.91*max(.0,t-hit))*sm(hit-.107,hit+.042,t)
 animated=J.liquid_fill((0,0,.247),.461,amount,dur,lambda t:1.0,lambda t:.0,0)
 # Local rotor deliberately avoids liquid leaving the rim.
 if cubes:
  ice=sculpture((.008,-.026,.704),.486,cup,241,11,23,.412)
  lower=sculpture((-.038,.016,.314),.292,cup,632,7,6,.282)
  lower.rotation_euler=(.161,.068,.11)
 optics(cup)
 root=empty('Single measure',place,parent)
 for o in set(P.objects)-before-{root}:
  if not o.parent:o.parent=root
 root.scale=(scale,)*3
 # Preserve apparent luminance after uniform scene scaling.
 def relight(n):
  for item in n.children:
   if item.type=='LIGHT':item.data.energy*=scale*scale
   relight(item)
 relight(root)
 def move(t):
  animated(t)
  u=max(0.,t-hit)
  v=sm(hit-.731,hit,t)
  recoil=sin(u*17.779)*exp(-3.364*u)
  if cubes:
   ice.rotation_euler=(.194+.043*sin(t*3.331)-.191*recoil,.172-.087*v+.116*recoil,-.34+.253*v-.03*sin(t*1.79))
   ice.location=(.024+.089*v-.074*recoil,-.02-.028*v+.029*recoil,.716+.018*cos(t*3.12)+.027*recoil)
   k(ice,'rotation_euler','location')
  for j in [3,9,19,37]:
   o,a,z,w=bead[j]
   shift=clamp((t-.031*j)/3.741)**2*.073
   o.location.z=z-shift;k(o,'location')
 return root,move
def patio(loc,r=.737):
 pivot=empty('Terrace',loc)
 lathe('Onyx café table',(0,0,0),[(r*.882,-.096),(r*.98,-.077),(r,-.034),(r,-.014),(r*.981,.0)],J.onyx2,128,par=pivot)
 for f,m,b in [(.982,gold,.0089),(.931,pale,.0031),(.913,bronze,.0023),(.701,bronze,.00171)]:ring('Brass',(0,0,0),r*f,b,m,pivot,res=104)
 lathe('Pedestal',(0,0,0),[(r*.474,-1.23),(r*.421,-1.188),(.128,-1.114),(.104,-.733),(.083,-.584),(.112,-.281),(.219,-.126),(.34,-.098)],bronze,48,par=pivot,flutes=12,depth=.057)
 for j in range(43):
  angle=tau*j/43
  block('Inlaid moiré',(.828*r*cos(angle),.828*r*sin(angle),.00027),(.054*r,.009*r,.00047),gold,.000214,(.0,.0,angle+.48),pivot)
 return pivot
