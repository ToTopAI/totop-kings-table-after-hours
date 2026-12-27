"""The House Pour • a brass referral machine assembled inside King's Table.
The glass is a visual metaphor. Actual rules are set in the English copy and spoken track.
"""
from atelier import *
from club import drinkshelf,chandelier,cabinet_scene
from jewels import diamond,foil,card,flourish
framemap=dict(dial=114,code=112,order=96,fees=189,cut=111,review=106)
def clock(shot):return framemap[shot]/FPS
def decor():
 global petrol,oxide,frame,face,onyx2,lit,low,shadow,brass,buff,bead,wheel,cerulean,copper,ebony
 petrol=lacquer('Guilloché petrol','011217','084045',(2.621,4.432,2.137),.26)
 oxide=surface('Brunswick green','022123',.224,.21,.39)
 frame=alloy('Aged alloy','a96323',.272,.916)
 face=alloy('Brushed gold','f4b057',.321,.832,.126)
 brass=surface('Gilded markers','ffc159',.753,.229,.229,'ffb94d',.672)
 buff=surface('Typing ink','ffe2a3',.319,.36,.093,'ffe9c1',.811)
 low=emission('Aperture','ff950e',2.364);lit=emission('Refraction','ffd481',6.91)
 cerulean=emission('Control jewel','04ffc9',3.073)
 copper=alloy('Copper pipes','c27139',.197,.984)
 bead=surface('Lacquer bead','64000b',.411,.241,.784,'fa122f',.491)
 shadow=surface('Dark gaskets','06050a',.161,.539,.017)
 wheel=lacquer('Ebonite','12020b','400610',(2.,7.,.48),.257)
 ebony=lacquer('Macassar','050613','45200b',(1.23,3.17,2.612),.211)
 onyx2=marble('Apatite','040711','613a1e')
def saloon(back=True,y=5.88,z=-.55):
 decor()
 stage_world(.146)
 if back:
  cabinet_scene(y=y,z=z,seed=27)
  chandelier((2.731,3.86,2.526),.541)
  for s in [-1,1]:
   lamp((s*2.708,2.868,1.258),1.693)
   point('Honey',(s*2.415,2.772,1.386),22.,'ff762e',.127)
  bokeh(5.5,3.63,77,.592,3.755,seed=23)
 else:
  curtains((0,3.951,-1.173),18.531,8.69,deep,folds=33,d=.231)
  bokeh(6.01,2.705,91,-.224,4.713,seed=717)
  for s in [-1,1]:
   lamp((s*1.716,1.334,1.101),1.974)
   area('Velvet',(s*2.214,2.213,.71),(s*1.983,3.886,1.822),54,'ff4168',1.489,1.038)
 block('Black marble counter',(0,0,-.224),(14.631,6.21,.445),onyx2,.061)
 for i in range(4):
  y=-2.941+i*.087
  block('Bar gold',(0,y,-.002),(13.71,.019,.004),gold,.001)
def softbox(z=1.083,amp=1.):
 area('Long strip',(-2.716,-1.367,2.167),(0,.187,z),109*amp,'ffca83',.438,3.091)
 area('Cool edge',(2.416,-.927,1.736),(0,0,z),84*amp,'55ddff',.396,2.821)
 area('Gold rim',(1.458,2.697,1.771),(0,0,z),89*amp,'ff9e3d',.447,3.241)
 area('Warm top',(-.192,.111,3.989),(0,0,z),104*amp,'ffd896',1.883,1.612)
 area('Violet fill',(-.477,-3.236,z+.396),(0,0,z),40*amp,'a6beff',1.779,1.077)
def rivet(parent,loc,r=.037,m=None,n=0):
 cyl('Fastener',loc,r,.024,m or gold,.004,par=parent,res=14)
 block('Slot',(loc[0],loc[1],loc[2]+.0122),(r*1.46,r*.213,.0018),shadow,.0003,(0,0,n*.782+.157),parent)
def bearing(par,x,y,z,r):
 cyl('Jet',(x,y,z),r,.046,bronze,.012,par=par)
 ring('Tube collar',(x,y,z+.018),r*.61,.01,pale,par,res=36)
 cyl('Fitting',(x,y,z+.027),r*.4,.032,bead,.01,par=par)
def pipe(par,pts,r=.048,m=None,smooth=True):
 return tube('Pipe',pts,r,m or copper,par,bez=smooth,res=4)
def plinth(loc,r,par=None):
 base=empty('Plinth',loc,par)
 lathe('Foot',(0,0,0),[(r*.94,0),(r*.997,.018),(r,.091),(r*.967,.117),(r*.921,.128),(r*.917,.169),(r*.886,.197),(r*.869,.239)],petrol,88,par=base)
 for rr,z,b,m in [(1.,.023,.017,frame),(.976,.11,.012,pale),(.927,.147,.006,gold),(.874,.221,.015,brass)]:
  ring('Band',(0,0,z),r*rr,b,m,base)
 cyl('Inlay',(0,0,.241),r*.823,.009,onyx2,.002,par=base,res=76)
 return base
