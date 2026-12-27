"""No. 06. One Quick Game. A receipt fed through a brass till during a very long weekend."""
from atelier import *
import club, pressed as B, grand as G
import district as D
import barware as F
from escape import fruit
import numpy as np
def thermal():
 g=Shader('Thermal stock','f7e5bd',.0,.597,.017)
 v=g.coord()
 grain=g.noise(v,671.3,3,.697)
 g.p('Base Color',g.mix(grain,'e4d8c1','ffffe9'))
 g.bump(grain,.131,.000479)
 return g.m
def ticket(x=-1.016,y=.117):
 # The receipt travels towards the viewer. The second imprint starts underneath the cover.
 receipt=empty('Weekend',(x,y,.0213),rot=(0,0,-.028))
 shell=empty('Brass register',(0,.157,.0),receipt)
 paper=empty('Paper feed',(0,0,0),receipt)
 pmt=thermal();ink=surface('Charcoal ink','0d1222',.01,.581)
 alert=surface('Cashier red','981239',.017,.627)
 # Serrated ribbon and perforations.
 vs=[(-.553,1.291,0),(-.553,-1.046,0)]
 for j in range(53):
  vs.append((-.553+1.106*j/52,-1.052-(j%2)*.017,.0))
 vs.append((.553,1.291,0))
 o=mesh('Paper edge',vs,[tuple(range(len(vs)))],pmt,parent=paper)
 mod=o.modifiers.new('Vellum','SOLIDIFY');mod.thickness=.003
 def label(text,a,b,width,m=ink,font='bold',space=1.):
  return text3(text,(a,b,.002),.105,m,font,paper,(0,0,0),deep=.0004,b=.00014,spacing=space,width=width)
 label('KING’S TABLE',0,-.861,.741,font='cinzel',space=1.091)
 label('BAR   /   014',0,-.723,.267,font='sans',space=1.071)
 for y0 in [-.629,-.156,.317]:
  for k1 in range(23):
   block('Rule',((k1-11)*.043,y0,.0017),(.026,.0038,.0008),ink,par=paper)
 for j in range(2):
  yo=(.0 if j==0 else .473)
  m=alert if j else ink
  table=[['FRI','11:58','PM','OPENED'],['MON','8:00','AM','CLOSED']][j]
  label(table[3],-.351,yo-.546,.242,m,'sans',1.126)
  label(table[0],-.342,yo-.346,.244,m)
  label(table[1],.038,yo-.346,.389 if j==0 else .344,m)
  label(table[2],.382,yo-.346,.153,m)
 for j in range(11):
  for f in [-1,1]:oval('Perforation',(.524*f,-.991+.112*j,.0),(.008,.011,.0019),G.basalt,paper,12)
 # A small Art Deco point of sale printer.
 block('Register',(0,.373,.191),(1.356,1.138,.352),G.cherry,.063,par=shell,segments=5)
 block('Register top',(0,.277,.37),(1.319,.852,.203),G.sable,.071,par=shell,segments=6)
 rectwire('Bezel',(0,.255,.471),1.193,.674,.113,.0076,G.patina,shell)
 for f in [-1,1]:
  block('End caps',(.641*f,.316,.201),(.117,1.061,.381),G.patina,.046,par=shell)
  for z in [.131,.292]:
   cyl('Stud',(.643*f,-.224,z),.031,.041,pale,.006,(pi/2,0,0),shell,res=22)
 block('Blade',(0,-.201,.033),(1.171,.046,.042),G.patina,.008,par=shell)
 block('Roller channel',(0,-.228,.119),(1.15,.023,.127),jet,.008,par=shell)
 roll=empty('Pin wheel',(0,-.218,.092),shell)
 cyl('Roller',(0,0,0),.076,1.084,G.patina,.003,(0,pi/2,0),roll,res=54)
 for i in range(21):ring('Ridge',((i-10)*.051,0,0),.076,.002,bronze,roll,(0,pi/2,0),res=24)
 for i in range(15):
  a=tau*i/15
  block('Teeth',(0,.072*cos(a),.072*sin(a)),(1.068,.011,.01),bronze,.002,(a,0,0),roll)
 for i in range(16):
  block('Vents',((i-7.5)*.047,.384,.472),(.023,.154,.006),bronze,.003,par=shell)
 text3('K T',(0,-.206,.246),.079,pale,'cinzel',shell,deep=.001,b=.00041,width=.147)
 led=emission('Printer light','34ffce',3.57)
 for i in range(3):oval('Diode',(.427+i*.052,-.204,.254),(.014,.013,.014),led if i==2 else gold,shell,14)
 for f in [-1,1]:
  block('Track',(.576*f,-.354,-.009),(.027,1.249,.021),G.patina,.006,par=receipt)
 def move(t):
  advance=0.
  for p in [.051,6.759]:
   for j in range(7):advance+=sm(p+j*.042,p+j*.042+.037,t)/7
  paper.location.y=.472-.473*advance+.0019*sin(152*t)*sin(pi*advance)
  k(paper,'location')
  roll.rotation_euler.x=advance*6.224
  k(roll,'rotation_euler')
 return move
