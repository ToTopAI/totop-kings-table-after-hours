"""10 • Ice Bar. A closed camera trajectory. The threshold is shot at two scales.
All optical motion, hanging crystals, the little room and the fracture are geometry.
"""
from atelier import *
import numpy as np, salon as S, barware as T, house as J, district as D, club as U, grand as G
counts={'crack':103,'hall':164,'home':93}
LENGTH=12.
def lens_ice():
 g=Shader('Melting window','dffaff',.011,.032,.193,'74ccff',.026,.963,1.313)
 uv=g.coord('Generated');u,v,w=g.split(uv)
 noise=g.noise(uv,6.13,5,.337)
 hot=g.noise(uv,29.254,4,.813)
 frost=g.remap(g.add(noise,g.mul(.37,hot)),.74,.911,0,1,True)
 g.bump(g.add(noise,g.mul(.078,hot)),.094,.0038)
 g.p('Coat Roughness',.067)
 g.p('Roughness',g.add(.027,g.mul(.137,frost)))
 g.p('Emission Strength',g.add(.019,g.mul(.114,frost)))
 trans=g.node('BsdfTransparent');g.set(trans,'Color','eefaff')
 mix0=g.node('MixShader');g.set(mix0,0,g.remap(frost,.0,1.,.142,.433));g.set(mix0,1,trans.outputs[0]);g.set(mix0,2,g.bs.outputs[0]);g.set(g.out,'Surface',mix0.outputs[0])
 g.m.cycles.emission_sampling='NONE'
 return g.m
def shell_material():
 g=Shader('Cloudy milk ice','c9efff',.067,.111,.294,'548cca',.074,.882,1.313)
 uv=g.coord('Generated')
 a=g.noise(uv,3.767,5,.781)
 b=g.noise(uv,13.821,4,.154)
 c=g.noise(uv,71.,2,.245)
 f=g.remap(g.add(g.add(a,g.mul(b,.466)),g.mul(c,.131)),.628,1.062,.0,1.,True)
 g.p('Roughness',g.remap(f,.0,1.,.037,.217))
 g.p('Coat Roughness',.092)
 g.p('Transmission Weight',g.remap(f,.119,.984,.986,.51))
 g.p('Emission Color',g.mix(f,'18396c','95e6ff'))
 g.p('Emission Strength',g.remap(f,.0,1.,.048,.392))
 g.bump(g.add(g.add(a,g.mul(b,.183)),g.mul(c,.025)),.281,.009)
 g.m.cycles.emission_sampling='NONE'
 return g.m
