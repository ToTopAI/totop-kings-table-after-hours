"""The Reservation. A three-act mechanical pop-up book.
All text, seals and fluting are modeled in the scene. The black card unfolds a black-lacquer and gold pagoda of spade feathers.
"""
from atelier import *
import grand as G, belle, club as C, house as H, jewels as J, idle as L, pressed as B
from idle import label
def palette():
 global silk0,cord,plum,pearl,night,royal,old,scarlet,mist,diode,ink,manila,gun
 G.init_pal();B.inks();H.decor()
 silk0=velvet('Tannery • half-leather binding','17040b','5d0615')
 cord=alloy('Gilding leaf','de9835',.359,.732,.044)
 plum=lacquer('Printer’s black','04030a','231434',(6.,.91,3.),.197)
 pearl=surface('Moonstone inlay','ebddac',.117,.31,.387)
 night=velvet('Deep void','040209','19091c')
 royal=surface('Amethyst enamel','351051',.292,.221,.563)
 old=surface('Patina','75371b',.547,.356,.084)
 scarlet=surface('Cinnabar seal','b40910',.091,.549,.011)
 mist=surface('Iridescent steel','6865be',.721,.237,.37,'bda6ff',.103)
 diode=emission('Starlight','ffe0ac',4.354)
 ink=surface('Letterpress','2a1026',.039,.592)
 paper=Shader('Wove paper','fff3c9',0,.686,.011)
 v=paper.coord();q=paper.noise(v,103.7,2.47,.166)
 paper.p('Base Color',paper.mix(q,'cc9753','fffce0'))
 paper.bump(q,.258,.00119)
 manila=paper.m
 gun=surface('Hematite','141421',.581,.218,.37)
 world('282444',.249)