def dial():
 root=empty('The commission dial',(0,-.042,1.318),rot=(pi/2,0,0))
 lathe('Instrument housing',(0,0,0),[(.806,-.313),(.933,-.261),(.975,-.182),(.981,-.062),(.996,.032),(.959,.084),(.905,.122),(.841,.108),(.816,.06)],petrol,144,par=root)
 cyl('Bezel',(0,0,.124),.937,.108,bronze,.024,par=root,res=128)
 cyl('Face',(0,0,.184),.849,.026,oxide,.003,par=root,res=128)
 for r,z,b,m in [(1.,-.084,.013,frame),(.998,.015,.021,gold),(.964,.084,.017,pale),(.933,.126,.022,frame),(.9,.163,.018,gold),(.868,.164,.019,pale),(.836,.172,.04,frame),(.809,.199,.007,low),(.787,.203,.003,brass),(.722,.203,.003,face),(.493,.203,.005,face),(.471,.203,.0025,pale),(.412,.205,.006,gold)]:
  ring('Turned brass',(0,0,z),r,b,m,root,res=112)
 for j in range(8):
  a=j*tau/8+.147
  rivet(root,(.933*cos(a),.933*sin(a),.12),.032,pale,j)
 for j in range(66):
  a=j*tau/66
  oval('Bead',(.88*sin(a),.88*cos(a),.167),.016,face,root,10)
 # Full 0 to 100 scale, with a running lamp for each two-point increment.
 leds=[]
 for j in range(51):
  a=rad(-121.5+4.86*j)
  b= .682 if j%5==0 else .696
  m=brass if j%5==0 else gold
  block('Graduation',(b*sin(a),b*cos(a),.208),(.017 if j%5==0 else .006,.107 if j%5==0 else .046,.012),m,.002,(0,0,-a),root,segments=2)
  if j<=15:
   led=oval('Running light',(.755*sin(a),.755*cos(a),.218),.0138,cerulean,root,12)
   leds.append(led)
  if j%5==0:
   text3(str(j*2),(.56*sin(a),.56*cos(a),.207),.092,brass if j==15 else buff,'sans',root,(0,0,-a),.001,.0003,1.0)
 # Center medallion
 cyl('Medallion',(0,0,.231),.451,.064,enamel,.021,par=root,res=90)
 ring('Rim',(0,0,.264),.421,.011,pale,root)
 ring('Hairline',(0,0,.27),.393,.0038,gold,root)
 text3('30%',(0,.017,.268),.329,brass,'sans',root,(0,0,0),.006,.0019,1.0,width=.633)
 for s in [-1,1]:
  tube('Divider',[(s*.039,-.158,.272),(s*.272,-.158,.272,.2)],.0045,gold,root)
 diamond('Gauge jewel',(0,-.158,.279),.022,root)
 art=artfan((0,.184,.271),.147,root,gold,brass,steps=9)
 art.rotation_euler.x=-pi/2;art.scale.x=1.314
 text3('REFERRAL',(0,-.566,.212),.107,brass,'cinzel',root,(0,0,0),.004,.001,1.094,width=.646)
 text3('PROGRAM',(0,-.674,.212),.079,buff,'sans',root,(0,0,0),.002,.0006,1.286,width=.428)
 for s in [-1,1]:
  bearing(root,s*.523,-.428,.213,.047)
 hand=empty('Ruby needle',(0,0,.205),root)
 v=[(-.042,.742,.049),(-.04,.781,.049),(0,.808,.049),(.04,.781,.049),(.042,.742,.049),(0,.629,.049)]
 n=mesh('Needle',v,[(5,4,3,2,1,0)],bead,parent=hand)
 sol=n.modifiers.new('Solid','SOLIDIFY');sol.thickness=.014
 tube('Pointer outline',v,.0048,pale,hand,True,res=2)
 oval('Needle gem',(0,.749,.05),(.019,.019,.009),lit,hand,12)
 return root,hand,leds
def gasworks():
 plinth((0,0,.0),1.165)
 block('Lower housing',(0,.101,.497),(1.627,1.145,.617),petrol,.072)
 for s in [-1,1]:
  x=1.156*s
  for j in range(3):
   X=x+j*.097*s
   pipe(None,[(X,.252,.081),(X,.252,1.341+.22*j),(X-.168*s,.283,1.691+.213*j),(.486*s,.277,1.873+.21*j),(.194*s,.162,1.859+j*.211)],.041 if j else .074,copper)
  for z in [.517,1.083]:
   cyl('Union',(x,.252,z),.088,.155,gold,.008,res=8)
  cyl('Column',(s*1.487,.042,1.352),.061,2.477,low,.008)
  for z in [.142,.359,2.97-.49,2.583]:cyl('End cap',(s*1.487,.042,z),.098,.091,gold,.013,res=14)
 for i in range(9):
  x=(i-4)*.156
  cyl('Rib',(x,-.493,.531),.031,.394,frame,.004,res=12)
 plaque=empty('Title plate',(0,-.547,.529),rot=(pi/2,0,0))
 rounded('Gold plate',(0,0,0),1.47,.312,.046,.036,bronze,.01,plaque)
 rounded('Enamel plate',(0,0,.03),1.441,.278,.037,.031,enamel,.005,plaque)
 rectwire('Pinstripe',(0,0,.052),1.389,.236,.021,.005,gold,plaque)
 for s in [-1,1]:rivet(plaque,(s*.629,0,.057),.019,gold,s)
 text3('REFERRAL PROGRAM',(0,0,.054),.121,brass,'sans',plaque,(0,0,0),.0023,.0009,1.112,width=1.129)
