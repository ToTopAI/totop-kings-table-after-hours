"""08 • The Missing K. A caper played by one heavy letter and four silent cards."""
from atelier import *
from club import table,cabinet_scene,game_light,chandelier
from jewels import diamond,twinkle
import grand as G,rain as A,belle as B,pressed as R
W=.781;H=W*642/444
def brassK(par=None,light=None):
 root=empty('Stolen property',parent=par)
 m=light or surface('Polished letter','ffd476',.823,.171,.224,'ff9b22',.372)
 for i,(depth,bevel,m0,w,z) in enumerate([(.021,.0024,bronze,.331,.0),(.018,.0017,pale,.323,.012),(.011,.0015,m,.311,.024)]):
  o=text3('K',(0,0,z),.35,m0,'cinzel',root,(0,0,0),depth,bevel,1.0,width=w)
 return root
def sign(kind):
 G.init_pal();R.inks();world('162444',.317)
 root=empty('The missing letter',(.0,0,1.0))
 block('Armature',(0,0,.662),(2.959,.083,.093),enamel,.017,par=root)
 tube('Brace',[(1.466,0,1.278),(-.733,0,.672)],.036,gold,root)
 for f in [-1,1]:
  x=.733*f
  cyl('Stud',(x,0,.684),.056,.078,gold,.011,par=root)
  for j in range(8):
   r=ring('Chain',(x,0,.638-.087*j),.058,.011,pale,root,(pi/2,0,pi/2*(j%2)+.198),res=28)
   r.scale.x=.719
 plaque=empty('Hanger',parent=root)
 rounded('Enamel of the night',(0,0,-.923),2.326,1.816,.273,.139,A.sign_glaze(),.041,plaque,(pi/2,0,0))
 for a,b,m in [(.0,.024,bronze),(.041,.018,gold),(.087,.008,G.sun),(.112,.004,pale),(.156,.008,gold)]:
  rectwire('Enamel crest',(0,-.079,-.924),2.292-a,1.802-a,.246-a*.38,b,m,plaque,(pi/2,0,0))
 embl=artfan((0,-.082,-.579),.317,plaque,pale,G.sun,steps=12)
 embl.scale=(1.593,1.,.986)
 light=Shader('Live circuit','ffd467',.801,.227,.156,'ffce64',.288)
 light.m.cycles.emission_sampling='NONE'
 # Use a real gap and oxidized sockets rather than a painted shadow.
 g=surface('Impression','130b08',.493,.531,.22)
 xk=-.65;zk=-.822
 for txt,x,z,w,m in [('ING’S',.193,zk,1.227,light.m),('TABLE',0,-1.253,1.594,light.m),('K',xk,zk,.318,g)]:
  text3(txt,(x,-.087,z),.364,m,'cinzel',plaque,deep=.011,b=.0026,spacing=1.057,width=w)
 for x,z in [(-.109,.088),(-.109,-.079),(.061,.077),(.061,-.083)]:
  cyl('Screw hole',(xk+x,-.103,zk+z),.012,.016,bronze,.003,(pi/2,0,0),plaque,res=22)
  oval('Socket',(xk+x,-.113,zk+z),.0089,jet,plaque,res=14)
 for s in [-1,1]:
  tube('Spear',[(s*.053,-.089,-1.557),(s*.589,-.089,-1.557,.186)],.009,G.wrt,plaque)
 diamond('Seal',(0,-.118,-1.552),.034,plaque).rotation_euler.x=pi/2
 y0=-.136
 stolen=brassK(plaque,light.m)
 sparks=[];rng=random.Random(75)
 for i in range(39):
  a=rng.uniform(-pi,pi);v=rng.uniform(.361,3.32);f=rng.random()
  sp=oval('Spark',(xk,-.156,zk),(.003,.004,.009),rng.choice([lightbulb,G.halo,G.sun,cold]),plaque,res=8)
  sparks.append((sp,v*cos(a),v*sin(a),f*.159,rng.uniform(.017,.069)))
 water=B.rain_beads(plaque)
 rain=A.downpour(x0=6.81,y0=-.464,w=4.256,d=3.629,n=58,groups=8,speed=7.352)
 bpy.data.objects['Summer rain'].location.x=.203
 # Black-blue street, amber windows receding in the rain.
 block('Midnight wall',(0,8.081,0),(28,1.06,22),G.basalt)
 for i in range(13):
  x=(i-6)*1.77
  for j in range(6):
   z=(j-3)*1.92+.324
   block('Window',(x,7.493,z),(1.61,.092,1.619),rng.choice([G.haze,G.stain,G.sable,G.stain,G.stain]),.011)
   block('Mullion',(x,7.412,z),(.066,.084,1.659),wall,.007)
  block('Cornice',(0,7.014,i*1.924-6.291),(23,.884,.142),G.deco,.011)
 curtains((3.69,2.61,-2.838),3.147,7.077,deep,folds=13)
 for s in [-1,1]:
  lamp((s*2.27,1.24,.365),1.572)
  point('Gold flecks',(s*2.131,1.196,.023),23,'ffbb67',.116)
 bokeh(6,4.43,138,-4.,4.,seed=36)
 area('Window',(-2.051,-2.527,2.336),(0,0,.081),76,'ffc072',.68,2.877)
 area('Neon return',(2.33,-2.13,.203),(0,0,-.02),61,'769aff',.4,2.33)
 area('Broad',(-.157,-1.122,-2.54),(0,0,-.224),31,'ff8531',1.34,.35)
 area('Street',(0,1.972,1.315),(0,0,-.046),188,'3baaff',4.712,1.893)
 flash=point('Contact',(xk,-.213,zk),0,'ffe2a5',.071,plaque)
 def move(t):
  u=sm(-.167,1.627,t)
  date=[.01,.098,.196][kind]
  e=max(0,t-date)
  wobble=sin(e*14)*exp(-3.626*e)
  water(t);rain(t)
  plaque.rotation_euler=(.054*sin(t*4.44)+.041*wobble,.051*sin(t*3.31+.3)+.039*wobble,.005*sin(t*4.39))
  k(plaque,'rotation_euler')
  a=sm(-.066,.374,t) if kind==2 else 0.
  if kind==2:
   stolen.location=(xk+2.016*(1-a),y0-1.782*(1-a),zk-2.871*(1-a)+.066*wobble)
   stolen.rotation_euler=(pi/2+3.351*(1-a),.13*wobble,-3.34*(1-a))
  else:stolen.location=(4.632,2.19,0)
  k(stolen,'location','rotation_euler')
  lvl=(.39 if kind==0 else (.46+sm(.081,.337,t)*3.478+1.284*sin(46*t)*exp(-1.045*t) if kind==1 else 3.59))
  light.p('Emission Strength',max(.096,lvl));k(light.bs.inputs['Emission Strength'],'default_value')
  origin=[.091,.237,.361][kind]
  ts=t-origin
  flash.data.energy=(1.99 if kind==0 else 14.381)*exp(-(ts/.036)**2);k(flash.data,'energy')
  for o,vx,vz,df,r in sparks:
   f=ts-df;h=max(0.,f)
   o.location=(xk+vx*h,-.176-h,zk+vz*h-5.93*h*h)
   q=sm(-.016,.018,f)*(1-sm(.104,.387,f))
   o.rotation_euler.y=atan2(vx,vz-11.86*h)
   o.scale=(max(.00001,.0027*q),max(.00001,.0028*q),max(.00001,r*q))
   k(o,'location','rotation_euler','scale')
  if kind==0:
   v=sm(1.211,1.551,t)
   eye=(1.137-1.298*u,-4.239+.526*u,-.567+.922*u-.137*v)
   target=(-.051-.039*u,.0,.021+.038*u-1.07*v)
   lens(eye,target,30.312,.272,(xk*.766,-.129,.18),roll=3.36-6.238*u-7.391*v)
  elif kind==1:
   v=sm(-.187,.942,t)
   lens((-1.673+.708*v,-1.971+.363*v,.044+.411*v),(-.636,-.118,.142),34.927,.192,(-.686,-.126,.198),roll=-4.815+5.811*v)
  else:
   v=sm(-.092,.93,t)
   lens((-1.226+1.723*v,-2.979-1.119*v,.081-.461*v),(-.331+.331*v,-.129,.014),31.881,.273,(-.168,-.118,.253),roll=-6.186+7.862*v)
 animate([44,23,32][kind]/30,move)
