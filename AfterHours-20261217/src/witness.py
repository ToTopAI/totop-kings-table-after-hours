"""No. 04 • The Second Guest. Two security feeds and a chair at the table.
One drag through the rain and a single downbeat on the change to eye level.
"""
from atelier import *
import grand as G
import rain as R
import club, belle
import pressed as B
import math
def upholstered(wet=True):
 g=Shader('Leather • oxblood in rain' if wet else 'Leather • peacock green','180615',.032,.333,.341)
 a,b=('210211','9b0513') if wet else ('021c20','027171')
 v=g.coord()
 marks=g.noise(v,5.442,4,.431)
 tooth=g.noise(v,237.29,3,.361)
 n=g.node('TexVoronoi')
 g.set(n,'Vector',v)
 g.set(n,'Scale',49.114)
 bead=g.remap(n.outputs['Distance'],.045,.166,1,0,True)
 g.p('Base Color',g.mix(g.remap(marks,.18,.773,.217,1.,True),a,b))
 normal=g.bump(tooth,.462,.00174)
 if wet:
  g.bump(bead,.741,.0026,normal)
  g.p('Coat Weight',g.add(.392,g.mul(.488,marks)))
  g.p('Roughness',g.remap(bead,.0,.711,.331,.054,True))
  g.p('Coat Roughness',g.remap(marks,.241,.63,.147,.019,True))
 return g.m
def water():
 g=Shader('Water accumulating in the seams','c0e1fa',.181,.029,.112,trans=.856,ior=1.333)
 return g.m
def seat(wet=True):
 c=G.chair((0,0,0),colour=upholstered(wet))
 shell=G.cherry
 lathe('Cast shoe',(0,0,0),[(.439,.002),(.482,.017),(.491,.061),(.479,.068),(.464,.126),(.401,.154)],shell,64,par=c)
 for z,r,s,m in [(.022,.474,.016,G.patina),(.069,.477,.009,gold),(.372,.565,.011,pale),(.395,.564,.008,bronze)]:
  ring('Ferrule',(0,0,z),r,s,m,c,res=58)
 for i in range(15):
  t=(i/14.-.5)*3.57
  h=1.139+.363*cos(t)
  bend=empty('Arc',(.548*sin(t),.51*cos(t),0),c,(0,0,-t))
  for f in [-1,1]:
   oval('Stud',(0,f*.114,h-.109),(.013,.011,.013),pale,bend,12)
   if abs(i-7) in [2,5]:
    tube('Hand-bound piping',[(0.,f*.115,h-.154),(.0,f*.115,.746)],.0036,G.patina,bend,res=1)
   if not wet:continue
   gen=random.Random(816+i*12+f)
   for j in range(9):
    x=gen.uniform(-.059,.059)
    z=mix(.72,h-.071,gen.random())
    r=.0036+.0079*gen.random()**2
    y=f*(.115-.015*abs(x/.066)**3)
    oval('Rain',(x,y,z),(r,r*.764,r*gen.uniform(1.018,2.412)),rainmat,bend,10)
    if j%5==0 and z<h-.235:
     tube('Run',( (x,y,z,.71),(x+.002,y,z+.041,.49),(x-.001,y,z+.151,.103)),.0047,rainmat,bend,res=1)
 if not wet:return c
 gen=random.Random(176)
 for j in range(152):
  a=gen.uniform(-pi,pi);d=gen.uniform(.033,.481)
  r=gen.uniform(.0038,.0117)
  oval('Lens',(d*cos(a),d*sin(a)-.019,.747),(1.317*r,r,r*.73),rainmat,c,res=10)
 for j in range(61):
  a=gen.uniform(-1.789,1.786)
  r=gen.uniform(.0036,.0107)
  oval('Beads on binding',(.549*sin(a),.511*cos(a),1.21+.363*cos(a)),(r,r,r),rainmat,c,res=10)
 return c
def glimmer():
 g=Shader('Dragged rain','304960',.19,.056,.18,trans=.736,ior=1.333)
 phase=g.noise(g.coord(),7.3,4,.169)
 g.p('Base Color',g.mix(phase,'192134','6b8daa'))
 g.p('Roughness',g.remap(phase,.171,.649,.015,.117))
 g.bump(g.noise(g.coord(),19.19,2),.168,.0018)
 tr=g.node('BsdfTransparent')
 mx=g.node('MixShader')
 g.set(mx,0,.49);g.set(mx,1,tr.outputs[0]);g.set(mx,2,g.bs.outputs[0]);g.set(g.out,'Surface',mx.outputs[0])
 return g.m