def mobile():
 phone=empty('Alarm clock',(.093,-1.218,.089),rot=(0,0,-.137))
 case=alloy('Titanium','83818b',.27,.837)
 p=surface('Screen glass','050b15',.193,.13,.436)
 rounded('Case',(0,0,-.044),.729,1.434,.113,.104,case,.012,phone)
 rounded('Glass',(0,0,.001),.709,1.422,.11,.026,p,.005,phone)
 rectwire('Lip',(0,0,.005),.719,1.434,.111,.0027,G.sable,phone)
 for k1 in range(3):block('Key',(-.369,.461-k1*.182,-.04),(.013,.092,.041),case,.005,par=phone)
 disp=empty('Lights on',(0,0,.0),phone)
 g=Shader('Alarm light','19203a',.231,.348,.19)
 uv=g.coord('Generated')
 a=g.split(uv)[1]
 g.p('Emission Strength',1.193)
 g.p('Emission Color',g.mix(a,'07101e','343568'));g.m.cycles.emission_sampling='NONE'
 rounded('Screen',(0,0,.017),.674,1.381,.103,.009,g.m,.003,disp)
 white=emission('Phone pixels','e3f6ff',1.51)
 tint=emission('Alert','ffac42',1.713)
 def line(text,y,size,m,font='sans'):
  return text3(text,(0,y,.024),.1,m,font,disp,(0,0,0),deep=.00028,b=.0001,width=size)
 line('MONDAY',.378,.361,white)
 line('8:00',.184,.509,white,'bold')
 line('WORK',.012,.227,tint,'bold')
 rounded('Snooze',(0,-.238,.023),.427,.117,.053,.002,tint,.0005,disp)
 line('SNOOZE',-.238,.231,jet,'bold')
 line('Stop',-.449,.109,white)
 rounded('Home bar',(0,-.623,.023),.17,.008,.0031,.001,white,0,disp)
 rounded('Sensor island',(0,.624,.023),.196,.039,.017,.002,jet,.001,disp)
 oval('Camera',(.069,.623,.026),(.012,.012,.003),G.sable,disp,14)
 def move(t):
  b=sm(7.092,7.148,t)
  disp.location.z= -.073*(1-b)
  k(disp,'location')
  u=max(0.,t-7.106)
  f=math.sin(u*13.74)**2
  phone.location=(.093+.011*f*sin(91*u),-1.218+.013*f*cos(113*u),.089+.004*f*sin(146*u))
  phone.rotation_euler.z=-.137+.012*sin(116*u)*f
  k(phone,'location','rotation_euler')
 return move