def theft_loss():sign(0)
def theft_circuit():sign(1)
def theft_fix():sign(2)

def stage():
 stage_world(.163);table(r=3.212)
 cabinet_scene(y=5.817,z=-.627,seed=518)
 chandelier((.398,3.86,2.553),.694)
 for f in [-1,1]:
  lamp((2.873*f,2.119,1.087),1.476)
  point('Warm pool',(2.407*f,2.22,.816),14.7,'ff9660',.206)
  curtains((f*4.884,1.877,-.061),2.037,5.641,deep,folds=13)
 bokeh(4.129,3.295,78,-.183,3.043,seed=540)
 game_light(.041)
 area('Soft bounce',(-1.21,-2.554,1.327),(0,0,.53),42,'fff3d3',.714,1.781)
def performer():
 c=R.rank('Q','heart',W,style='covert')
 front=next(x for x in c.children if x.type=='FONT' and x.data.body=='Q')
 s=front.scale.copy()
 def hide(u):
  front.scale=s*max(.0001,1-u);k(front,'scale')
 return c,hide
def hop(t,freq=2.8,strength=.16):
 # A short two-corner waddle. Keep the bottom edge touching the ground.
 a=sin(t*pi*freq)*strength
 return a,H*.5*cos(a)+W*.5*abs(sin(a))+.006