def make_book():
 root=empty('Late seating')
 rounded('Binding',(0,.0,-.176),6.638,4.372,.166,.143,silk0,.027,root)
 rectwire('Gilt rule',(0,0,-.104),6.501,4.251,.137,.011,H.face,root)
 rounded('Journal block',(0,.0,-.096),6.381,4.12,.104,.096,H.frame,.014,root)
 for f in [-1,1]:
  bind=empty('Volume',(1.626*f,.0,0.),root)
  for j in range(7):
   o=rounded('Gilt edge',(0,0,-.094+.0137*j),3.177-.0124*j,4.128-.0131*j,.068,.0132,manila if j>5 else H.face if j%2 else H.frame,.0027,bind)
   o.rotation_euler.z=-f*.00087*(j-6)
  for hw,hh,r,b,m in [(2.926,3.856,.071,.009,cord),(2.847,3.767,.032,.003,old),(2.799,3.724,.043,.002,old)]:
   rectwire('Page rule',(0,0,-.0036),hw,hh,r,b,m,bind)
  for y in [-1.722,1.374]:
   tube('Double hairline',[(-1.391,y,-.003),(1.391,y,-.003)],.004,cord,bind,res=1)
   tube('Hairline',[(-1.391,y-.037,-.003),(1.391,y-.037,-.003)],.002,old,bind,res=1)
  for y in [1.247,.925,.604,.285,-.041,-.367,-.693,-1.019,-1.345]:
   block('Rule',(0,y,-.003),(2.781,.004,.001),cord,par=bind)
  for j in range(9):
   label(bind,('%02d'%(9+j+(f+1)*4)),(-1.283,1.088-.324*j,-.001),.093,old,'serif')
  for x in [-1.161,.786]:
   block('Column',(x,-.139,-.003),(.007,3.041,.001),cord,par=bind)
  label(bind,'KING’S TABLE' if f<0 else 'RESERVATIONS',(0,1.622,-.003),1.737,ink,'cinzel',1.091)
  for s in [-1,1]:
   B.emblem((1.156*s,1.62,-.002),.119,H.frame,bind)
   B.pip('heart' if s<0 else 'spade',(1.231*s,-1.616,-.003),.054,old,bind)
  label(bind,'L A T E    S E A T I N G' if f<0 else 'M I D N I G H T',(0,-1.611,-.002),.796,old,'sans')
  for j in range(3):
   obj=rounded('Index tab',(1.608*f,1.406-j*.819,-.04),.331,.662,.041,.023,[H.petrol,H.wheel,plum][j],.004,bind)
   txt=label(obj,['I','II','III'][j],(.074*f,.0,.014),.042*(1+j),H.buff,'cinzel',1.071)
  if f<0:
   for j,name in enumerate(['Vanessa','Scarlett','Victoria']):
    if j==2:break
    txt=label(bind,name,(-.417,-.527-.324*j,-.001),.936,ink,'Allura-Regular.ttf',1.,.0007)
    txt.rotation_euler.z=.031
  else:
   label(bind,'02',(.976,-.503,-.002),.176,ink,'bold')
 # Book block has a sunken channel and raised bands on the spine.
 for j,(x,z,r,m) in enumerate([(.0,-.087,.069,H.ebony),(.0,-.096,.091,H.frame),(.067,-.024,.022,manila),(-.067,-.024,.022,manila)]):
  cyl('Sewn spine',(x,0,z),r,4.017,m,.003,(pi/2,0,0),root,res=24)
 for j in range(22):
  y=-1.89+.179*j
  tube('Stitch',[(-.094,y,-.003),(-.021,y,-.006),(.023,y,-.006),(.094,y,-.003)],.0044,old,root,res=2,bez=True)
 for f in [-1,1]:
  for g in [-1,1]:
   x=f*3.173;y=g*2.019
   rounded('Corner shield',(x,y,-.011),.249,.247,.063,.032,H.frame,.009,root)
   H.rivet(root,(x,y,.008),.037,H.face,1)
 for j in range(2):
  t=empty('Ribbon bookmark',(-.284-.207*j,-2.235,-.029),root,(.019,.0,.14-j*.228))
  block('Moire ribbon',(0,0,0),(.157,.692,.007),silk if j else H.petrol,par=t)
  for f in [-1,1]:block('Thread',(f*.061,0,.004),(.004,.682,.002),gold,par=t)
 return root
def scheme():
 palette()
 C.table((0,0,-.257),4.217)
 make_book()
 for i in range(7):
  a=.097*i
  o=J.card('The previous hands',B.stock,.817,th=.011)
  o.rotation_euler.z=-.93+a
  o.location=(-1.186+.126*i,-2.611-.071*sin(i),-.247+.013*i)
 C.cabinet_scene(9.142,.033,23,False)
 for f in [-1,1]:
  curtains((f*3.284,5.411,-1.013),2.634,7.389,deep,folds=15,d=.152,seed=24+f)
  G.chair((f*2.893,3.71,-1.766),-f*.517,2.184)
  lamp((2.431*f,5.108,2.263),2.144)
  point('Ivory lamps',(f*2.26,5.211,2.44),63,'ff9965',.291)
  C.chandelier((f*1.467,6.694,3.281),.709,n=2)
  area('Top light',(f*2.541,1.736,3.519),(.066,.463,.771),67,'ffb05e',1.714,.643)
  tube('Light line',[(f*1.913,4.951,.391),(f*1.913,4.951,3.467)],.012,warm,res=2)
 curtains((0,7.071,-1.38),4.892,10.389,deep,folds=26,d=.226)
 for f in [-1,1]:
  area('The house',(.614*f,5.214,3.012),(.793*f,7.293,3.338),64,'fa203c',1.011,2.763)
  for j in range(3):
   x=f*(1.741+.148*j)
   tube('Gilt proscenium',[(x,6.391,-.167),(x,6.391,4.281),(.432*f,6.391,5.327),(.0,6.391,5.387)],.026 if j==2 else .014,H.face if j!=1 else H.low,bez=True)
  for j in range(23):oval('Opera light',(f*1.837,6.319,.036+j*.204),.045,diode,res=10)
 for j in range(3):
  arc=[(2.037*i/30,5.982+.197*cos(pi*i/61.0),3.143+.377*j+.726*(i/30)**2) for i in range(-30,31)]
  tube('Balcony',arc,.011,H.face,res=1)
  for x,y,z in arc[::2]:oval('Satin light',(x,y,z),.026,H.lit if j%2==0 else H.face,res=10)
 bokeh(4.703,4.314,73,-.166,4.427,seed=12741)