def velour():
 g=Shader('Evergreen table','07362c',.061,.654,.04)
 g.p('Sheen Weight',.279)
 n=g.noise(g.coord(),379.,2,.317)
 g.p('Base Color',g.mix(n,'04211a','114f46'));g.bump(n,.183,.0013)
 block('Band of wood',(0,-.1,-.383),(8.965,6.589,.431),G.cherry,.068)
 block('Green baize',(0,-.1,-.13),(5.84,4.672,.253),g.m,.084)
 for i in range(3):
  rectwire('Braid',(0,-.1,-.004),5.618-i*.096,4.343-i*.092,.303,.006 if i==0 else .003,G.patina)
 for s in [-1,1]:
  block('End moulding',(s*2.915,-.1,-.052),(.168,4.413,.274),G.cherry,.081)
  ring('Well',(s*2.272,.613,.0),.288,.009,bronze)
 for f in range(11):
  for s in [-1,1]:B.pip('diamond',(s*2.489,-1.57+.292*f,.0003),.031,G.patina)


def cycle(t):
 # Advance from Friday 23:58 to Monday 08:00 in one special long exposure.
 return -.0333333+56.03333*ramp(1.803,6.736,t)
def skyline():
 # Layered glass and stone, with warm windows that go dark in daylight.
 rng=random.Random(598)
 q=D.Kit()
 office=[]
 for j,c in enumerate(['fff88c','ff9334','bbeeff','97b1f3','433861','2f3549']):
  g=Shader('Window light '+str(j),'192035',.371,.326,.127)
  g.p('Emission Color',c)
  gain=g.val(1.,'Electricity')
  g.p('Emission Strength',gain)
  g.m.cycles.emission_sampling='NONE'
  office.append((g.m,gain))
 for j in range(3):
  for i in range(-5,6):
   x=i*4.211+rng.uniform(-.428,.427)
   y=13.23+j*6.413+rng.uniform(-1.316,2.353)
   h=rng.uniform(2.0,6.47)+j*.986
   w=rng.uniform(3.047,4.147)
   if abs(x)<3:h*=.627
   m=rng.choice([D.slate,D.shade,G.deco])
   q.box(x,y,-2+h/2,w,3.431,h+4,m)
   for z in [h-.183,h]:q.box(x,y,z,w+.131,3.617,.051,G.basalt)
   if j>0:
    q.box(x+.451,y,h+.383,w*.417,2.674,.731,m)
    q.box(x+.451,y,h+.763,w*.434,2.824,.048,G.patina)
   for level in range(-2,int(h)):
    for l in range(6):
     a=x+(l-2.5)*(w/6.5)
     z=level+.36
     q.box(a,y-1.723,z,.312,.067,.473,rng.choice(office)[0])
     q.box(a,y-1.762,z,.019,.041,.493,G.basalt)
     q.box(a,y-1.762,z-.246,.391,.079,.042,G.cream)
   if j==2:
    q.box(x-.773,y,h+1.103,.061,.061,2.473,G.sable)
    q.box(x-.773,y,h+2.346,.091,.091,.111,office[1][0])
 q.make('Sunday skyline')
 sk=Shader('Sky in motion','08172b')
 v=sk.vec('NORMALIZE',sk.coord(),(0,0,0));sx,sy,sz=sk.split(v)
 day=sk.val(0,'Daylight');dusk=sk.val(0,'Sunset');wind=sk.val(0,'Wind')
 vv=sk.vec('ADD',v,sk.combine(wind,.0,sk.mul(wind,.205)))
 n=sk.noise(sk.vec('MULTIPLY',vv,(1.,1.,2.118)),5.3,6,.514)
 a=sk.remap(sz,.0,.538,.0,1.,True)
 night=sk.mix(a,'514d82','031039')
 sky=sk.mix(a,'fcf0ad','407ffe')
 sunlight=sk.mix(a,'ff6434','482974')
 tone=sk.mix(day,night,sky)
 tone=sk.mix(dusk,tone,sunlight)
 cloud=sk.mix(day,'686183','fffcf0')
 cloud=sk.mix(dusk,cloud,'ffb764')
 tone=sk.mix(sk.remap(n,.384,.691,.0,.756,True),tone,cloud)
 p=sk.node('Emission');sk.set(p,'Color',tone)
 sk.set(p,'Strength',sk.add(.627,sk.add(sk.mul(2.71,day),sk.mul(1.721,dusk))));sk.set(sk.out,'Surface',p.outputs[0])
 sk.m.cycles.emission_sampling='NONE'
 sphere=oval('Passing clouds',(0,0,0),95,sk.m,res=96)
 sphere.visible_shadow=False;sphere.visible_diffuse=False
 sun=oval('Timekeeper',(0,36,17.),2.837,emission('Sunlight','fffac3',13.226),res=56)
 moon=oval('Lunar transit',(0,31,8.),1.419,emission('Cold moon','cde3ff',2.163),res=56)
 for o in [sun,moon]:o.visible_shadow=False;o.visible_diffuse=False
 for f in [-1,1]:
  # A bay of four panes. The traversing shadows on the table mark each sunrise.
  x=f*2.896
  block('Frame',(x,4.169,1.804),(.316,.481,6.71),G.cherry,.031)
  for i in [-1,1]:block('Casing',(x+i*.092,3.921,1.704),(.023,.018,6.824),G.patina)
  block('Muntin',(f*1.33,4.164,1.847),(.079,.109,6.21),G.sable,.006)
  curtains((f*3.051,3.919,-1.77),1.529,6.317,deep,folds=12)
  lamp((f*2.494,3.793,1.448),1.48)
  point('Oil lamp',(f*2.446,3.552,1.521),21,'f79936',.172)
 for z in [-.821,1.098,3.574,3.719]:
  block('Bar',(0,4.269,z),(6.614,.117,.066),G.sable,.01)
  block('Wire',(0,4.198,z+.018),(6.614,.013,.009),G.patina,.004)
 light=area('Sun',(-2.,3.634,2.918),(0,0,0),272,'ffd877',.721,.773)
 soft=area('Window glow',(0,3.931,2.076),(0,-1.,0.),98,'597afe',4.821,3.391)
 ceiling=area('Skylight',(-.274,.0,4.113),(0,0,.207),64,'d3eaff',4.873,4.113)
 for item in [light,soft,ceiling]:item.visible_glossy=False
 def update(t):
  h=cycle(t)
  hr=(h%24.)
  az=tau*(h-6.)/24.
  u=sin(az)
  value=sm(-.167,.337,u)
  d=sm(-.313,.0,u)*(1.-sm(.012,.382,u))
  for q,b in [(day,value),(dusk,d),(wind,h*.0336)]+[(g,((1.-value)*(.093 if i>=4 else 1.684)+.022)) for i,(_,g) in enumerate(office)]:
   q.default_value=b;k(q,'default_value')
  sun.location=(-17.441*cos(az),32.894,-.216+18.916*sin(az))
  moon.location=(15.181*cos(az-.167),34.,.316-14.029*sin(az))
  for item in [sun,moon]:
   if item.location.z<.0:item.location.z=-4.71
   k(item,'location')
  light.location=(-5.131*cos(az),5.279,.654+max(0.,u)*4.113)
  light.rotation_euler=(Vector((.016,-.174,.113))-light.location).to_track_quat('-Z','Y').to_euler()
  k(light,'location','rotation_euler')
  for ob,pow,c0,c1,c2 in [(light,449*sm(.031,.371,u)+132*d,'5c8be7','fff0cd','ff8137'),(soft,32+117*value+23*d,'4979ff','a3d6ff','ff702d'),(ceiling,12+52*value+12*d,'4e6bff','dae6fe','ff9786')]:
   ob.data.energy=pow
   a1=Vector(color(c0)[:3]).lerp(Vector(color(c1)[:3]),value)
   ob.data.color=a1.lerp(Vector(color(c2)[:3]),d)
   k(ob.data,'energy','color')
 return update
