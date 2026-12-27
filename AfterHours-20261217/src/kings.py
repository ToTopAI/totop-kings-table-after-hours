"""12 • A playable bluff. The chapter one deal 16489 with a typographic, figure-free deck."""
from atelier import *
from club import table,cabinet_scene,game_light,bokeh
import pressed as R
from jewels import dust,twinkle,card,foil
def hand():
 order=('heart','spade','diamond','club','heart')
 return [R.rank(s,order[j],.881) for j,s in enumerate('KKKKA')]
def spread(cards,t=3):
 for i,c in enumerate(cards):
  p=i-2
  u=sm(-.31+.087*i,.581+.073*i,t)
  c.location=(p*(.289+.18*u),-1.106-.058*p*p-.238*(1-u),.0095+.0181*i+.091*(1.-u))
  c.rotation_euler.z=-p*rad(9.151)*u-.042*(1-u)
  k(c,'location','rotation_euler')
def pair():
 c=R.rank('JOKER',w=1.042)
 return c,R.clone(c,name='The second wild')
def layout(js,t=6,flip=False):
 for i,j in enumerate(js):
  f=2*i-1
  slide=sm(.841+.402*i,1.538+.404*i,t) if not flip else 1.
  throw=clamp((t-.047-i*.239)/.884) if flip else 0
  u=sm(-.01,1.01,throw)
  rise=sin(pi*throw)
  dance=max(0.,t-1.001-i*.239)
  settle=abs(sin(dance*28))*exp(-13.5*dance) if flip else 0.
  a=rad(4.2*f)
  j.location=(f*.618+f*(1-slide)*.38+.031*rise*f,.653+.079*f+4.22*(1-slide)-.492*u,.0081+1.34*sm(.987,.471,slide)+.896*rise+.031*settle)
  j.rotation_euler=(-.071*(1-slide)-.161*rise,pi*(1.-u),-.45*f*(1-slide)+a*(1-.57*u)+f*.118*rise)
  k(j,'location','rotation_euler')
def striker(loc=(1.475,1.53,0),scale=.731):
 root=empty('Challenge bell',loc);root.scale=(scale,)*3
 pr=[(.501,0),(.562,.03),(.561,.091),(.532,.126),(.489,.133),(.476,.166),(.474,.193),(.449,.214),(.387,.228),(.341,.229)]
 lathe('Bakelite', (0,0,0),pr,enamel,120,par=root,flutes=74,depth=.006)
 for r,z,b,m in [(.558,.04,.013,gold),(.541,.12,.011,pale),(.481,.178,.009,gold),(.433,.221,.021,bronze),(.383,.246,.01,pale)]:
  ring('Pinstripe',(0,0,z),r,b,m,root)
 cyl('Bell stem',(0,0,.261),.119,.136,bronze,.004,par=root)
 g=alloy('Nickel silver','edc27c',.189,.931,.028)
 body=empty('The struck bell',(0,0,.238),root)
 pr=[(.433,.066),(.438,.042),(.471,.017),(.503,.023),(.504,.049),(.485,.061),(.477,.076),(.462,.089)]
 pr+=[(.462*cos(.5*pi*i/36),.089+.374*sin(.5*pi*i/36)) for i in range(1,33)];pr+=[(.073,.467),(.071,.485)]
 lathe('Spun brass',(0,0,0),pr,g,136,par=body)
 for r,z,b,m in [(.502,.042,.008,pale),(.477,.076,.006,bronze),(.46,.12,.0043,gold),(.453,.156,.0051,bronze),(.145,.449,.014,gold),(.097,.469,.026,bronze)]:
  ring('Stamped',(0,0,z),r,b,m,body)
 lathe('Pivot',(0,0,.466),[(.091,.012),(.073,.034),(.078,.047),(.063,.066)],pale,96,par=body)
 top=empty('Plunger',(0,0,.491),body)
 lathe('Hammer',(0,0,0),[(.035,-.14),(.038,.157),(.061,.162),(.071,.181),(.138,.202),(.156,.22),(.15,.247),(.126,.258),(.025,.27)],g,96,par=top)
 ring('Crown',(0,0,.247),.138,.012,bronze,top)
 oval('Cap',(0,0,.261),(.126,.126,.046),R.merlot,top,res=40)
 return body,top
def signal():
 rack,rot=R.rotary(None,[None,'TWO KINGS'],2.112,.43,bulbs=True,line=R.ivory)
 rack.location=(0,2.169,.517);rack.rotation_euler.x=-.288
 rounded('Foot',(0,2.17,.068),2.531,.791,.12,.134,enamel,.023)
 rectwire('Rail',(0,2.17,.068),2.531,.791,.12,.011,gold)
 for f in [-1,1]:
  for j in range(3):
   cyl('Leg',(1.063*f,2.12+j*.066,.189),.027,.223,gold,.005)
  cyl('Fluted pivot',(f*1.194,2.17,.517),.117,.129,bronze,.015,(0,pi/2,0))
  cyl('End cap',(f*1.27,2.17,.517),.081,.026,gold,.011,(0,pi/2,0))
 return rot
def stage(back=False):
 stage_world(.15);table(r=3.143)
 game_light()
 if back:
  cabinet_scene(y=6.688,z=-.59,seed=161)
  for f in [-1,1]:
   lamp((f*2.79,2.902,1.47),1.96)
   point('Window',(f*2.68,2.703,1.53),17,'ff8829',.17)
  bokeh(5.,3.926,66,-.14,3.014,seed=327)
  block('Parquet',(0,0,-1.817),(21,14,.121),wall)
 else:
  block('Private carpet',(0,0,-1.313),(17,14,.116),deep)