def house_dial():
 saloon(False);gasworks();root,hand,leds=dial();softbox(1.39,.787)
 area('Highlight',(1.038,-1.294,2.609),(0,0,1.141),26,'ffd691',1.613,.13)
 def move(t):
  u=sm(-.339,2.771,t);v=sm(1.277,4.022,t);recoil=max(0,t-.531)
  angle=-118.5+69.9*sm(-.149,.573,t)+9.61*exp(-5.885*recoil)*sin(19.*recoil)
  for j,o in enumerate(leds):
   o.scale=(.0138*(.004+.996*sm(j*.031-.041,j*.031+.065,t)),)*3;k(o,'scale')
  hand.rotation_euler.z=-rad(angle);k(hand,'rotation_euler')
  d=3.806+.629*u+.383*v
  yaw=-.372+.491*u+.131*v
  target=(0,-.236,1.38+.223*v)
  eye=(d*sin(yaw),-d*cos(yaw)-.238,1.534+.522*u-.215*v)
  lens(eye,target,40.18,.162+.111*u,(0,-.291,1.41),roll=-8.91+11.873*u-2.314*v)
 animate(clock('dial'),move)

def drum_keys(root=None):
 # Enamel letter keys, phased with the stamp's detents.
 keys=[]
 for i,s in enumerate("KINGSTABLE"):
  x=(i-4.5)*.168
  holder=empty("Key "+s,(x,-.562,.334),root,(rad(26),0,0))
  cyl("Shank",(0,0,.009),.026,.147,gold,.003,par=holder,res=18)
  cyl("Keycap",(0,0,.089),.073,.045,gold,.006,par=holder,res=30)
  ring("Lip",(0,0,.119),.067,.007,face,holder,res=32)
  cyl("Onyx",(0,0,.112),.066,.012,oxide,.002,par=holder,res=30)
  text3(s,(0,0,.122),.093,buff,'cinzel',holder,(0,0,0),.0023,.0005)
  keys.append(holder)
 return keys
def printer():
 # A carriage with an actual opening. The foil ticket feeds between polished rollers.
 root=empty('The print room')
 block('Printer foot',(0,.033,.16),(2.637,1.563,.319),petrol,.048,par=root)
 block('Drip tray',(0,.031,.126),(2.683,1.584,.06),frame,.029,par=root)
 for s in [-1,1]:
  y=s*.251
  block('Carriage',(0,y,.476),(2.199,.312,.362),petrol,.031,par=root)
  block('Embossed lining',(0,y*.876,.664),(2.171,.234,.065),gold,.018,par=root)
  cyl('Registration bar',(0,s*.135,.736),.081,2.103,frame,.007,(0,pi/2,0),root,res=44)
  for j in range(-4,5):
   ring('Section',(j*.217,s*.135,.736),.082,.006,pale,root,rot=(0,pi/2,0),res=24)
  x=s*1.14
  block('Sides',(x,.0,.578),(.251,.859,.616),petrol,.052,par=root)
  for h,b,m in [(.39,.067,bronze),(.766,.044,gold),(.827,.009,pale)]:block('Band',(x,.0,h),(.261,.879,b),m,min(.009,.31*b),par=root)
  rivet(root,(x,-.286,.891),.044,face,1+s)
  lathe('Cap',(x,.149,.882),[(.082,0),(.088,.027),(.079,.043),(.049,.077),(.04,.106)],gold,28,par=root)
  oval('Control bead',(x,.149,1.008),(.061,.061,.081),bead,root)
  pipe(root,[(x,.358,.637),(x+.196*s,.744,1.442),(x+.218*s,1.035,1.859),(x+.739*s,1.232,1.891)],.035)
  for j in range(4):cyl('Reed',(x-.058+.04*j,-.446,.561),.012,.277,gold,par=root,res=10)
 keys=drum_keys(root)
 block('Keyboard surround',(0,-.531,.307),(1.926,.327,.064),ebony,.021,(rad(23),0,0),root)
 for i,w in enumerate([2.415,2.337]):rectwire('Scroll',(0,.017,.323),w,1.407-.071*i,.044,.008 if i else .011,bronze,root)
 return root,keys
def ticket(par=None,copy=('REFERRAL','CODE'),font='cinzel'):
 root=empty('A personal code',(0,0,0),par,rot=(pi/2,0,0))
 g=Shader('Cotton rag paper','ecc895',.034,.632,.017)
 v=g.coord();n=g.noise(v,176,4,.17)
 g.p('Base Color',g.mix(g.remap(n,.231,.711),'b88846','fff4cc'))
 g.bump(n,.226,.00111)
 ink=surface('Deep wine ink','360617',.153,.421)
 rounded('Gilt ticket',(0,0,0),1.842,1.293,.073,.015,frame,.003,root)
 rounded('Face',(0,0,.011),1.812,1.26,.068,.013,g.m,.003,root)
 for i,(r,b,m) in enumerate([(0,.006,frame),(.033,.0032,ink),(.092,.006,ink)]):
  rectwire('Border',(0,0,.023),1.741-r,1.182-r,.066-.041*i/2,b,m,root)
 for s in [-1,1]:
  for j in [-1,1]:
   x=s*.723;y=j*.423
   o=artfan((x,y,.0191),.119,root,frame,face,ang=pi*.523,steps=5)
   o.rotation_euler=(-pi/2,0,atan2(s,-j))
  tube('Divider',[(s*.051,-.292,.023),(s*.481,-.292,.023,.031)],.0067,frame,root)
 for j,(s,y,w) in enumerate([('KING’S TABLE',.382,.848),(copy[0],.113,1.312),(copy[1],-.136,.796)]):
  text3(s,(0,y,.023),.205,ink if j else frame,'cinzel' if not j else font,root,(0,0,0),.0018,.0004,1.128,width=w)
 diamond('Ticket ruby',(0,-.297,.026),.031,root)
 # Perforations punched into the foot of the ticket.
 for i in range(28):
  x=(i-13.5)*.049
  cyl('Punch',(x,-.444,.021),.009,.003,frame,.0003,par=root,res=12)
 return root