def light():
 left=area('Triangular box',(-2.636,-1.286,2.416),(.0,.381,.688),73,'ffcd77',.719,2.84)
 right=area('Marquee',(2.913,.349,1.672),(.0,.426,.879),86,'79dfff',.417,2.437)
 edge=area('Rim light',(.061,3.283,2.547),(.0,.0,.63),62,'ffb663',2.194,.431)
 top=area('Diffuser',(-.377,-.386,4.263),(.0,.0,.143),113,'ffe1ba',2.117,2.445)
 front=area('Face',(.716,-3.144,1.727),(.0,.03,.676),54,'ffecdb',2.359,1.868)
 ray=area('Highlight',(-1.843,-2.379,1.88),(.0,.43,1.038),21,'ffab48',.177,1.437)
 def act(t):
  a=sm(2.854,3.821,t);b=sm(7.193,8.315,t)
  u=sm(9.098,11.779,t)
  down=1.-.276*(sm(2.44,2.949,t)-sm(3.138,3.667,t))-.491*(sm(6.747,7.29,t)-sm(7.618,8.046,t))
  for i,(o,p,q,r) in enumerate([(left,'ffcd77','ff5764','aa8aff'),(right,'75deff','ffb53a','54caff'),(edge,'ffb663','ff4017','ac66f2')]):
   o.data.color=path(path(color(p)[:3],color(q)[:3],a),color(r)[:3],b)
   o.data.energy=[78,63,61][i]*(1.+.511*a+.317*b)*down
   k(o.data,'color','energy')
  front.data.energy=54*down*(1.-.698*u)
  top.data.energy=116*down*(1.-.539*b)
  k(top.data,'energy');k(front.data,'energy')
  ray.location.x=-2.869+6.314*(sm(.116,2.931,t)-sm(3.423,5.481,t)+u)
  ray.rotation_euler=(Vector((.0,.22,1.036))-ray.location).to_track_quat('-Z','Y').to_euler()
  ray.data.energy=14.1+7.197*b
  k(ray,'location','rotation_euler');k(ray.data,'energy')
 return act

def corners_press(p,watermark=False):
 for f in [-1,1]:
  for h in [-1,1]:
   x=f*.933;y=h*.462
   B.emblem((x,y,.027),.046,cord,p,count=8)
   for j in range(2):
    amt=j*.034
    tube('Corner',( (x-f*(.183+amt),y+h*.058,.024,.13),(x+f*.022,y+h*.058,.024),(x+f*.064,y+h*.022,.024),(x+f*.064,y-h*(.123+amt),.024,.13)),.0047,cord,p,res=1)
