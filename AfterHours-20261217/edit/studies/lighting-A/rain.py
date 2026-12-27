"""The door that bluffs | Cities, reflections and crossing the waterline."""
from atelier import *
from grand import facade,swing
def rain_proof():
 gates=facade(mirror=True)
 tile=surface("Slate","17181e",.842,.017,.0)
 block("Road",(0,-8,-.14),(36,16,.28),tile,.005)
 def move(t):
  swing(gates,t)
  lens((0,-11.243,2.365),(0,0,.067),35.83,1.85,(0,0,.183))
 animate(5,move)

def mirror_tile(centre=True):
 # A pooled film of water on rain-slicked paving. Animated Voronoi groups give each
 # impact a different phase. Three concentric surface waves ride the main ripple.
 g=Shader('After the rain','304050',.68,.028,.019)
 v=g.coord()
 x,y,z=g.split(v)
 gout=g.val(0,'Time · s')
 ve=g.vec('ADD',v,g.combine(g.mul(gout,.021),g.mul(gout,.041),0))
 flow=g.noise(ve,2.26,4,.31)
 frag=g.noise(v,6.92,3,1.15)
 edge=g.add(g.mul(g.noise(v,1.364,5,.81),.79),g.mul(frag,.21))
 if centre:
  near=g.remap(y,4.264,5.618,0,1,True)
  X=g.remap(g.calc('ABSOLUTE',x),.63,2.78,1,0,True)
  pool=g.remap(g.add(g.mul(near,g.mul(X,.52)),edge),.404,.694,.153,1,True)
 else:pool=g.remap(edge,.317,.682,.05,.87,True)
 stone=g.mix(g.remap(flow,.21,.718),'0a0e16','24243b')
 tile=g.mix(g.remap(frag,.18,.81),'627089','c2ccdc')
 # Fine seams in the flags at the edge of the pool
 Y=g.mul(y,1.28);X=g.add(g.mul(x,.948),g.mul(g.calc('FLOOR',Y),.524))
 gx=g.calc('ABSOLUTE',g.sub(g.calc('FRACT',X),.5));gy=g.calc('ABSOLUTE',g.sub(g.calc('FRACT',Y),.5))
 seams=g.remap(g.calc('MAXIMUM',gx,gy),.487,.5,0,1,True)
 wet=g.mul(seams,g.remap(pool,.32,1,.85,.036))
 g.p('Base Color',g.mix(wet,g.mix(pool,stone,tile),'050512'))
 g.p('Metallic',g.remap(pool,0,1,.319,.967))
 rough=g.add(g.remap(pool,0,1,.143,.013),g.mul(.063,wet))
 g.p('Roughness',rough)
 # Secondary cover in fine drops not seen on glass
 r=0.
 for j in range(2):
  n=g.node('TexVoronoi');n.voronoi_dimensions='2D';n.feature='F1'
  vec=g.vec('ADD',v,(5.24*j,1.443*j,0.));g.set(n,'Vector',vec);g.set(n,'Scale',[1.189,1.964][j]);g.set(n,'Randomness',.879)
  a,b,c=g.split(n.outputs['Color'])
  phase=g.calc('FRACT',g.add(a,g.mul(gout,[.947,.826][j])))
  dist=n.outputs['Distance']
  radius=g.mul(phase,.459)
  offset=g.sub(dist,radius)
  wave=g.calc('SINE',g.mul(offset,121.))
  atten=g.mul(g.remap(offset,-.169,-.014,0.,1.,True),g.remap(offset,.013,.045,1,0,True))
  mag=g.mul(g.remap(phase,.12,.848,1.,0.,True),g.remap(dist,.024,.392,1.,0.,True))
  r=g.add(r,g.mul(g.mul(g.mul(atten,mag),wave),g.mul(g.remap(b,0.,1.,.24,.98),1/(1+j))))
 micro=g.noise(v,194.,2)
 normal=g.bump(seams,g.remap(pool,.2,.94,.369,.002),.008)
 normal=g.bump(micro,g.remap(pool,.4,.957,.621,0.),.0014,normal)
 normal=g.bump(flow,.21,.00281,normal)
 normal=g.bump(r,.367,.0023,normal)
 return g.m,gout