def house_code():
 saloon();softbox(.897,.749)
 root,keys=printer();o=ticket()
 strip=area('Hot press glint',(.0,-.432,1.232),(.0,0.,1.114),4.411,'ffd679',1.617,.027)
 def move(t):
  u=sm(-.197,2.982,t);rise=sm(.219,.761,t);eject=sm(1.075,1.702,t);fly=sm(2.944,3.971,t)
  h=.153+.562*rise+.731*eject+.48*fly
  h+=sum(.041*sin(44.*max(0,t-j))*exp(-9*max(0,t-j)) for j in [.741,1.693])
  o.location=(1.716*fly,-.044-.342*fly,h)
  o.rotation_euler=(pi/2-.079*fly,.028*(1.-eject)+.013*eject-.299*fly,-.46*fly)
  k(o,'location','rotation_euler')
  for j,cap in enumerate(keys):
   press=sum(exp(-((t-j*.062-q)/.087)**2) for q in [.069,.979])
   cap.location.z=.337-.054*press;k(cap,'location')
  strip.data.energy=4.517-4.374*eject;k(strip.data,'energy')
  d=4.278+.955*u-.68*fly;angle=.447-.786*u+.448*fly
  eye=(sin(angle)*d,-cos(angle)*d,2.647-.841*u+.361*fly)
  tar=(.0+.674*fly,.0,.786+.411*rise+.421*eject)
  lens(eye,tar,38.573+3.116*u,.167+.137*eject,(0,-.124,.673+.741*eject),roll=-4.417+6.441*u+8.996*fly)
 animate(clock('code'),move)

def cellar():
 global crystal,liquor,spark,foam,liquid,fxglass,topaz,brassline
 # Thin optical shells and a separate, shaped meniscus. Coloured absorption
 # gives the amber its body while letting the back lights read as highlights.
 def medium(name,c,tr,rough,ior,emit,amp,dist=0.):
  g=Shader(name,c,0.,rough,.125,emit,amp,tr,ior)
  g.p('Coat Roughness',.05)
  if dist>0:
   a=g.node('VolumeAbsorption');g.set(a,'Color','ff7e18');g.set(a,'Density',dist);g.set(g.out,'Volume',a.outputs[0])
  g.m.cycles.emission_sampling='NONE'
  return g.m
 crystal=medium('Lead glass','fbfdfd',1.,.033,1.462,'ffe0b6',.009)
 liquor=medium('Golden amber','ffc444',.966,.038,1.342,'ff8104',.082,1.32)
 liquid=medium('Liquid stream','ffd442',.949,.029,1.332,'ff9e0b',.262,.471)
 topaz=medium('Charged capillary','ff9f35',.296,.072,1.341,'ff9414',1.363)
 fxglass=medium('Glass tube','bcd4df',.853,.062,1.35,'4c6880',.03)
 spark=surface('Gold bubbles','fdc458',.663,.11,.36,'ffcd5e',.95)
 foam=surface('White horses','ffbb68',.226,.203,.351,'ffb125',.413,trans=.348)
 brassline=surface('Etched line','ffdc84',.632,.349,.036,'ffbf59',.492)
 scene.cycles.transmission_bounces=10
 scene.cycles.max_bounces=10
 scene.cycles.glossy_bounces=4
 scene.cycles.sample_clamp_indirect=3.6
 scene.cycles.blur_glossy=.329
