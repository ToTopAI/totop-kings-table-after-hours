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