def frozen(parent,hero=True):
 # The thick frosted walls surround a real, independently lit miniature.
 rim=shell_material();clear=lens_ice()
 speck=surface('Trapped air','aacfff',.327,.19,.326,'b5eeff',.271,.518,1.162)
 flaw=surface('Bright fracture','cee7ff',.315,.104,.124,'b1eeff',1.836,.412,1.231)
 if parent:
  for f in (-1,1):
   block('Column of ice',(f*.245,-.016,1.111),(.084,.517,.391),rim,.027,par=parent,segments=5)
  block('Crystal base',(.0,.001,.808),(.581,.558,.309),rim,.066,par=parent,segments=5)
  block('Ice ceiling',(.0,.001,1.292),(.578,.553,.071),rim,.029,par=parent,segments=6)
  block('Ice rear',(.0,.207,1.081),(.49,.094,.338),rim,.028,par=parent,segments=4)
 else:
  block('Frozen base',(0.,-.011,.814),(.58,.552,.309),rim,.055,par=parent)
  block('Crystal',(0.,-.005,1.078),(.575,.532,.434),rim,.039,par=parent)
 # Jagged seal. Both sides meet along the same fracture path until the crack propagates.
 rng=random.Random(376)
 zs=np.linspace(.709,1.306,39)
 split=np.array([rng.uniform(-.02,.02)+.017*cos(z*43.693)+.021*sin(z*21.143)+.017*sin(z*12.27) for z in zs])
 pieces=[];veins=[]
 for f in (-1,1):
  pane=empty('Sliding fracture',parent=parent)
  pieces.append((f,pane))
  v=[];fs=[];nx=12
  for j,z in enumerate(zs):
   for k0 in range(nx+1):
    a=k0/nx;q=max(.0,.033-min(z-zs[0],zs[-1]-z))
    x=mix(split[j]+f*.00017,f*(.289-.032+sqrt(.033**2-q*q)),a)
    y=-.301+.011*(a**7)+.0047*cos(37.*z+x*27.81)*cos(z*27.94)*(.267+a)+.011*q/.033
    v.append((x,y,z))
    if j*k0:
     n=j*(nx+1)+k0;fs.append((n-nx-2,n-nx-1,n,n-1)[::f])
  o=mesh('A cleaved lens',v,fs,clear,parent=pane,smooth=True)
  mod=o.modifiers.new('Frost depth','SOLIDIFY');mod.thickness=.019
  mod=o.modifiers.new('Broken edge','BEVEL');mod.width=.0011;mod.segments=2;mod.limit_method='ANGLE'
  if hero:
   for j in range(24,38):
    a,b=j,j+1
    pts=[(split[a]+f*.00019,-.305,zs[a]),(split[b]+f*.00019,-.306,zs[b])]
    if (f<0 and j%3) or (f>0 and j%3==0):continue
    veins.append((tube('First fracture',pts,.00092,flaw,pane,res=1),.611+(37-j)*.0313,.00092))
    if j in (27,29,31,34,35,37):
     length=rng.uniform(.052,.242)
     pts=[(split[j]+f*length*l/9.,-.305+rng.uniform(-.0001,.0001),zs[j]+.042*sin(l/7.6)+rng.uniform(-.009,.009),1.-l/9.1) for l in range(10)]
     veins.append((tube('Stress line',pts,.00091,flaw,pane,res=1),.649+(37-j)*.0317,.00091))
   for i in range(130):
    x=f*(.207+rng.uniform(-.009,.067));z=rng.uniform(.717,1.262);y=rng.uniform(-.286,.148)
    r=.000521+.00374*rng.random()**3.2
    oval('Pearl',(x,y,z),(r,r,1.39*r),speck,parent,res=8)
   for i in range(32):
    x=f*rng.uniform(.044,.284);z=rng.uniform(.973,1.273)
    if abs(x)<.17 and z<1.204:continue
    r=.000473+rng.random()**2.75*.002557
    oval('Melt',(x,-.303,z),(r,r*.618,1.378*r),speck,pane,res=8)
   for i in range(6):
    x=rng.uniform(.201,.283)*f;y=rng.uniform(-.221,.172);z=rng.uniform(.722,1.177)
    pts=[(x+rng.uniform(-.013,.013),y+.009*l,z+l*.017+rng.uniform(-.011,.011),.3+.7*sin(pi*l/7)) for l in range(8)]
    tube('Occlusion',pts,.000851,speck,parent,res=1)
 chips=[]
 if hero:
  for i in range(46):
   r=rng.uniform(.00173,.006719)
   x=.021*sin(i*1.71);z=rng.uniform(1.033,1.267)
   o=oval('Splinter',(x,-.316,z),(r,r,r*2.93),flaw if i%4==0 else speck,parent,res=6,faceted=True)
   chips.append((o,x,z,r,.924+rng.uniform(.0,.537),rng.uniform(.158,.49)*(-1 if i%2 else 1),rng.uniform(.08,.337)))
 def move(t):
  u=sm(.933,2.636,t)
  v=sm(1.269,2.961,t)
  for f,pane in pieces:
   pane.location=(f*(.178*u+.121*v),.061*v,.014*u*sin(4.223*t+f))
   pane.rotation_euler.z=-f*.171*u
   k(pane,'location','rotation_euler')
  for obj,at,w in veins:
   obj.data.bevel_depth=(.00001+sm(at,at+.057,t))*(1.-.861*sm(1.621,2.776,t))*w
   k(obj.data,'bevel_depth')
  for o,x,z,r,at,vx,vz in chips:
   h=max(0.,t-at);a=sm(0.,.027,h)*(1.-sm(.397,.911,h))
   o.location=(x+vx*h,-.311-.127*h,z+h*vz-.558*h*h)
   o.scale=(r*a,.81*r*a,2.198*r*a)
   o.rotation_euler=(vx*h*13.41,vz*h*7.034,8.1*h)
   k(o,'location','scale','rotation_euler')
 return move
