"""No. 05. One Star. A loop of interiors with matching stains and a final exit across the avenue."""
from atelier import *
import grand as G
import belle
import district as D
import club
import pressed as B
import barware as F
import house as J
import rain as R

def fruit(parent):
 p=empty('Orange, sliced',(.292,.293,.971),parent,(1.234,.419,-.434))
 g=Shader('Oil of orange','f24804',.017,.367,.124,'ff7802',.167,.063,1.36)
 v=g.coord();a=g.noise(v,67,3,.474)
 g.p('Base Color',g.mix(a,'c32300','ff990a'))
 g.bump(a,.476,.0071)
 rind=g.m
 fibre=surface('Pith','fff0aa',.04,.316,.11,'ffb53e',.31)
 cyl('Peel',(0,0,0),.261,.047,rind,.011,par=p,res=84)
 cyl('Albedo',(0,0,0),.245,.049,fibre,.008,par=p,res=84)
 segs=[]
 for j,(a,b) in enumerate([('ea3604','ffab23'),('bd2804','ff9d23'),('e1350a','ffbb17')]):
  g=Shader('Citrus flesh',a,.041,.312,.39,'ff750c',.42,.089,1.37)
  c=g.noise(g.coord(),95.17,3,.477)
  g.p('Base Color',g.mix(c,a,b));g.bump(c,.334,.0091)
  segs.append(g.m)
 for i in range(10):
  a=tau*(i+.5)/10
  for f in [-1,1]:
   edge=[(r*cos(a+t),r*sin(a+t),f*.026) for r,t in [(.026,-.159),(.206,-.289),(.221,-.263),(.226,-.174),(.231,-.073),(.232,.1),(.226,.211),(.213,.273),(.191,.29),(.026,.178)]]
   mesh('Juicy vesicles',edge,[tuple(range(len(edge)))],segs[(i%4)%3],parent=p)
   for j in range(4):
    u=a+(.101*j-.173)
    tube('Rays',[(r*cos(u),r*sin(u),f*.0262,g) for r,g in [(.066,.19),(.155,.541),(.206,.21)]],.0014,fibre,p,res=1)
 cherry=surface('Maraschino','850012',.1,.147,.514,'ef0009',.082)
 oval('Cherry',(-.183,-.014,.837),(.154,.154,.146),cherry,parent,32)
 tube('Stem',[(-.169,.014,.946),(-.145,.137,1.048),(-.289,.197,1.224),(-.296,.18,1.397,.48)],.0081,bronze,parent,res=2,bez=True)
def signet(x,y,z):
 rng=random.Random(1681)
 m=surface('Pale amber tide','b87c3d',.168,.099,.217,'f77c16',.08,.193,1.34)
 w=surface('Water on ebony','184050',.37,.053,.461,'a5dcff',.066,.279,1.33)
 hi=surface('Light on water','bddcef',.643,.046,.41,'d0ecff',.281)
 # A broad wet circle with an unmistakable break at two o'clock.
 group=empty('The same broken ring',(x,y,z))
 for i in range(3):
  vv=[]
  for j in range(172):
   a=1.52+j/171*5.362
   r=.151+.012*(i-1)+.0019*cos(a*13.173)+.0024*sin(a*31.449)
   b=.747+.195*cos(a*12.1)+.088*math.sin(a*64.417)
   vv.append((r*cos(a),r*sin(a),.0012,[.83,.61,.69][i]*b))
  tube('Pressure stain',vv,[.0039,.0126,.0047][i],[hi,w,m][i],group,res=2)
 for j in range(111):
  angle=1.42+rng.random()*5.49
  r=rng.gauss(.158,.0217)
  a=rng.uniform(.001,.0061)
  oval('Condensation',(r*cos(angle),r*sin(angle),.0008),(a*1.111,a,a*.419),w if j%7 else hi,group,10)
 for j in range(5):
  x=.074+.052*j
  oval('Run',(.141+.057*math.sin(j),-.092-j*.031,.001),(.028-j*.004,.016-.002*j,.003),w,group,14)
 return group