def theft_drag():
 R.inks();q,hide=performer();lett=brassK()
 G.init_pal()
 G.main_wall(False);gates=G.threshold('single')
 world('0d2146',.39)
 tm=A.roadway(False)
 block('Tiled hallway',(0,2.761,-.032),(4.643,5.533,.064),G.jasper,.011)
 for j in range(6):
  block('Brass fillet',(0,.491+j*.581,.002),(3.801,.021,.004),gold,.001)
 cabinet_scene(y=5.54,z=-.43,seed=61)
 area('Foyer glow',(.13,1.692,2.569),(.09,-.113,.456),102,'ff9f3a',1.77,.68)
 area('Rain key',(-1.766,-2.544,2.713),(.0,-1.542,.687),93,'ffe7b7',1.61,2.333)
 area('Street',(1.761,-1.228,1.113),(.0,-1.246,.51),34,'53c5ff',.263,1.779)
 area('Cut',(-2.244,-1.662,.644),(.0,-1.565,.23),67,'ffc651',.431,1.887)
 area('Waist',(.32,-4.239,.746),(-.139,-1.563,.627),27,'ffe3bb',1.07,1.312)
 for s in [-1,1]:
  lamp((s*1.509,-.371,1.652),1.301)
  point('Lamp glow',(s*1.496,-.528,.928),21,'ffb137',.188)
  area('Sidewalk',(-s*1.777,-3.458,2.264),(.074,-1.677,.078),49,'357dff' if s>0 else 'ff3174',1.19,.531)
 drizzle=A.downpour(x0=.0,y0=-2.414,w=5.941,d=4.733,n=67,groups=7,speed=9.268)
 cable=[]
 for j in range(18):
  v=ring('Lucky chain',(0,0,0),.0186,.0067,R.gilt,rot=(0,0,0),res=20);v.scale.y=1.301
  cable.append(v)
 glint=twinkle((-.266,-1.462,.413),None,lightbulb)
 def move(t):
  G.swing(gates,1.199+t*1.307);tm.default_value=t;k(tm,'default_value');drizzle(t)
  p=sm(-.57,2.677,t);u=sm(-.261,2.587,t)
  y=-2.651+3.632*p+.053*sin(14*t)
  a,z=hop(t,3.048,.18)
  x=-.29+.368*p+.077*sin(9.57*t)
  q.location=(x,y,z);q.rotation_euler=(pi*.5-.062-.081*cos(19.1*t),a,-.278+.336*p-.096*a)
  k(q,'location','rotation_euler')
  off=Vector((.293,-.406,.012))
  foot=q.location+q.rotation_euler.to_matrix()@off
  drop=.141+.015*sin(13*t+pi/2)+.0045*abs(sin(14.438*t))
  lett.location=(.431-.12*u+.036*cos(t*4.1),y-.718+.028*sin(t*16),drop)
  lett.rotation_euler=(.861+.127*cos(13*t),.044*sin(21*t),.216+.123*sin(5*t))
  k(lett,'rotation_euler','location')
  v0=lett.location+lett.rotation_euler.to_matrix()@Vector((-.124,.128,0))
  glint.location=lett.location+lett.rotation_euler.to_matrix()@Vector((.127,.103,.048))
  glint.rotation_euler=(pi/2,0,-.146)
  glint.scale=(.00001+.131*exp(-((t-.569)/.123)**2),)*3
  k(glint,'location','rotation_euler','scale')
  for j,v0c in enumerate(cable):
   f=j/17
   v0c.location=path(foot,v0,f)-Vector((0,0,.069*sin(pi*f)))
   tangent=(v0-foot)-Vector((0,0,.069*pi*cos(pi*f)))
   v0c.rotation_mode='QUATERNION'
   v0c.rotation_quaternion=Y.rotation_difference(tangent.normalized())@Quaternion(Y,(j%2)*pi*.5+.164*sin(7*t+f))
   v0c.scale.y=max(1.,tangent.length/(.0186*17)*.692)
   k(v0c,'location','rotation_quaternion','scale')
  eye=(-.261+.677*u,y-3.016-.336*u,.783+.389*u)
  aim=(.088-.031*u,y-.227,.449+.137*u)
  focal=path(lett.location,q.location,sm(.172,.847,t))
  lens(eye,aim,36.767+.46*u,.291+.21*u,focal,roll=-5.31+9.331*u)
 animate(76/30,move)
