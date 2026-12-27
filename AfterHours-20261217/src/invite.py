"""No. 15. One invitation, two tables.
An overhead mechanism shows each event separately. The register cannot move when the card skin unlocks.
"""
from atelier import *
import house as H
import pressed as B
import jewels as J
import grand as G
import math
def word(text,p,w,par=None,m=None,font='bold',track=1.053):
 return text3(text,p,.275,m or H.buff,font,par,rot=(0,0,0),deep=.00173,b=.00049,spacing=track,width=w)
def rect(name,loc,w,h,r,ht,m,b=.007,parent=None):
 return rounded(name,loc,w,h,r,ht,m,b,parent,N=8)
def saddle(side):
 mat=Shader('Evergreen' if side>0 else 'Wineskin','540912',0,.368,.016)
 v=mat.coord()
 t=mat.noise(v,156.1,2,.632)
 mat.p('Base Color',mat.mix(t,'02151a' if side>0 else '250212','076464' if side>0 else '790722'))
 mat.p('Sheen Weight',.316);mat.bump(t,.326,.0022)
 root=empty('Sender' if side==1 else 'Recipient',(0,2.473*side,.0))
 rect('Club rail',(0,.0,-.179),6.94,4.918,.492,.387,H.ebony,.044,root)
 rect('Lay',(0,.0,-.036),6.891,4.617,.413,.121,mat.m,.019,root)
 for w,h,r,b,m in [(6.919,4.727,.439,.014,H.frame),(6.884,4.614,.388,.007,pale),(6.416,4.233,.591,.018,H.frame),(5.089,4.164,.983,.007,H.face),(4.914,4.019,.917,.013,H.frame),(4.846,3.947,.846,.0026,pale)]:
  rectwire('Gold leaf',(0,0,.022),w,h,r,b,m,root)
 for s in [-1,1]:
  for j in range(-4,5):
   x=s*(2.348-.021*j*j);y=j*.396
   B.pip('diamond' if j%2 else 'heart',(x,y,.026),.069,H.frame,root,.0 if side>0 else pi)
   if j%2==0:
    for f in [-1,1]:
     oval('Brass bead',(x+.041*f,y+.113,.028),(.012,.012,.005),bronze,root,12)
 # Bands on the edge of each table are reserved for copy.
 for y in [1.429*side,1.527*side]:
  for f in [-1,1]:
   tube('Flare',[(.183*f,y,.034,.192),(.863*f,y,.034),(1.317*f,y,.034,.186)],.008,H.frame,root,res=1)
 B.emblem((0,1.479*side,.044),.098,H.frame,root,count=6)
 return root
def gear(x,y,z,r,par,m=None,n=23):
 root=empty('Index ratchet',(x,y,z),par)
 cyl('Press wheel',(0,0,.0),r*.913,.081,m or H.frame,.011,par=root,res=64)
 cyl('Inner field',(0,0,.039),r*.769,.033,H.oxide,.009,par=root,res=54)
 for i in range(n):
  t=tau*i/n
  block('Tooth',(r*.931*cos(t),r*.931*sin(t),0),(r*.207,pi*r*.989/n,.074),m or H.frame,.007,(0,0,t),root,segments=2)
 for i in range(6):
  t=i*tau/6
  block('Spoke',(r*.454*cos(t),r*.454*sin(t),.06),(r*.774,r*.114,.043),m or H.frame,.011,(0,0,t),root)
 ring('Rim',(0,0,.048),r*.785,.006,pale,root,res=48)
 cyl('Axle',(0,0,.086),r*.214,.077,gold,.01,par=root,res=28)
 cyl('Cut',(0,0,.131),r*.127,.021,bronze,.003,par=root,res=6)
 return root