def emerald(loc):
 root=empty('Jade lamp',loc)
 m=surface('Pistachio shade','028677',.263,.184,.22,'43ffd9',.92)
 lathe('Foot',(0,0,0),[(.101,0),(.119,.018),(.093,.028),(.027,.046),(.023,.261),(.134,.323)],G.patina,44,par=root)
 lathe('Shade',(0,0,.288),[(.113,0),(.17,.016),(.161,.059),(.126,.117),(.073,.141),(.023,.149)],m,52,par=root,flutes=14,depth=.028)
 ring('Trim',(0,0,.31),.166,.007,pale,root)
 oval('Finial',(0,0,.448),.023,pale,root,16)
 point('Mint spill',(0,0,.227),4.91,'49d3ba',.129,root)
 return root
Z0=1.053
def island(y,duration,street=False):
 group=empty('Table repeated across thresholds',(0,y,Z0))
 desk=club.table((0,0,0),2.39,group,True)
 desk.scale=(.372,.372,.627)
 lathe('Birdcage pedestal',(0,0,-Z0),[(.531,.007),(.522,.053),(.22,.111),(.119,.217),(.091,.584),(.124,.752),(.429,.854)],G.cherry,58,par=group,flutes=24,depth=.076)
 for r,z in [(.517,.051),(.1,.592),(.127,.749),(.302,.842)]:ring('Rib',(0,0,z-Z0),r,.009,G.patina,group)
 # A framed inset of polished basalt interrupts the green table.
 cyl('Inset onyx',(0,0,.0017),.621,.0061,G.jasper,.002,par=group,res=128)
 ring('Brass',(0,0,.004),.622,.0047,G.patina,group,res=96)
 signet(.119,-.213,.0057).parent=group
 emerald((-.534,.313,.012)).parent=group
 B.inks()
 for j in range(4):
  c=B.card('Invitation',B.stock,.186,th=.0023)
  c.parent=group
  c.location=(.211+.088*j,.219-.027*j,.0074+j*.0031)
  c.rotation_euler.z=.403-j*.317
 obj,update=F.reserve((-.253,-.006,.006),duration,.339,hit=-.241,amount=.497,parent=group)
 fruit(obj)
 for sign in [-1,1]:
  if sign==-1:
   G.chair((-.718,y+1.233,0),-.376,.927)
  else:
   guest=G.chair((1.292,y-.215,0),1.754,1.032,G.lincoln)
 for p in [(-.253,-.313,1.976),(.351,-.78,1.653)]:
  side=1 if p[0]>0 else -1
  area('Lime and tonic',(p[0]*2.85,p[1]+y,p[2]),(-.211,y,1.18),22 if side>0 else 9.3,'ffcf91' if side>0 else 'ffe7b8',.179,1.163)
 area('One lamp on',(.19,y+.139,3.031),(0,y,.37),73,'ffc373',1.189,1.102)
 area('Water glints',(.332,y+.763,1.648),(.127,y-.14,1.101),8.3,'75caff',.076,1.272)
 if street:
  point('Personal halo',(.177,y-.15,1.641),17,'ffb856',.419)
 return guest,update
def setup():
 D.palette()
 world('19325b',.264)