def downpour(x0=0,y0=-6,w=14,d=10,groups=9,n=77,speed=12,seed=55):
 rng=random.Random(seed)
 o=empty('Summer rain',(x0,y0,0))
 def spraymat(n,c,p):
  g=Shader(n)
  dist=g.node('CameraData').outputs['View Distance'];f=g.remap(dist,.739,2.125,0.,1.,True)
  a=g.node('BsdfTransparent');b=g.node('Emission');g.set(b,'Color',c);g.set(b,'Strength',p)
  sh=g.node('MixShader');g.set(sh,0,f);g.set(sh,1,a.outputs[0]);g.set(sh,2,b.outputs[0]);g.set(g.out,'Surface',sh.outputs[0])
  g.m.cycles.emission_sampling='NONE'
  return g.m
 mist=[spraymat('Drops '+str(i),c,s) for i,(c,s) in enumerate([('839acc',.425),('7387b7',.656),('fbdb9a',.781),('7199eb',.827),('ffcb74',1.61),('f7c996',2.41)])]
 pieces=[]
 for j in range(groups):
  vs=[];fs=[];idx=[]
  ry=rng.uniform(.8,1.15)
  rate=speed*ry;H=7.5;dx=.108+rng.random()*.039;dy=.015+rng.random()*.036
  # Depth-stratified streaks. Negative groups are the near foreground.
  for m in range(n):
   X=rng.uniform(-w*.5,w*.5);Y=rng.uniform(-d*.5,d*.5)
   if abs(X+x0)<3.11 and y0+Y> -1.74:continue
   z=rng.uniform(-.97,H-.97)
   length=rng.uniform(.039,.179);r0=rng.uniform(.00091,.00233)
   side=Vector((1,.26,0))*r0
   i=rng.choices(range(6),[5,4,5,5,1,1])[0]
   if rng.random()<.17:i=rng.choice([4,5]);r0*=.71;length*=1.235
   for sc in (0,1,2):
    a=Vector((X-dx*H*sc,Y-dy*H*sc,z+sc*H))
    b=a+Vector((dx,dy,-1.))*length
    k0=len(vs)
    vs.extend([a,a.lerp(b,.73)-side,b,a.lerp(b,.73)+side])
    fs.append((k0,k0+1,k0+2,k0+3));idx.append(i)
  streak=mesh('Drops '+str(j),vs,fs,parent=o)
  for m in mist:streak.data.materials.append(m)
  for p,i in zip(streak.data.polygons,idx):p.material_index=i
  streak.visible_shadow=False;streak.visible_glossy=False;streak.visible_diffuse=False
  if hasattr(streak.cycles,'use_motion_blur'):streak.cycles.use_motion_blur=False
  pieces.append((streak,rate,dx,dy,H,rng.random()))
 def move(t):
  # A repeating lattice spaced one storey apart. Motion vector interpolation
  # across an integer restart is disabled just for the rain via static trails.
  for streak,rate,dx,dy,H,phase in pieces:
   fall=H*((t*rate/H+phase)%1.)
   streak.location=(dx*fall,dy*fall,-fall);k(streak,'location')
 return move
def roadway(centre=True):
 mat,tm=mirror_tile(centre)
 block('Water over slate',(0,-12.51,-.082),(64.1,25.012,.164),mat,.006)
 return tm
def rain_lie():
 gates=facade(mirror=True)
 timer=roadway(True)
 drizzle=downpour(groups=12,n=186,w=7.7,d=10.07,y0=-5.264,speed=10.61)
 def move(t):
  swing(gates,t)
  timer.default_value=t;k(timer,'default_value')
  drizzle(t)
  u=sm(-1.2,3.746,t)
  sw=sm(2.92,5.817,t)
  q=sm(3.04,5.81,t)
  dist=11.698-1.64*u-2.8*sw;h=2.031+.329*u-.914*sw
  tar=(0,.005,.17-.205*u-1.716*sw-.282*sm(4.95,5.896,t))
  loc=(-.284*(1-u)-.67*sin(pi*sw),-dist,h)
  lens(loc,tar,33.93+1.102*u+.171*q+50.67*sm(3.33,6.018,t),1.23-.261*q,tar,roll=1.79*(1-u)-180*q)
 animate(5.9,move)

