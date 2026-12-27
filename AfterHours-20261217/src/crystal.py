"""11 • A prism that deals itself into two hands and four hidden cards.
This is all glass geometry. Cut edges, inlaid filigree, wet emerald and an anamorphic pool of light.
"""
from atelier import *
import pressed as R
from club import cabinet_scene,chandelier
from jewels import diamond,twinkle
W=.692;H=W*642/444;T=.071;STEP=.078
CX=1.22;CY=-2.307
order=[(-1,2),(1,2),(-1,1),(1,1),(-1,0),(1,0),(-1,-1),(1,-1),(-1,-2),(-.316, .497),(.316,.497),(-.316,-.497),(.316,-.497),(1,-2)]
ranks=['A','Q','K','Q','Q','K','A','A','K','?','?','?','?','K']
def init():
 global crystal,blue,amber,rime,line,amethyst,prism,blank
 R.inks()
 scene.cycles.transmission_bounces=9;scene.cycles.max_bounces=9
 scene.cycles.sample_clamp_indirect=4.3
 g=Shader('Lead crystal','e3fcff',0,.028,.155,'70e8ff',.032,1.,1.486)
 g.p('Coat Roughness',.044);g.m.cycles.emission_sampling='NONE'
 crystal=g.m
 g=Shader('Blue spinel','8edee4',0,.043,.061,'15d0ee',.081,.951,1.352)
 g.m.cycles.emission_sampling='NONE';blue=g.m
 g=Shader('Undealt · blue opal','047983',.233,.133,.45,'057294',.323,.274,1.362)
 blank=g.m
 amber=surface('Ion-plated','ffc45f',.79,.167,.217,'ffa239',.76)
 rime=surface('Cut edge','f6ffff',.28,.129,.27,'6defff',1.067)
 line=surface('Gilding','f8b439',.837,.167,.236,'ffb72c',.459)
 amethyst=surface('Radiant brass','ffcd77',.689,.164,.381,'ffbc4d',1.376)
 prism=emission('Star points','f5ffff',12.14)
def wetstone():
 g=Shader('Flame-swept malachite','002222',.223,.231,.236)
 co=g.coord();v=g.vec('MULTIPLY',co,(1.751,.519,1.178))
 veins=g.noise(v,2.294,6,1.236)
 fleck=g.noise(co,103,2,.086)
 body=g.mix(g.remap(veins,.15,.711),'001214','017361')
 body=g.mix(g.mul(g.remap(g.calc('ABSOLUTE',g.sub(veins,.631)),.001,.016,1.,.0),.227),body,'b3c681')
 damp=g.noise(v,4.769,6,.723)
 layer=g.remap(damp,.429,.457,1.,0.,True)
 g.p('Base Color',g.mix(g.mul(layer,.36),body,'02171a'))
 g.p('Roughness',g.add(g.mul(fleck,.14),g.remap(damp,.417,.48,.046,.378)))
 g.p('Coat Roughness',g.remap(damp,.421,.474,.027,.284))
 g.bump(g.add(layer,g.mul(fleck,.248)),.18,.00136)
 return g.m