def gallery(y,scenery=0):
 # Indoor pocket of space, repeated across all three impossible cuts.
 block('Coffered ceiling',(0,y,4.419),(9.62,7.813,.261),G.cherry)
 for sign in [-1,1]:
  x=sign*3.196
  block('Walls',(x,y,2.228),(.453,8.31,4.62),G.bois,.021)
  block('Teal border',(x*.913,y,2.106),(.272,8.28,2.033),G.greenstone,.04)
  for i in [1,2,3]:
   dy=y+(i-2)*2.682
   x1=sign*2.719
   lamp((x1,dy,2.064),1.47)
   point('Sconce',(x1*.867,dy,2.116),29,'ffa65b',.232)
   block('Stepped column',(x1,dy+.146,2.191),(.386,.517,4.429),G.jasper,.064)
   for f in [-1,1]:tube('Gold run',[(x1*.932,dy+.172*f,.441),(x1*.932,dy+.172*f,4.28)],.014,G.patina,res=2)
   if i<=2 and scenery==1:G.chair((sign*2.376,dy+1.093,0),sign*pi/2,.873)
  for z in [.438,.504,3.244,3.582]:
   block('Chair rail',(sign*2.681,y,z),(.273,8.21,.049 if z<1 else .153),G.patina if z in [.438,3.244] else G.cherry,.017)
  for r in [.12,.19,.32]:
   block('Inlaid band',(sign*(2.014-r),y,.001),(.016,8.176,.004),G.patina)
 block('Floor',(0,y,-.131),(6.709,8.241,.258),G.jasper)
 for dy in [y-1.739,y+1.57]:
  rectwire('Panel',(0,dy,4.267),5.032,2.81,.19,.028,G.patina)
  if scenery: 
   belle.palatial((0,dy,3.598),.721,n=1)
   point('Lustre',(0,dy,3.259),29,'ffc981',.247)
  area('Pool light',(.17,dy,3.613),(.03,dy,.06),67,'ffae54',1.307,1.065)