from jewels import card,foil
def rain_cross():
 gates=facade(mirror=False,rich=True)
 # One continuous camera move, matching the mirror's roll into the real room.
 # World-space door travel ends in the same position as the previous shot.
 for s,o in gates:o.rotation_euler.z=-s*1.367
 for o in scene.objects:
  if o.name.startswith(('Doormat','Braid')):o.visible_camera=False
 # On the table a solitary deck is waiting. Only genuine back art is ever shown.
 m,_=foil('Letterpress rose',raw=True)
 for i in range(14):
  o=card('Deck',m,.338,th=.006,side=pale)
  o.location=(-.063+.001*sin(i),5.947,1.144+i*.0065);o.rotation_euler.z=-.097+.01*sin(3*i)
 def move(t):
  u=sm(-.055,4.938,t)
  lift=sm(.073,2.28,t)
  z=-1.446+3.086*lift+.389*sm(2.102,4.666,t)
  x=.221*sin(pi*u*2)
  y=-7.258+10.12*u
  eye=(x,y,z)
  v=sm(.129,2.323,t)
  tar=(0,6.125*sm(.452,3.917,t),1.752+.282*(1.-sm(.119,1.31,t))+.271*v+.355*sin(pi*sm(.05,2.706,t))-.43*sm(2.78,4.5,t))
  f=85.212-54.757*sm(.147,2.34,t)+6.64*sm(2.4,5.32,t)
  focus=(0,.211+6.446*sm(1.352,4.33,t),1.882)
  focus=path(focus,(-.063,5.947,1.18),sm(3.202,4.337,t))
  lens(eye,tar,f,.896-.634*sm(2.441,5.15,t),focus,roll=3.09*sin(2*pi*u))
 animate(4.6,move)
def rain_ace():
 # Table scale follows the interior shot. Camera swings overhead as the deck deals itself.
 import grand
 grand.init_pal();world('0a1f3e',.21)
 grand.room(1,True)
 m,_=foil('Letterpress rose')
 ctr=Vector((-.063,5.947,1.144));deck=[]
 for i in range(14):
  o=card('Top deal',m,.338,th=.006,side=pale)
  deck.append(o)
 # The clockwise quarter orbit lingers on the last empty seat.
 area('Table catch',(0.,4.61,2.017),(0,5.941,1.13),4,'ffbd7e',.221,1.167)
 scene.view_settings.exposure=-.656
 def move(t):
  u=sm(-.751,4.344,t)
  rise=sm(.19,2.337,t)
  for i,o in enumerate(deck):
   j=13-i;start=.279+j*.162
   s=sm(start,start+.657,t) if j<3 else 0
   arc=sin(pi*s)
   c=Vector((.013,-.382+j*.34,0))
   end=Vector((.431-j*.411,5.428-.072*(j%2),1.144))
   base=ctr+Vector((.001*sin(i),0,i*.0065))
   o.location=base.lerp(end,s)+Vector((.057*arc,.064*arc,.247*arc))
   o.rotation_euler=(-.389*arc,(j-1)*arc*.411,mix(-.097+.01*sin(3*i),.218*(j-1)+.011,s)+.194*arc)
   k(o,'rotation_euler','location')
  d=2.563-.527*u
  yaw=-.226+.407*u;tilt=.497+.806*rise+.036*u
  tar=(0,5.706+.148*u,1.317-.04*u)
  loc=Vector(tar)+d*Vector((sin(yaw)*cos(tilt),-cos(yaw)*cos(tilt),sin(tilt)))
  lens(loc,tar,36.3-5.38*u,.224-.04*rise,(0,5.626-.198*rise,1.197),roll=-6.237+7.375*u)
 animate(3.86,move)