def prepare(n,mid=False):
 D.palette();B.inks();world('35435c',.267)
 velour()
 feed=ticket()
 alarm=mobile()
 drink,turn=F.reserve((.861,.286,.003),n,.736,hit=n-.186,amount=.589)
 fruit(drink)
 for j in range(6):
  card=B.card('A minute more',B.stock,.367,th=.0041)
  card.location=(-.223+j*.124,1.343-j*.046,.007+.005*j)
  card.rotation_euler.z=.673-j*.218
 for j in range(2):
  chip=cyl('Coin',(-.789-.219*j,-1.737+.167*j,.011),.127,.024,G.patina,.003,res=54)
  ring('Coin rim',(0,0,.013),.111,.0036,pale,chip)
  B.pip('spade',(0,0,.014),.071,bronze,chip)
 hero=B.rank('A','diamond',.505,simple=False)
 def flight(t):
  u=ramp(2.201,6.681,t)
  phase=clamp(u+.068*sin(tau*u))
  theta=-pi+pi*phase
  v=sin(pi*phase)
  hit=max(.0,t-6.667)
  recoil=.063*abs(sin(32*hit))*exp(-14.113*hit)
  hero.location=(.041+.061*v+.010*u,-.018-.089*v,.008+1.189*v+recoil)
  hero.rotation_euler=(theta-.147*recoil,.297*sin(phase*tau)+.13*v,-.09+.181*u+.693*sin(pi*phase))
  k(hero,'location','rotation_euler')
 area('Rake left',(-2.18,-1.781,2.682),(-.401,.015,.136),53,'ffad52',1.123,1.847)
 area('Paper detail',(-1.18,-.939,1.671),(-.441,-.139,.012),24,'ffe8ad',.812,1.376)
 area('Catchlight',(1.761,-.117,1.261),(.079,-.314,.037),26,'8bcdf3',.137,1.074)
 area('Front of card',(-.024,-2.236,1.406),(.011,.084,.947),58,'ffde9e',1.272,1.734)
 sky=skyline()
 def action(t,base):
  time=base+t
  flight(time);turn(t);sky(time)
  feed(time);alarm(time)
 return action