def sister(j):
 x=0.
 root=empty('A first reservation' if j==0 else 'Sister')
 pivot=empty('Scored fold',(x,.0,.034),root)
 side=empty('Tent',(0,.592,.0),pivot)
 col=ink if j==0 else scarlet
 # Embossed stock with a printed message hidden on the reverse.
 rounded('Card base',(0,0,.0),2.137,1.186,.064,.023,H.face,.0037,side)
 rounded('Ivory face',(0,0,.012),2.102,1.168,.059,.011,pearl if j==0 else manila,.0027,side)
 for n,(w,h,r,b,M) in enumerate([(2.027,1.092,.069,.009,cord),(1.984,1.049,.093,.0038,col),(1.934,1.019,.131,.0017,old)]):
  rectwire('Border',(0,0,.018),w,h,r,b,M,side)
 corners_press(side)
 label(side,'VANESSA' if j==0 else 'SCARLETT',(0,.007,.024),1.649,col,'cinzel',1.114,.00176)
 label(side,'N I G H T     I' if not j else 'N I G H T     I I',(.0,-.321,.023),.652,old,'sans',1.084)
 for f in [-1,1]:
  tube('Dash',[(f*.074,.327,.023,.17),(f*.396,.327,.023),(f*.691,.327,.023,.0)],.0064,cord,side)
 B.pip('heart' if not j else 'diamond',(.0,.352,.027),.1,col,side)
 ring('Monogram',(.0,.341,.024),.127,.0036,gold,side)
 back=empty('Rematch',(0,0,-.013),side,(pi,0,0))
 rounded('Ink stock',(0,0,0),2.122,1.16,.047,.013,H.petrol if j==0 else H.wheel,.004,back)
 rectwire('Rule',(0,.0,.008),2.061,1.086,.06,.009,gold,back)
 rectwire('Rule',(0,.0,.009),2.011,1.034,.081,.003,cord,back)
 for f in [-1,1]:
  B.emblem((f*.85,.011,.012),.079,H.brass,back,count=8)
 if j==0:
  label(back,'Rematch',(.0,.166,.013),1.129,H.buff,'Caveat-Strong.ttf',1.,.00117)
  label(back,'tomorrow?',(.0,-.163,.013),1.337,H.buff,'Caveat-Strong.ttf',1.,.00117)
  tube('Nib',[[x,(-.346+.018*cos(4*x)),.013,.837-.915*abs(x)]for x in [q/14 for q in range(-9,10)]],.007,H.face,back,res=2)
 else:
  label(back,'II',(.0,.0,.013),.47,H.brass,'cinzel')
 for f in [-1,1]:
  xx=f*.859
  cyl('Pin',(xx,.0,.033),.027,.284,gold,.004,(0,pi/2,0),root,res=20)
  for k1 in [-.073,.073]:
   cyl('Barrel',(xx+k1,.0,.034),.031,.089,H.frame,.003,(0,pi/2,0),root,res=20)
  rounded('Holder',(xx,0,.014),.39,.181,.047,.028,H.frame,.004,root)
  H.rivet(root,(xx-.121,.047,.026),.014)
  H.rivet(root,(xx+.121,.047,.026),.014)
 def move(t):
  a=sm(.459,1.117,t);bounce=max(.0,t-1.083)
  up=sm(2.95,3.712,t)
  time1=max(.0,t-3.676)
  down=sm(7.016,7.682,t)
  move=sm(7.606,8.981,t)
  if j==0:
   x=-1.117*up-1.039*move
   z=.092*sin(pi*up)
   rx=pi*.515+(pi*.481)*(a-up)-abs(sin(33.*bounce))*.197*exp(-8.145*bounce)+.079*sin(24*time1)*exp(-5.773*time1)
   yaw=.061-.19*up
  else:
   entry=sm(3.051,4.293,t)
   root.scale=(.967,)*3
   x=3.981-2.864*entry+1.056*move
   z=.363*(1.-entry)+.096*sin(pi*entry)
   rx=pi*(.916-.414*entry)+.147*sin(17.*max(0.,t-4.179))*exp(-5.351*max(0.,t-4.172))
   yaw=.077+.636*(1.-entry)
  root.location=(x,.471+.432*move+.217*j,.0+z)
  root.rotation_euler.z=yaw+(-.807 if not j else .772)*move
  pivot.rotation_euler.x=rx+.211*down-.392*move
  k(root,'location','rotation_euler');k(pivot,'rotation_euler')
 return move