def exit_leaf(y,id=0,front=True):
 # 0 the paneled room, 1 the fire exit, 2 a walk-in cooler, 3 the final street door.
 red=G.mosaic('Oxblood enamel','7c0004','e41d0e',.334)
 steel=alloy('Brushed steel','b4c0ca',.372,.826)
 window=B.ink if 'ink' in B.__dict__ else enamel
 black=surface('Rubber','111920',.044,.456)
 jade=emission('Exit strip','7effb1',4.86)
 arctic=emission('Icebox','aff3ff',3.018)
 root=empty('Passage '+str(id),(0,y,0))
 sign=1 if id in [0,2] else -1
 hinge=empty('Pivot',(sign*1.044,.0,0),root)
 obj=empty('Door',(-sign*1.044,.0,0),hinge)
 handle=None
 for s in [-1,1]:
  block('Architrave',(s*1.122,.017,1.446),(.148,.393,2.892),G.jasper,.019,par=root)
  block('Gasket',(s*1.048,-.146,1.441),(.047,.078,2.888),black if id in (1,2) else G.patina,.009,par=root)
  block('Wall',(s*2.891,.087,2.211),(3.517,.392,4.422),G.greenstone if id!=2 else G.basalt,.019,par=root)
  for x,w,m in [(1.308,.129,G.sable),(1.471,.013,pale),(1.50,.032,bronze),(1.918,.078,G.cherry),(2.011,.019,G.patina)]:
   block('Inlay',(s*x,-.119,1.974),(w,.104,3.981),m,.004,par=root)
  if front:
   if id==2:
    block('Fluorescent tube',(1.69*s,-.145,1.566),(.047,.076,2.191),arctic,.021,par=root)
    for j in range(13):
     block('Cold storage tile',(s*1.667,-.129,.212+j*.302),(.654,.023,.298),G.basalt,.009,par=root)
   else:
    lamp((s*1.703,-.217,1.924),1.531,root)
  for z,h in [(.236,.197),(.413,.039),(.481,.017),(2.89,.073),(3.739,.122)]:
   block('Moulding',(s*2.614,-.157,z),(2.957,.1,h),G.cherry if h>.083 else G.patina,.01,par=root)
  for z in [.507,1.874,2.502]:
   cyl('Clasp',(s*1.047,-.124,z),.044,.218,steel if id in (1,2) else gold,.008,par=root,res=20)
 block('Header',(0,.037,3.674),(3.841,.406,1.784),G.bois,.024,par=root)
 block('Lintel',(0,-.132,2.818),(2.354,.146,.144),G.sable,.02,par=root)
 block('Trim',(0,-.201,2.834),(2.427,.028,.031),pale,.006,par=root)
 if id in (0,3):
  # Brass sunburst and heavy rosewood. EXIT is a genuine overhead practical.
  shade=G.bois if id==0 else G.greenstone
  block('Carved door',(0,0,1.403),(2.046,.184,2.767),shade,.037,par=obj)
  block('Skirting',(0,-.096,.158),(2.036,.067,.283),G.patina,.029,par=obj)
  for width,height,z in [(1.811,1.471,1.892),(1.813,.554,.701)]:
   block('Ebonised field',(0,-.093,z),(width-.09,.057,height-.118),G.cherry if id==0 else G.sable,.061,par=obj)
   for j,(w,m,b) in enumerate([(.0,G.patina,.025),(.061,pale,.0051),(.186,gold,.012),(.241,G.patina,.006)]):
    G.upright('Sunk line',0,-.129,z,width-w,height-w,b,m,.051,obj)
  panel=empty('EXIT pillar',(0,-.168,1.993),obj)
  block('Black enamel',(0,0,.0),(1.219,.073,.482),G.sable,.073,par=panel)
  G.upright('Lit edge',0,-.039,0,1.176,.442,.009,jade,.047,panel)
  text3('EXIT',(0,-.044,.012),.338,jade,'bold',panel,spacing=1.197,deep=.0034,b=.001,width=.793)
  area('Neon bounce',(0,-.11,.0),(0,.0,.0),4.216,'48ffb7',.871,.267,par=panel)
  for i in range(11):
   a=i*pi/10
   tube('Engraved fan',[(.233*cos(a),-.147,1.361),(.671*cos(a),-.147,1.361+.276*sin(a))],.009,bronze,obj,res=1)
  handle=empty('Pull',(-sign*.673,-.137,1.446),obj)
  for r,d,c in [(.108,.054,G.patina),(.093,.064,bronze),(.074,.092,gold)]:
   cyl('Mount',(0,-.031,.0),r,d,c,.008,(pi/2,0,0),handle)
  cyl('Knob',(0,-.131,.0),.049,.192,bronze,.008,(pi/2,0,0),handle)
  lathe('Brass lever',(0,-.201,.0),[(.036,-.048),(.046,.009),(.031,.089),(.037,.221),(.044,.298),(.027,.316)],pale,36,rot=(0,sign*pi/2,0),par=handle,flutes=16,depth=.046)
 if id==1:
  block('Pressed steel',(0,.0,1.403),(2.046,.184,2.767),red,.036,par=obj)
  for x in [-.951,.951]:
   block('Edge rail',(x,-.105,1.391),(.096,.054,2.719),black,.012,par=obj)
  for u in [-.458,.458]:
   x=u
   G.upright('Frame',x,-.146,2.051,.546,.921,.043,steel,.087,obj)
   block('Wired glass',(x,-.116,2.051),(.514,.049,.878),window,.037,par=obj)
   for i in range(7):tube('Mesh',[(x+(i-3)*.062,-.145,1.641),(x+(i-3)*.062,-.145,2.466)],.0026,steel,obj,res=1)
   for i in range(13):tube('Mesh',[(x-.238,-.145,2.058+(i-6)*.061),(x+.238,-.145,2.058+(i-6)*.061)],.0026,steel,obj,res=1)
  block('Fire notice',(0,-.171,1.57),(1.143,.059,.262),black,.023,par=obj)
  text3('FIRE EXIT',(0,-.204,1.576),.189,lightbulb,'bold',obj,spacing=1.119,width=.903,deep=.003,b=.0007)
  for s in [-1,1]:
   block('Panic rail',(s*.711,-.189,1.225),(.243,.218,.209),black,.032,par=obj)
   block('Strike',(s*.679,-.176,.391),(.471,.073,.516),steel,.026,par=obj)
   for i in range(7):
    block('Vent',(s*.679,-.216,.391+(i-3)*.051),(.381,.046,.02),black,.006,par=obj)
  handle=empty('Crash bar',(0,-.341,1.236),obj)
  block('Push bar',(0,.0,.0),(1.706,.144,.178),steel,.028,par=handle)
  block('Push',(0,-.079,.0),(.621,.023,.126),G.sable,.027,par=handle)
  text3('P U S H',(0,-.094,0),.083,B.ivory,'bold',handle,deep=.0023,b=.00041,spacing=1.089)
 if id==2:
  g=Shader('Frost on the freezer','6192ae',.47,.341,.211)
  n=g.noise(g.coord(),8.91,4,.644)
  n2=g.noise(g.coord(),64.874,4,.171)
  g.p('Base Color',g.mix(g.add(g.mul(n,.57),g.mul(n2,.43)),'153753','ceecef'))
  g.bump(n2,.423,.00217)
  block('Cooler',(0,0,1.398),(2.045,.237,2.745),g.m,.065,par=obj)
  G.upright('Gasket',0,-.139,1.417,1.947,2.59,.019,black,.082,obj)
  G.upright('Rubber edge',0,-.159,1.418,1.902,2.542,.014,arctic,.069,obj)
  block('Cooling grille',(0,-.136,2.433),(1.618,.081,.283),black,.028,par=obj)
  for i in range(29):
   block('Fin',((i-14)*.051,-.188,2.434),(.016,.061,.204),steel,.007,(0,0,.416),obj)
  block('Temperature display',(.197,-.143,1.987),(1.103,.112,.437),G.sable,.06,par=obj)
  text3('−18°C',(.204,-.209,1.989),.268,arctic,'bold',obj,width=.713,deep=.004,b=.0007)
  text3('COLD  ROOM',(.187,-.153,1.444),.227,G.sable,'bold',obj,width=1.112,deep=.0041,b=.0013)
  for i in range(3):
   a=pi/3*i
   r=.231
   for f in [-1,1]:
    x=.183+f*r*cos(a);z=.961+f*r*sin(a)
    tube('Frost',[(.183,-.146,.961),(x,-.146,z)],.013,arctic,obj)
    for k0 in [-1,1]:
     tube('Frost',[(x,-.146,z),(x-f*.105*cos(a+.698*k0),-.146,z-f*.105*sin(a+.698*k0))],.009,arctic,obj)
  handle=empty('Friction latch',(-.681,-.121,1.486),obj)
  for f in [-1,1]:
   block('Latch',(0,-.093,.438*f),(.227,.179,.148),steel,.027,par=handle)
  cyl('Pull',(0,-.224,.0),.063,1.094,steel,.021,par=handle)
  for f in [-1,1]:ring('Black ferrule',(0,-.224,.351*f),.062,.012,black,handle)
 if front:
  for s in [-1,1]:
   area('Bright jamb',(s*1.353,-1.233,2.161),(0,0,1.347),66,'94d9ff' if s>0 or id==2 else 'ffad67',.513,2.094,par=root)
   area('Floor glow',(s*.083,.751,.039),(s*.121,-.543,.046),13.471,'83dfff' if id==2 else 'ffa642',1.231,.111,par=root)
  area('Sign light',(0,-.739,3.143),(0,-.21,1.381),61,'c3e8fa' if id==2 else 'ffcd8b',1.219,.588,par=root)
 def action(u):
  motion=sm(.112,.621,u)
  w=max(.0,u-.596)
  hinge.rotation_euler.z= -sign*(1.442*motion+.079*math.sin(w*26)*exp(-8.884*w))
  k(hinge,'rotation_euler')
  z=sm(.013,.149,u)-sm(.279,.61,u)
  if id==1:handle.location.y=-.341+.053*z;k(handle,'location')
  else:
   handle.rotation_euler.y=sign*(.281 if id!=2 else .067)*z;k(handle,'rotation_euler')
 return action