def kings_deal():
 R.inks();cards=hand();js=pair();rot=signal();body,top=striker((1.615,.409,0),.682);stage()
 def move(t):
  u=sm(-.34,1.21,t);v=sm(.822,2.828,t)
  spread(cards,t);layout(js,t)
  loc=(.023-.064*u,-1.763+.611*u-.679*v,5.617+.486*u+.589*v)
  eye=(.01,-.622+.397*u+.276*v,.044)
  lens(loc,eye,37.81,.507,(0,-.981+1.619*v,.047),roll=-4.4+6.581*u-.791*v)
 animate(69/30,move)
def kings_claim():
 R.inks();js=pair();rot=signal();body,top=striker((1.615,.409,0),.682);stage(True)
 def move(t):
  u=sm(.137,.701,t);v=sm(-.271,2.001,t);b=max(0,t-.686)
  layout(js)
  rot.rotation_euler.x=-pi/2*u-exp(-12*b)*.103*sin(b*31.0);k(rot,'rotation_euler')
  lens((.785-.94*v,-2.637+.816*v,1.52-.551*v),(.0,2.02,.466+.084*v),33.319,.197,(.0,1.933,.399),roll=-6.+7.1*v)
 animate(49/30,move)
def kings_scan():
 R.inks();cards=hand();js=pair();stage()
 def move(t):
  spread(cards);layout(js)
  # Follow the arc of the indexes, landing on four.
  p=mix(-2.18,1.23,sm(-.303,2.535,t))
  x=.469*p-.298*cos(rad(-p*9.151))-.479*sin(rad(-p*9.151))
  y=-1.106-.058*p*p+.487*cos(rad(-p*9.151))-.298*sin(rad(-p*9.151))
  z=.009+.0181*(p+2)
  a=sm(-.2,2.5,t)
  lens((x-.263+.279*a,y-1.427+.124*a,1.023+.174*a),(x+.067,y-.061,z),41.917,.302,(x,y,z),roll=-16.11+23.71*a)
 animate(68/30,move)
def kings_bell():
 R.inks();js=pair();rot=signal();body,top=striker((1.615,.409,0),.682);stage(True)
 def move(t):
  u=sm(-.2,1.483,t);p=sm(.343,.451,t)-sm(.452,.761,t);f=max(.0,t-.427)
  body.rotation_euler.x=.056*exp(-4.1*f)*sin(61.2*f)
  top.location.z=.491-.114*p-.014*sin(31*f)*exp(-6*f);k(body,'rotation_euler');k(top,'location')
  layout(js);rot.rotation_euler.x=-pi/2
  lens((2.591-.58*u,-.984+.173*u,.787+.231*u),(1.621,.399,.304+.054*u),34.321,.24,(1.61,.227+.169*u,.301+.18*u),roll=-4.9+8.109*u)
 animate(36/30,move)
def kings_dare():
 R.inks();cards=hand();js=pair();rot=signal();body,top=striker((1.615,.409,0),.682);stage()
 def move(t):
  spread(cards);layout(js);rot.rotation_euler.x=-pi/2
  u=sm(-1.29,3.941,t)
  lens((.021,-2.446+.53*u,7.101-.51*u),(0,.075,.027),37.753,.622,(0,.171,.051),roll=-1.43+2.936*u)
 animate(78/30,move)
def kings_show(queens=False):
 R.inks();cards=hand()
 js=[R.rank('Q',suit,1.042) for suit in ['diamond','spade']] if queens else pair()
 rot=signal();body,top=striker((1.615,.409,0),.682);stage()
 # Set into an ebonite rail in the cloth below the discard.
 port=empty('Wild-card rail',(0,-.923,.079))
 rounded('Inlay',(0,0,0),2.374,.391,.067,.104,bronze,.022,port)
 rounded('Black enamel',(0,0,.047),2.322,.352,.061,.043,R.ink,.017,port)
 rectwire('Fluting',(0,0,.067),2.253,.292,.053,.006,gold,port)
 g=Shader('Letter by letter','ac8031',.581,.289,.116,'ffde80',0)
 g.m.cycles.emission_sampling='NONE'
 R.printline('BLUFF  CAUGHT' if queens else 'JOKERS  ARE  WILD',0,0,1.879 if queens else 1.962,g.m,port,.077,'cinzel',depth=.005,b=.0014,tracking=1.073)
 for f in [-1,1]:
  R.emblem((f*1.044,0,.071),.046,g.m,port)
 def move(t):
  spread(cards);layout(js,t,True);rot.rotation_euler.x=-pi/2
  u=sm(-.26,1.32,t);v=sm(1.082,3.851,t)
  # Same framing until the reveal. Give each result a different, readable landing.
  d=.092*sm(3.765,4.277,t)-.043*sm(4.243,5.163,t)
  rake=(-31.4 if not queens else 26.3)*d
  glint=sm(3.893,4.137,t)-sm(4.137,4.619,t)
  x=sm(1.021,1.601,t)
  port.location.z=-.192+.256*x;k(port,'location')
  for i,c in enumerate(cards):
   c.location.y-=1.228*sm(.024,.847,t);k(c,'location')
  g.p('Emission Strength',.036+2.713*sm(1.26,1.424,t)-1.019*sm(1.428,1.767,t)+1.031*glint);k(g.bs.inputs['Emission Strength'],'default_value')
  lens((-.617+.727*u-.124*v,-3.014+2.039*u+.341*v,3.806+1.46*u+.281*v-3.31*d),(.0,.381-.438*u-.073*v,.026+.211*(1-u)),34.117+.752*u,.369+.071*v,(0,.494-.362*u,.036+.867*sin(pi*sm(0,1.168,t))),roll=5.234-11.319*u+8.372*v+rake)
 animate(150/30,move)