def liquid_fill(origin,r,h,dur,level,flow,detail=0):
 # Flow is the strength of the incoming jet. A second, independent function
 # controls the volume in the vessel. The top ripples as it rises or drains.
 import numpy as np
 N=64 if detail else 52
 rr=[0.,.024,.054,.1,.171,.249,.333,.42,.51,.61,.72,.824,.9,.951,.981,1.]
 ang=np.arange(N)*tau/N
 xx=np.cos(ang);yy=np.sin(ang)
 R=np.asarray(rr[::-1])[:,None]*r
 x=R*xx[None,:];y=R*yy[None,:]
 z0=np.zeros(N)
 def surface_pts(t):
  L=max(.0025,h*level(t));p=flow(t)
  # Radial packets emitted from the impact point; a slow tilt appears after the pour.
  d=np.sqrt((x-.038*math.cos(9.1*t))**2+(y-.031*math.sin(7.21*t))**2)
  amp=min(1,L/.127)
  meniscus=.023*(R/r)**22
  ripple=.012*np.sin(51*d-29*t)*np.exp(-2.17*d)+.008*np.cos(13*y+6.89*t+3.08*x)
  splash=.054*np.sin(34*d-2.15)*np.exp(-6.83*d)
  S=L+amp*(meniscus+.006*np.sin(5.57*t+x*9.)*np.cos(6*y-7.213*t)+p*(ripple+splash+.022*np.sin(4.76*t)*x/r))
  vertices=np.stack((x,y,S),axis=2)
  base=np.stack((xx*r,yy*r,z0),axis=1)
  return np.vstack([base,vertices.reshape(-1,3)])
 faces=[tuple(reversed(range(N)))]
 for j in range(len(rr)):
  for k1 in range(N):
   m=j*N+k1;l=j*N+(k1+1)%N
   faces.append((m,l,l+N,m+N))
 o=mesh('Free surface',surface_pts(0),faces,liquor,loc=origin,smooth=True)
 o.data.polygons[0].use_smooth=False
 deformation(o,surface_pts,dur,step=2,label='Fill')
 # Gold specks follow rising bubbles and the moving free surface.
 rng=random.Random(237)
 motes=[];spatter=[]
 for j in range(27 if not detail else 45):
  q=rng.uniform(.115,.914);a=rng.uniform(-pi,pi)
  r0=rng.uniform(.0026,.0108)
  o=oval('Bubble',origin,r0,spark if j%4 else foam,res=10)
  motes.append((o,r*q*cos(a),r*q*sin(a),r0,rng.uniform(.217,.594),rng.random()))
 for j in range(23):
  q=rng.random();a=rng.uniform(0,tau)
  r0=rng.uniform(.004,.017)
  o=oval('Splash',origin,r0,liquid if j%4 else spark,res=10)
  spatter.append((o,q,a,r0,rng.uniform(.061,.194),rng.uniform(.134,.314)))
 def move(t):
  L=h*level(t);f=flow(t);amp=sm(.003,.151,L)
  for o,x1,y1,rr1,rate,p0 in motes:
   a=(p0+t*rate)%1.;s=rr1*amp*sm(.0,.086,a)*(1-sm(.83,1.,a))
   o.location=Vector(origin)+Vector((x1+.004*sin(t*17),y1+.006*cos(t*13),L*a))
   o.scale=(s,s,s*1.131);k(o,'location','scale')
  for o,q,a,r0,H,dt in spatter:
   s=(q+t/dt)%1.
   R0=(.034+.214*s)*f
   o.location=Vector(origin)+Vector((R0*cos(a),R0*sin(a),L+f*H*4*s*(1-s)))
   k1=r0*sin(pi*s)*amp*f
   o.scale=(k1,k1,k1*(.87+1.64*abs(.5-s)));k(o,'location','scale')
 return move
def jet_stream(x,y,z,base,r,start,stop,level,duration,mat=None):
 # Accelerating sheet. The lower end catches the rising surface.
 n=46;segments=16
 def path(t):
  u=clamp((t-start)/.414);d=clamp((t-stop)/.312)
  bottom=max(base+.001,level(t)-.019)
  hi=mix(z,bottom,d*d);lo=mix(z,bottom,u*u)
  rad0=r*max(.0005,sm(start-.021,start+.167,t)*(1.-sm(stop,stop+.328,t)))
  verts=[]
  for i in range(n+1):
   a=i/n;Z=mix(lo,hi,a)
   s=(z-Z)
   cx=x+.01137*s*cos(14.262*t-8.27*s)+.00831*s*sin(9.18*t+4.99*s)
   cy=y+.01214*s*sin(12.192*t-7.146*s)
   radius=rad0*(1+.058*sin(t*27.-s*22.31)+.044*sin(t*19.-s*16.1))*(1.+1.12*s)**(-.241)
   radius*=1+.334*(1-a)**12+.147*a**7
   for j in range(segments):
    phi=tau*j/segments
    r2=radius*(1.+.081*sin(3*phi+s*8.711+t*7.1)+.051*sin(5*phi+s*17-t*13.66))
    verts.append((cx+r2*cos(phi),cy+r2*sin(phi),Z))
  return verts
 faces=[]
 for i in range(n):
  for j in range(segments):
   a=i*segments+j;b=i*segments+(j+1)%segments
   faces.append((a,b,b+segments,a+segments))
 faces+=[tuple(reversed(range(segments))),tuple(n*segments+j for j in range(segments))]
 o=mesh('Accelerating jet',path(0),faces,mat or liquid,smooth=True)
 deformation(o,path,duration,step=1,label='Pour')
 return o
def tap(loc,scale=1.):
 x,y,z=loc
 pivot=empty('Tap',loc);pivot.scale=(scale,)*3
 pipe(pivot,[(0,0,.119),(0,0,.396),(0,.062,.547),(0,.21,.646),(0,1.34,.661),(0,1.46,.5),(0,1.46,-z/scale+.14)],.121,frame)
 lathe('Nozzle',(0,0,0),[(.082,0),(.103,.022),(.108,.11),(.161,.141),(.164,.193),(.146,.223),(.147,.272),(.166,.286),(.163,.344),(.136,.376)],gold,48,par=pivot,flutes=18,depth=.034)
 for h,q,b,m in [(.016,.101,.007,brass),(.111,.116,.019,bronze),(.174,.161,.013,brass),(.222,.158,.016,bronze),(.338,.163,.012,pale)]:
  ring('Spout ring',(0,0,h),q,b,m,pivot,res=44)
 for h in [.419,.687,.859,1.252]:
  cyl('Collar',(0,h,.661),.151,.082,bronze,.009,(pi/2,0,0),pivot,res=16)
  ring('Seal',(0,h-.041,.661),.148,.007,pale,pivot,rot=(pi/2,0,0),res=32)
 cyl('Stem',(0,.432,.814),.068,.476,frame,.012,par=pivot)
 handle=empty('Porcelain handle',(0,.432,1.04),pivot)
 ring('Wheel grip',(0,0,0),.34,.053,wheel,handle)
 for n in range(4):
  a=n*pi/2
  tube('Spoke',[(0,0,0),(.34*cos(a),.34*sin(a),0)],.023,gold,handle)
 bearing(handle,0,0,.0,.116)
 for h,q in [(.162,.278),(.214,.246),(.448,.178),(.601,.164)]:
  cyl('Pedestal',(0,1.46,h-z/scale),q,.083,brass,.014,par=pivot,res=36)
 return handle
