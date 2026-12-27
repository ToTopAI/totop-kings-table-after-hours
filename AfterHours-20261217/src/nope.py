"""09 • OPEN ↦ NOPE. Hand-bent neon, a dry doorman and a long wet queue."""
from atelier import *
import grand as G,rain as A,pressed as R
from jewels import card,foil,diamond
def palette():
 global off,rose,orange,reds,teal,wax,fire,bright,hot,aqua
 G.init_pal()
 world('0b1638',.266)
 off=surface('Ceramic support enamel','140b12',.358,.212,.236)
 wax=surface('Moonstone','ffecbf',.316,.247,.252,'ffd378',1.517)
 bright=surface('Letter lamp','ffe196',.646,.196,.259,'ffbf69',1.018)
 rose=emission('Neon sheath','e40042',5.11)
 teal=emission('Turquoise sheath','06acb4',5.399)
 orange=emission('Tangerine','ff952b',5.07)
 reds=emission('Crimson glass','ff2444',1.3)
 fire=emission('Core','ffc4be',15.8)
 hot=emission('Tube','ffd09a',12.)
 aqua=emission('Mint','b7ffff',8.)
def bent(letter):
 if letter=='O':
  return [[(x,z) for x,z in corners(.238,.398,.118,10)]+[(.119,.081)]]
 if letter=='N':return [[(-.12,-.198),(-.12,.191),(.119,-.191),(.119,.199)]]
 if letter=='E':return [[(.114,.196),(-.111,.196),(-.111,-.197),(.118,-.197)],[(-.11,.004),(.087,.004)]]
 if letter=='P':return [[(-.121,-.196),(-.121,.198),(.011,.198)]+[(.012+.109*sin(pi*j/20),.089+.109*cos(pi*j/20)) for j in range(1,21)]+[(-.117,-.02)]]
def tubeletter(L,x=0,parent=None):
 root=empty('Hand-bent '+L,(x,0,0),parent)
 g=Shader('Running gas • '+L,'ff3217',.026,.133,.399,'ff0a37',3.)
 g.m.cycles.emission_sampling='NONE'
 g.p('Specular IOR Level',.167)
 for pts in bent(L):
  for m,r,y in [(jet,.038,.034),(g.m,.022,.0),(fire,.008,-.016)]:
   tube('Glass tubes',[(x1,y,z) for x1,z in pts],r,m,root,res=4)
  for x0,z0 in pts[:1]+pts[-1:]:
   cyl('Clip',(x0,.044,z0),.031,.091,bronze,.004,(pi/2,0,0),root,res=16)
 return root,g