def proof():
 root=empty('Reservations',(.0,.0,.0))
 # Rubber stamp, turned walnut handle and a dented ink impression.
 press=empty('Next appointment',parent=root)
 rounded('Rubber block',(0,0,.058),2.373,.734,.109,.116,B.merlot,.021,press)
 rounded('Base',(0,0,.164),2.446,.793,.137,.137,H.frame,.023,press)
 rounded('Pad',(0,0,.249),2.383,.769,.123,.141,H.ebony,.034,press)
 rectwire('Brass inlay',(0,.0,.313),2.212,.652,.09,.012,gold,press)
 lathe('Turned wood',(0,0,.31),[(.297,.0),(.321,.031),(.276,.086),(.188,.126),(.164,.194),(.091,.417),(.107,.57),(.21,.686),(.271,.795),(.246,.922),(.158,.997),(.063,1.042)],mahog,66,par=press,flutes=7,depth=.041)
 for r,z,b in [(.276,.412,.019),(.146,.539,.016),(.117,.899,.014),(.269,1.133,.013)]:
  ring('Brass',(0,.0,z),r,b,gold,press,res=52)
 for f in [-1,1]:
  H.rivet(press,(.941*f,0,.323),.071,gold,f)
  B.pip('diamond',(.601*f,0,.323),.087,H.face,press)
 smudge=empty('Sister’s Revenge • chapter two',(0,0,.0),root)
 for s in [-1,1]:
  for j in [0,1]:
   tube('Border',[(s*.964,.262-j*.037,.002),(.982*s,.262-j*.037,.002)],.0036,scarlet,smudge)
 rectwire('Correction',(.0,.0,.001),2.256,.579,.084,.017,scarlet,smudge)
 rectwire('Border',(.0,.0,.001),2.177,.519,.049,.0046,scarlet,smudge)
 label(smudge,'SISTER’S REVENGE',(.0,.0,.003),1.968,scarlet,'bold',1.037,.00046)
 rng=random.Random(761)
 for j in range(93):
  x=rng.uniform(-1.193,1.193)
  y=rng.uniform(.292,.368)*rng.choice([-1,1])
  r=rng.uniform(.0016,.0097)
  oval('Ink', (x,y,.003),(r,r*.7,.0004),scarlet,smudge,res=8)
 root.location=(1.662,-1.063,.001)
 root.rotation_euler.z=.103
 def move(t):
  u=sm(5.043,5.67,t)-sm(5.79,6.171,t)
  a=sm(4.712,5.675,t)
  b=sm(5.782,6.263,t)
  press.location=(.437*(1.-a)+1.992*b,.331*(1.-a)+1.096*b,2.767*(1.-u)+.009)
  press.rotation_euler=(.26*(1.-u),-.42*(1.-u),.33*(1.-u))
  smudge.location.z=-.061+.062*sm(5.595,5.69,t)
  k(press,'location','rotation_euler');k(smudge,'location')
 return move