def table(back=True):
 stage_world(.119)
 # The long axis and the fine inlay lead the eye from the foreground to the bar.
 block('Malachite',(0,0,-.106),(6.041,11.431,.212),wetstone(),.033)
 for s in [-1,1]:
  for i,(x,r,m) in enumerate([(1.729,.003,line),(1.788,.007,gold),(1.878,.004,gold),(1.912,.009,line),(1.999,.006,bronze),(2.04,.013,warm),(2.547,.006,bronze),(2.58,.018,pale)]):
   block('Fillet',(s*x,0,.00023),(r,11.395,.0032),m,.0011)
  for j in range(-11,12):
   y=j*.477
   node=empty('Fan',(2.299*s,y,.003),rot=(0,0,s*-pi*.5))
   R.emblem((0,0,0),.143,line,node)
   tube('Marquetry',[(0,.209,0),(.231,0,0),(.0,-.209,0),(-.231,0,0)],.0039,bronze,node,True,res=1)
  cyl('Guard',(s*2.979,0,.021),.079,11.46,mahog,.012,(pi/2,0,0))
  if back:
   for j in range(4):
    lamp((s*2.83,.33+j*1.29,.944),1.391)
    point('Wax',(s*2.797,.287+j*1.29,.662),19.,'ff983d',.265)
 rng=random.Random(26)
 for i in range(132 if back else 87):
  x=rng.uniform(-2.424,2.424);y=rng.uniform(-4.38,4.376)
  if abs(x)<.418 and abs(y)<.717:continue
  if .727<x<1.866 and -3.691<y<-1.7:continue
  rr=.007+.038*rng.random()**2.5;h=rr*rng.uniform(.227,.851)
  o=oval('Condensation',(x,y,.0008),(rr,rr*rng.uniform(.931,2.),h),blue,res=14)
  o.rotation_euler.z=rng.random()*pi
 if back:
  cabinet_scene(y=6.751,z=-.38,seed=78,sign=True)
  chandelier((-.961,4.462,3.238),.82)
  for s in [-1,1]:
   curtains((s*3.988,1.078,-.851),2.139,7.81,deep,folds=10,d=.12)
   bokeh(3.989,4.449,51,.054,4.35,seed=157+int(11*s))
 area('Soft top',(-.354,.21,5.691),(0,0,.67),104,'93f1ff',1.841,1.163).visible_glossy=False
 area('Rake',(-2.474,-.788,1.295),(0,-.3,.413),85,'74eeff',.153,3.889)
 area('Halo',(2.621,.74,2.578),(0,-.03,.824),131,'ffbc57',.369,4.127)
 area('Pin',(1.253,-3.947,2.151),(.79,-.736,.271),66,'ffdf99',.146,1.682)
 area('Ambient',(.176,-4.556,3.101),(.026,-.738,.267),68,'789dfa',2.181,1.062)
 if back:
  for i in range(6):
   x=(i-2.5)*.707
   area('Shard',(x,2.943,2.737),(.0,.0,.967),14,'ffc458' if i%2 else '8cffff',.267,.727).visible_glossy=False
def shard(letter='K',cut=0):
 root=empty('Cut crystal • '+letter)
 rounded('Optical blank',(0,0,0),W,H,.054,T,crystal,.015,root,N=9)
 rectwire('Core',(0,0,.011),W-.001,H-.001,.054,.0034,rime,root)
 rectwire('Rolled edge',(0,0,.0246),W-.001,H-.001,.054,.0068,line,root)
 rectwire('Rolled edge',(0,0,-.028),W-.014,H-.014,.051,.0035,line,root)
 for w,b,m in [(.043,.0037,rime),(.067,.0021,gold),(.088,.0014,amethyst)]:
  rectwire('Hairline',(0,0,.0359),W-w,H-w,.042,b,m,root)
 if letter!='?':
  for f in [-1,1]:
   R.printline(letter,-.229*f,.379*f,.079,line,root,.0368,angle=0 if f>0 else pi,depth=.00091,b=.00039)
   R.emblem((f*.236,f*.389,.0378),.05,amber,root)
   fan=artfan((0,.252*f,.0378),.126,root,pale,line,steps=8)
   fan.rotation_euler=(-pi/2,0,0 if f>0 else pi)
   fan.scale=(1.148,1.,1.)
  R.rosette(root,amber,(0.,0.,.0367),.219)
  R.printline(letter,0,0,.252,amethyst,root,.0417,depth=.0039,b=.00153)
 else:
  rounded('Opaque verso',(0,0,.032),W-.096,H-.096,.033,.011,blank,.004,root)
  R.rosette(root,gold,(0,0,.039),.23)
  for f in [-1,1]:
   fan=artfan((0,.0,.041),.177,root,pale,amber,steps=8)
   fan.rotation_euler=(-pi/2,0,0 if f>0 else pi)
   for j in range(3):
    p=.167-j*.054
    tube('Fold',[(f*-p,f*.387,.039),(0,f*(.258+.028*j),.039),(f*p,f*.387,.039)],.0037,line,root,res=1)
  R.emblem((0,0,.049),.064,rime,root)
 return root
def deck():
 temp={};cards=[]
 for i,L in enumerate(ranks):
  if L in temp:o=R.clone(temp[L])
  else:o=shard(L);temp[L]=o
  cards.append(o)
 return cards
def shuffle(i,t):
 h=sm(.793+.018*i,2.358,t)
 z=.042+i*STEP+h*(.142+i*.118)
 return z,(.0192+.0558*h)*(i-6.5)*h
def position(i):
 x,y=order[i];z=.042
 return Vector((CX*x,y*1.1535,z))