def escape_review():
 setup()
 n=55/30
 gallery(-3.923,1)
 stool,glass=island(-3.784,n)
 exit_leaf(0,0)
 def move(t):
  glass(t)
  a=ramp(0,n,t)
  b=sm(.461,1.811,t);c=sm(.846,1.629,t)
  x=.233-.368*sm(-.321,1.443,t)+.117*b
  z=1.577+.231*sin(pi*b)+.129*b
  y=-4.386+.197*a+1.872*b
  pos=(x,y,z)
  target=(-.191*(1.-b),-3.812*(1.-c),1.29+.436*c)
  lens(pos,target,23.767+1.81*b,1.151+.281*b,(-.181*(1.-c),-3.876*(1.-b),1.249+.381*c),roll=-3.4*(1.-b)+2.184*sin(pi*b))
 animate(n,move)
def next_room(id,n):
 setup()
 gallery(-4.076)
 gallery(4.079,1)
 y=3.863
 seat,liquid=island(y,n)
 fx=exit_leaf(0,id)
 exit_leaf(7.841,(id+1)%4,False)
 for f in [-1,1]:
  curtains((f*2.872,.428,0),1.409,4.381,deep,folds=7,d=.116,par=None)
  area('Red slash',(f*1.92,2.493,1.171),(f*1.348,.375,1.109),41,'ff3a43' if f<0 else '159ace',.229,1.946)
 def move(t):
  u=t/n
  v=sm(.023,.934,u)
  fx(u*1.28)
  liquid(t)
  b=sm(.537,.946,u)
  rush=sm(.229,.833,u)
  eye=(.057*sin(pi*u*2.441)-.034*v,-2.321+.341*sm(-.097,.353,u)+5.199*rush,1.721+.247*b+.083*sin(pi*u*4)*(1.-sm(.671,.897,u)))
  target=(-.061*b,-.114+3.883*sm(.162,.801,u),1.748-.574*b-.221*sin(pi*u))
  focus=(-.039*b,-.119+(y+.011)*sm(.217,.787,u),1.581-.431*b)
  lens(eye,target,25.58-4.71*v+.961*b,.836+.971*sin(pi*clamp(u)),focus,roll=-3.391*sin(pi*2*u)+.653*sin(pi*3.061*u))
 animate(n,move)