def axis():
 root=empty('Brass relay')
 for y,r,m in [(0,.124,H.oxide),(.113,.036,H.frame),(-.113,.036,H.frame)]:
  cyl('Divider',(0,y,.067),r,6.28,m,.011,(0,pi/2,0),root)
 wheels=[]
 for f in [-1,1]:
  for i,(x,y,r) in enumerate([(2.417,.0,.237),(2.139,.127,.144),(1.863,-.027,.184)]):
   wheels.append((gear(f*x,y,.183,r,root,n=12+i*3),f*((i%2)*2-1)))
  cyl('Needle',(.914*f,.0,.194),.015,1.321,H.brass,par=root,rot=(0,pi/2,0))
  for j in range(6):ring('Lip',(f*(1.266+j*.047),.0,.079),.122,.011,gold,root,(0,pi/2,0),res=24)
 cyl('Medallion',(0,0,.157),.252,.132,H.frame,.019,par=root)
 ring('Cabochon',(0,0,.231),.226,.012,pale,root)
 cyl('Cloisonné',(0,0,.224),.202,.037,H.oxide,.013,par=root)
 # Engrave the full title where it is legible even on the creator's cut.
 rect('Sign',(0,0,.257),2.241,.341,.13,.061,H.frame,.008,root)
 rect('Obsidian cartouche',(0,0,.286),2.185,.284,.096,.028,H.oxide,.004,root)
 rectwire('Polish',(0,0,.3),2.141,.263,.089,.0051,pale,root)
 word('KING’S TABLE',(0,0,.305),1.798,root,H.buff,'cinzel',1.062)
 for s in [-1,1]:B.emblem((s*.977,.0,.307),.054,H.brass,root,count=6)
 return wheels
def station():
 # The ticket exits a genuine gap between the two rails of a gilding press.
 root=empty('Hot stamp',(0,1.604,.039))
 rect('Carriage',(0,0,.079),3.67,1.931,.286,.143,H.frame,.026,root)
 rect('Dark bed',(0,0,.143),3.614,1.891,.253,.089,H.petrol,.014,root)
 rectwire('Gold leaf',(0,.0,.194),3.471,1.741,.201,.009,pale,root)
 rect('Type field',(0,0,.192),2.889,1.379,.114,.061,H.wheel,.009,root)
 for s in [-1,1]:
  for k0 in range(5):
   x=s*(1.437+.061*k0)
   cyl('Guide',(x,.0,.269),.031 if k0%2==0 else .017,1.428,H.face if k0%2==0 else bronze,.006,(pi/2,0,0),root,res=20)
  for y in [-.763,.763]:
   rect('Bushing',(s*1.503,y,.238),.364,.21,.044,.12,H.oxide,.012,root)
   H.rivet(root,(s*1.533,y,.311),.049,H.face,int(y>.0)+1)
  for i in range(19):block('Registration',(s*1.284,(i-9)*.073,.261),(.123 if i%4==0 else .056,.009,.014),H.face,.002,par=root)
 for k0 in range(26):
  for s in [-1,1]:cyl('Bead',((k0-12.5)*.1,.782*s,.223),.011,.009,gold,.001,par=root,res=8)
 return root
def key_in_press(root):
 obj=empty('Full-game master key',(0,0,.643),root)
 # Circular lock escutcheon, keyhole and a fully modeled bit.
 lock=empty('Barrel',(-.561,.0,.0),obj)
 cyl('Cylinder',(0,0,0),.519,.124,H.oxide,.018,par=lock,res=72)
 for i,(r,h,b,m) in enumerate([(.507,.057,.013,H.frame),(.458,.072,.012,gold),(.406,.079,.007,H.brass),(.318,.086,.018,H.frame)]):
  ring('Revolving lock',(0,0,h),r,b,m,lock,res=64)
 for j in range(36):
  a=tau*j/36
  block('Engraved index',(.364*cos(a),.364*sin(a),.071),(.056 if j%3==0 else .022,.013,.007),pale,.003,(0,0,a),lock)
 key=empty('Key • bow and shaft',(0,0,.074),lock)
 ring('Bow',(0,0,.102),.267,.043,H.face,key,res=64)
 ring('Bow highlight',(0,0,.129),.224,.009,H.brass,key,res=55)
 B.pip('diamond',(.0,.0,.16),.169,H.bead,key)
 B.pip('diamond',(.0,.0,.164),.117,H.brass,key)
 cyl('Pin',(0,0,.01),.066,.244,gold,.008,par=key)
 cyl('Stem',(.816,.0,.101),.062,1.09,gold,.017,(0,pi/2,0),key,res=32)
 for x in [.336,.373,.96,1.081,1.367]:ring('Shaft rib',(x,.0,.101),.064,.014,H.face,key,(0,pi/2,0),res=25)
 for i in range(4):
  x=1.123+i*.082
  h=[.187,.113,.211,.236][i]
  block('Bit',(x,-h/2,.101),(.068,h,.068),H.face,.009,par=key)
 note=empty('Keyplate',(0,-.549,.008),obj)
 rect('Plate',(0,0,0),1.961,.396,.116,.036,H.oxide,.008,note)
 rectwire('Bevel',(0,0,.019),1.922,.359,.087,.007,H.face,note)
 word('FULL GAME',(0,0,.021),1.502,note)
 return obj,key