def theft_disguise():
 R.inks();q,hide=performer();lett=brassK()
 stage()
 star=twinkle((.1,0.,.4),None,lightbulb)
 def move(t):
  u=sm(.294,1.223,t);v=sm(-.319,2.598,t);f=max(0.,t-1.21)
  arc=sin(pi*u)
  angle=-.024-.084*arc+.193*sin(15.287*f)*exp(-f*4.01)
  turn=.26-.353*v+.574*sm(1.496,1.895,t)-.729*sm(1.886,2.19,t)
  q.location=(.034-.026*v,.032+.031*arc,H*.501+.012+.5*W*abs(sin(angle)))
  q.rotation_euler=(pi*.5-.034,angle,turn)
  k(q,'location','rotation_euler')
  pivot=q.location+q.rotation_euler.to_matrix()@Vector((.0,.008,.029))
  lett.location=path((.085,-.666,.048),pivot,u)+Vector((.295*arc,-.007*arc,.712*arc))
  lett.rotation_euler=(.073+(2.5*pi-.106)*u,angle*u,-.747*(1.-u)+turn*u)
  k(lett,'location','rotation_euler')
  hide(sm(.877,1.173,t))
  star.location=pivot+q.rotation_euler.to_matrix()@Vector((.123,.111,.069))
  star.rotation_euler=(pi/2,.168,turn);star.scale=(.0001+.119*exp(-((t-1.279)/.086)**2),)*3
  k(star,'location','rotation_euler','scale')
  cam=(.967-1.386*v,-2.366+.278*v,1.754-1.158*v)
  aim=(.038,-.248+.283*v,.422+.167*v)
  lens(cam,aim,44.828-1.31*v,.197+.081*v,path((.084,-.662,.041),pivot,sm(.107,.97,t)),roll=6.112-7.018*v)
 animate(68/30,move)