def gauge(loc=(0,0,0),short=False):
 # A hollow graduated vessel, with thickness at both the mouth and the foot.
 x,y,z=loc
 plinth(loc,.806)
 pr=[(.412,.252),(.497,.268),(.534,.296),(.541,.34),(.541,1.931),(.536,1.958),(.512,1.966),(.505,1.951),(.502,.426),(.486,.389),(.423,.366),(.317,.363)]
 lathe('Measuring glass',loc,pr,crystal,104)
 for z0,r,b,m in [(.289,.544,.03,face),(.315,.543,.023,gold),(.388,.545,.018,bronze),(.456,.541,.006,gold),(1.717,.541,.003,brassline),(1.871,.541,.012,face),(1.93,.544,.022,pale)]:
  ring('Turned rim',(x,y,z+z0),r,b,m,res=102)
 # Original order amount indicated by one unbroken line
 for j in range(21):
  z1=z+.389+(1.718-.389)*j/20
  for s in [-1,1]:
   w=.164 if j%2==0 else .079
   pts=[(x+.544*sin(s*(.539+i*w/6)),y-.544*cos(s*(.539+i*w/6)),z1) for i in range(7)]
   tube('Graduations',pts,.005 if j%2==0 else .0032,brassline,res=1)
 for s in [-1,1]:
  cyl('Brace',(x+.49*s,y+.305,z+1.051),.027,1.729,gold,.005,res=18)
  for h in [.308,.419,1.797,1.842]:
   cyl('Union',(x+.49*s,y+.305,z+h),.042,.055,bronze,.004,res=16)
 label=empty('Basis',(x,y-.791,z+.124),rot=(pi/2,0,0))
 rounded('Plate',(0,0,0),.788,.19,.026,.027,bronze,.007,label)
 rounded('Porcelain',(0,0,.017),.762,.16,.02,.016,enamel,.002,label)
 text3('ORDER',(0,0,.029),.11,brass,'cinzel',label,(0,0,0),.002,.0007,1.194,width=.492)
 for s in [-1,1]:rivet(label,(s*.332,0,.021),.013,pale)
 return label
def liquid_stage(y=5.987):
 saloon(True,y,-.271)
 for light in scene.objects:
  if light.type=='LIGHT' and light.location.y>1.5:light.data.energy*=.305
 for mt in bpy.data.materials:
  if mt.name.startswith('Marigold backlight'):
   m=next((o for o in mt.node_tree.nodes if o.type=='EMISSION'),None)
   if m:m.inputs['Strength'].default_value=.349
 cellar()
 softbox(1.167,.512)
 # Long bright strips and negative fill on each side of the cylindrical glass.
 for s in [-1,1]:
  block('Negative fill',(s*1.964,.304,1.632),(.061,1.141,3.331),jet,.022)
  area('Back edge',(s*.812,.973,1.217),(.021,.046,.911),13.1,'ff9224' if s<0 else 'ffcd71',.119,2.11)
 # Black reflector, two strips. The curved vessel picks up a narrow warm reflection.
 block('Flag',(.0,2.181,1.354),(1.693,.094,3.928),jet,.03).visible_camera=False
 for s in [-1,1]:
  area('Gold ribbon',(.482*s,1.412,1.093),(.0,.0,.892),4.66,'ffca65',.028,2.192)
 for lampob in scene.objects:
  if lampob.type=='LIGHT' and lampob.location.y>.41:lampob.visible_transmission=False
 scene.view_settings.exposure=-.344
def house_order():
 dur=clock('order');liquid_stage()
 gauge();cap=tap((0,0,2.484))
 level=lambda t:.003+.997*sm(.511,2.79,t)
 flow=lambda t:sm(.458,.596,t)*(1-sm(2.65,3.265,t))
 wets=liquid_fill((0,0,.368),.497,1.348,dur,level,flow,1)
 jet_stream(0,0,2.487,.369,.053,.083,2.54,lambda t:.368+level(t)*1.348,dur)
 def move(t):
  u=sm(-.221,2.96,t);q=sm(.166,1.55,t)
  cap.rotation_euler.z=1.181*sm(-.228,.131,t)-1.333*sm(2.172,2.614,t);k(cap,'rotation_euler')
  wets(t)
  d=2.781+1.796*u;a=.538-.754*u
  eye=(sin(a)*d,-cos(a)*d,2.661-.846*q+.291*u)
  target=(0,0,1.942-1.131*q+.463*sm(.978,2.771,t))
  lens(eye,target,43.-2.385*u,.219+.094*u,(0,-.176,.167+target[2]),roll=6.77-9.116*u)
 animate(dur,move)

