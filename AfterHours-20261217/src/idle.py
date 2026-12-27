"""Fifteen Seconds • a watchmaker's comedy in three chapters.
The hands, ratchets and cutaway balance are mechanical. A fifth-second hand and the split seconds register stop in sync.
"""
from atelier import *
import grand as G, pressed as B, club as C, house as H, jewels as J
import invite as I
def label(parent,message,p,w,m=None,font='cinzel',track=1.043,ink=.00038):
 return text3(message,p,.135,m or B.ink,font,parent,(0,0,0),deep=ink,b=ink*.296,spacing=track,width=w)
def watch(place,scale=1.,turn=0.,full=True):
 root=empty('V • Rattrapante No. 15',place,rot=(0,0,turn))
 root.scale=(scale,)*3
 red=surface('Oxblood seconds','aa0208',.283,.227,.639,'f20210',.11)
 blue=alloy('Blued steel','174171',.188,.846,.073)
 pearl=Shader('Enamel • eggshell','fff3d5',.036,.266,.27)
 n=pearl.noise(pearl.coord(),96.,3,.11)
 pearl.p('Base Color',pearl.mix(n,'f0d297','fffbe3'));pearl.bump(n,.18,.00011)
 for j,(r,z,h,m,b) in enumerate([(.876,.051,.102,bronze,.042),(.913,.101,.106,gold,.031),(.923,.123,.056,H.frame,.012),(.916,.156,.042,gold,.021),(.847,.184,.049,blue,.008),(.813,.203,.016,pearl.m,.006)]):
  cyl('Case',(0,0,z),r,h,m,b,par=root,res=144)
 for r,h,b,m in [(.913,.102,.012,pale),(.897,.177,.015,H.face),(.87,.185,.022,pale),(.851,.198,.012,bronze),(.824,.207,.012,gold),(.804,.208,.002,blue),(.789,.21,.003,blue),(.715,.21,.002,B.merlot),(.578,.209,.004,bronze),(.559,.21,.003,gold),(.551,.21,.0015,blue)]:
  ring('Bezel',(0,0,h),r,b,m,root,res=158)
 for i in range(60*(5 if full else 1)):
  a=-tau*i/(300 if full else 60)
  j=i if full else i*5
  main=j%25==0
  ht=.094 if main else .071 if j%5==0 else .033
  r=.785-ht*.5
  block('Railroad minute track',(-r*sin(a),r*cos(a),.212),(.013 if main else .0062 if j%5==0 else .0033,ht,.002),red if main else H.oxide,0,(0,0,a),root)
  if main:
   x=-.649*sin(a);y=.649*cos(a);txt=str(j//5 or 60)
   label(root,txt,(x,y,.213),.119 if len(txt)>1 else .056,red if j%75==0 else B.ink,'bold',1.)
   if full:
    oval('Cabochon',(-.832*sin(a),.832*cos(a),.212),(.013,.013,.009),red,root,16)
  if full and j%2==0:
   block('Coin edge',(-.923*sin(a),.923*cos(a),.126),(.011,.004,.046),gold,.001,(0,0,a),root,segments=1)
 for i in range(8 if full else 2):
  ring('Concentric engine turning',(0,0,.21),.511+i*.004,.00131,H.face,root,res=134)
 if full:
  # Shallow engraved waves and gilt batons on the main dial.
  for s in [-1,1]:
   for i in range(12):
    r0=.236+i*.0215
    def arc(a):
     return (s*r0*cos(a),r0*sin(a),.2112,.9-.561*(abs(a)/.547)**2)
    tube('Rose engine',[arc(-.51+j*.017) for j in range(61)],.00119,H.face,root,res=1)
   B.pip('heart' if s<0 else 'spade',(.376*s,.0,.214),.053,H.frame,root)
   ring('Ink cartouche',(.376*s,.0,.213),.086,.002,gold,root,res=38)
  for i in [1,2,4,5,7,8,10,11]:
   a=tau*i/12
   w=.549
   block('Applied baton',(w*sin(a),w*cos(a),.213),(.017,.049,.011),gold,.0047,(0,0,-a),root)
 # Crown, pusher and flattened bow.
 crown=empty('Winding mechanism',(0,.923,.108),root,(-pi/2,0,0))
 lathe('Crown stem',(0,0,0),[(.131,-.057),(.122,.018),(.066,.054),(.054,.083),(.111,.127)],gold,52,par=crown)
 lathe('Knurled pusher',(0,0,0),[(.098,.112),(.147,.144),(.159,.173),(.151,.206),(.106,.227)],H.face,132,par=crown,flutes=33,depth=.047)
 cyl('Stop button',(0,0,.239),.102,.047,blue,.016,par=crown)
 ring('Bow',(0,1.191,.117),.237,.027,gold,root)
 for f in [-1,1]:
  cyl('Clevis',(.114*f,1.019,.117),.056,.111,gold,.008,(0,pi/2,0),root)
  cyl('Clevis pin',(.159*f,1.019,.117),.041,.032,pale,.005,(0,pi/2,0),root)
 # Guilloché and running train at six o'clock.
 for y,r in [(-.276,.211),(.231,.211)]:
  cyl('Recessed aperture',(0,y,.213),r,.004,blue if y>0 else H.shadow,.0006,par=root)
  for rad0,b,m in [(r,.011,bronze),(r-.007,.004,pale),(r+.017,.002,H.frame)]:
   ring('Aperture trim',(0,y,.218),rad0,b,m,root,res=62)
 if full:
  for i in range(49):
   p=tau*i/49
   block('Gear cut',(.182*cos(p),-.276+.182*sin(p),.215),(.031,.006,.005),H.face,par=root,rot=(0,0,p))
 r1=I.gear(-.063,-.324,.22,.104,root,H.face,21)
 r2=I.gear(.091,-.245,.22,.079,root,gold,16)
 for g in [r1,r2]:
  g.scale.z=.112
  oval('Ruby',(0,0,.147),(.011,.011,.051),H.bead,g,16)
 bal=empty('Balance staff',(-.056,-.214,.244),root)
 ring('Balance',(0,0,0),.102,.004,pale,bal,res=42)
 for i in range(3):
  a=tau*i/3
  block('Spoke',(.051*cos(a),.051*sin(a),0),(.103,.011,.005),gold,.002,(0,0,a),bal,segments=2)
 oval('Cap stone',(0,0,.005),(.018,.018,.007),red,bal)
 if full:
  tube('Spiral',[(.093*u*cos(9*tau*u),.093*u*sin(9*tau*u),.002) for u in [j/300 for j in range(301)]],.0017,blue,bal,res=1)
 label(root,"KING’S TABLE",(.0,.476,.213),.397,H.oxide,'cinzel')
 label(root,"SEC",(.0,.112,.223),.102,H.buff,'sans',1.223)
 # The two digits jump independently on their sapphire drums.
 cylinders=[]
 for i in [0,1]:
  g=empty('Seconds wheel',((i-.5)*.133,.274,.16),root)
  for j,dig in enumerate(('11','45')[i]):
   face=empty('Seconds dial',(0,0,0),g,(pi/2*j,0,0))
   block('Sapphire',(0,0,.051),(.128,.131,.071),B.mid,.004,par=face)
   label(face,dig,(.0,.0,.089),.052 if i==0 else .092,H.buff,'bold')
  cylinders.append(g)
 rectwire('Seconds cartouche',(0,.274,.232),.276,.158,.022,.0067,H.face,root)
 needle=empty('Sweep seconds',(0,0,.274),root)
 mesh('Counterpoise',[(-.014,-.184,0),(.014,-.184,0),(.0085,.554,0),(-.0085,.554,0)],[(0,1,2,3)],red,parent=needle)
 tube('Seconds window',[(.086*cos(tau*j/60),.645+.094*sin(tau*j/60),0) for j in range(60)],.008,red,needle,cyclic=True,res=2)
 mesh('Pointer',[(-.023,.729,0),(.023,.729,0),(.0,.782,0)],[(0,1,2)],red,parent=needle)
 ring('Teardrop',(0,-.219,0),.049,.009,red,needle,res=32)
 for r,h,b,m in [(.075,.222,.021,H.face),(.058,.26,.05,blue),(.049,.284,.021,pale),(.026,.296,.014,red)]:
  cyl('Pivot',(0,0,h),r,b,m,.003,par=root,res=48)
 def clock(h):
  advance=sm(.863,.935,h)
  a=max(h-.936,0)
  seconds=14.+advance+.077*exp(-17*a)*sin(46*a)
  needle.rotation_euler.z=-seconds*pi/30
  cylinders[1].rotation_euler.x=-pi*.5*advance-.081*sin(a*35)*exp(-11*a)
  for ob in (needle,cylinders[1]):k(ob,'rotation_euler')
  for o,m in [(r1,1.882),(r2,-2.468)]:
   o.rotation_euler.z=m*min(.936,h);k(o,'rotation_euler')
  bal.rotation_euler.z=2.268*sin(tau*3.164*h)
  k(bal,'rotation_euler')
 return root,clock
def chain(root):
 # Lay an alternating series of ovals on the felt behind the crown.
 prev=Vector((0,1.459,.058))
 for i in range(24):
  a=i*.067
  p=Vector((.041+.84*a-.072*sin(4.03*a),1.416+.079*sin(2.71*a)+.025*sin(7.19*a)-.121*a*a,.046 if i%2 else .038))
  if i==0:p.x=.025
  direction=p-prev;prev=p
  r=ring('Anchor link',p,.054,.0097,pale if i%2 else gold,root,(1.279 if i%2 else .213,0,atan2(direction.y,direction.x)),res=22)
  r.scale.y=.631

def seal(parent,pos,size,color,what='heart',seed=1):
 rng=random.Random(41+seed);seal=empty('Broken wax seal',pos,parent,(0,0,rng.uniform(-.176,.167)))
 seal.scale=(size,)*3
 ring1=[(.0,.0),(.57,.012),(.716,.033),(.742,.121),(.875,.178),(.977,.18),(1.066,.087),(1.04,.017),(.997,-.018),(.0,-.018)]
 vs=[];fs=[];N=89
 # Warm wax around a crisp stamped centre, with a slightly uneven meniscus.
 for j,(r,h) in enumerate(reversed(ring1)):
  for i in range(N):
   a=tau*i/N;delta=sin(a*3)+.94*cos(a*7)+.93*sin(a*5+.21)+.59*sin(15*a)
   v=sm(.741,1.102,r)
   vs.append(((r+delta*.058*v)*cos(a),(r+delta*.058*v)*sin(a),h+v*.022*delta))
   if j:
    k0=j*N+i;k1=j*N+((i+1)%N)
    fs.append((k0-N,k1-N,k1,k0))
 mesh('Wax flow',vs,fs,color,parent=seal,smooth=True)
 for r,z,b in [(.754,.077,.027),(.621,.042,.012)]:ring('Seal rule',(0,0,z),r,b,gold,seal,res=60)
 B.pip(what,(0,0,.054),.459,H.brass,seal)
 for i in range(4):
  a=rng.uniform(0,tau)
  b=rng.uniform(.047,.117)
  oval('Spill',(1.24*cos(a),1.27*sin(a),.013),(b,.76*b,.055),color,seal,14)
 return seal
words=[
 ('Vanessa','Need a little','hint?',.698,'I'),
 ('Scarlett',"Just don’t expect",'a hint.',.65,'II'),
 ('Victoria','Take your time.','',.737,'III'),
 ('Vanessa',"Even I’m getting",'impatient!',.711,'III')]
def billet(j):
 name,m0,m1,nw,ch=words[j]
 par=empty('Note from '+name)
 v=Shader('Handmade notepaper',('f2e1af','ffb4ac','c0c3ee','ffc1b2')[j],.0,.657,.01)
 q=v.noise(v.coord(),194.,3.,.33)
 v.p('Base Color',v.mix(q,('f0c896','e5888e','9eaccc','fa9e8b')[j],('fff8df','fff1d3','fbffff','fff8cf')[j]))
 v.bump(q,.236,.00072)
 # Deckled edges and a gently lifted paper corner.
 icol=['780914','511027','0d1e54','7c090e'][j]
 m=surface('Nib ink',icol,.016,.572,.016)
 wax=surface('Sealing wax',['98061c','8e0211','2c1384','86000c'][j],.128,.329,.27)
 w=2.176;h=1.444
 rounded('Notepaper',(0,0,0),w,h,.047,.0127,v.m,.002,par)
 for width,rim,z,th,M in [(.039,.026,.0066,.0049,H.face),(.077,.019,.0068,.0023,m)]:
  rectwire('Double rule',(0,0,z),w-width*2,h-width*2,rim,th,M,par)
 for f in [-1,1]:
  B.emblem((f*.897,.529,.009),.06,H.frame,par,pi/8,8)
  tube('Printed rule',[(f*.482,.512,.008,.1),(f*.717,.512,.008),(f*.819,.512,.008,.1)],.0046,H.frame,par,res=1)
  B.pip(['heart','diamond','spade','heart'][j],(f*.849,.493,.008),.034,m,par)
 label(par,'CHAPTER  '+ch,(0,.504,.009),.754,m,'cinzel',1.133)
 # A separate nib, slant and line composition for each correspondent.
 font=['Caveat-Strong.ttf','Kalam-Regular.ttf','Cormorant-Italic.ttf','Caveat-Strong.ttf'][j]
 body=empty('The waiting line',(.0,.027,.009),par,(0,0,[.037,-.007,.012,-.021][j]))
 a=label(body,m0,(.0,.182 if m1 else .052,.0),[1.487,1.694,1.73,1.828][j],B.ink if j==0 else m,font,1.,ink=.00054)
 if m1:
  b=label(body,m1,(.0,-.116,.0),[.666,.716,.0,1.274][j],B.ink if j==0 else m,font,1.,ink=.00054)
 # Initials are handwritten separately from the embossed stationery.
 sig=label(par,name,(.419,-.459,.01),nw,m,['Allura-Regular.ttf','Kalam-Regular.ttf','Allura-Regular.ttf','Allura-Regular.ttf'][j],1.011,ink=.00056)
 sig.rotation_euler.z=.048 if j!=1 else -.043
 tube('Hairline',[(-.451,-.46,.008,.28),(-.231,-.46,.008),(-.063,-.46,.008,.22)],.0043,H.frame,par)
 seal(par,(-.761,-.419,.011),.167,wax,['heart','diamond','spade','heart'][j],j)
 if j==3:
  for i in range(2):
   tube('Underscore',[(-.653,-.254-.041*i,.01,.37),(-.163,-.234-.041*i,.01),( .574,-.249-.015*i,.01,.21)],.012,m,body,res=2,bez=True)
 return par
def prepare(intro=False,timepiece=True):
 G.init_pal();B.inks();H.decor()
 world('2c3354',.213)
 C.table(r=3.352)
 # No occupants. A cocktail lounge appears over the far side of the table.
 if intro:
  C.cabinet_scene(9.913,-.177,17,True)
  C.chandelier((1.819,6.37,3.02),.91)
  for i in (-1,0,1):
   G.chair((3.923*sin(i*.948),3.923*cos(i*.948),-1.586),-i*.948,2.067,colour=G.lincoln if i==0 else deep)
   if i:
    lamp((3.21*i,6.249,1.921),2.697)
    area('Lounge',(2.018*i,2.713,3.118),(1.327*i,3.93,1.122),61,'ffb661',.711,2.37)
  area('Reader',(0,2.516,2.593),(0,3.917,.68),44,'ffdf83',1.117,1.956)
  bokeh(4.93,6.125,39,.051,3.134,seed=839)
 sides=[]
 for j in range(6):
  o=J.card('Untouched hand',B.stock,.732,th=.0082)
  q=.310*(j-2.5)
  o.location=(1.474*sin(q),-2.746+.774*cos(q),.006+.009*j)
  o.rotation_euler.z=-q-.116
  sides.append(o)
 for j in range(9):
  o=J.card('Draw pile',B.stock,.767,th=.012)
  o.location=(.976+.073*cos(3*j),1.938+.077*sin(4*j),.0063+.0122*j)
  o.rotation_euler.z=-.257+.037*sin(1.704*j)+.065*(j==8)
 w=None
 if timepiece:
  w,clock=watch((-.752,1.851,.0),.673,.216,full=intro)
  chain(w)
 area('Chandelier',(-.57,-.139,4.764),(0,0,0),131,'fff1cc',2.125,1.867)
 area('Pocket',( .863,2.821,2.053),(-.603,1.124,.227),52,'ffb766',2.143,.479)
 area('Lights in the rain',(2.352,-1.118,1.572),(.761,.391,.137),36,'89e7ff',.223,2.621)
 left=area('Chapter left',(-2.757,-.414,1.169),(-.637,1.233,.061),69,'ff8751',.371,2.874)
 right=area('Chapter right',(2.372,1.769,1.338),(.78,-.061,.047),54,'56e4e4',1.319,1.279)
 return (clock if w else lambda t:0),left,right
def idle_watch():
 clock,l,r=prepare(True)
 def action(t):
  clock(t)
  a=sm(-.332,.97,t)
  b=smoother(1.018,1.868,t)
  spin=sm(-.32,1.819,t)
  eye=path((-.326-.314*a,1.107+.189*a,1.987+.632*a),(-.064,-1.062,1.127),b)
  target=path((-.619-.132*a,1.838,.157),(-.014,3.492,.765),b)
  focus=path((-.674,1.989,.167),(-.021,4.886,.822),sm(1.289,1.893,t))
  lens(eye,target,48.893-4.526*a-14.173*b,.397+.214*a-.337*b,focus,roll=-11.176+10.572*spin)
 animate(64/30,action)
def message(i):
 clock,left,right=prepare()
 nframes=[63,65,60,138]
 off=[64,127,192,252][i]/30
 # The same table and camera are matched at three lights. The slips have actually stacked up.
 slips=[billet(j) for j in range(i+1)]
 cuts=[(.382,.277,-.139),(-.408,-.153,.181),(.002,.143,-.061),(-.011,-.132,.01)]
 for a,light in enumerate((left,right)):
  light.data.color=color([('ff8442','95e4d2'),('ff1858','ff6122'),('7354ff','42eeef'),('ff732a','ff3164')][i][a])[:3]
  light.data.energy=(89.631 if a==0 else 54.192)*(1.479 if i>=1 else 1.)
 def act(t):
  g=t+off;clock(g)
  for j,o in enumerate(slips):
   u=g-[64,127,192,252][j]/30
   final=j==3
   arrive=.491 if not final else .39
   fly=1-(1-sm(-.081,arrive,u))**1.674
   spin=[-.093,.069,-.044,.012][j]
   gain=1.+.055*final
   skip=max(.0,u-arrive+.055)
   tap=.049*exp(-13*skip)*abs(sin(32*skip))
   prev=sm(1.818,2.36,u) if j<3 else 0.
   # Slide in from beyond the upper frame, tails still flexed upwards.
   x=[.613,-.893,.261,-.49][j]*(1.-fly)
   y=(3.396 if j<3 else .117)*(1.-fly)
   z=(.561 if j<3 else 3.312)*(1.-fly)+.0072+.0491*j+.236*sin(fly*pi)+tap
   dx,dy,rz=cuts[j]
   o.location=(x-.037+dx*prev,y+.026+dy*prev,z)
   o.rotation_euler=(.291*(1.-fly)-tap,.136*sin(pi*fly)+.513*(1.-fly)*final,spin+(rz-spin)*prev+(.531 if j%2 else -.717)*(1.-fly))
   o.scale=(gain,)*3
   k(o,'location','rotation_euler','scale')
  q=sm(-.379,2.093,t)
  comp=sm(.431,3.79,t) if i==3 else .0
  shake=0.0
  if i==3 and t>.34:shake=.039*sin((t-.34)*46)*exp(-(t-.34)*12)
  eye=(.128-.223*q,-1.419+.278*q-.364*comp,4.262+.029*i-.199*q+.499*comp+shake)
  lens(eye,(-.003,.067+.076*q-.491*comp,.011+i*.059),31.643-.072*i-.967*comp,.813+.234*comp,(0,.057,.009+.0491*i),roll=1.681*(1.-q)-.817*q+shake*86)
 animate(nframes[i]/30,act)
def idle_kind():message(0)
def idle_sharp():message(1)
def idle_calm():message(2)
def idle_enough():message(3)