def fan():
 base=empty('Clockwork peacock',(0,1.494,.093))
 base.scale=(.963,1.,1.219)
 wings=[]
 # Each vane has its own brass spine, enamel and visible three-dimensional emerald-cut centre.
 style=alloy('Purpleheart gold','b79858',.194,.94)
 for j in range(-12,13):
  f=j/12.
  w=.116 if j%2 else .144
  rad0=(2.463 if j%2 else 2.713)-.127*abs(j/12.)
  turn=empty('Filigree',(0,.018*abs(j)+.004*(j%2),0),base)
  wings.append((turn,j))
  u=empty('Vane',(0,0,.0),turn,(pi/2,0,0))
  shape=[(0,.293),(-w*.55,rad0-.793),(-w,rad0-.406),(-w*.782,rad0-.22),(0,rad0),(w*.782,rad0-.22),(w,rad0-.406),(w*.55,rad0-.793)]
  z=-.017
  pts=[(x,y,z) for x,y in shape]
  mesh('Lacquer',pts,[tuple(range(len(pts)-1,-1,-1))],plum if j%2 else royal,parent=u)
  tube('Crown outline',pts,.0135,style,u,True,res=2)
  tube('Feather shaft',[(0,.123,.0,.62),(0,rad0-.894,.0),(0,rad0-.42,.0,.36)],.013,H.face,u,res=2)
  for side in [-1,1]:
   tube('Filament',[(0,.439,.0,.156),(side*w*.63,rad0-.574,.0),(side*w*.576,rad0-.211,.0,.61),(0,rad0-.079,.0,.1)],.0065,diode if j%2==0 else gold,u,res=1)
   for g in [0,1,2]:
    y=rad0-1.073+.113*g
    tube('Engraved barb',[(0,y,.0,.391),(side*w*.378,y+.147,.0,.97)],.0055,gold,u,res=1)
  B.pip('spade' if j%2==0 else 'diamond',(.0,rad0-.352,.003),.069 if j%2==0 else .049,diode if j%2==0 else H.brass,u)
  oval('Galloon',(.0,rad0,.0),.032,gold,u,12)
  r=.04 if j%2 else .067
  oval('Crystal',(.0,rad0+.063,.0),(r*.7,r,.7*r),H.lit if j%4 else mist,u,res=10,faceted=True)
 # The outer line and smaller arc of bulbs travel behind the articulated leaves.
 band=empty('Corona',(0,.441,0.),base,(pi/2,0.,0.))
 for r,b,m in [(2.482,.022,H.face),(2.616,.013,cord),(2.667,.016,H.face),(2.803,.006,diode),(2.927,.019,cord),(2.974,.006,pale)]:
  tube('Arch',[(r*sin(a),r*cos(a),.0) for a in [(k/112-.5)*2.969 for k in range(113)]],b,m,band,res=2)
 for i in range(85):
  a=(i/84-.5)*2.969
  r=2.873
  oval('Festival light',(r*sin(a),r*cos(a),.0),.024 if i%4 else .046,diode if i%2 else H.brass,band,res=10)
 def open_fan(t):
  u=sm(8.438,9.757,t)
  pivot=max(.0,t-9.543)
  for o,j in wings:
   ratio=abs(j/12)
   v=sm(8.317+.518*ratio,9.731+.349*ratio,t)
   b=max(.0,t-9.673-.334*ratio)
   o.scale=(max(.0001,v**.39),max(.0001,v),max(.0001,v))
   o.rotation_euler.y=j*.118*v+.04*sin(b*13.471)*exp(-4.434*b)*ratio
   k(o,'scale','rotation_euler')
  band.scale=(max(.0001,u),)*3
  k(band,'scale')
  base.rotation_euler.z=.018*sin(pivot*3.771)*exp(-1.117*pivot)
  k(base,'rotation_euler')
 return open_fan