def siphons():
 # Liquid progresses through two glass capillaries. The left fraction is deliberately
 # unnumbered because the transaction charge varies with the order.
 mechanisms=[]
 for s in [-1,1]:
  z0=1.386 if s<0 else 1.251
  pts=[(s*.476,0,z0),(s*.728,0,z0),(s*.911,0,z0-.011),(s*1.056,0,z0-.067),(s*1.131,0,z0-.171),(s*1.142,0,z0-.297),(s*1.142,0,.408),(s*1.109,0,.247),(s*1.052,0,.181),(s*.994,0,.14),(s*.732,0,.14)]
  c=pipe(None,pts,.061,fxglass)
  g=pipe(None,pts,.0517,topaz)
  if hasattr(g.cycles,'use_motion_blur'):g.cycles.use_motion_blur=False
  for z,x in [(z0,.589),(.14,.869)]:
   cyl('Outlet',(x*s,0.,z),.097,.167,frame,.009,(0,pi/2,0),res=12)
   for n in [-1,1]:
    ring('Union',(x*s+.057*n,0,z),.089,.011,pale,rot=(0,pi/2,0),res=24)
  for z in [.32,.463,z0-.312]:
   cyl('Mount',(s*1.141,0,z),.088,.049,bronze,.006,res=16)
  croot=empty('Tally',(s*1.081,-.107,.644),rot=(pi/2,0,0))
  cyl('Counter seal',(0,0,0),.236,.107,bronze,.026,par=croot)
  cyl('Inscription',(0,0,.064),.202,.036,oxide,.009,par=croot)
  ring('Marker',(0,0,.066),.202,.014,gold,croot)
  text3('FEES' if s<0 else '10%',(0,0,.091),.117,buff,'bold',croot,(0,0,0),.002,.00044,1.08,width=.304)
  valve=empty('Siphon valve',(s*.829,-.031,z0),rot=(pi/2,0,0))
  cyl('Mount',(0,0,.0),.079,.169,bronze,.008,par=valve,res=18)
  ring('Control',(0,0,.093),.126,.022,wheel,valve,res=44)
  for k0 in range(4):
   a=pi*k0/2
   tube('Web',[(.017*cos(a),.017*sin(a),.073),(.126*cos(a),.126*sin(a),.092)],.013,face,valve,res=2)
  rivet(valve,(0,0,.106),.041,gold,s)
  ring('Ferrule',(0,0,.101),.049,.009,gold,valve,res=24)
  light=point('Signal',(s*.892,-.368,1.003),1.4,'ffb542',.202);light.visible_glossy=False
  glint=ring('Pilot',(0,0,.074),.187,.006,lit,croot,res=48)
  mechanisms.append((g,valve,light,glint))
 def move(t):
  for j,(o,handle,light,glint) in enumerate(mechanisms):
   delay=.307+2.212*j;x=t-delay
   f=sm(.0,1.291,x);g=sm(.769,1.963,x)
   o.data.bevel_factor_end=.001+.999*f;o.data.bevel_factor_start=.999*g
   k(o.data,'bevel_factor_end','bevel_factor_start')
   handle.rotation_euler.y=(1-j*2)*(.079+1.445*sm(-.163,.228,x)-1.414*sm(.663,1.265,x))
   k(handle,'rotation_euler')
   light.data.energy=7.382*sm(.044,.231,x)*(1-sm(1.217,1.869,x));k(light.data,'energy')
   glint.location.z=.011+.094*sm(.136,.317,x);k(glint,'location')
 return move
def house_fees():
 dur=clock('fees');liquid_stage()
 gauge();tap((0,0,2.484))
 meter=siphons()
 level=lambda t:1.-.083*sm(.254,1.776,t)-.10*sm(2.578,4.218,t)
 flow=lambda t:.263+.57*(exp(-((t-1.267)/.363)**2)+exp(-((t-3.559)/.779)**2))
 fluid=liquid_fill((0,0,.368),.497,1.348,dur,level,lambda t:0.,0)
 def move(t):
  fluid(t);meter(t)
  u=sm(-.83,2.54,t);v=sm(1.479,3.28,t);w=sm(3.852,6.624,t)
  yaw=-.472+.391*u+.514*v-.532*w
  d=4.116+1.61*u-1.211*v+1.731*w
  z=1.644+.431*v+.393*w
  tar=(-.441+.81*v-.367*w,0,1.177+.118*u+.161*w)
  eye=Vector(tar)+Vector((sin(yaw)*d,-cos(yaw)*d,z-tar[2]))
  focus=(tar[0],-.297,1.157)
  lens(eye,tar,38.77-.923*v,.268+.183*w,focus,roll=5.82-9.844*v+4.02*w)
 animate(dur,move)
def coaster(loc=(0,0,0),text='PENDING',stamp=True,r=.691):
 hub=empty('Reversible coaster',loc)
 cyl('Rim',(0,0,0),r,.062,gold,.008,par=hub,res=96)
 cyl('Core',(0,0,0),r-.027,.076,oxide,.004,par=hub,res=96)
 for s in [-1,1]:
  for rad0,b,m in [(r-.059,.0082,brass),(r-.086,.0023,pale),(r-.17,.005,bronze)]:
   ring('Concentric',(0,0,s*.04),rad0,b,m,hub)
 artfan((0,.184,.043),.238,hub,face,brass,steps=9).rotation_euler.x=-pi/2
 if stamp:
  for j,(txt,y,w) in enumerate([(text,.043,.928),('REVIEW',-.123,.758)]):
   text3(txt,(0,y,.041),.167,brass,'cinzel',hub,(0,0,0),.002,.0005,1.039,width=w)
  diamond('Seal',(0,-.294,.048),.044,hub)
  for s in [-1,1]:
   tube('Seal rule',[(s*.064,-.287,.044),(s*.294,-.287,.044,.17)],.005,brass,hub)
 return hub