def crystal_prism():
 init();cards=deck()
 # Fourteen fine engraved lines bite into the solid block before separation.
 mono=empty('A single crystal')
 o=rounded('Monolith',(0,0,STEP*7),W,H,.057,STEP*14,crystal,.031,mono,N=16)
 for i in range(2):
  for f in [-1,1]:
   z=STEP*7+f*(STEP*7-.043-.018*i)
   rectwire('Fine gold lip',(0,0,z),W,H,.054,.005 if i==0 else .002,line,mono)
 for f in [-1,1]:
  for s in [-1,1]:
   tube('Chamfer',[(.335*f,.472*s,.042),(.335*f,.472*s,1.043)],.0042,rime,mono)
 face=empty('Light engraving',(0,-H/2-.001,.529),mono,(pi/2,0,0))
 R.rosette(face,line,(0.,0.,.001),r=.242)
 artfan((0,-.045,.005),.151,face,pale,amber,steps=8).rotation_euler.x=-pi/2
 R.printline('KING’S TABLE',0,-.098,.393,amethyst,face,.003,depth=.00072,b=.00039)
 fills=[];emission_range=emission("Diamond split","bafffa",6.75)
 for i in range(13):
  o=rectwire('Split',(0,0,.078*(i+1)),W,H,.054,.0042,emission_range)
  fills.append(o)
 table()
 p=point('Internal flare',(0,0,.37),1,'67feff',.326)
 def move(t):
  u=sm(-.554,2.533,t);switch=sm(.849,.855,t);d=sm(.66,1.175,t)
  mono.location.z=-13*switch;k(mono,'location')
  p.data.energy=1.37+exp(-((t-.86)/.098)**2)*37.72-1.22*d;k(p.data,'energy')
  p.location.z=.176+.871*sm(.089,.867,t);k(p,'location')
  for i,o in enumerate(fills):
   o.location.z=.078*(i+1) if .109+.054*i<t<.851 else -7
   k(o,'location')
  for i,c in enumerate(cards):
   z,a=shuffle(i,t)
   c.location=(0,0,z-12*(1-switch));c.rotation_euler.z=a;k(c,'location','rotation_euler')
  eye=(.931+.68*sin(pi*u)-.138*u,-2.118-1.598*u,1.148+.849*u)
  aim=(0.,0.,.579+.87*u)
  lens(eye,aim,39.33-3.11*u,.213+.127*u,(.0,-.434+.373*u,aim[2]),roll=-5.264+7.519*u)
 animate(72/30,move)

def beat(i):
 return [.0,.299,.581,.798,1.109,1.337,1.667,1.881,2.231,2.598,2.874,3.105,3.312,4.197][i]
def fall(i):
 return .721+.022*i
def settled(i):
 return (.015 if i%2==0 else -.012) if i!=13 else -.011
def crystal_chorus():
 init();cards=deck();table()
 pulses=[]
 for i in range(14):
  x,y,z=position(i)
  p=point('Bell • '+str(i+1),(x,y,.197),.0,'ffbd4c' if i%2 else '61eaff',.181);p.visible_glossy=False
  pulses.append(p)
 def move(t):
  for i,c in enumerate(cards):
   start=beat(i);dt=t-start;life=fall(i);q=clamp(dt/life)
   u=sm(0.,.932,q);z0,a=shuffle(i,3.)
   dst=position(i)
   # The next tile leaves high enough to clear the previously set row.
   p=4*q*(1-q);j=1. if dst.x>0 else -1.
   dx=.187*j*sin(pi*q) if i<9 else .041*j*sin(pi*q)
   y=dst.y*sm(.039,.996,q)
   x=dst.x*u+dx
   z=.042+(z0-.042)*(1.-q*q)+.062*p
   wave=dt-life
   if wave>=0:
    z+=.031*abs(sin(32.17*wave))*exp(-wave*9.874)
    x+=.037*j*sin(17*wave)*exp(-wave*12.)
   c.location=(x,y,z)
   c.rotation_euler=(.14*p*(y-.33),-.224*p*j,a*(1-u)+settled(i)*u+j*.133*p+.127*sin(t*1.71)*(1.-u))
   k(c,'location','rotation_euler')
   pulses[i].data.energy=3.272*exp(-((wave+.017)/.147)**2);k(pulses[i].data,'energy')
  v=sm(0.,3.731,t);a=sm(-.23,2.862,t);b=sm(3.417,5.844,t)
  eye=(.793-.902*sin(v*pi)-.793*v,-3.716-1.172*sin(pi*v)+2.523*v,1.997+5.587*a-.413*b)
  target=(.0,-.144*v+.082*b,1.449-1.166*v-.241*b)
  focal=(0,0,.97+.238*sin(pi*v)-.876*v)
  lens(eye,target,36.22-.324*v+.168*b,.341+.243*v,focal,roll=2.255-8.277*sin(pi*v)-2.958*v)
 animate(176/30,move)