def skyline():
 # View down the wet boulevard along the -X axis. Set back the hotel facades.
 rng=random.Random(73)
 gray=surface('Night stone','07152b',.27,.51)
 blue=surface('Teal tower','071126',.404,.211)
 on=[emission('Office',col,p) for col,p in [('ffe3af',1.47),('adbff6',1.54),('66ebff',2.91),('f3ac4d',1.993),('6286b5',.694)]]
 pink=emission('Pink lights','f72175',6.75)
 azure=emission('Cobalt lights','2293ff',6.46)
 lilac=emission('Azure lights','191e58',.213)
 block('Midnight horizon',(-82.,-8.,18.),(.4,179.,66),lilac)
 win=[];fs=[];indices=[]
 def building(cx,cy,w,d,h,mat,special=False):
  block('Hotel',(cx,cy,h*.5),(w,d,h),mat,.059,segments=2)
  for a in [0,1]:
   band=d if a else w
   nx=max(2,int(band*1.28));nz=int(h//.984)
   for i in range(nx):
    for j in range(nz):
     if rng.random()>.41:continue
     dx=(i-(nx-1)/2)*band/nx
     x=cx+w*.5+.014 if a else cx+dx
     y=cy+dx if a else cy+d*.5+.014
     p=Vector((x,y,.58+(j+.054)*h/nz))
     W=.147*rng.uniform(.79,1.35);H=.23*rng.uniform(.66,1.13)
     T=Vector((0,W,0) if a else (W,0,0));B=Vector((0,0,H))
     n=len(win);win.extend([p-T-B,p+T-B,p+T+B,p-T+B]);fs.append((n,n+1,n+2,n+3));indices.append(rng.randrange(5))
  for z in [h-.077,h-.341]:block('Sill',(cx,cy,z),(w+.15,d+.15,.131),blue,.038)
  if special:
   for j in range(4):
    f=1-.19*j;z=h+j*.779
    block('Setback',(cx,cy,z+.372),(w*f,d*f,.811),gray,.041)
    for k0 in range(7-j):
     block('Light',(cx+w*f*.5+.042,cy+(k0-3.+j*.5)*.124*d,z+.44),(.051,.126,.66),warm,.011)
   cyl('Spire',(cx,cy,h+3.615),.054,2.33,pale)
   oval('Red eye',(cx,cy,h+4.841),.081,pink,res=10)
  elif rng.random()>.636:
   for z in [h-.256,h-.523]:block('Crown',(cx,cy,z),(w+.214,d+.214,.047),rng.choice([pink,azure,cold]))
 for j in range(8):
  building(-4.426*j,-18.687,4.389,6.718,rng.uniform(7,16),rng.choice([gray,blue]))
 for j in range(7):
  building(-24.7-4.312*j,4.823,4.271,9.445,rng.uniform(7,17),gray)
 for j in range(9):
  x=-45.368-rng.random()*8
  building(x,-29.321+j*5.172,8.11,5.113,rng.uniform(9.,17.2),blue)
 building(-37.8,-10.6,5.542,4.681,16.63,gray,True)
 q=mesh('Lighted windows',win,fs)
 for m in on:q.data.materials.append(m)
 for p,i in zip(q.data.polygons,indices):p.material_index=i
 block('Arcade',(-7.91,-14.158,2.481),(29.,3.468,4.981),gray,.127)
 for k1,(z,m) in enumerate([(4.889,pink),(4.722,pink),(4.26,azure),(3.928,pink),(3.76,pink),(.15,azure)]):
  block('Neon stripe',(-7.91,-12.391,z),(28.918,.12,.057),m,.018)
 for k1 in range(13):
  block('Post',(-21.14+k1*2.235,-12.27,1.96),(.33,.324,3.825),blue,.041)
  lamp((-21.14+k1*2.235,-12.119,2.3),1.043)
 for i in range(5):
  x0=4.472-6.16*i
  area('Blue ambience',(x0,-11.86,3.93),(x0,-7.774,0.),87,'3593ff',4.91,1.33)
  area('Neon',(x0,-12.252,2.298),(x0,-5.231,0.),129,'ff2291',1.413,2.131)
 for s in [-1,1]:
  for j in range(7):
   x0=-2.77-j*5.47;y0=-4.721 if s==1 else -11.361
   if s==1 and j==0:x0=-5.911
   ht=3.53
   lathe('Lamp post',(x0,y0,0),[(.243,0),(.236,.237),(.164,.353),(.123,.61),(.087,.714),(.054,2.886),(.117,2.939),(.197,3.075)],enamel,18)
   for h in [.24,.68,2.91]:ring('Brass',(x0,y0,h),.132,.036,gold,res=22)
   lathe('Light',(x0,y0,3.04),[(.171,0),(.274,.692),(.248,.733)],warm,6,faceted=True)
   for t in range(6):
    a=t*pi/3
    tube('Glazing',[(x0+.17*cos(a),y0+.17*sin(a),3.037),(x0+.286*cos(a),y0+.286*sin(a),3.777)],.021,enamel,res=1)
   lathe('Hood',(x0,y0,3.776),[(.321,0),(.322,.063),(.103,.24),(.036,.331),(.029,.462)],enamel,6,faceted=True)
   point('Street lamp',(x0,y0,3.384),51,'ffc067',.22)
  block('Curb',(-13.54,-4.998 if s==1 else -11.06,.067),(62.62,.207,.137),gray,.036)
  for j in range(12):
   block('Road marking',(-3.311*j,-7.193 if s==1 else -9.176,.006),(1.489,.062,.012),bronze)
   a=-21.476-rng.random()*21
   oval('Distant taillight',(a,(-8.634 if s==1 else -6.961)+rng.uniform(-.38,.38),rng.uniform(.431,.841)),rng.uniform(.032,.083),pink if s==1 else cold,res=10)
def marquee():
 # Blade sign patterned on the rose card's border and lobby crest.
 from grand import halo,sun,wrt
 root=empty('Projecting blade sign',(3.56,-1.866,4.912),rot=(0,0,pi*.5))
 block('Bracket',(0,0,1.624),(3.732,.083,.098),enamel,.02,par=root)
 tube('Brace',[(1.691,0,2.39),(-.674,0,1.629)],.039,gold,root)
 for s in [-1,1]:
  tube('Short chain',[(s*.716,0,1.619),(s*.716,0,.933)],.024,bronze,root)
  for i in range(4):
   ring('Catch',(s*.716,0,1.526-.124*i),.063,.012,pale,root,rot=(pi/2,0,0),res=18)
 sig=empty('Enamel sign',(0,0,.917),root)
 rounded('Signboard',(0,0,-.922),2.371,1.966,.27,.181,enamel,.044,sig,(pi/2,0,0))
 for a,b,m in [(0.,.041,gold),(.079,.015,sun),(.137,.005,wrt),(.185,.009,gold)]:
  rectwire('Gilt line',(0,-.108,-.922),2.327-a,1.902-a,.251-.33*a,b,m,sig,(pi/2,0,0))
 art=artfan((0,-.116,-.591),.453,sig,pale,sun)
 art.scale.x=1.486;art.scale.z=.849
 for j,(txt,z,w) in enumerate([('KING’S',-.874,1.608),('TABLE',-1.308,1.431)]):
  text3(txt,(0,-.138,z),.41,halo,'cinzel',sig,deep=.015,b=.003,spacing=1.061,width=w)
 for s in [-1,1]:
  tube('Spear',[(s*.071,-.127,-1.617),(s*.632,-.127,-1.617,.151)],.015,halo,sig)
 for i in range(4):
  t=i*pi/2;oval('Stone',(.047*cos(t),-.127,-1.617+.047*sin(t)),.039,sun,sig,res=12)
 return sig
def rain_street():
 gates=facade(True,False,True)
 skyline();sign=marquee();tm=roadway(False)
 spray=downpour(x0=1.553,y0=-4.4,w=16.269,d=8.441,n=193,groups=12,speed=11.469)
 for j in range(3):
  area('Limestone',(3.252-j*5.832,-2.496,4.912),(3.011-j*5.391,-.191,3.681),107,'ffab66',.77,3.26)
 area('Sign key',(5.31,-2.752,4.761),(3.51,-1.831,4.111),41,'ffbb6b',1.011,2.411)
 def move(t):
  tm.default_value=t;k(tm,'default_value');spray(t)
  u=sm(-.614,2.924,t);r=sm(.369,2.692,t)
  sign.rotation_euler.x=.033*sin(2.73*t+.74);k(sign,'rotation_euler')
  eye=(8.46-4.077*u,-3.134-3.82*r,2.728-1.181*u)
  tar=path((3.363,-2.152,3.684),(-1.275,-.38,2.58),r)
  foc=path((3.56,-1.83,3.937),(0,-.191,2.006),sm(.827,1.921,t))
  lens(eye,tar,27.792-4.231*r,.328+.158*r,foc,roll=4.761-7.012*u)
 animate(2.633333,move)