def engraved(par,front):
 # Wrap the type, lining and enamel around the cylindrical wall. Curved foil is not a billboard.
 import bmesh
 bpy.context.view_layer.update()
 ev=bpy.context.evaluated_depsgraph_get()
 for ob in list(front.children):
  xform=par.matrix_world.inverted()@ob.matrix_world
  geo=bpy.data.meshes.new_from_object(ob.evaluated_get(ev))
  geo.transform(xform)
  # Add enough tessellation to keep curved faces on the glass.
  buf=bmesh.new();buf.from_mesh(geo)
  bmesh.ops.triangulate(buf,faces=list(buf.faces))
  if ob.type!='FONT':
   bmesh.ops.subdivide_edges(buf,edges=list(buf.edges),cuts=5,use_grid_fill=True)
  elif len(buf.faces)>0:
   # Text contours already have enough points. Extra cuts only on long strokes.
   large=[e for e in buf.edges if abs(e.verts[0].co.x-e.verts[1].co.x)>.071]
   if large:bmesh.ops.subdivide_edges(buf,edges=large,cuts=1,use_grid_fill=True)
  buf.to_mesh(geo);buf.free()
  for v in geo.vertices:
   x,y,z=v.co
   v.co=(sin(x/.497)*(-y+.019),cos(x/.497)*(y-.019),z)
  geo.update()
  link(bpy.data.objects.new('Curved '+ob.name,geo),parent=par)
  bpy.data.objects.remove(ob,do_unlink=True)
def tumbler(loc=(0,0,0),label=True):
 # Hand-cut lower flutes, heavy foot, rolled rim and a separate inner optical wall.
 c=empty('Lowball',loc)
 profile=[(.382,0),(.454,.017),(.479,.033),(.481,.066),(.485,.099),(.488,.257),(.5,.864),(.5,.909),(.493,.924),(.481,.925),(.474,.918),(.473,.896),(.468,.322),(.455,.162),(.421,.146),(.336,.141)]
 lathe('Glass',(.0,.0,0),profile,crystal,120,par=c)
 for j in range(28):
  a=j*tau/28
  pos=lambda r,z:(r*cos(a),r*sin(a),z)
  v=[pos(.484,.061),pos(.5,.23),pos(.491,.364+(j%2)*.051)]
  d=Vector((-sin(a),cos(a),0))
  pts=[v[0],tuple(Vector(v[1])-d*.043),v[2],tuple(Vector(v[1])+d*.043),pos(.524,.233)]
  mesh('Lozenge',pts,[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0)],crystal,parent=c)
 for R,z,b,m in [(.496,.877,.008,brassline),(.496,.856,.003,brassline),(.485,.089,.004,gold),(.484,.063,.008,brass)]:
  ring('Painted gold',(0,0,z),R,b,m,c,res=96)
 if label:
  front=empty('Gold leaf',(0,-.491,.619),c,rot=(pi/2,0,0))
  rounded('Gilt plate',(0,0,0),.578,.253,.059,.019,brass,.006,front)
  rounded('Enamel',(0,0,.01),.566,.23,.051,.017,oxide,.004,front)
  text3('30%',(0,.0,.023),.21,buff,'sans',front,(0,0,0),.002,.0007,1.026,width=.433)
  engraved(c,front)
 return c
def house_cut():
 dur=clock('cut');liquid_stage()
 coaster((0,0,.047),stamp=False)
 glass=tumbler((0,0,.091))
 tap((0,0,1.754),.87)
 level=lambda t:.003+.997*sm(1.017,3.314,t)
 flow=lambda t:sm(.962,1.196,t)*(1-sm(3.083,3.742,t))
 f=liquid_fill((0,0,.233),.449,.397,dur,level,flow,1)
 jet_stream(.0,0.,1.753,.235,.045,.681,2.948,lambda t:.233+level(t)*.397,dur)
 def move(t):
  f(t);u=sm(-.197,1.434,t);v=sm(1.312,4.186,t)
  eye=(.917-1.061*u-.418*v,-2.771+.531*u-.377*v,1.08+.514*u+.641*v)
  target=(0,0,.689+.253*u-.331*v)
  focal=path((0,-.488,.668),(0,-.331,.745),sm(.663,1.244,t))
  lens(eye,target,41.6-.77*u,.282+.211*v,focal,roll=-6.09+8.61*u-3.774*v)
 animate(dur,move)
def house_review():
 dur=clock('review');liquid_stage()
 hub=coaster((0,-.326,.046))
 c=tumbler((.393,.787,.017))
 init=liquid_fill((.393,.787,.159),.449,.399,.14,lambda t:1.,lambda t:.0)
 # Air bubbles remain fixed in the hero glass, leaving the moving stamp in focus.
 m,sh=foil('A corner of velvet')
 for j in range(3):
  o=card('Invitation',m,.641,th=.009)
  o.location=(-.641+j*.07,.498+.087*j,.01+.011*j);o.rotation_euler.z=.072+j*.21
 def move(t):
  u=sm(-.476,3.815,t);w=sm(-.073,.872,t)
  e=max(0.,t-.874);hop=.074*abs(sin(e*27))*exp(-10.26*e)
  hub.rotation_euler=(pi*(1-w)+hop*.471,.012*sin(26*e)*exp(-8.598*e),-.182+.244*w)
  hub.location.z=.047+.87*sin(pi*w)+hop;k(hub,'rotation_euler','location')
  yaw=.286-.427*u
  angle=.836+.558*u
  center=Vector((-.04,.038-.079*u,.231))
  eye=center+Vector((sin(yaw)*cos(angle),-cos(yaw)*cos(angle),sin(angle)))*(3.824-.497*u)
  lens(eye,center,38.726+1.014*u,.161+.241*u,(0,-.347,.102+.87*sin(pi*w)),roll=3.961-5.218*u)
 animate(dur,move)