def streak(y0,y1,z,amount,seed=345):
 gen=random.Random(seed)
 m=glimmer()
 # Droplets, spreading edges and three continuous darker lanes beneath the swivel foot.
 beads=[]
 for j in range(amount):
  y=gen.uniform(y0,y1)
  f=gen.choice([-1,1])
  t=(y-y0)/(y1-y0)
  w=gen.uniform(.009,.083)
  x=gen.gauss(f*.348,.179)+.093*sin(t*4.611)
  ob=oval('Drag',(x,y,z+.0016),(w,w*gen.uniform(.49,1.851),.0024),m,res=10)
  beads.append((ob,ob.scale.copy(),y))
 o=empty('Moving water mark',(0,y0,z+.0011))
 for j,(x,w) in enumerate([(-.352,.041),(.358,.047),(.113,.013),(-.227,.011)]):
  vs=[];fs=[]
  for i in range(81):
   u=i/80
   mid=x+sin(4.611*u)*.078+sin(19.*u+j)*.009
   a=w*gen.uniform(.671,1.317)
   vs.extend([(mid-a,u,0),(mid+a,u,0)])
   if i>0:
    index=2*i
    fs.append((index-2,index-1,index+1,index))
  mesh('Wet seam',vs,fs,m,parent=o)
 def trace(y):
  o.scale.y=max(.0001,min(y-.23,y1)-y0)
  k(o,'scale')
  for ob,s,h in beads:
   f=sm(h-.121,h+.419,y)
   if f<.001 and ob.scale.x<.0001 and h-y>.29:continue
   if f>=1. and ob.scale.x>=s.x*.999:continue
   ob.scale=s*max(.0001,f)
   k(ob,'scale')
 return trace
def exterior(raining=False):
 road,timer=R.mirror_tile(False)
 block('Water on paving',(0,-9.168,-.317),(25.,15.812,.258),road,.012)
 block('Step',(0,-.803,-.118),(11.,1.723,.236),G.basalt,.018)
 for z,h,m in [(-.021,.046,G.patina),(-.067,.016,bronze),(-.152,.018,G.patina)]:
  block('Nosing',(0,-1.667,z),(10.84,.028,h),m,.004)
 for f in [-1,1]:
  G.palm((f*2.952,-1.176,.0),1.019,56+f)
  area('Threshold spill',(2.573*f,-1.497,2.573),(0,-.428,1.224),79,'ff9a44',.518,2.619)
  area('Cold paint',(3.291*f,-4.336,2.868),(.216*f,-2.117,.612),147,'47ceff',.442,2.336)
  area('Gutter glow',(2.417*f,-5.865,.127),(.071,-2.641,.17),51,'61abff',.228,1.813)
 area('Sky',(0,-3.931,7.712),(0,-2.219,.27),614,'6ba7ff',7.241,5.184)
 area('Street sign',(-.912,-6.228,3.591),(.211,-.816,1.051),134,'79c8ee',2.338,1.783)
 rain=R.downpour(y0=-4.419,w=6.746,d=5.736,groups=11,n=79,speed=11.4) if raining else lambda t:None
 def timecode(t):
  timer.default_value=t;k(timer,'default_value')
  rain(t)
 return timecode
def lobby(minimal=False):
 # The two cameras share one entry, one floor pattern and the very same wet chair.
 global rainmat
 G.init_pal();rainmat=water()
 world('0d2341',.519)
 G.main_wall(False)
 gates=G.threshold('single')
 for sign,leaf in gates:
  inner=leaf.children[0]
  for dz,x in [(.0,.0),(.062,.061),(.178,.176)]:
   G.upright('Inner gold fillet',0,.114,1.786,1.244-x,3.287-dz,.012 if x>0. else .025,G.patina,.037,inner)
  for s in [-1,1]:
   pts=[(s*.513,.116,.412),(s*.514,.116,.891),(s*.136,.116,2.222),(s*.137,.116,2.916)]
   tube('Inside chevron',pts,.009,G.patina,inner,res=2)
   pts=[(s*.472,.116,1.771),(s*.472,.116,2.017),(.047*s,.116,2.613),(s*.047,.116,2.867)]
   tube('Fan',pts,.007,gold,inner,res=2)
  for z in [1.316,1.981]:
   cyl('Inner handle stud',(-sign*.473,.163,z),.044,.132,G.patina,.007,(pi/2,0,0),inner,res=22)
  cyl('Latch',(-sign*.473,.234,1.654),.031,.931,G.patina,.013,par=inner,res=26)
 belle.floor()
 for x in [-1.376,-1.318,1.318,1.376,-3.541,3.541]:
  tube('Map line',[(x,.047,.0),(x,9.426,.0)],.009,G.patina,res=1)
 for f in [-1,1]:
  x=3.27*f
  curtains((x*1.6,.514,.024),5.313,4.941,deep,folds=19,d=.116)
  curtains((x+1.21*f,4.248,0),1.772,5.266,deep,folds=8)
  if not minimal:
   for y in [2.919,6.744]:
    block('Pillar',(x,y,2.582),(.521,.531,5.17),G.jasper,.037)
    for u in [-1,1]:
     block('Fluting',(x+u*.191,y+.265,2.735),(.031,.03,5.13),G.patina,.011)
    lamp((x-.049*f,y+.367,2.443),1.503)
    point('Pillar light',(x-.187*f,y+.561,2.427),32,'ff9046',.294)
   G.shade((x*.826,1.269,1.068),1.012)
   cyl('Drinks table',(x*.826,1.269,1.),.657,.136,G.cherry,.042)
   lathe('Column',(x*.826,1.269,0.),[(.412,0),(.342,.048),(.088,.217),(.089,.785),(.427,.931)],G.patina)
   G.palm((x*1.013,1.853,0),1.141,181+f)
   tube('Gilt reveal',[(f*1.413,.452,.02),(f*1.413,.452,3.547)],.033,G.patina,res=2)
   if f==1:G.upright('Surround',0,.421,1.81,2.882,3.672,.041,G.patina,.127)
   area('Backlight',(f*2.544,.721,2.241),(0,4.746,1.081),83,'e9ad66' if f>0 else '7bccfa',.396,1.817)
  area('Spill',(x,2.173,3.181),(0,1.129,1.135),69,'e4a654',1.37,2.75)
 block('Ceiling',(0,4.818,5.741),(12.,11.,.213),G.cherry)
 return gates