def invitation():
 root=empty('The invitation')
 mat=Shader('Blush stock','be8e47',.043,.603,.036)
 q=mat.noise(mat.coord(),192.3,2,.674)
 mat.p('Base Color',mat.mix(q,'d6a158','fff3c8'));mat.bump(q,.347,.00077)
 rect('Gilt edges',(0,0,0),2.543,1.303,.119,.046,H.face,.011,root)
 rect('Cotton',(0,0,.028),2.496,1.256,.094,.017,mat.m,.004,root)
 for w,h,r,z,b,m in [(2.384,1.166,.081,.039,.008,H.frame),(2.319,1.101,.071,.04,.003,H.frame)]:
  rectwire('Inner rule',(0,0,z),w,h,r,b,m,root)
 ink=empty('Foil impression',(.0,.0,.047),root)
 for s in [-1,1]:
  B.pip('spade' if s>0 else 'heart',(s*1.013,.342,.0),.063,B.merlot,ink)
  B.pip('heart' if s>0 else 'spade',(s*1.013,-.342,.0),.063,B.merlot,ink,pi)
  for j in range(2):
   tube('Rule',[(s*.589,.282+j*.038,.0,.27),(s*.818,.282+j*.038,.0),(s*.866,.282+j*.038,.0,.17)],.006,H.frame,ink)
 word('KING’S TABLE',(0,.304,.0),.961,ink,B.merlot,'cinzel')
 word('REFERRAL CODE',(0,-.061,.0),2.039,ink,B.ink,'bold',1.047)
 word('•   INVITATION   •',(0,-.344,.0),.861,ink,B.merlot,'sans',1.061)
 return root,ink


def head():
 root=empty('Engraving press')
 rect('Pad',(0,0,-.113),2.42,1.144,.081,.231,H.shadow,.027,root)
 rect('Embosser',(0,0,.0),2.479,1.203,.119,.179,H.frame,.029,root)
 rect('Black plate',(0,0,.104),2.348,1.109,.078,.056,H.petrol,.011,root)
 for f in [-1,1]:
  cyl('Lead screw',(f*.937,0,.178),.116,.114,H.frame,.017,par=root,res=32)
  H.rivet(root,(f*.937,0,.257),.083,pale,int(f)+2)
  for a in range(5):block('Vents',(f*(.531+.058*a),0,.141),(.029,.576,.033),gold,.006,par=root)
 B.emblem((0,0,.144),.523,H.face,root,count=24)
 word('K',(0,0,.178),.401,root,H.buff,'cinzel')
 return root
def book():
 root=empty('Creator ledger')
 rect('Ledger',(0,0,.0),2.927,1.421,.173,.129,H.ebony,.028,root)
 rect('Page block',(0,0,.073),2.874,1.38,.126,.069,B.paper,.014,root)
 rect('Binding',(0,0,.129),2.801,1.338,.116,.071,H.oxide,.012,root)
 rectwire('Rule',(0,.0,.171),2.733,1.266,.087,.009,H.face,root)
 for s in [-1,1]:
  H.rivet(root,(s*1.199,.519,.193),.031,H.face,1)
  H.rivet(root,(s*1.199,-.519,.193),.031,H.face,2)
 word('COMMISSION',(0,.407,.187),1.757,root,H.brass,'cinzel')
 display,rotor=B.rotary(root,['NONE','PENDING REVIEW','—','—'],w=2.257,h=.459,font='bold',line=H.buff)
 display.location=(.0,-.157,.39)
 for child in rotor.children_recursive:
  if child.type=='FONT' and child.data.body=='NONE':child.scale*=.671
 display.rotation_euler.x=-pi/2
 return root,rotor