def lineup(which):
 R.inks();q,hide=performer();lett=brassK()
 mates=[R.rank('K',suit,W,style='covert') for suit in ['spade','diamond','club']]
 stage()
 xs=[-1.249,-.415,1.249];y=-.06
 def move(t):
  enter=which==0;lift=which==1;end=which==2
  if enter:
   u=sm(.027,1.265,t);v=sm(-.239,2.116,t)
   x=.415+.517*(1-u);py=y-1.104*(1-u)
   lean,h=hop(t,3.229,.164*(1.-sm(.73,1.392,t)))
   roll=.03*sin(13*t)*exp(-1.593*max(.0,t-1.204))
   ang=.546*(1-u)-.382*sm(1.378,1.705,t)+.493*sm(1.711,2.01,t)
  elif lift:
   v=sm(-.071,.893,t);g=sm(.127,.619,t);x=.415;py=y-.123*sin(g*pi)
   lean=.174*sin(g*pi)*cos(11.431*t);roll=-.348*sin(g*pi);ang=.111+.442*sin(g*pi)
   h=H*.511+.098*sin(g*pi)
  else:
   v=sm(-.136,2.741,t);x=.415;py=y
   lean=-.054*sm(.247,1.041,t);roll=.061*sm(.797,2.286,t)
   ang=.111-.588*sm(.106,.554,t)+.931*sm(.576,1.037,t)-.476*sm(1.066,1.641,t)
   h=H*.506+W*.5*abs(lean)
  q.location=(x,py,h);q.rotation_euler=(pi*.5+roll,lean,ang);k(q,'location','rotation_euler')
  start=q.location+q.rotation_euler.to_matrix()@Vector((.0,.008,.029))
  d=sm(.176,.894,t) if lift else 1. if end else 0.
  hide(1-sm(.048,.276,d))
  lett.location=start+Vector((-.779*d,-2.383*d,1.368*d+.176*sin(pi*d))) if not end else (4.,0.,-4.313)
  lett.rotation_euler=(pi*.5+roll+4.76*d,lean-1.784*d,ang+5.813*d)
  k(lett,'location','rotation_euler')
  for i,other in enumerate(mates):
   g=sm(.0,1.271,t) if enter else 1.
   angle=-.096*xs[i]+(.053*sin(t*11.+i) if enter else 0.)
   tilt=.0
   b=.0
   if end:
    dt=t-[.839,.391,1.169][i];u=sm(.04,.401,dt);e=max(.0,dt-.415)
    b=abs(sin(21*e))*exp(-9.49*e)
    tilt=1.564*u-.161*b
    angle+=.101*sin(dt*17.)*sm(-.19,.137,dt)*(1-u)
   z=.013+H*.5*cos(tilt)
   other.location=(xs[i]+(-.184 if i<2 else .184)*(1-g),y-H*.5*sin(tilt),z)
   other.rotation_euler=(pi*.5+tilt,0.,angle)
   k(other,'location','rotation_euler')
  if enter:
   eye=(.957-1.216*v,-5.481-1.421*v,1.036+.579*v)
   tar=(.081,-.216,.602)
   lens(eye,tar,31.711,.317,(x,py,.546),roll=-2.716+4.128*v)
  elif lift:
   lens((-.089+.621*v,-2.283-.617*v,1.013-.311*v),(.333,-.041,.604),39.341,.172,path((.407,-.07,.582),start,.26),roll=5.211-12.063*v)
  else:
   eye=(.047,-6.509+1.913*sm(1.319,2.962,t),1.31+.563*v)
   tar=(.011+.251*v,-.087,.519)
   lens(eye,tar,31.977,.423,(.422,-.127,.644),roll=1.971-3.284*v)
 animate([62,29,82][which]/30,move)
def theft_line():lineup(0)
def theft_launch():lineup(1)
def theft_laugh():lineup(2)