def quick_receipt():
 n=57/30
 state=prepare(n)
 def move(t):
  state(t,0.)
  u=sm(.011,2.,t)
  v=sm(1.313,2.247,t)
  a=sm(.16,1.341,t)
  eye=(-1.39+.643*u,-1.651-.185*u,2.044+.583*a-.391*v)
  target=(-.996+.247*v,-.224-.069*a,.014)
  lens(eye,target,38.6-5.714*a,.56-.183*v,target,roll=-4.771+5.352*u)
 animate(n,move)
def quick_hours():
 n=147/30
 state=prepare(n,True)
 def move(t):
  state(t,1.9)
  a=sm(-.211,4.96,t)
  b=sm(.085,1.473,t)-sm(3.784,4.883,t)
  x=.516-.712*a;z=.741+.322*b+.088*sin(a*pi)
  target=(.389-.189*b,-.078,.303+.697*b)
  focus=(.61-.716*sm(.171,1.353,t),-.132,.214+.957*b)
  lens((x,-2.636-.108*b,z),target,32.751-3.301*b,.561+.751*b,focus,roll=2.361-3.712*a)
 animate(n,move)
def quick_monday():
 n=66/30
 state=prepare(n)
 def move(t):
  state(t,6.8)
  a=sm(.173,2.106,t)
  focus=(-.722+.494*a,-.739-.217*a,.046)
  lens((-.561+.063*a,-1.762-.344*a,3.141+.402*a),(-.557+.035*a,-.648-.226*a,.041),31.136-.519*a,1.184,focus,roll=-1.671+3.746*a)
 animate(n,move)