def drink(offset,scale,d,hero):
 hub=empty('Crown ice • location',offset);hub.scale=(scale,)*3
 # Everything here is in glass coordinates, with small intentional differences in specular colour.
 pre=set(P.objects)
 root,step=T.reserve((0,0,0),d,1.,hit=19.,amount=.504,mark=False,cubes=False)
 for x in set(P.objects)-pre:
  if x.name.startswith('Free surface') and x.data.shape_keys:
   x.data.shape_keys.animation_data_clear();x.data.shape_keys.eval_time=0
 ice=frozen(root,hero)
 area('Turquoise shard',(.552,.414,1.336),(.04,.02,1.214),8.261,'54cdff',.183,.283).visible_glossy=False
 area('Blue runner',(-.448,.013,1.522),(.0,.0,1.),4.128,'6cd9ff',.086,.776)
 area('Slotted gold',(-.361,-.413,1.48),(.0,.0,1.127),.616,'ffb249',.227,.123)
 point('Crystal uplight',(.036,.141,.927),.16,'60beff',.111)
 S.put_under(pre,hub)
 def motion(t):
  # Gentle cyclic drift even in the tiny rising champagne beads.
  a=t+.007
  step(a)
  ice(a if hero else -.688)
 return motion
def reduced(offset,scale):
 pre=set(P.objects)
 doors=S.guide()
 q=D.Kit()
 q.box(.0,2.361,.01,15.153,16.377,.197,G.greenstone)
 q.box(.0,10.161,5.221,15.23,.422,10.4,D.royal)
 for s in [-1,1]:
  q.box(s*6.771,2.331,5.14,.47,16.295,10.478,D.royal)
  for i in range(4):q.rod(s*5.774,.23+2.141*i,3.37,.153,6.74,D.lantern)
 q.rod(0,2.,1.299,2.19,.33,D.cobalt,20)
 for j in range(3):q.rod(.0,2.08,7.672-j*.6,2.-.34*j,.569,D.lantern,20)
 q.make('Candlelit interior')
 hub=empty('The next glass',offset);hub.scale=(scale,)*3
 S.put_under(pre,hub)
 return doors