def ace():
 deploy=fan()
 root=empty('Third night')
 box=empty('Plinth',(0,0,0),root)
 for j,(w,y,z,h,m,b) in enumerate([(2.811,.317,.042,.081,plum,.021),(2.744,.258,.107,.067,H.face,.012),(2.654,.215,.159,.057,plum,.014),(2.613,.198,.191,.033,pale,.007),(2.543,.16,.483,.526,gun,.024),(2.601,.16,.773,.07,H.face,.016)]):
  rounded('Plinth',(0,.0,z),w,.566+y,.119,h,m,b,box)
 for z in [.277,.317,.329,.637,.674]:
  block('Keyline',(-.357,-.369,z),(1.589,.009,.009),cord,par=box)
 for j in [-1,1]:
  x=1.144*j
  cyl('Pillar',(x,-.349,.478),.057,.478,H.frame,.009,par=box,res=38)
  for h in [-1,1]:ring('Belt',(x,-.349,.48+.173*h),.057,.009,pale,box,res=21)
 label0=empty('Legend',(-.352,-.374,.489),box,(pi/2,.0,.0))
 label(label0,'LOSSES',(.0,.0,.027),1.033,H.buff,'bold',1.204,.0027)
 for f in (-1,1):B.emblem((f*.627,.0,.034),.06,cord,label0)
 screen,drum=B.rotary(box,['','0','0','0'],w=.479,h=.366,line=H.buff,font='bold')
 screen.location=(.686,-.357,.479)
 for child in drum.children_recursive:
  if child.type=='FONT':child.scale*=.484
 for i in [-1,1]:
  for j in [0,1,2]:
   x=i*(1.019+j*.109)
   cyl('Gilded column',(x,.029,1.323),.041,1.138,cord,.007,par=box,res=24)
   oval('Point',(x,.029,1.893),.043,H.lit if j==2 else gold,box,12)
 plaque=empty('Queen of spades',(0,-.123,1.296),box,(pi/2,0,0))
 rounded('Black card',(0,.0,.0),2.376,1.062,.113,.056,gold,.009,plaque)
 rounded('Obsidian stock',(0,.0,.037),2.331,1.013,.083,.049,plum,.013,plaque)
 for w,h,b,m in [(2.279,.967,.011,H.face),(2.189,.894,.0046,pale),(2.151,.857,.0023,H.frame)]:
  rectwire('Plate liner',(0,.0,.063),w,h,.067,b,m,plaque)
 for f in [-1,1]:
  for g in [-1,1]:
   B.emblem((.997*f,.332*g,.069),.051,cord,plaque)
   oval('Sparkle',(.997*f,.332*g,.074),.012,diode,plaque,10)
 label(plaque,'VICTORIA',(.0,.038,.073),1.887,H.buff,'cinzel',1.094,.00331)
 label(plaque,'THE UNDEFEATED ACE',(.0,-.242,.073),1.567,H.brass,'sans',1.163,.00266)
 for f in [-1,1]:
  tube('Whisker',[(.081*f,.318,.069,.23),(.334*f,.318,.069),(.726*f,.318,.069,.133)],.008,H.face,plaque)
 B.pip('spade',(.0,.311,.073),.082,H.brass,plaque)
 circ=empty('Crown',(0,-.049,1.884),box,(pi/2,0,0))
 for r,z,m in [(.349,.0,H.frame),(.303,.021,plum),(.281,.049,royal),(.241,.071,H.face),(.232,.094,night)]:
  cyl('Crown',(0,.0,z),r,.039,m,.007,par=circ,res=54)
 B.pip('spade',(.0,.012,.118),.177,H.brass,circ)
 for i in range(36):
  a=tau*i/36
  oval('Pearl',(.267*cos(a),.267*sin(a),.086),.011,diode if i%2 else gold,circ,10)
 burst=[]
 rng=random.Random(7624)
 for j in range(98):
  a=rng.uniform(-1.283,1.263);distance=rng.uniform(1.812,3.684);y=rng.uniform(-.69,1.842)
  o=oval('Crown fleck',(0.,0.,0.),.018,diode if j%3 else H.frame,res=8)
  burst.append((o,sin(a)*distance,y,cos(a)*distance,rng.uniform(.0,1.961),rng.uniform(.003,.023)))
 lit=point('The ace',(.0,.968,2.016),.0,'ffc55f',.63)
 rim=area('Star',(.0,1.161,3.221),(.0,.323,1.372),.0,'ffeebc',1.819,.419)
 def drive(t):
  deploy(t)
  rise=smoother(8.046,9.635,t)
  overshoot=max(.0,t-9.386)
  root.location=(0,.159,.003+.119*exp(-4.279*overshoot)*sin(11.6*overshoot))
  root.scale=(.318+.682*rise,.137+.863*rise,max(.0001,rise))
  k(root,'location','scale')
  a=sm(10.381,11.331,t)
  tt=max(.0,t-11.223)
  drum.rotation_euler.x=-pi*.5*a-.107*sin(21.*tt)*exp(-5.612*tt)
  k(drum,'rotation_euler')
  lit.data.energy=82.5*exp(-((t-9.62)/.384)**2)+12.*rise
  rim.data.energy=177.*rise
  k(lit.data,'energy');k(rim.data,'energy')
  for o,x,y,z,delay,size in burst:
   u=ramp(8.987+delay,11.301+delay,t)
   drift=1.-(1.-u)**2
   o.location=(x*drift,.213+drift*y,.317+z*drift+.941*sin(pi*u)-.496*u*u)
   o.scale=(size*sin(pi*u)+.0001,)*3
   k(o,'location','scale')
 return drive