def player():
 arts=[]
 for j in range(7):
  m,ctrl=J.foil('Foil, copy '+str(j),magic=True)
  c=J.card('The gift, all cards',m,.868,th=.017,side=gold)
  arts.append((c,ctrl))
 seal=empty('Linked')
 rect('Ticket endorsement',(0,0,0),1.792,.419,.162,.084,H.oxide,.013,seal)
 rectwire('Double rule',(0,0,.041),1.717,.354,.126,.008,H.brass,seal)
 word('LINKED',(0,.0,.053),1.116,seal,H.buff,'bold',1.151)
 dot=empty('New purchase')
 rect('Order slip',(0,0,.0),1.864,1.362,.089,.026,B.paper,.009,dot)
 for j in range(2):
  rectwire('Slip surround',(0,0,.016),1.753-.083*j,1.246-.071*j,.037,.004,H.frame,dot)
 for f in [-1,1]:
  for i in range(13):cyl('Punched hole',(f*.902,.077*(i-6),.017),.014,.001,H.shadow,par=dot,res=10)
 word('ORDER',(0,.369,.029),.751,dot,B.ink,'sans',1.197)
 word('FULL GAME',(0,.055,.029),1.417,dot,B.merlot,'bold')
 for j in range(39):
  h=.187 if j%4 else .229
  block('Inventory mark',((j-19)*.03,-.316,.022),(.009+.0035*(j%4),h,.0021),B.ink,par=dot)
 return arts,seal,dot
def illuminated_rail():
 # A single indication of the eligible purchase travels up to the ledger.
 wire=[]
 for f in [-1,1]:
  x=1.928*f
  tube('Circuit',[(x,-1.336,.064),(x,1.363,.064)],.031,H.frame,res=3)
  for j in range(15):
   y=(j-7)*.174
   cyl('Pilot',(x,y,.115),.053,.028,H.oxide,.003,par=None,res=16)
   ring('Rim',(x,y,.133),.055,.004,H.face,res=16)
   wire.append((oval('Status lamp',(x,y,.144),.031,H.cerulean,res=12),j))
 return wire