def sign():
 base=empty('Gasworks',(0,0,2.17))
 for r,b,m,dy in [(0.,.036,bronze,.058),(.04,.015,gold,.033),(.077,.011,teal,.026),(.097,.004,aqua,.017),(.157,.004,gold,.006)]:
  rectwire('Frame',(0,dy,0),2.13-r,.841-r,.214-r*.5,b,m,base,(pi/2,0,0))
 rounded('Enamel',(0,.074,0),2.132,.832,.204,.082,off,.03,base,(pi/2,0,0))
 for f in [-1,1]:
  for j in range(7):
   r=ring('Chain',(f*.704,.076,.411+.083*j),.053,.011,pale,base,(pi/2,0,pi*.5*(j%2)+.31),res=24)
   r.scale.x=.67
  for s in (-1,1):
   cyl('Stud',(f*.967,.011,.161*s),.014,.027,bright,.003,(pi/2,0,0),base,res=16)
 strip=empty('Identity',(0,.0,.56),base,(pi/2,0,0))
 rounded('Enamel',(0,0,0),1.251,.209,.083,.051,off,.019,strip)
 rectwire('Gold lip',(0,0,.028),1.226,.189,.079,.006,gold,strip)
 R.printline('KING’S TABLE',0,0,.959,bright,strip,.036,depth=.002,b=.00087,tracking=1.121)
 elements=[]
 for i,letter in enumerate('OPEN'):
  o,g=tubeletter(letter,(i-1.5)*.426,base);elements.append((o,g))
 for s in [-1,1]:
  lamp((s*1.229,-.186,0),.58,base,m=warm)
 p=area('Neon bleed',(0,-.089,.02),(0,.192,.02),3.3,'fc0033',1.476,.399,par=base);p.visible_glossy=False
 def turn(t):
  for i,(o,g) in enumerate(elements):
   if i==3:
    f=sm(.496,1.308,t);a=sin(pi*f)
    x=(1.5-3*f)*.426;z=-a*.511;y=-.057-.596*a
    rot=(.243*a,-pi*f,.213*a)
   else:
    f=sm(.614+.053*(2-i),1.319-.053*i,t);a=sin(pi*f)
    x=(i-1.5+f)*.426;z=.073*a;y=-.057-.071*a
    rot=(.0,-.164*a,0)
   e=max(0.,t-1.323)
   o.location=(x-.027*sin(e*22+i*.172)*exp(-e*7.34)*(1 if e>0 else 0),y,z)
   o.rotation_euler=rot;k(o,'location','rotation_euler')
   h=1.-.87*exp(-((t-.308)/.042)**2)+.528*exp(-((t-1.332)/.109)**2)
   g.p('Emission Strength',(3.86+.075*sin(t*16.14+i))*h);k(g.bs.inputs['Emission Strength'],'default_value')
  p.data.energy=3.17+.141*sin(t*17.39)+1.563*exp(-((t-1.36)/.236)**2);k(p.data,'energy')
 return turn
def entrance():
 block('Lintel',(0,.089,3.653),(4.89,.311,1.348),G.bois,.057)
 for i,z in enumerate([2.998,3.041,3.132,3.275]):
  block('Frame',(0,-.12,z),(4.97,.124,.046),gold if i%2==0 else G.cherry,.009)
 block('Sill',(0,.063,.132),(4.731,.264,.257),G.bois,.013)
 for s in [-1,1]:
  x=s*1.668
  block('Jamb',(x,.041,1.5),(.543,.232,3.),G.bois,.019)
  for dx,m,b in [(-.289,gold,.024),(-.252,G.cherry,.035),(-.221,gold,.007),(-.14,G.jasper,.03),(.156,gold,.017),(.199,pale,.007)]:
   block('Fluting',(x+s*dx,-.086,1.53),(b,.041,3.192),m,.003)
  G.upright('Rail',x,-.116,1.53,.296,2.848,.011,gold,.081)
 for i in range(3):
  block('Seal',(0.,-.081-i*.029,.289-i*.021),(2.746,.074,.037),bronze if i==1 else pale,.006)
 plank=empty('Reservation',(0,-.161,.348),rot=(pi/2,0,0))
 rounded('Pelmet',(0,0,0),1.952,.342,.073,.079,bronze,.024,plank)
 rounded('Pelmet',(0,0,.041),1.902,.296,.061,.037,G.greenstone,.016,plank)
 rectwire('Line',(0,0,.062),1.821,.24,.044,.0053,bright,plank)
 R.printline('TABLE FOR ONE',0,0,1.489,wax,plank,.066,depth=.0023,b=.001,tracking=1.102)
 for f in [-1,1]:R.emblem((f*.823,0,.063),.042,bright,plank)
 area('Exit light',(-.132,-.519,3.018),(.03,.277,.456),72,'ffb559',2.,.246)
 area('Cobalt',(-2.24,-1.106,.724),(.013,.521,.762),41,'79ecff',.298,1.863)
 area('Cherry',(2.245,.27,2.5),(.0,0.,1.313),77,'ff4053',.266,2.116)
 area('Amber key',(.092,-3.071,1.893),(0,.517,1.012),31,'ffe7c3',1.916,1.546)