def go(scene_no):
 frames=[93,61,62,62,92,80];offset=sum(frames[:scene_no])/30.
 scheme()
 follow=light()
 v=sister(0);s=sister(1) if scene_no else None
 stamp=proof() if scene_no>=2 else None
 victoria=ace() if scene_no>=3 else None
 dust=belle.lamp_dust((0,1.667,1.842),71,91)
 def move(local):
  t=local+offset
  v(t)
  if s:s(t)
  if stamp:stamp(t)
  if victoria:victoria(t)
  follow(t)
  dust(t)
  if scene_no==0:
   a=sm(-.413,1.471,t);b=sm(.353,1.974,t)
   target=path((.0,.386,.617),(.0,-.093,.041),a)
   eye=path((-.718,-3.401,1.283),(.249,-1.196,4.136),b)
   h=path((.071,.437,.694),(.0,-.068,.047),sm(.583,1.167,t))
   lens(eye,target,31.29-3.261*sin(pi*b)+1.631*b,.587+.823*b,h,roll=4.227-5.213*a)
  elif scene_no==1:
   a=sm(3.018,4.861,t)
   target=path((-.363,.187,.419),(.0,.519,.68),a)
   lens((-.971+1.221*a,-4.135-2.292*a,2.661-1.069*a),target,29.127-2.591*a,.859+.551*a,target,roll=-4.173+5.663*a)
  elif scene_no==2:
   a=sm(5.019,7.201,t);h=max(.0,t-5.646)
   shake=.081*sin(h*46)*exp(-14*h)
   point0=(1.637,-1.059,.013)
   lens((1.17+.729*a,-2.173+.177*a,3.851+.267*a+shake),point0,26.613+.417*a,.631+.684*a,point0,roll=-.97+4.913*a+shake*88)
  elif scene_no==3:
   a=sm(7.061,8.364,t)
   b=sm(7.743,9.676,t)
   target=(.117-.139*a,.517,.716+.371*b)
   eye=(.091-.546*a+.311*b,-5.921+2.164*a-2.517*b,1.069-.521*a+.46*b)
   lens(eye,target,25.117+1.387*a,.443+.716*b,target,roll=3.991-8.684*a+6.621*b)
  elif scene_no==4:
   a=sm(9.167,10.841,t);b=sm(10.314,11.876,t);c=sm(11.783,12.791,t)
   target=path((.017,.0,1.277),(-.018,-.204,.836),a)
   eye=(.671-.84*a,-5.089+.553*a-.423*c,1.137+.119*a)
   lens(eye,target,33.087-1.617*b-.831*c,.721+.151*b,target,roll=-2.643+3.186*a)
  else:
   a=sm(12.163,14.924,t)
   target=(.011,.226,1.398+.053*a)
   lens((-.473+.613*a,-5.587-.834*a,1.111+.147*a),target,26.813-.71*a,1.237+.781*a,(.0,.137,1.139),roll=1.667-1.747*a)
 animate(frames[scene_no]/30,move)
def encore_one():go(0)
def encore_two():go(1)
def encore_stamp():go(2)
def encore_open():go(3)
def encore_zero():go(4)
def encore_three():go(5)