# A shape-preserving C1 camera spline. Focal length, target, bank and iris are independent channels.
def track():
 pts=[]
 def put(t,pos,tar,lens,stop,bank):
  pts.append([t,*tuple(pos),*tuple(tar),lens,stop,bank])
 def to_room(p):return (Vector(p)-S.ORIGIN)/S.M
 def table(p):return S.CUP+S.S*Vector(p)
 # World scale on each side of a cut is related by the exact similarity transform of the nested set.
 pre=[
   (8.319,(.463,-4.142,2.114),(.0,.0,.79),29.136,.317,-1.472),
   (8.871,(.349,-3.114,1.874),(.02,.01,.806),32.184,.371,-.777),
   (9.936,(.138,-2.513,1.695),(.0,-.021,.848),35.833,.427,.926),
   (10.913,(-.073,-2.142,1.491),(.0,-.031,.94),39.879,.531,1.321),
 ]
 post=[
   (.0,(-.231,-1.826,1.471),(.0,-.05,1.044),40.581,.677,.681),
   (.631,(-.224,-1.675,1.437),(.0,-.077,1.073),40.687,.724,.31),
   (1.307,(-.133,-1.382,1.347),(.0,-.127,1.109),39.511,.912,-.561),
   (1.864,(-.062,-1.081,1.234),(.0,-.174,1.111),36.211,1.404,-1.144),
   (2.394,(-.019,-.837,1.179),(.0,-.192,1.096),31.243,1.929,.463),
   (2.8,(-.012,-.553,1.124),(.0,-.203,1.073),24.233,4.962,1.783),
 ]
 for t,p,a,m,s,r in pre[-2:]:put(t-12.,to_room(p),to_room(a),m,s*S.M,r)
 for t,p,a,m,s,r in post:put(t,to_room(p),to_room(a),m,s*S.M,r)
 put(3.188,(-.426,-11.213,5.583),(-.048,-2.083,4.292),20.927,.178,1.432)
 put(3.687,(.146,-6.482,4.341),(.614,1.384,5.43),17.743,.226,-1.641)
 put(4.312,(1.429,-2.933,4.597),(-.052,2.037,6.137),16.628,.199,-9.831)
 put(4.965,(2.044,-.613,4.516),(-.013,2.186,5.594),16.814,.142,-11.51)
 put(5.477,(1.913,.223,3.786),(.173,2.043,2.493),18.449,.152,-4.631)
 put(6.139,(.391,1.041,3.058),(-.063,2.154,1.357),20.091,.147,3.141)
 put(6.691,(-.368,1.733,2.277),(.0,2.691,1.481),20.378,.165,5.779)
 put(7.222,(-.349,3.133,1.772),(.011,6.668,1.548),22.142,.347,2.781)
 put(7.849,(.129,4.893,2.084),(.0,7.652,1.782),25.312,.729,-.871)
 for t,p,a,m,s,r in pre+[(12.+t,p,a,m,s,r) for t,p,a,m,s,r in post[:2]]:
  put(t,table(p),table(a),m,s/S.S,r)
 rows=np.asarray(pts)
 xs=rows[:,0];v=rows[:,1:]
 h=np.diff(xs)
 slope=np.diff(v,axis=0)/h[:,None]
 dv=np.zeros_like(v)
 for j in range(1,len(xs)-1):
  a=slope[j-1];b=slope[j]
  w=2*h[j]+h[j-1];u=2*h[j-1]+h[j]
  ok=a*b>0
  dv[j,ok]=(w+u)*a[ok]*b[ok]/(w*b[ok]+u*a[ok])
 def curve(t,tag):
  i=max(0,min(len(xs)-2,int(np.searchsorted(xs,t)-1)))
  q=(t-xs[i])/h[i]
  p=(1+2*q)*(1-q)**2*v[i]+q*q*(3-2*q)*v[i+1]+q*(1-q)**2*h[i]*dv[i]+q*q*(q-1)*h[i]*dv[i+1]
  eye=Vector(p[:3]);aim=Vector(p[3:6]);mm,fstop,bank=p[6:]
  if tag=='crack':
   eye=S.ORIGIN+S.M*eye;aim=S.ORIGIN+S.M*aim;fstop/=S.M
  elif tag=='home':
   eye=(eye-S.CUP)/S.S;aim=(aim-S.CUP)/S.S;fstop*=S.S
  # On the approach to the ice we let the rim dissolve before the room resolves.
  focus=aim.copy()
  if t<2.85 or t>8.872:
   a=sm(9.136,10.337,t) if t>8.8 else 1.-sm(1.316,2.471,t)
   if tag!='hall':
    focus.y-=.134*a
    if t>8.872:focus.y-=.131*(1.-a)*sm(8.9,9.1,t)
  if 4.131<t<5.64:
   focus.z+=.442*sm(4.131,4.931,t)*(1.-sm(4.931,5.64,t))
  lens(eye,aim,mm,max(.052,fstop),point=focus,roll=bank)
 return curve
def stage(tag,handle=0):
 at=0 if tag=='crack' else (counts['crack']/30 if tag=='hall' else 8.9)
 d=(counts[tag] if not handle else handle)/30
 at-=handle/30
 stage_world(.098)
 cam.clip_start=.000561
 S.setup()
 if tag!='hall':
  S.counter(-S.CUP/S.S,1./S.S)
  show=S.shell(S.ORIGIN,S.M,lite=False)
  pour=drink((0,0,0),1.,d,True)
  sub=lambda t:None
 else:
  show=S.shell(lite=False)
  pour=drink(S.CUP,S.S,d,False)
  sub=reduced(S.CUP+S.ORIGIN*S.S,S.S*S.M)
 scene.cycles.transmission_bounces=9;scene.cycles.max_bounces=10
 scene.cycles.sample_clamp_indirect=4.17
 curve=track()
 def move(t):
  u=at+t
  phase=u if tag!='home' else u-12.
  show(phase);pour(u if tag=='crack' else u-12.);sub(u-12.)
  curve(u,tag)
 animate(d,move)
def ice_crack():stage('crack')
def ice_hall():stage('hall')
def ice_home():stage('home')
def ice_resolve():stage('home',12)
