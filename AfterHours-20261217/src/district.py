"""Crown Quay. A procedural set for street, rooftop and aerial cameras.
Batched architectural meshes and deformable blocks. Units are metres.
"""
from atelier import *
import numpy as np
import grand as G,belle as B, rain as A
class Kit:
 def __init__(self):
  self.v=[];self.f=[];self.mi=[];self.slots={};self.norm=[]
 def paint(self,m):
  if m not in self.slots:self.slots[m]=len(self.slots)
  return self.slots[m]
 def face(self,v,m):
  a=len(self.v);self.v.extend(v);self.f.append(tuple(range(a,a+len(v))));self.mi.append(self.paint(m));self.norm.append(False)
 def box(self,x,y,z,w,d,h,m):
  x0=x-w*.5;y0=y-d*.5;z0=z-.5*h
  x1=x+w*.5;y1=y+d*.5;z1=z+h*.5
  a=len(self.v);self.v.extend([(x0,y0,z0),(x1,y0,z0),(x0,y1,z0),(x1,y1,z0),(x0,y0,z1),(x1,y0,z1),(x0,y1,z1),(x1,y1,z1)])
  self.f.extend(((a,a+2,a+3,a+1),(a+4,a+5,a+7,a+6),(a,a+1,a+5,a+4),(a+1,a+3,a+7,a+5),(a+3,a+2,a+6,a+7),(a+2,a,a+4,a+6)))
  self.mi.extend([self.paint(m)]*6);self.norm.extend([False]*6)
 def quad(self,x,y,z,w,h,m):
  self.face([(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],m)
 def ruled(self,x,y,z,w,d,h,m,step=.612):
  # Cornices and walls are tessellated so a turning corner does not shear apart.
  nx=max(1,math.ceil(w/step));nz=max(1,math.ceil(h/step))
  for j in range(nz):
   for i in range(nx):
    self.box(x+w*((i+.5)/nx-.5),y,z+h*((j+.5)/nz-.5),w/nx,d,h/nz,m)
 def pillar(self,x,y,z,points,mat,n=10,axis='Z',polish=True):
  a=len(self.v);m=self.paint(mat)
  for j,(r,t) in enumerate(points):
   for i in range(n):
    u=tau*i/n;px,py=cos(u)*r,sin(u)*r
    self.v.append((x+px,y+py,z+t) if axis=='Z' else ((x+px,y-t,z+py) if axis=='Y' else (x+t,y+px,z+py)))
   if j:
    for i in range(n):
     b=a+n*(j-1);l=(i+1)%n
     self.f.append((b+i,b+l,b+n+l,b+n+i));self.mi.append(m);self.norm.append(polish)
  self.f.extend((tuple(reversed(range(a,a+n))),tuple(range(len(self.v)-n,len(self.v)))))
  self.mi.extend([m,m]);self.norm.extend([False,False])
 def rod(self,x,y,z,r,h,m,n=10,axis='Z'):
  self.pillar(x,y,z,[(r,-h/2),(r,h/2)],m,n,axis)
 def bulb(self,x,y,z,r,m,n=7,ax='Y'):
  self.pillar(x,y,z,[(r*.67,-.31*r),(r,0),(r*.847,r*.537),(r*.48,r*.847)],m,n,ax)
 def ray(self,x0,y,z0,x1,z1,r,m):
  a=atan2(z1-z0,x1-x0);dx=r*sin(a);dz=r*cos(a)
  self.face([(x0+dx,y,z0-dz),(x1+dx,y,z1-dz),(x1-dx,y,z1+dz),(x0-dx,y,z0+dz)],m)
 def arc(self,x,y,z,r,b,m,n=29,lo=0.,hi=pi,aspect=1.):
  def pt(i,R):
   a=lo+(hi-lo)*i/n;return (x+R*cos(a),y,z+R*sin(a)*aspect)
  for i in range(n):
   self.face([pt(i,r-b),pt(i,r+b),pt(i+1,r+b),pt(i+1,r-b)],m)
 def slab(self,x,y,z,r,m,n=16,lo=0.,hi=pi,aspect=1.):
  self.face([(x,y,z)]+[(x+r*cos(lo+(hi-lo)*i/n),y,z+r*aspect*sin(lo+(hi-lo)*i/n)) for i in range(n+1)],m)
 def flower(self,x,y,z,r,m,metal,n=12):
  self.slab(x,y,z,r,m,32,hi=tau)
  for j in range(n):
   a=tau*j/n
   q=lambda v,d:(x+r*v*cos(a+d),y-.013,z+r*v*sin(a+d))
   self.face([q(.12,0),q(.51,-.137),q(.913,0),q(.51,.137)],metal)
  self.pillar(x,y-.028,z,[(r*.145,0),(r*.117,r*.061)],metal,10,'Y')
 def make(self,name='Architecture',par=None,loc=(0,0,0),rot=(0,0,0)):
  # Single editable mesh with original material slots. Avoid tens of thousands of scene nodes.
  model=P.meshes.new(name)
  v=np.asarray(self.v,dtype=np.float32)
  lens0=np.asarray([len(x) for x in self.f],dtype=np.int32)
  offsets=lens0.cumsum(dtype=np.int32)-lens0
  from itertools import chain
  loop=np.fromiter(chain.from_iterable(self.f),dtype=np.int32,count=int(lens0.sum()))
  model.vertices.add(len(v));model.vertices.foreach_set('co',v.ravel())
  model.loops.add(len(loop));model.loops.foreach_set('vertex_index',loop)
  model.polygons.add(len(lens0));model.polygons.foreach_set('loop_start',offsets)
  for m in self.slots:model.materials.append(m)
  model.polygons.foreach_set('material_index',np.asarray(self.mi,dtype=np.int32))
  model.polygons.foreach_set('use_smooth',np.asarray(self.norm,dtype=bool))
  model.update(calc_edges=True)
  return link(P.objects.new(name,model),loc,rot,par)
def lattice(name,root,items,loc,size,shape,dur,func,step=3):
 data=P.lattices.new(name);o=link(P.objects.new(name,data),loc,parent=root)
 data.points_u,data.points_v,data.points_w=shape
 data.interpolation_type_u='KEY_CARDINAL';data.interpolation_type_v='KEY_LINEAR';data.interpolation_type_w='KEY_CARDINAL'
 base=np.array([p.co_deform[:] for p in data.points],dtype=np.float32)
 size=np.array(size);pivot=np.array(loc)
 o.scale=size
 local=base*size+pivot
 deformation(o,lambda t: (func(t,local)-pivot)/size,dur,step,name)
 for x in items:
  mod=x.modifiers.new('Wind across masonry','LATTICE');mod.object=o
 o.hide_render=True;o.display_type='WIRE'
 return o
def palette():
 global dark,shade,hazel,casement,venice,chiffon,sodium,opal,sky,royal,royal2,lilac,coral,white,glint,lantern,slate,cobalt,alabaster,wet
 G.init_pal()
 dark=surface('Oxidised copper','101c27',.669,.281,.197)
 shade=G.mosaic('Slate on limestone','070912','3a3547',.618)
 hazel=G.mosaic('Honey stone','754433','d5aa74',.393)
 casement=surface('Japanned wood','120b17',.284,.326,.385)
 venice=alloy('Gilded bronze','d99242',.292,.91)
 royal=surface('Claret canopy','660316',.041,.39,.209)
 royal2=velvet('Cabaret velvet','500311','bc1230')
 lilac=emission('Periwinkle','6daeff',2.886)
 coral=emission('Fuchsia','ff335c',3.239)
 white=emission('Incandescent','ffdea2',9.21)
 sodium=emission('Night amber','ff9c30',2.491)
 opal=emission('Warm uplight','ffe599',2.971)
 glint=surface('Gleaming bronze','f1b555',.857,.237,.173,'e98023',.261)
 sky=surface('Night haze','081530',.034,.562,.03,'233970',.194)
 lantern=surface('Mica','ffba62',.083,.316,.128,'ffaa36',5.74)
 slate=G.mosaic('Pennant slate','110918','161f38',.389)
 cobalt=surface('Peacock glaze','063047',.376,.267,.292,'095daa',.076)
 alabaster=G.mosaic('Alabaster crest','7f6744','eabf88',.349)
 wet=surface('Rainwater','345073',.643,.118,.292)
 chiffon=[]
 for i,(a,b,k0) in enumerate([('b23a0e','ffd786',1.594),('db6f17','fff1ac',1.919),('6d2206','f59b32',1.266),('c03b1c','ffd485',1.087),('254671','a8deff',.973),('111431','58628c',.328)]):
  g=Shader('Silk and gaslight '+str(i),'f9d99e',.321,.251,.217)
  v=g.coord();x,y,z=g.split(v)
  n=g.noise(g.vec('MULTIPLY',v,(9.41,9.41,.417)),2.61,3,.114)
  f=g.noise(v,.354,3)
  mix0=g.mix(g.remap(g.add(g.mul(n,.534),g.mul(f,.466)),.32,.693),a,b)
  g.p('Base Color',mix0);g.p('Emission Color',mix0);g.p('Emission Strength',k0);g.m.cycles.emission_sampling='NONE'
  chiffon.append(g.m)
def ironfan(q,x,y,z,r,n=11,base=None,light=None,aspect=1.):
 q.slab(x,y,z,r,base or dark,36,aspect=aspect)
 q.arc(x,y-.029,z,r,.017,glint,36,aspect=aspect)
 q.arc(x,y-.021,z,r*.913,.008,venice,36,aspect=aspect)
 for j in range(n):
  a=pi*j/n
  def p(f,d):return (x+r*f*cos(a+pi*d/n),y-.021,z+r*f*aspect*sin(a+pi*d/n))
  q.face([p(.186,.5),p(.691,.147),p(.893,.5),p(.691,.853)],light or sodium)
  ax,ay,az=p(1.,0)
  q.ray(x,y-.037,z,ax,az,.012,glint)
 q.slab(x,y-.047,z,r*.177,venice,16,aspect=aspect)
 q.box(x,y-.023,z,2.073*r,.055,.041,glint)
def fenestra(q,x,y,z,w,h,m,style=0,detailed=True):
 # Venetian window with separate painted trim, glowing silk, bent irons and an arched fanlight.
 r=w*.5
 head=z+h-r
 q.box(x,y+.079,z+(h-r)*.5,w+.036,.219,h-r+.031,m)
 q.quad(x,y-.033,z+(h-r)*.5,w-.026,h-r-.015,m)
 q.slab(x,y-.007,head,r,m)
 q.arc(x,y-.037,head,r,.046,casement,20)
 q.arc(x,y-.051,head,r+.049,.014,glint,20)
 q.box(x,y-.047,head,w+.064,.08,.047,casement)
 for j in range(1,6):
  u=j*pi/6
  q.ray(x,y-.047,head,x+(r-.032)*cos(u),head+(r-.032)*sin(u),.012,casement)
 for dx in (-r,0,r):
  q.box(x+dx,y-.041,.5*(z+head),.049 if dx else .037,.057,head-z+.021,casement)
  if dx:q.box(x+dx*1.045,y-.076,.5*(z+head),.016,.023,head-z,glint)
 for f in ([.27,.72] if detailed else [.64]):
  q.box(x,y-.039,z+f*(head-z),w-.076,.049,.021,casement)
 q.box(x,y-.064,z,w+.231,.297,.104,hazel if style else shade)
 q.box(x,y-.226,z+.024,w+.247,.049,.029,glint)
 if not detailed:return
 for i in [-1,1]:
  q.box(x+i*(r+.086),y-.024,(z+head)*.5,.117,.154,head-z,venice if style else G.cream)
  q.box(x+i*(r+.082),y-.112,(z+head)*.5,.037,.018,head-z-.083,glint)
  q.box(x+i*(r+.086),y-.074,head,.189,.234,.119,venice)
  # Cut velvet drapes visible behind the bars.
  q.face([(x+i*(r-.042),y-.042,head-.018),(x+i*(r*.447),y-.042,head-.018),(x+i*(r*.72),y-.042,head-.376),(x+i*(r-.042),y-.042,head-.471)],royal)
 q.flower(x,y-.074,head+r+.083,.123,glint,venice,8)
 q.box(x,y-.267,z-.042,w+.349,.493,.095,G.greenstone)
 q.rod(x,y-.496,z+.542,.031,w+.337,venice,8,'X')
 for j in range(13):
  xp=x+(j-6)*(w+.25)/12
  q.rod(xp,y-.491,z+.258,.012,.544,dark,5)
  if j%3==0:q.bulb(xp,y-.498,z+.552,.037,glint,6)
 for j in range(6):
  x1=x+(j-2.5)*(w+.244)/6
  q.arc(x1,y-.514,z+.286,.078,.008,glint,8,0,tau,1.861)
 for i in [-1,1]:
  q.rod(x+i*(r+.127),y-.265,z+.542,.026,.49,venice,7,'Y')
def lightstaff(x,y,scale=1,detail=True,par=None):
 root=empty('Quayside • three flames',(x,y,0),par);root.scale=(scale,)*3
 lathe('Cast base',(0,0,0),[(.238,0),(.242,.171),(.191,.243),(.137,.344),(.102,.811),(.119,.844),(.098,.937),(.072,1.017),(.054,3.277),(.113,3.347),(.102,3.517)],dark,48,par=root,flutes=12,depth=.046)
 for h,r in [(.138,.237),(.821,.128),(.936,.101),(2.671,.073),(3.314,.113),(3.497,.111)]:
  ring('Turned brass',(0,0,h),r,.011,glint,root,res=36)
 for f in ([-1,0,1] if detail else [0]):
  x0=f*.591;z=3.281 if f else 3.816
  if f:
   tube('Swan neck',[(0,0,2.741),(x0*.71,0,2.799),(x0,0,3.139)],.037,dark,root,bez=True)
   ring('Trefoil',(f*.318,0,2.912),.156,.014,glint,root,(pi/2,0,0),res=24)
  lathe('Shade',(x0,0,z),[(.051,-.224),(.168,-.179),(.163,-.104),(.074,-.046)],venice,16,par=root)
  oval('Frosted globe',(x0,0,z+.061),(.163,.163,.221),white,root,res=20)
  lathe('Cowl',(x0,0,z),[(.171,.217),(.139,.261),(.047,.289),(.027,.356)],dark,16,par=root)
  ring('Lip',(x0,0,z+.213),.169,.014,glint,root,res=24)
 if detail:point('Arc lamp',(0,0,3.21),71,'ffac53',.398,root)
 return root

def vault(moon=(-47,82,85),radius=8.9):
 # A three-scale indigo cloud deck. The dome is visible to the camera and reflected in the slipway.
 world('386bb8',.349)
 g=Shader('Rain front','000000')
 uv=g.coord();x,y,z=g.split(uv)
 k=g.vec('MULTIPLY',uv,(1.,1.,1.427))
 bank=g.noise(k,3.771,7,.436,.566)
 scud=g.noise(k,10.738,6,.652,.568)
 cloud=g.add(g.mul(bank,.763),g.mul(scud,.237))
 horizon=g.mix(g.remap(z,.041,.644,0,1,True),'4c5886','071c41')
 rim=g.mix(g.remap(z,.071,.616,0,1,True),'ae87a0','2a5fb1')
 s=g.mix(g.remap(cloud,.379,.684,0.,1,True),horizon,rim)
 darkmask=g.remap(cloud,.462,.291,0,1,True)
 s=g.mix(darkmask,s,'090d29')
 nv=g.vec('NORMALIZE',uv,(0,0,0))
 pos=Vector(moon).normalized()
 sep=g.node('VectorMath');sep.operation='DISTANCE';g.set(sep,0,nv);g.set(sep,1,tuple(pos))
 dist=sep.outputs['Value'];edge=radius/Vector(moon).length
 glow=g.remap(dist,edge*.847,.51,.813,0.,True)
 s=g.mix(g.mul(glow,g.remap(cloud,.196,.684,.31,.974)),s,'9adaff')
 s=g.mix(g.remap(dist,edge*.8,edge*1.331,.63,0.,True),s,'ffeacf')
 tar=g.remap(dist,edge+.0007,edge-.0008,0,1,True)
 grain=g.noise(uv,47.16,6,.322)
 lunar=g.mix(g.remap(grain,.341,.713),'e9be8a','fffbce')
 s=g.mix(tar,s,lunar)
 em=g.node('Emission');g.set(em,'Color',s);g.set(em,'Strength',g.add(.724,g.mul(tar,g.remap(grain,.327,.719,.834,3.561))));g.set(g.out,'Surface',em.outputs[0])
 g.m.cycles.emission_sampling='NONE'
 sphere=oval('Midnight sky',(0,0,0),241,g.m,res=128)
 sphere.visible_shadow=False;sphere.visible_diffuse=False
 rng=random.Random(239);q=Kit()
 stars=[emission('Dust in space',c,p) for c,p in [('ffdbbc',5.431),('94caff',4.93),('bafbff',1.97)]]
 for i in range(1933):
  a=rng.uniform(0,tau);b=rng.uniform(.117,1.526);r=rng.uniform(132,172)
  loc=Vector((r*cos(b)*sin(a),r*cos(b)*cos(a),r*sin(b)))
  if (loc.normalized()-pos).length<edge*1.073:continue
  n=loc.normalized().cross(X).normalized();v=loc.normalized().cross(n)
  w=rng.uniform(.014,.119)*(1.65 if i%67==0 else 1.)
  q.face([loc-w*n,loc-w*v,loc+w*n,loc+w*v],rng.choice(stars))
 o=q.make('Vault stars');o.visible_shadow=False;o.visible_diffuse=False
def skyline(seed=968,mode=0):
 # A compact Art Deco skyline, with deliberately quieter values behind the hero block.
 rng=random.Random(seed)
 q=Kit()
 exteriors=[surface('Distant slate '+str(i),c,.21,.61,.013,c,.318) for i,c in enumerate(('0c1329','162841','232346','1c2351','12233e'))]
 skyblue=[emission('Night offices',c,e) for c,e in [('ffac56',1.311),('ffc579',2.09),('ff7d39',.848),('528ad1',1.679),('69c6f2',.843),('65528a',.537),('99737a',.688)]]
 cowl=emission('Beacon red','ff173d',3.41)
 def tower(x,y,w,d,h,special=False):
  if mode==2 and y<-48.0 and abs(x)<23.91:y-=59.367
  z0=-1.379
  m=rng.choice(exteriors)
  q.box(x,y,(h+z0)/2,w,d,h-z0,m)
  for e in [.032,.38]:
   q.box(x,y,h-e,w+.174,d+.174,.134,dark)
  # Every high-rise gets a rhythm of lit rooms and shadow floors.
  for axis in range(2):
   side=d if axis else w
   nx=max(3,int(side/1.31));ny=max(4,int(h/1.782))
   sig=rng.choice(skyblue[:6])
   for j in range(ny):
    if rng.random()<.15:continue
    z=h*(j+.51)/ny
    for i in range(nx):
     if rng.random()>.466:continue
     off=side*((i+.51)/nx-.5)
     c=sig if rng.random()<.612 else rng.choice(skyblue)
     s=(1 if x<0 else -1) if axis else (1 if y<0 else -1)
     r0=side*.223/nx;r1=h*.159/ny
     xx=x+(w*.5+.034)*s if axis else x+off
     yy=y+off if axis else y+(d*.5+.034)*s
     dx=0 if axis else r0;dy=r0 if axis else 0
     q.face([(xx-dx,yy-dy,z-r1),(xx+dx,yy+dy,z-r1),(xx+dx,yy+dy,z+r1),(xx-dx,yy-dy,z+r1)],c)
  if special:
   c=rng.choice([sodium,lilac,opal,skyblue[0]])
   for j in range(4):
    sw=w*(.867-j*.177);sd=d*(.863-j*.177)
    top=h+(j+1)*1.711
    q.box(x,y,top-.893,sw,sd,1.847,m)
    q.box(x,y,top-.127,sw+.08,sd+.083,.136,c)
    for k in range(-2,3):
     q.box(x+sw*k*.196,y,top-.844,.102,sd+.096,1.178,c)
   q.pillar(x,y,h+6.839,[(.726,0),(.362,1.491),(.083,4.512),(.074,6.773)],dark,11)
   q.bulb(x,y,h+13.593,.129,cowl,6)
   for s in [-1,1]:q.box(x+s*w*.446,y,h*.578,w*.023,d+.049,h*.783,c)
  else:
   if rng.random()>.21:
    q.box(x,y,h+.572,w*.669,d*.762,1.141,m)
    q.box(x,y,h+1.101,w*.684,d*.775,.111,rng.choice(skyblue))
 for j in range(2):
  n=32 if j==0 else 51
  for i in range(n):
   a=tau*(i+.376*j)/n+.021
   r=(62.+j*39.)+rng.uniform(-4.,6.)
   x,y=r*sin(a),r*cos(a)-6.618
   h=rng.uniform(9,26)+j*6
   if abs(x)<12 and y>0 and mode==0:h*=.536
   special=i%5==2 or i%11==8
   tower(x,y,rng.uniform(6.57,10.91),rng.uniform(5.56,9.84),h+(8 if special else 0),special)
 return q.make('Crown Quay • 83 towers')
def apartments(seed,w=9.41,h=19.23,d=7.142,n=3,top=5,rich=False,shadeid=0,marquee=True):
 rng=random.Random(seed);q=Kit()
 wallmat=[shade,G.deco,slate,dark,G.greenstone][shadeid%5]
 facade=[G.cream,hazel,G.deco,venice,bronze][shadeid%5]
 lit=[coral,lilac,sodium,opal,glint][shadeid%5];panel=rng.choice([royal,cobalt,casement])
 q.box(0,d*.5+.072,h*.5,w-.046,d-.12,h,wallmat)
 q.box(0,.011,h-.122,w+.322,.841,.277,facade)
 for i in range(4):
  q.box(0,-.323,h-.018-i*.124,w+.624-.081*i,.512-.068*i,.061,[glint,facade,venice,dark][i])
 spacing=(h-4.61)/top
 for j in range(top):
  z=4.19+spacing*j
  for i in range(n):
   x=w*((i+.5)/n-.5)
   fenestra(q,x,-.083,z+.294,w/n*.542,spacing*.714,rng.choice(chiffon+[chiffon[0],chiffon[-1]]),j%2,rich and j<2)
  if j==0 or j==top-1 or j==2:
   q.box(0,-.197,z+.014,w+.173,.404,.131,facade)
   q.box(0,-.395,z+.031,w+.207,.047,.031,glint)
  if j==top-1:q.box(0,-.251,z-.123,w+.133,.053,.043,lit)
 for k in range(n+1):
  x=(k/n-.5)*w
  if k in (0,n):
   q.box(x,-.201,h*.5,.318,.314,h-.171,facade)
   q.box(x,-.369,h*.5,.033,.018,h-.171,venice)
  else:q.box(x,-.036,h*.5,.168,.147,h-.132,facade)
  q.pillar(x,-.229,0,[(.294,.01),(.271,.667),(.241,.725),(.161,.804),(.151,3.471),(.214,3.702),(.269,3.977)],glint if k%2 else facade,8)
  if rich:
   q.bulb(x,-.48,2.641,.167,lantern)
   q.box(x,-.392,2.417,.092,.116,.311,venice)
 for i in range(n):
  x=w*((i+.5)/n-.5);ww=w/n-.511
  q.box(x,-.143,1.87,ww,.116,3.309,panel)
  q.quad(x,-.209,1.981,ww-.173,2.777,rng.choice(chiffon[:4]))
  for k in [-1,0,1]:
   q.box(x+ww*.267*k,-.251,1.987,.043,.053,2.81,casement)
  for k in [0,1]:q.box(x,-.237,2.449+k*.316,ww,.085,.054,casement)
  q.box(x,-.183,.319,ww,.11,.462,facade)
  if marquee:
   q.face([(x-ww*.5,-.27,3.826),(x-ww*.5,-1.413,3.22),(x+ww*.5,-1.413,3.22),(x+ww*.5,-.27,3.826)],panel)
   q.box(x,-1.419,3.097,ww,.041,.263,panel)
   q.box(x,-1.433,3.013,ww,.031,.034,glint)
   for j in range(8):q.bulb(x+ww*((j+.5)/8-.5),-1.43,3.116,.031,opal,5)
 for i in range(7):
  x=rng.uniform(-w*.374,w*.374);y=rng.uniform(.391,d*.875)
  z=rng.uniform(.451,1.841)
  q.box(x,y,h+z*.5,.541,.643,z,G.deco)
  q.box(x,y,h+z,.657,.791,.141,facade)
 return q
def avenue(spread=12.417,front=.0,number=5,rich=True):
 rng=random.Random(817);models=[]
 for j in range(4):
  h=[13.11,16.611,18.454,14.921][j]
  block0=apartments(j*18+197,9.573,h,7.61,4,4 if h>15 else 3,rich,j,True)
  bandpass(block0,9.573,h,7.61,j*771+5)
  models.append(block0)
 ys=[front-9.61*j-4.81 for j in range(number)]
 built={}
 for s in [-1,1]:
  for j,y in enumerate(ys):
   i=(j+int(s==1)*2)%4
   loc=(spread*s,y,0);rot=(0,0,-s*pi*.5)
   if i in built:dup(built[i],loc,rot)
   else:built[i]=models[i].make('Grand Avenue • east wing',None,loc,rot)
   if j<3:
    area('Hotel bounce',(s*(spread-3.241),y,2.723),(s*spread,y,4.279),317,'ffad62' if i%2 else 'f68c67',2.813,3.417).visible_glossy=False
    point('Portico',(s*(spread-1.628),y,2.319),76,'ffa45a',.693)
   if rich:
    a=lightstaff(s*(spread-2.365),y-.628,.887,j<3)
    a.rotation_euler.z=pi/2
 quayside=Kit()
 for s in [-1,1]:
  x=spread-1.384
  quayside.box(s*x,-24,.057,3.441,57.837,.114,G.basalt)
  for j in range(60):
   quayside.box(s*x,-51.227+j*.935,.113,3.412,.912,.019,shade if j%3 else slate)
  quayside.box(s*(spread-3.117),-24,.094,.138,57.837,.156,G.cream)
  quayside.box(s*(spread-3.218),-24,.052,.071,57.837,.113,venice)
 return quayside.make('The promenade')

def pavers(center=-10):
 g=Shader('Wet market street','131421',.418,.124,.358)
 v=g.coord();x,y,z=g.split(v)
 uv=g.combine(g.mul(x,1.824),g.mul(y,3.183),.0)
 u,vv,_=g.split(uv)
 u=g.add(u,g.mul(g.calc('FLOOR',vv),.5))
 n=g.noise(v,1.531,7,.683)
 b=g.noise(v,14.436,4,.447)
 c=g.noise(v,89.34,2.761,.21)
 u=g.add(u,g.mul(b,.046));vv=g.add(vv,g.mul(b,.072))
 joint=g.calc('MAXIMUM',g.calc('ABSOLUTE',g.sub(g.calc('FRACT',u),.5)),g.calc('ABSOLUTE',g.sub(g.calc('FRACT',vv),.5)))
 grout=g.remap(joint,.411,.491,.0,1.,True)
 pool=g.remap(n,.391,.547,1.,0.,True)
 f=g.mix(g.remap(g.add(g.mul(b,.43),g.mul(c,.57)),.283,.714),'111522','344055')
 g.p('Base Color',g.mix(grout,f,'06040a'))
 g.p('Roughness',g.remap(n,.366,.619,.042,.407))
 g.p('Coat Roughness',g.add(g.mul(b,.07),g.remap(n,.39,.592,.023,.237)))
 g.p('Metallic',g.remap(n,.352,.601,.702,.212))
 h=g.add(g.mul(g.sub(1,pool),g.add(g.mul(grout,-.69),g.mul(c,.044))),g.mul(b,.123))
 g.bump(h,.327,.039)
 block('Rain and small-setts',(0,center,-.121),(148.,141.,.242),g.m,.013)
def masterlight(z=17):
 area('Azure cloud deck',(-4.7,-4.363,z+11.866),(0,-.633,z*.391),5471,'5d99ff',24.,16.31).visible_glossy=False
 area('City fill',(-19.481,-12.967,8.45),(5.,0.,9.8),3603,'505fed',4.,19.).visible_glossy=False
 area('Distant flare',(14.37,11.46,23.12),(-1.,-6.,8.409),4219,'ffb47c',9.77,4.84).visible_glossy=False
 area('Window glints',(0,-16.87,12.563),(.024,.014,8.1),2788,'ffbb84',7.571,6.638).visible_glossy=False
def district_check():
 palette();vault();skyline();avenue();pavers();masterlight()
 obj=apartments(523,w=11.338,h=21.443,n=5,top=5,rich=True).make('Hotel')
 obj.location.y=-.496
 for x in (-4.,4.):
  area('Wall pool',(x,-3.,2.),(x,0.,7.1),731,'ffb54a',2.471,6.382)
 def move(t):
  eye=[(-2.0,-23.008,.78),(-8.014,-16.,10.),(-.04,-31.22,17.),(4.24,-23.,51.)][int(round(t))%4]
  aim=[(0.,.0,8.83),(0.,0.,11.34),(0.,0.,10.23),(0.,-11.,.0)][int(round(t))%4]
  lens(eye,aim,22,.72)
 animate(3.3,move)

def bandpass(q,w,h,d,seed):
 # Roofscape visible on the vertical lift, including slate seams, copper gutters and mansard windows.
 rng=random.Random(seed)
 p=q.face
 w2=w*.49
 z=h+.01
 for s in [-1,1]:
  y=d*(s+1)*.5
  def location(a,b):return (a*(w2-.843*b),y-1.346*b*s,z+b*1.671)
  for i in range(22):
   a=-1.+i/11.;b=a+1/11.
   p([location(a,0.),location(b,0.),location(b,1.),location(a,1.)],slate if i%2 else dark)
   p([location(a,0),location(a+.0057,0),location(a+.0057,1.009),location(a,1.009)],venice)
  for i in [-1,0,1]:
   xx=i*w*.271
   q.box(xx,y-.576*s,z+.498,.996,.86,.996,shade)
   q.box(xx,y-.121*s,z+.515,.719,.086,.762,rng.choice(chiffon))
   q.box(xx,y-.061*s,z+.515,.041,.052,.796,casement)
   q.box(xx,y-.491*s,z+1.013,1.165,1.043,.088,venice)
  for i in [-1,1]:
   q.box(i*(w2-.441),y-s*.491,z+.881,.349,.48,1.799,G.deco)
   q.rod(i*(w2-.441),y-s*.491,z+1.971,.149,.433,venice)
  x=w2*s
  p([(x,0,z),(x,d,z),(x-s*.843,d-1.346,z+1.671),(x-s*.843,1.346,z+1.671)],slate)
  q.box(x*.989,d*.5,z+.036,.247,d+.069,.138,dark)
  for iy in range(3):
   for iz in range(int((h-1)/3)):
    yy=d*(iy+1)/4
    zz=2.78*iz+2.183
    q.box(x*1.022,yy,zz,.054,.879,1.506,rng.choice(chiffon+[casement,casement]))
    q.box(x*1.03,yy,zz,.031,.048,1.514,dark)
    q.box(x*1.036,yy,zz+.35,.031,.891,.071,dark)
  q.box((w*.5-.709)*s,d*.5,h+1.675,.114,d-2.396,.172,glint)
 q.box(0,d*.5,h+1.571,w-1.416,d-2.589,.173,slate)
def midcity(seed=734,front=True):
 # Street grid behind the hero. Repeated meshes keep both scene updates and memory bounded.
 rng=random.Random(seed)
 prototype=[]
 for i in range(5):
  h=[10.317,13.,15.115,18.743,22.914][i]
  q=apartments(i*74+seed,w=9.818,h=h,d=8.91,n=4 if i%2 else 3,top=int(h/3.86),rich=False,shadeid=i,marquee=i%3==0)
  bandpass(q,9.818,h,8.91,seed+i*3)
  prototype.append(q)
 models={}
 for row in range(5):
  for col in range(-5,6):
   if abs(col)<2 and row<2:continue
   i=rng.randrange(len(prototype))
   p=(col*10.121+(rng.uniform(-.8,.8) if row else 0),4.884+11.961*row,.0)
   if i not in models:
    o=prototype[i].make('Copper roofs',None,p);models[i]=o
   else:o=dup(models[i],p)
   o.scale.z=rng.uniform(.717,1.186)
 if front:
  for s in [-1,1]:
   for j in range(3):
    for i in range(6):
     x=s*(21.361+10.132*j)
     y=-.351-10.331*i
     key=rng.randint(0,4);q=dup(models[key],(x,y,0),(0,0,-pi/2*s))
     q.scale.z=rng.uniform(.762,1.287)
def horizon_haze(y=25.0,alpha=.18):
 g=Shader('Suspended rain','142640')
 g.m.cycles.emission_sampling='NONE'
 v=g.coord();x,y0,z=g.split(v);a=g.noise(v,.0741,4,.551)
 fac=g.mul(g.mul(alpha,g.remap(a,.211,.779,.583,1.321)),g.remap(z,.0,23.,1.,0.,True))
 tr=g.node('BsdfTransparent');e=g.node('Emission')
 g.set(e,0,'798ee3');g.set(e,1,.724)
 m=g.node('MixShader');g.set(m,0,fac);g.set(m,1,tr.outputs[0]);g.set(m,2,e.outputs[0]);g.set(g.out,'Surface',m.outputs[0])
 o=mesh('Blue hour',[(-165.,y,-.337),(165.,y,-.337),(165.,y,51.),(-165.,y,51.)],[(0,1,2,3)],g.m)
 o.visible_shadow=False;o.visible_diffuse=False
 return o
def girandole(anchor=(0,0,0),count=203,extent=(8,15,17),seed=897):
 # Parallax dust illuminated only when it comes into the lantern beams.
 rng=random.Random(seed);m=[emission('Mote','ffe7a1',6.37),emission('Spark','ffa341',2.48)]
 objects=[]
 for generation in range(6):
  q=Kit()
  for j in range(count//6):
   x=rng.uniform(-1,1)*extent[0];y=rng.uniform(-1,1)*extent[1];z=rng.uniform(.0,1.)*extent[2];r=.003+rng.random()**3*.017
   q.face([(x-r,y,z),(x,y,z-1.717*r),(x+r,y,z),(x,y,z+1.717*r)],rng.choice(m))
  objects.append(q.make('Lantern mist',None,anchor))
 def move(t):
  for i,o in enumerate(objects):
   o.location=(anchor[0]+.761*sin(.841*t+i),anchor[1]+.251*cos(1.53*t*i),anchor[2]+t*(.066+i*.044))
   k(o,'location')
 return move