def escape_oak():next_room(0,81/30)
def escape_fire():next_room(1,57/30)
def escape_cold():next_room(2,48/30)
def crossing(y):
 D.vault(moon=(1.446,88,31.978),radius=5.114)
 D.skyline(327)
 D.pavers(9.136)
 D.masterlight(13.63)
 # Opposite side of the street. Art Deco windows bracket a deep canyon with remote blue lights.
 for j,side in enumerate([-1,1]):
  s=side
  for i in [0,1]:
   block0=D.apartments(149+j*31+3*i,w=8.64,h=16.094 if j==0 else 12.774,d=7.351,n=4,top=4 if j==0 else 3,rich=True,shadeid=(1+j+i)%4,marquee=True)
   D.bandpass(block0,8.64,16.094 if j==0 else 12.774,7.351,18+i*3)
   x=(7.291+8.683*i)*s
   block0.make('The block across the street',None,(x,y+2.309,0))
  x=(3.812 if j==0 else 3.341)*s
  D.lightstaff(2.951*s,y+.293,1.166,True)
  D.lightstaff(3.127*s,y+7.876,.939,False)
  row=D.apartments(17+j*7,w=8.641,h=14.884,d=6.86,n=4,top=4,rich=False,shadeid=1+j,marquee=True)
  a=row.make('Canyon',None,(x,y+13.391,.0),(0,0,-s*pi*.5))
  for k in range(1,4):dup(a,(x,y+13.391+8.674*k,.0),(0,0,-s*pi*.5))
  for k in range(7):
   block('Kerb',(s*(2.678+1.181*k),y-.979,.097),(1.174,.317,.193),G.basalt,.022)
   block('Paving',(s*(2.678+1.181*k),y+.641,.071),(1.172,2.899,.139),G.basalt,.017)
  area('Masonry',(.277*s,y-1.861,5.472),(4.929*s,y+2.136,5.618),197,'75abff' if s>0 else 'ff904f',2.736,4.911).visible_glossy=False
  area('Rim light',(.871*s,y+1.574,1.776),(.17,y,1.129),82,'ff893d' if s<0 else '6bd3ed',.219,2.283)
  area('Lamp',(3.011*s,y-.417,3.173),(.741*s,y-.271,.211),158,'ff9a44',.553,1.734)
  for k in [2,8]:
   area('Terrace glow',(1.461*s,y+k,6.452),(4.037*s,y+k+1.777,1.14),226,'ffab63',2.489,2.114)
  for pos in [y+11.806,y+20.431,y+23.173]:
   D.lightstaff(2.481*s,pos,.771,False)
   point('Amber fog',(2.381*s,pos,2.418),71,'ff8c53',.411)
  # Thin gold rails lead the eye through the puddles.
  for k in [.0,.179]:
   tube('Tramline',[(-25.,4.419+k+s*.931,.0021),(25.,4.419+k+s*.931,.0021)],.0095,G.patina,res=1)
  for k in range(9):
   m=surface('Pale line','cfc398',.082,.441)
   block('Crossing paint',(s*(1.842+.613*k),7.07,.00027),(.204,1.744,.0012),m,.001)
  area('Cold city',(.821*s,21.379,7.263),(.124*s,8.167,.147),542,'5187ff',1.831,8.471)
 for x,v in [(-1.678,6.247),(1.487,3.717)]:
  cyl('Cast iron drain',(x,v,.008),.247,.014,D.dark,.004,res=54)
  ring('Seal',(x,v,.019),.231,.008,G.patina,res=48)
  for j in range(7):
   block('Slats',(x+(j-3)*.059,v,.014),(.029,.361-.023*(j-3)**2,.034),D.casement,.004)
 # Close the vista with a distant cafe and strips of warm festoon light.
 exit=D.apartments(189,w=11.164,h=8.316,d=7.111,n=5,top=2,rich=True,shadeid=2,marquee=True)
 exit.make('Last facade',None,(0,y+18.311,.0))
 for f in [-1,1]:
  area('Theatre light',(2.371*f,y+13.722,3.733),(f*1.896,y+19.116,2.883),277,'ff8231',2.437,4.712)
  for j in range(6):
   block('Ribbed limestone',(2.916*f,y+2.821+j*.794,4.637),(.094,.296,9.318),G.deco,.024)
   block('Relay trim',(2.854*f,y+2.822+j*.794,2.211),(.061,.036,4.578),bronze,.009)
 for j in range(5):
  cable=[]
  for i in range(25):
   u=(i-12)/12
   pos=(u*3.893,13.115+j*2.963+.527*u*(1-2*(j%2)),4.763+.318*j-.83*(1.-u*u))
   cable.append(pos)
   oval('Festoon',(pos[0],pos[1],pos[2]-.068),(.037,.037,.062),D.white if i%3==0 else D.opal,res=12)
  tube('Cable',cable,.011,G.sable,res=1)
 bokeh(3.,26.133,103,.5,9.316,seed=372)
 # A broad pool of amber keeps this very small silhouette readable.
 for f in [-1,1]:
  area('Dressed table',(f*1.23,y-1.517,2.658),(0,y,1.),85,'ffd066' if f>0 else '68addc',.457,2.326)
 area('Seat for one',(-.073,y,4.552),(0,y,.951),203,'ffb848',1.719,1.82)