def witness_front():
 gates=lobby(True)
 tr=exterior(True)
 hero=seat()
 hero.scale=(1.119,)*3
 for f in [-1,1]:
  G.chair((f*2.122,4.193,0),f*.746,1.032)
  area('Strip on wet back',(2.232*f,-2.716,2.178),(0,-2.214,.994),42,'ffbc86' if f<0 else 'a6e7fc',.183,1.728)
  area('Sconce through rain',(1.317*f,.904,2.301),(.384*f,-2.427,.781),67,'fe7f2e',.731,2.864)
 G.cabinet_bar(False)
 block('Lintel shadow',(0,4.72,3.71),(9.66,.31,1.089),G.cherry)
 sill=streak(-1.504,-.091,.034,89)
 drag=streak(-4.479,-1.683,-.186,111)
 waves=[belle.splay((x,y,-.1845),t,d,r,81+j) for j,(x,y,t,d,r) in enumerate([(-.463,-3.376,.37,.736,.364),(.418,-3.044,.68,.719,.317),(-.312,-2.399,1.126,.841,.284),(.433,-2.107,1.406,.742,.37)])]
 def move(t):
  # A dragging sound, a hesitation, then the front lip bites the step.
  wind=sm(-.719,1.618,t)
  jump=sm(1.527,2.251,t)
  up=sm(1.902,2.297,t)
  down=sm(2.217,2.488,t)
  yaw=sm(.031,1.746,t)
  jolt=max(t-2.211,.0)
  u=sm(2.432,5.263,t)
  y=-4.339+2.143*wind+1.058*jump+2.634*u
  x=.373*(1-yaw)-.152*sin(wind*4.32)*(1.-jump)-.037*sin(3*u)
  z=-.187+.221*sm(1.516,2.214,t)+.149*sin(pi*jump)+.049*abs(sin(18*jolt))*exp(-6.2*jolt)-.035*sm(3.429,4.313,t)
  hero.location=(x,y,z)
  tilt=.283*sin(pi*sm(1.409,2.241,t))-.128*sin(pi*sm(2.077,2.437,t))+.041*sin(17*jolt)*exp(-7.2*jolt)
  hero.rotation_euler=(tilt,.041*sin(pi*jump),2.378+.721*yaw+.077*sin(wind*14.133)*sin(pi*wind)+.114*jump-.048*u)
  k(hero,'location','rotation_euler')
  tr(t)
  G.swing(gates,t-.248)
  sill(y);drag(y)
  for f in waves:f(t)
  lens((-1.288,-6.318,4.391),(.197,-2.343,.852),26.217,2.44,(-.181,-2.079,1.079),roll=-1.065)
 animate(134/30,move)