def glint(word='Q',w=.407):
 # Longitudinal colour fringes, foil ripple and a soft point source on the cloth.
 pivot=empty('A contradiction in light',(CX,CY-.774,.0063),rot=(0,0,-.164))
 sig=[]
 for j,(col,amp,d,st) in enumerate([('f73e08',2.46,.012,.006),('ffbe29',2.15,-.013,.004),('ffc42b',4.461,.007,.007),('ffcf47',6.162,0.,.0014)]):
  g=Shader('Dispersed gold','000000')
  g.m.cycles.emission_sampling='NONE'
  e=g.node('Emission')
  coord=g.coord('Object',pivot)
  sh=g.vec('MULTIPLY',coord,(1.1,3.494,1.))
  b=g.noise(sh,13.,5,.416);r=g.remap(b,.411,.671,.13,1.)
  val=g.val(0,'Energy')
  g.set(e,'Color',col);g.set(e,'Strength',g.mul(val,r))
  g.set(g.out,'Surface',e.outputs[0])
  obj=R.printline(word,d*.9,-d,.418,g.m,pivot,.00067+j*.00091,angle=-.117,depth=.00011,b=st*.09)
  obj.visible_shadow=False
  obj.scale.y*=.79;sig.append((val,amp,obj,d))
 lensing=point('Refracted sunlight',(CX-.037,CY-.788,.068),0,'ffb536',.175)
 lensing.visible_glossy=False
 rays=[]
 rng=random.Random(312)
 for j in range(59):
  t=tau*j/59
  x=.168*cos(t);y=.142*sin(t)
  s=.234+rng.uniform(-.024,.107)
  pts=[(x*1.25,y*1.39,.0003,.16),(s*.856*cos(t),s*.777*sin(t),.0003,1.),(s*cos(t),s*.901*sin(t),.0003,.04)]
  m=amber if j%6==0 else line
  o=tube('Diffraction',pts,rng.uniform(.00034,.00119),m,pivot,res=1);o.visible_shadow=False
  rays.append((o,j*.213))
 def move(t):
  u=sm(.36,1.702,t);b=sm(.779,1.182,t);h=sm(.848,1.329,t)
  pivot.location.y=CY-.413-.292*u+.014*sin(t*1.643)
  pivot.rotation_euler.z=-.275+.412*u+.031*sin(2.778*t)
  pivot.scale=(.0001+.9999*h,.0001+.912*h+.076*sm(1.298,2.04,t),.152+.848*h)
  k(pivot,'rotation_euler','location','scale')
  for v,amp,obj,d in sig:
   v.default_value=amp*b*(1.+.161*sin(t*7.312)+.051*cos(t*4.383)+.471*exp(-((t-1.136)/.129)**2))
   k(v,'default_value')
   obj.location.x=d*(.773+.233*sin(t*3.84)+1.5*(1-u));k(obj,'location')
  for j,(o,q) in enumerate(rays):
   o.scale=(.82+.143*sin(q+5*t),.68+.252*sin(q+3.041*t),1)
   k(o,'scale')
  lensing.data.energy=(2.071+.223*sin(6.287*t))*b;k(lensing.data,'energy')
 return move
def crystal_lie():
 init();table(False)
 cut=shard('K')
 for i in (6,7,8,11,12):
  c=shard(ranks[i]);c.location=position(i);c.rotation_euler.z=settled(i)
 rays=glint()
 rim=area('The tell',(.706,.473,.728),(1.328,-2.971,.071),9.6,'ffed9a',.176,.521)
 rim.visible_glossy=False
 point('Salt glow',(.73,-3.598,.321),1.16,'1ac3ee',.127)
 def move(t):
  rays(t)
  a=sm(.041,1.519,t);u=sm(-.631,1.512,t);b=sm(.837,4.017,t)
  cut.location=(CX,CY,.042+.333*a+.006*sin(4.33*t)*a)
  cut.rotation_euler=(-.252*a,.133*a-.161*b,-.011-.143*a+.102*b)
  k(cut,'location','rotation_euler')
  rim.data.energy=7.61+26.421*a;k(rim.data,'energy')
  eye=(CX+.438-.509*u+.099*b,CY-1.799+.229*u+.196*b,1.887+1.01*u-.082*b)
  spot=(CX,CY-.443-.043*b,.201-.036*b)
  lens(eye,spot,46.284-4.451*u+2.06*b,.21+.196*u+.134*b,(CX,CY-.75*sm(.398,1.34,t)+.541*b,.073+.07*u),roll=4.894-10.569*u+5.916*b)
 animate(112/30,move)