def escape_street():
 setup()
 n=149/30
 y=10.077
 gallery(-4.123)
 crossing(y)
 guest,liquid=island(y,n,True)
 fx=exit_leaf(0,3)
 def move(t):
  a=sm(-.087,.901,t)
  enter=sm(.374,1.961,t)
  find=sm(1.719,3.312,t)
  pull=sm(2.351,3.281,t)
  settle=max(0.,t-3.169)
  angle=sm(2.573,3.571,t)
  fx(t*.931);liquid(t)
  guest.location=(1.271+.241*pull-.396*angle,y-.191-1.248*pull-.076*math.sin(14.574*settle)*exp(-4.771*settle),.001)
  guest.rotation_euler.z=1.754-1.139*angle+.123*math.sin(settle*11.377)*exp(-4.43*settle)
  k(guest,'location','rotation_euler')
  eye=(-.126*sin(2.717*t)+.073*enter,-2.374+.411*a+4.136*enter+.983*find+.093*t,1.717+.07*sin(8.91*t)*sin(pi*enter)+.344*find)
  aim=(.053+.191*find,-.044+10.241*sm(.214,1.615,t),1.849+1.286*sin(enter*pi)-.516*find)
  focus=(.117,-.144+10.21*sm(.161,1.782,t),1.418-.214*find)
  lens(eye,aim,23.652+3.711*enter+6.388*find,1.311-.555*find,focus,roll=4.41*sin(2*pi*enter)*sin(enter*pi)-.419*sin(1.327*t))
 animate(n,move)