def scene_two(lock=False):
 gates=lobby()
 lag=exterior(False)
 hero=seat()
 hero.scale=(1.119,)*3
 eye=seat(False)
 eye.location=(.0,7.275,.0)
 eye.scale=(1.074,)*3
 mid=5.342
 # Front edge y=4.09. Contact of the burgundy seat is at 3.425.
 tab=club.table((0,mid,1.062),2.39)
 tab.scale=(.498,.498,.793)
 lathe('Pedestal',(0,mid,0),[(.649,0),(.647,.047),(.267,.174),(.132,.263),(.116,.714),(.531,.818)],G.cherry,64)
 for z,r in [(.052,.621),(.183,.241),(.701,.161)]:
  ring('Footrail',(0,mid,z),r,.021,gold)
 G.shade((-.807,mid+.017,1.063),.834)
 B.inks()
 # Two player positions. Tiny pools are lit specularly to show the track in a single cut.
 for s in [-1,1]:
  for j in range(2):
   card=B.card('The only hand',B.stock,.187,th=.0023)
   card.location=(.319-.101*j,mid+s*(.607+.018*j),1.065+.0033*j)
   card.rotation_euler.z=.298*s-.367*j
 for j in range(5):
  card=B.card('The house',B.stock,.216,th=.0021)
  card.location=(.33-j*.167,mid+.066*sin(pi*j/4.),1.066+.0038*j)
  card.rotation_euler.z=.259*(j-2)
 area('Cool entrance',(-1.788,1.135,3.612),(.113,3.981,1.126),178,'81e3f7',.474,2.211)
 area('Pool over the pot',(.141,5.062,4.729),(-.116,5.088,1.),125,'ffb258',2.193,2.237)
 area('Chair in foreground',(1.816,6.227,3.532),(.118,7.526,.973),151,'64d9e8',.712,2.723)
 area('Gilded chair',(-2.561,7.917,2.113),(.008,7.217,.934),64,'ffc051',.598,2.217)
 area('Wet floor',(2.201,2.611,2.711),(0,2.173,.837),91,'78bce8',.377,2.317)
 area('Eye in the dark',(-1.716,5.776,2.314),(-.317,3.494,1.138),39,'ffa369',.947,2.216)
 area('Red edge',(-.933,.964,1.496),(-.129,3.443,1.332),48,'fb6341',.317,.907)
 for f in [-1,1]:area('Seat strip',(f*1.556,4.318,1.736),(.0,3.338,.914),23,'ffcb88' if f<0 else '97dcf7',.143,1.613)
 track=streak(.026,3.687,.0005,166,811)
 return (gates,hero,eye,track,lag)
def witness_lounge():
 gates,hero,eye,track,lag=scene_two()
 def move(t):
  a=sm(-.827,2.214,t)
  j=max(.0,t-2.091)
  y=.391+a*3.017+.067*sin(j*14.317)*exp(-4.293*j)
  hero.location=(-.043+.119*sin(pi*a),y,.003)
  hero.rotation_euler=(.025*sin(j*11.13)*exp(-5.*j),0.,3.16+.156*sin(pi*a)*sin(a*8.7))
  k(hero,'location','rotation_euler')
  track(y)
  lag(4.467+t)
  G.swing(gates,3.01-2.476*sm(.266,1.882,t))
  b=sm(2.926,4.913,t)
  wob=max(.0,t-4.841)
  eye.rotation_euler.z=2.479*b+.057*sin(wob*7.414)*exp(-3.341*wob)+.129*sm(2.657,2.896,t)-.124*sm(3.288,4.039,t)
  eye.location=(.0,7.227+.249*sm(2.413,2.916,t),0)
  k(eye,'location','rotation_euler')
  lens((1.991,10.174,5.202),(.012,5.517,.878),30.77,3.142,(.117,5.471,1.06),roll=1.19)
 animate(167/30,move)
def witness_view():
 gates,hero,eye,track,lag=scene_two(True)
 # No intermediary move. The next frame already sits in the second chair.
 eye.rotation_euler.z=.0
 hero.location=(-.043,3.408,.003)
 hero.rotation_euler.z=3.16
 drop=oval('Last bead',(-.254,.355,1.434),(.014,.009,.021),rainmat,hero,26)
 def move(t):
  f=sm(.214,3.579,t)
  drop.location=(-.268-.005*f+.003*sin(f*9),.348-.006*sin(f*pi),1.334-.527*f)
  drop.scale=(.014+.004*f,.012,.021+.011*sin(pi*f))
  k(drop,'location','scale')
  track(3.425)
  lag(t+10.03)
  depth=max(0.,t)
  pressure=sm(.0,.226,t)
  bounce=sin(max(.0,t-.223)*18.9)*exp(-6.9*max(.0,t-.223))
  a=.037*sin(t*1.416)
  z=1.733-.173*pressure+.083*bounce+.009*sin(t*3.817)
  lens((.034+a,7.216-.148*pressure+.033*bounce,z),(-.039,3.371,1.203+.074*bounce),43.9,1.19,(-.017,3.082,1.356),roll=.674*(1.-pressure)-.534*bounce)
 animate(119/30,move)