def lane():
 mat,timer=A.mirror_tile(False)
 block('Rain-slick delivery lane',(0,8.772,-.123),(29.51,28.971,.246),mat,.008)
 rng=random.Random(155)
 block('End of street',(0,17.461,4.5),(21,.451,9.),G.basalt,.015)
 for j in range(8):
  x=j*2.384-8.323
  block('Bay window',(x,17.217,2.613),(2.106,.052,4.612),rng.choice([G.stain,G.haze,G.sable]))
  for h in [1.52,3.126,3.231,3.477,4.863]:
   block('Window divider',(x,17.129,h),(2.136,.126,.092),G.cherry,.007)
  block('Mullion',(x,17.088,2.611),(.084,.079,4.667),gold,.011)
  lamp((x+1.151,17.032,2.631),1.591)
 bokeh(11,14.269,145,.371,5.826,seed=35)
 for f in [-1,1]:
  block('Terrace',(4.721*f,6.929,4.837),(1.141,19.294,10.001),G.deco,.043)
  for i in range(7):
   y=.986+i*2.482
   block('Shop window',(4.103*f,y,1.932),(.13,2.189,3.211),G.stain,.013)
   for j in [-1,0,1]:
    block('Glazing bar',(3.996*f,y+j*1.032,1.94),(.076,.071,3.26),off,.007)
   for j in (0,1,2):
    block('Glazing bar',(3.968*f,y,2.632+j*.244),(.051,2.172,.027),bronze,.003)
   lamp((3.847*f,y+1.182,2.309),1.237)
   block('Band',(4.062*f,y,3.731),(.311,2.483,.043),rose if f<0 else aqua,.011)
   if i%2==0:
    area('Bars',(3.68*f,y,2.671),(0,y,.193),112,'ff9031' if f<0 else '2ad3ff',.493,1.713)
  for d,m in [(1.869,gold),(1.959,bronze),(.884,gold)]:
   block('Pavement band',(d*f,7.334,.001),( .013,14.66,.003),m)
  area('Floor reflection',(f*2.066,8.816,3.218),(.33,2.23,.66),134,'e70642' if f<0 else '1f99dd',.366,4.796)
 spray=A.downpour(8.,6.543,9.64,13.981,11,96,9.33,507)
 bpy.data.objects['Summer rain'].location.x=0.
 def flow(t):
  spray(t);timer.default_value=t;k(timer,'default_value')
 return flow

def customers():
 m,_=A.guide_foil(.433)
 night,_=foil('Midnight queue','after-dark.png')
 b=night.node_tree.nodes.get('Principled BSDF')
 night.node_tree.links.new(b.inputs['Base Color'].links[0].from_socket,b.inputs['Emission Color'])
 b.inputs['Emission Strength'].default_value=.684;night.cycles.emission_sampling='NONE'
 for j in range(3):
  y0=2.132+j*4.411
  area('Card line',(1.633,y0-.741,1.731),(.07,y0+.811,.782),49,'ffbb67',.181,1.744).visible_glossy=False
  area('Rim line',(-1.506,y0+.431,1.233),(.01,y0-.124,.93),46,'21e6ff',.378,2.611).visible_glossy=False
 items=[]
 # All edges coincide on the first camera axis. The tail is around the corner.
 for j in range(38):
  obj=card('Guest %02d'%(j+1),m if not j or j%3==0 else night,.846,th=.013)
  x=0.;y=.532+j*.399
  # A slight bend at the very end remains inside the foreground silhouette.
  if j>31:x=-.025*(j-31)**2;y-=.011*(j-31)**2
  obj.location=(x,y,.68);obj.rotation_euler.x=pi/2;items.append((obj,x,y))
 def move(t,travel=0):
  for j,(o,x,y) in enumerate(items):
   t0=t-.034*j
   rate=sm(.05,.873,travel)
   f=sum(exp(-((t0-m)/.076)**2) for m in [.338,.821])
   if j==0:
    o.location=(0,y-.186*f,.756-.017*f)
    o.rotation_euler=(pi/2+.244*f,0.,0.)
   else:
    a=.112*sin(t0*7.7+.71*j)*rate
    skew=rate*(.146*sin(4.736*t0)*sin(j)+.611*sm(14.,21.,j))
    o.location=(x+.072*sin(.963*j)*rate-.272*max(0,j-14)*rate,y+.062*rate*sin(t*4.684+j*.77)-.106*max(0,j-14)*rate,.672+.443*abs(a))
    o.rotation_euler=(pi/2,a,-skew)
   k(o,'rotation_euler','location')
 return move