def scene(t0,n):
 G.init_pal();H.decor();B.inks()
 world('253660',.283)
 saddle(1);saddle(-1)
 drums=axis()
 base=station()
 carriage,key=key_in_press(base)
 message,typeface=invitation()
 block0=head()
 account,rotor=book()
 fan,linked,order=player()
 wire=illuminated_rail()
 # Moving slivers of light from the invitation and edge of the deck.
 points=[]
 rng=random.Random(4895)
 for group,count in [(0,33),(1,87),(2,27)]:
  for i in range(count):
   t=rng.uniform(-pi,pi)
   size=rng.uniform(.004,.019)
   ob=oval('Foil',(0,0,0),size,H.lit if i%3 else H.brass,res=10)
   points.append((ob,group,cos(t),sin(t),rng.random(),size,rng.uniform(.001,.426)))
 for f in [-1,1]:
  area('Brass strip',(2.666*f,1.681,2.36),(-.11*f,1.502,.0),97,'ffa148' if f<0 else '69efff',.391,3.423)
  area('Playing cards',(1.859*f,-1.69,3.11),(.117*f,-1.422,.0),73,'ffbd7e' if f>0 else 'abbaff',1.017,2.617)
  area('Belt light',(2.141*f,-.36,.411),(.397*f,.147,.136),8.178,'ffbd54',.186,.474)
 area('Floor of velvet',(-1.442,1.138,5.398),(.4,0,.0),124,'ffd399',3.127,5.271)
 a=point('Foil flash',(0,1.431,.917),0,'ffc530',.461)
 b=point('Midnight',(-1.361,-1.427,1.537),0,'ffca65',.61)
 cam.type='ORTHO'
 def act(t):
  h=t+t0
  enter=sm(-.169,1.038,h)
  half=sm(.821,1.662,h)
  hide=sm(1.836,2.547,h)
  carriage.location=(.0,2.114*hide,.452+.496*hide)
  carriage.scale=(max(.0001,1.-hide),)*3
  k(carriage,'scale','location')
  key.location.z=.629-.549*enter
  key.rotation_euler.z=-.097+.096*enter+tau*.26*half+.071*sin(max(0.,h-1.593)*12)*exp(-7.*max(.0,h-1.593))
  k(key,'location','rotation_euler')
  stamp=sm(2.441,2.974,h)-sm(3.114,3.636,h)
  impulse=math.exp(-((h-3.079)/.126)**2)
  block0.location=(3.981*(1.-sm(2.173,2.793,h))-4.331*sm(3.189,3.83,h),1.604,1.667-1.113*stamp)
  block0.rotation_euler.x=.46*(1.-stamp)
  k(block0,'location','rotation_euler')
  a.data.energy=18.*impulse;k(a.data,'energy')
  fly=sm(4.261,6.379,h)
  signed=sm(6.234,6.657,h)
  stow=sm(7.271,7.936,h)
  message.location=(-.511*sin(pi*fly)+4.44*stow,1.604-3.051*fly-.434*stow,.313+.717*fly+.771*sin(pi*fly))
  message.rotation_euler=(.428*sin(pi*fly),-.796*sin(pi*fly)*math.cos(pi*fly),-.387*sin(tau*fly)-.077*fly-.517*stow)
  k(message,'location','rotation_euler')
  typeface.location.z=-.123+.172*sm(2.86,3.12,h)
  k(typeface,'location')
  linked.location=message.location+Vector((.329,.491,.131+.091*(1.-signed)))
  linked.scale=(max(.0001,sm(6.311,6.573,h)),)*3
  linked.rotation_euler.z=.111-.348*stow
  k(linked,'location','scale','rotation_euler')
  open_book=sm(5.337,6.14,h)
  account.location=(.0,1.606+.211*(1.-open_book),-.973+1.384*open_book)
  account.scale=(.129+.871*open_book,)*3
  k(account,'location','scale')
  approved=sm(13.243,13.861,h)
  j=max(.0,h-13.833)
  rotor.rotation_euler.x= -pi/2*approved-.066*sin(17.*j)*exp(-7.714*j)
  k(rotor,'rotation_euler')
  growth=sm(7.713,9.146,h)
  cascade=sm(10.846,11.713,h)
  pick=sm(11.377,12.314,h)
  for i,(o,p) in enumerate(fan):
   iv=i-3
   shift=.071*i
   fanout=.89+.101*sm(-.14,.941,h)-.927*sm(4.578,5.917,h)+.932*sm(7.147+shift,8.816+shift,h)
   angle=-iv*(.247*fanout)
   x=1.174*math.sin(-angle)+iv*.181*fanout
   y=-1.546+.856*(math.cos(angle)-.687)
   factor=1.+.137*growth-.211*cascade
   o.location=(x*(1.-.598*cascade)+.979*cascade,y-.061*cascade,.11+i*.019+.341*sin(pi*sm(7.121+shift,8.873+shift,h)))
   o.scale=(factor,)*3
   o.rotation_euler=(.0,.0,angle-.231*cascade)
   k(o,'location','rotation_euler','scale')
   p.default_value=-.312+1.919*sm(7.639+i*.167,9.022+i*.176,h);k(p,'default_value')
  slide=sm(11.001,11.983,h)
  order.location=(-3.829+2.878*slide,-1.403+.188*sin(pi*slide),.448+.276*sin(pi*slide))
  order.rotation_euler=(.216*(1.-slide),.362*(1.-slide),.282-.17*slide)
  k(order,'location','rotation_euler')
  for wheel,f in drums:
   wheel.rotation_euler.z=f*(.931*enter+3.915*half+4.36*fly+.357*signed+.561*growth+1.171*approved)
   k(wheel,'rotation_euler')
  for glow,i in wire:
   bright=sm(12.017+.082*i,12.143+.082*i,h)-sm(13.477+i*.041,14.091+i*.041,h)
   glow.scale=(.003+.032*bright,)*3;k(glow,'scale')
  b.data.energy=16.*sin(pi*sm(7.772,9.811,h))
  b.location.x=-1.302+2.683*sm(7.743,9.911,h)
  k(b,'location');k(b.data,'energy')
  for o,g,x,y,spd,size,delay in points:
   u=sm([2.916,7.863,13.731][g]+delay,[3.961,9.146,14.761][g]+delay,h)
   f=.713+(1.511 if g==1 else .934)*u*(.387+.614*spd)
   o.location=(f*x,y*f*.567+(1.602 if g!=1 else -1.581),.547+.971*sin(pi*u))
   o.scale=(.0001+size*sin(pi*u),)*3
   k(o,'location','scale')
  # A restrained drift keeps both semi-circles in place while the viewer follows the invitation.
  cam.ortho_scale=9.511-.293*math.sin(math.pi*sm(.0,4.376,h))-.117*growth
  k(cam,'ortho_scale')
  lens((.0,-.617,11.391),(.0,.0,.141),47.211,4.311,tuple(message.location) if h<7.216 else (0.,-.031,.424))
 animate(n/30,act)
def invite_press():scene(.0,159)
def invite_link():scene(159/30,165)
def invite_order():scene(324/30,186)