def shutter():
 base=empty('Bolt',(0,-.051,1.613),rot=(pi/2,0,0))
 rounded('Lock case',(0,0,0),1.189,.193,.09,.039,G.cherry,.013,base)
 rectwire('Case',(0,0,.031),1.132,.157,.071,.006,gold,base)
 for s in (-1,1):
  cyl('Keeper',(s*.379,0,.093),.073,.189,bronze,.007,(0,pi/2,0),base)
  for j in [-1,1]:
   cyl('Ferrule',(s*.381+j*.074,0,.093),.076,.018,pale,.003,(0,pi/2,0),base)
 arm=empty('Slide',parent=base)
 cyl('Bolt',(.013,0,.091),.048,.799,pale,.007,(0,pi/2,0),arm)
 cyl('Grip',(.042,0,.164),.052,.147,gold,.011,par=arm)
 oval('Top',(.042,0,.256),(.084,.084,.056),pale,arm)
 cyl('Jewel',(.042,0,.301),.044,.021,reds,.008,par=arm)
 def shut(t):
  f=sm(1.412,1.589,t);x=max(0.,t-1.589)
  arm.location.x=-.221+.267*f-.018*exp(-22*x)*sin(47*x);k(arm,'location')
 return shut
def stage(exterior=True):
 palette();turn=sign();entrance();bolt=shutter()
 if exterior:flow=lane()
 else:
  block('Dark street',(0,8.6,2.17),(17,.231,12.873),G.basalt)
  bokeh(5.831,3.841,123,-1.49,4.13,seed=313)
  flow=lambda t:None
 return turn,flow,bolt
def axes(t):
 v=sm(-.668,2.641,t)
 return Vector((0,-4.416+.347*v,1.319-.092*v)),Vector((0,.036,1.448-.084*v)),Vector((0,.053+.489*sm(.019,.986,t),1.917-.966*v))
def nope_knock():
 turn,flow,bolt=stage();march=customers()
 def move(t):
  turn(-.51);flow(t);bolt(-.1);march(t)
  a,b,c=axes(t)
  lens(a,b,35.26,.471,c,roll=1.382-1.382*sm(-.891,2.17,t))
 animate(71/30,move)
def nope_queue():
 turn,flow,bolt=stage();march=customers()
 def move(t):
  u=sm(.079,1.926,t);v=sm(.0,1.369,t);w=sm(1.226,2.286,t)
  turn(-.51);flow(t+71/30);bolt(-.1);march(t+71/30,u)
  a,b,c=axes(71/30)
  eye=path(a,(.783,.364,1.141),v)+Vector((1.531*w,-.024*w,1.732*w))
  aim=path(b,(.0,1.822,.813),v)+Vector((-.341*w,1.749*w,.068*w))
  lens(eye,aim,35.26-13.913*u-1.163*w,.471+.524*w,path(c,(0,2.019,.827),u),roll=-3.782*sin(u*pi)+1.466*w)
 animate(78/30,move)
def nope_answer():
 turn,flow,bolt=stage();march=customers()
 def move(t):
  u=sm(-.426,1.387,t);w=sm(1.431,3.163,t);e=max(0,t-1.589);j=.021*sin(e*29)*exp(-e*14.877)
  turn(t);bolt(t);march(5+t,.0);flow(5+t)
  lens((.477-.678*u+.312*w,-4.487+.301*u+.245*w,2.397-.335*u+.138*w),(.01,0,1.524-.094*u-.019*w+j),30.563+.56*w,.228+.163*u,(0,-.113,2.164),roll=4.903-6.893*u+1.54*w)
 animate(87/30,move)
