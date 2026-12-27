"""02. Midnight Shuffle. Fourteen blocks are themselves the stock in a three-dimensional riffle."""
from atelier import *
import district as D, grand as G, rain as A, numpy as np
import palace as H, house as J
W=10.28;HGT=W*642/444;TH=5.12;LOT=W+.312;MID=-LOT*3.-.481;SPREAD=8.638
clock={'seam':66,'flight':74,'riffle':91,'fan':70,'land':72,'neat':124}
def timemap(tag):
 n=0
 for name,k0 in clock.items():
  if name==tag:return n/FPS,k0/FPS
  n+=k0
 raise ValueError(tag)
issued=(7,12,14,11,10,15,13,6,2,5,8,3,4,9,1)
def drop(i):return 9.777+(13-i)*.16
def flick(i):return 5.344+i*.147
def roll(i):return .084+.071*i
def position(t,i):
 # The camera and geometry use one continuous clock, so a cut never resets a trajectory.
 j,s=i//2,1 if i%2 else -1
 u=roll(i)
 a0=sm(u,u+1.094,t)
 a=sm(.664+.861*u,3.367+.294*u,t)
 a2=sm(.954+.728*u,3.691+.348*u,t)
 collect=sm(3.418+.052*(3-j),5.214-.019*j,t)
 arch=sm(3.836,5.566,t)
 fire=flick(i);rel=sm(fire,fire+.309,t)
 push=sm(7.411,8.181,t)
 fan=sm(7.539,8.691,t)
 relax=sm(7.571,8.614,t)
 end=drop(i);fall=sm(max(8.641,end-1.497),end,t)
 lower=sm(max(8.642,end-1.714),end-.064,t)
 rail=sm(max(8.842,end-.879),end+.088,t)
 level=sm(max(8.916,end-.813),end+.013,t)
 # Each concealed foundation is first turned up by wind. It becomes the free end of a curved card.
 pack=(1-fan)*collect
 bend=1.103*a0*(1-a2)+(.643+.542*arch)*(a2*(1-rel))
 bend+=.467*sm(7.382,7.936,t)*(1-sm(7.924,8.621,t))
 bend+=.813*sm(max(8.591,end-1.485),end-.715,t)*(1-sm(end-.711,end-.044,t))
 e=5.331+(.221*sin(i*.427))+(HGT-5.331-.221*sin(i*.427))*sm(2.135+.271*u,4.378,t)
 # Set stack separation along the axis of thickness rather than scaling details in screen space.
 air=sm(u-.041,u+.761,t)*(1.-level)
 depth=1.-.9476*air
 # Constant-length arc points in local space. -Y is the face of the architecture.
 slide=sm(.662+u*.652,3.908+.197*u,t)*(1.-rail)
 y0=MID+(j-3.)*LOT
 delta=(i-6.5)*.174+.27*s
 cy=mix(y0,MID+delta*(1.-rel),pack)
 x=SPREAD+(3.541*slide+(.555*sin(i*2.39))*a*(1.-collect))
 x=mix(x,6.422+.039*i,collect*(1.-push))
 x-=.196*rel*(1-push)
 x-=2.341*fan*(1-rail)
 x+=math.sin(a0*pi)*.304
 z=HGT*.5+(.002+(.191+.093*sin(i*2.3))*a0*(1.-a))
 z+=(1.241*sin(pi*sm(u-.046,u+.962,t))+.469*a0)*(1.-a)
 z=mix(z,25.361+1.037*i,a)
 z=mix(z,20.471+.509*i,rel)
 z+=(6.923+.283*i)*sin(pi*sm(7.438,9.16,t))
 z+=(5.231+.138*i)*fan
 z=mix(z,HGT*.5+.014,fall)
 hit=clamp(t-end)
 z+=.341*abs(sin(17.546*hit))*exp(-6.267*hit)
 z+=.274*abs(sin(16.773*clamp(t-fire-.269)))*exp(-6.36*clamp(t-fire-.269))
 z-=.28*sm(end-.554,end,t)*(1-sm(end,end+.209,t))
 z=max(z,HGT*.5+.007)
 angle=.5*pi*a2*(1.-lower)+.114*sin(pi*a2)*sin(i*.835)-.121*sin(pi*fan)+.014*sin(pi*fan)*cos(i*.943)
 angle+=.107*sin(a0*pi)
 angle-=.026*sin(18.12*hit)*exp(-5.812*hit)
 z=max(z,HGT*.5+.007+2.998*abs(sin(18.12*hit))*exp(-5.533*hit)*.068 + 5.24*(max(.0,angle)+bend*depth)*sm(end-.312,end-.191,t))
 # Banking fills the top of the vertical frame whilst the sections peel up.
 bank=sin(pi*a2)*.031*sin(.947*i+2.011)+.014*sin(pi*fan)*sin(i*.862)
 yaw=-s*pi*.5+.019*sin(pi*a2)*cos(i+.545)+.013*(j-3.)*pack*(1.-rel)
 yaw+=.019*sin(pi*fan)*sin(i*1.387)
 return ((s*x,cy,z),(-angle,bank,yaw),depth,e,bend)
def arcpos(v,depth,e,theta):
 x,y,z=v.T
 y=y*depth
 R=e/max(.0001,theta)
 d=np.maximum(.0,e-z)
 a=d/R
 return np.stack((x,y*np.cos(a)-R*(1.-np.cos(a)),z+d-R*np.sin(a)-y*np.sin(a)),axis=1)
def reverse(mat,root):
 nx=8;nz=76
 uv=[];pts=[];fs=[]
 for j in range(nz+1):
  u=j/nz
  for i in range(nx+1):
   v=i/nx
   pts.append(((v-.5)*(W-.108),TH+.231,.0+u*HGT))
   uv.append((1.-v,u))
   if i*j:
    b=j*(nx+1)+i
    fs.append((b-1,b,b-nx-1,b-nx-2))
 return mesh('Rose and sunburst • verso',pts,fs,mat,parent=root,uv=uv,smooth=True)
def deco(q,index):
 # Batched runs of masonry. The rear surface is subdivided so each gilded back stays clear of the window geometry.
 rim=[D.glint,D.venice,D.hazel,G.cream][index%4];dark=[D.dark,G.deco,D.slate,D.cobalt][(index//2)%4]
 colour=[D.lilac,D.coral,D.opal,D.sodium][(index//3)%4]
 rng=random.Random(8704+index*52)
 n=38
 for i in range(n):
  z=HGT*(i+.5)/n
  q.box(0,TH*.5+.056,z,W-.04,TH-.127,HGT/n,dark)
  for f in (-1,1):
   q.box(f*(W*.5-.063),TH*.5,z,.09,TH+.025,HGT/n,rim)
   q.box(f*(W*.5-.093),-.079,z,.137,.149,HGT/n,D.glint)
   q.box(f*(W*.5-.093),-.164,z,.048,.031,HGT/n,D.sodium)
   q.box(f*(W*.5-.116),TH+.001,z,.107,.062,HGT/n,D.glint)
 # Three illuminated storefronts. The center door has a large rotating address.
 for iy in range(4):
  h=2.33;z=4.394+2.472*iy
  n=4 if index%3!=2 else 3
  for j in range(n):
   xx=(j-(n-1)*.5)*(W-.479)/n
   D.fenestra(q,xx,-.024,z+.107,(W-.483)/n*.474,h*.846,rng.choice(D.chiffon+D.chiffon[:4]),iy%2,False)
   for s in (-1,1):
    x=xx+s*.312*(W-.493)/n
    q.box(x,-.063,z+h*.494,.124,.241,h-.104,rim)
    q.box(x,-.186,z+h*.497,.031,.048,h-.247,D.glint)
    q.box(x,-.177,z+h-.074,.216,.184,.131,rim)
   if iy==0 and index%2:
    q.box(xx,-.241,z-.007,1.827,.561,.117,D.hazel)
    for k0 in range(9):q.rod(xx+(k0-4)*.197,-.478,z+.217,.015,.467,D.venice,5)
    q.rod(xx,-.479,z+.457,.024,1.692,D.glint,7,'X')
  q.box(0.,-.173,z-.034,W-.173,.491,.174,rim)
  q.box(0.,-.427,z-.021,W-.222,.04,.032,D.glint)
  if iy==0 or iy==3:q.box(0,-.236,z-.147,W-.338,.173,.049,colour)
 for i in range(3):
  x=(i-1)*3.117
  w=2.639
  q.box(x,-.136,1.764,w+.133,.341,3.426,D.casement)
  q.quad(x,-.323,1.842,w,3.111,rng.choice(D.chiffon[:4]))
  if i==1:
   q.quad(x,-.341,1.631,w*.89,3.055,D.royal if index%2 else D.cobalt)
   for f in (-1,1):
    q.quad(f*.572,-.362,1.842,.946,2.416,D.chiffon[1])
    q.box(f*.13,-.39,1.468,.049,.122,.643,D.glint)
  for j in range(5):
   q.box(x+(j-2)*.64,-.365,1.747,.039,.114,3.105,D.casement)
  for j in range(3):q.box(x,-.396,1.017+j*.856,w,.064,.042,D.dark)
  if i!=1:
   m=D.cobalt if index%3==0 else D.royal
   q.face([(x-w*.5,-.224,3.982),(x-w*.5,-1.253,3.229),(x+w*.5,-1.253,3.229),(x+w*.5,-.224,3.982)],m)
   q.box(x,-1.251,3.116,w,.053,.291,m)
   q.box(x,-1.286,3.022,w,.022,.028,D.sodium)
   for j in range(10):q.bulb(x+(j-4.5)*.246,-1.28,3.154,.038,D.white,5)
 for i in range(4):
  x=(i-1.5)*3.117
  for n1 in range(4):
   q.box(x,-.191,.5+n1,.399,.588,1.001,rim)
   q.box(x,-.492,.5+n1,.041,.065,1.001,D.glint)
  q.box(x,-.187,.203,.565,.793,.417,D.dark)
  q.box(x,-.306,3.873,.642,.648,.241,rim)
  q.rod(x,-.571,2.351,.083,1.429,D.lantern,8)
  for z in (1.597,3.063):q.rod(x,-.576,z,.114,.107,D.venice,8)
 for z0 in [.107,HGT-.173]:
  q.box(0,-.334,z0,W,.862,.195,D.glint)
  q.box(0,-.746,z0,W*.978,.137,.094,D.venice)
  q.box(0,-.819,z0,W*.957,.031,.038,D.lantern)
  q.box(0,TH*.5,z0+.032,W-.096,TH+.01,.105,D.venice)
 for j in range(17):
  xx=(j-8)*.562
  q.bulb(xx,-.216,HGT-.478,.069,colour if j%2 else D.white)
  q.box(xx,-.117,HGT-.474,.412,.124,.245,D.venice)
 for f in (-1,1):
  for yy in (.69,2.531,4.287):
   for j in range(5):
    z=1.596+j*2.679
    q.box(f*(W*.5+.002),yy,z,.061,1.137,1.633,rng.choice(D.chiffon))
    q.box(f*(W*.5+.041),yy,z,.061,.063,1.701,D.dark)
    q.box(f*(W*.5+.046),yy,z+.417,.047,1.143,.064,D.dark)
 # Roof and foundation gilding reflect a broken streak of light as the building rises.
 for z in [.008,HGT-.014]:
  q.box(.0,TH*.49,z,W-.031,TH+.034,.061,D.dark)
  for s in (-1,1):
   q.box(s*(W*.5-.141),TH*.491,z,.247,TH+.077,.098,D.glint)
   for i in range(3):q.box(0,TH*.5+s*(TH*.48-.112*i),z,W-.027,.066,.089,D.glint if i else D.sodium)
  for i in range(18):
   xx=(i-8.5)*.551
   q.box(xx,TH*.5,z,.026,TH-.832,.082,D.venice)

def plaque(idx,root,small=False):
 anchor=empty('Number',parent=root)
 plate=empty('Address • from %02d to %02d'%(idx+1,issued[idx]),parent=anchor)
 block('Cloisonné',(0,0,0),(2.469,.199,1.264),D.glint,.082,par=plate)
 for face in range(2):
  side=(-1 if face else 1)
  block('Enamel',(0,-.092*side,0),(2.393,.072,1.173),D.cobalt if face else D.casement,.031,par=plate)
  n=issued[idx] if face else idx+1
  text3('%02d'%n,(0,-.133*side,.009),1.173,D.white if face else D.lantern,'cinzel',plate,rot=(pi/2+pi*face,0,0),deep=.011,b=.0017,spacing=1.051)
  for u in (-1,1):
   x=.947*u
   block('Cut crystal',(x,-side*.141,0),(.138,.031,.138),D.lilac if face else D.sodium,.012,(0,pi*.25,0),plate)
   if not small:oval('Fixing',(x,-side*.157,0),.035,pale,plate,10)
  rectwire('Rim',(0,-.132*side,0),2.267,1.076,.113,.012,D.glint,plate,(pi*.5,0,0))
 return anchor,plate
def spin(t,change):
 u=sm(change-.521,change+.213,t)
 b=max(0.,t-change-.213)
 return pi*3*u+.156*sin(22.75*b)*exp(-6.197*b)
def make_block(i,at,dur,mat,static=False):
 start=position(at,i)
 root=empty('Lot %02d'%(i+1),start[0],rot=start[1])
 zero=empty('Crown and foundations',(0,0,-HGT*.5),root)
 q=D.Kit()
 deco(q,i)
 facade=q.make('House %02d • windows and masonry'%(i+1),zero)
 back=reverse(mat,zero)
 a,p=plaque(i,zero,True)
 if not static:
  def deform(t,v):return arcpos(v,*position(t+at,i)[2:])
  D.lattice('Turned foundations • %02d'%(i+1),zero,[facade,back],(.0,1.715,HGT*.5),(W+.806,7.724,HGT+.09),(2,2,39),dur,deform,1)
 def key(t):
  loc,rot,dp,e,theta=position(t,i)
  f=.146+dp*.854
  root.location,root.rotation_euler=loc,rot
  a.location=arcpos(np.array([[0.,-1.061,3.456]]),dp,e,theta)[0]
  a.rotation_euler.x=-theta*max(.0,(e-3.456)/e)
  a.scale=(1.,dp,1.)
  p.rotation_euler.x=spin(t,drop(i)+(.244 if i==0 else .144))
  if not static:
   k(root,'location','rotation_euler');k(a,'location','rotation_euler','scale');k(p,'rotation_euler')
 key(at) if static else None
 return key
def paving():
 q=D.Kit()
 for s in (-1,1):
  q.box(s*(SPREAD-1.849),MID,.055,3.974,7.*LOT,.11,D.dark)
  for j in range(84):
   y=MID+LOT*((j+.5)/12.-3.5)
   q.box(s*(SPREAD-1.891),y,.114,3.748,.846,.072,D.slate if j%3 else D.shade)
   q.box(s*(SPREAD-3.89),y,.101,.128,.864,.166,D.venice)
   for b in (-1,1):
    q.box(s*(SPREAD+.274+b*2.536),y,.031,.031,.863,.062,D.glint)
  for j in range(7):
   y0=MID+(j-3)*LOT
   D.lightstaff((SPREAD-3.643)*s,y0-3.591,.796,j in [0,1,5,6]).rotation_euler.z=pi*.5*s
   q.box(s*(SPREAD+TH*.5),y0,.02,TH+.029,W-.034,.037,D.dark)
   for k0 in (-1,1):q.box(s*(SPREAD+TH*.5),y0+k0*W*.5,.026,TH+.031,.064,.051,D.sodium)
   q.box(s*(SPREAD+TH),y0,.031,.103,W-.034,.062,D.sodium)
   area('Amber pavement',(s*(SPREAD-3.879),y0,3.737),(s*SPREAD,y0,1.927),317 if j%3 else 281,'ffae52' if j%2 else 'ff8850',2.411,5.361).visible_glossy=False
 for s in (-1,1):
  for i in range(3):q.box(s*(.143+i*.084),MID,.005,.034 if i!=2 else .01,.973*7.*LOT,.008,D.venice)
 q.make('The long way home')
def seam():
 # Constant-speed front tangent with a narrow white core and two articulated trailing edges.
 light=emission('Superheated','fff294',42.)
 edge=emission('Amber sparks','ff7304',11.)
 dim=emission('Reflection','ffad07',4.)
 for m in (light,edge,dim):m.cycles.emission_sampling='NONE'
 o=empty('Time cut',(0,-69.3,.0))
 for x,w,h,m in [(0,.091,.028,light),(.067,.037,.019,edge),(.096,.021,.011,dim)]:
  for side in ([-1,1] if x else [1]):block('Split',(x*side,.5,h*.5+.009),(w,1.,h),m,par=o)
 needles=[]
 rng=random.Random(794)
 for j in range(7):
  y=MID+LOT*(j-3)
  for s in (-1,1):
   line=empty('Radial light • %d'%j,(0.,y,.016))
   for k1 in range(4):
    dx=(k1+.5)/4.
    block('Vein',(s*dx,.0,.02),(.25,.027 if k1%2 else .031,.02),dim,par=line)
    if k1<3:block('Tick',(s*dx,0,.031),(.012,.227,.019),edge,par=line)
   needles.append((line,roll(2*j+(s==1))+.064,drop(2*j+(s==1))+.036))
 point0=point('Gold front',(0,-60.,.464),671,'ffa339',1.047)
 cone=area('Kicker',(.0,MID,.493),(.0,MID,.0),1511,'ff8611',.57,73.631)
 cone.visible_glossy=False
 arcs=[]
 for j in range(17):
  qq=D.Kit()
  for i in range(48):
   x=rng.uniform(-.881,.881);y=rng.uniform(-2.623,2.623);z=rng.uniform(.03,1.749)*(1.-.43*abs(x))
   w=.005+rng.random()**2.5*.033;h=rng.uniform(.021,.142)
   m=rng.choice([light,edge,dim])
   qq.face([(x-w,y,z),(x,y,z-h*.5),(x+w,y,z),(x+w*.4,y,z+h)],m)
  piece=qq.make('Spall')
  piece.visible_shadow=False
  arcs.append((piece,-67.47+j*4.108,j*.062,rng.uniform(1.072,2.178)))
 def move(t):
  travel=max(.0001,clamp((t+.024)/1.131)*73.49)
  out=sm(9.767,11.946,t)
  x=(1.-sm(11.742,12.131,t))*(.83+.17*sin(t*3.941)+.041*cos(t*7.473))
  o.location.y=-69.3
  o.scale=(x+.0001,max(.0001,travel*(1.-out)),x+.0001);k(o,'location','scale')
  point0.location=(0,-69.3+travel,.941+.537*sin(15.53*t))
  point0.data.energy=966.71*(1-sm(1.06,1.631,t));k(point0,'location');k(point0.data,'energy')
  cone.data.energy=(1229+282*cos(t*5.311))*sm(-.23,1.173,t)*(1.-out);k(cone.data,'energy')
  for line,on,off in needles:
   f=sm(on,on+.218,t)*(1.-sm(off-.193,off,t))
   line.scale=(.00001+f*(SPREAD+TH-.116),.001+f,.001+f);k(line,'scale')
  for a,y,on,vel in arcs:
   u=max(.0001,t-on);g=sm(.0,.067,u)*(1-sm(.542,1.011,u))
   a.scale=(.0001+g*(.169+1.068*u),.0001+g,.0001+g*(.333+u*vel))
   a.location=(.13*sin(y+u*7.),y+.119*u,.06+g*(vel*1.49*u-3.1*u*u))
   k(a,'location','scale')
 return move
def steam():
 # Low rolls of gold dust on the tops of the outermost leaves punctuate the riffling.
 rng=random.Random(11);g=[]
 for j in range(14):
  q=D.Kit()
  for n in range(113):
   x=rng.uniform(-1.363,1.363);y=rng.uniform(-5.11,5.11);z=rng.uniform(-.311,1.621)
   w=.008+rng.random()**2.5*.061;h=.012+rng.random()*.121
   q.face([(x-w,y,z),(x,y,z-h),(x+w,y,z),(x,y,z+h)],rng.choice([D.white,D.lantern,D.glint]))
   q.face([(x,y-w,z),(x,y,z-h),(x,y+w,z),(x,y,z+h)],D.sodium)
  o=q.make('Gold flecks');o.visible_shadow=False
  g.append(o)
 def move(t):
  for i,o in enumerate(g):
   lift=2.432+i*.071
   if t<5.3:at=lift;s=1 if i%2 else -1;x=s*7.131;y=MID+(i//2-3)*LOT;z=8.294;v=9.411
   elif t<8.687:at=flick(i)+.246;s=1 if i%2 else -1;x=-s*.817;y=MID;z=20.72+.51*i;v=4.981
   else:at=drop(i)-.048;s=1 if i%2 else -1;x=s*(SPREAD-.331);y=MID+(i//2-3)*LOT;z=.29;v=4.36
   u=clamp(t-at,0.,1.696);f=sm(0.,.077,u)*(1.-sm(.722,1.649,u))
   a=.000001+f
   o.location=(x-s*1.33*u,y+.381*u,z+u*v-u*u*3.481)
   o.scale=((.441+u*1.573)*a,a,a*(.244+.781*u))
   o.rotation_euler=(s*.328*u,s*1.86*u,.381*u)
   k(o,'location','scale','rotation_euler')
 return move

def setcity(tag,sky=True,static=False):
 at,dur=timemap(tag)
 D.palette()
 D.vault((-21.178,92.713,74.51),9.126)
 D.skyline(482,2);D.midcity(267)
 # The quay is longer than the inner district.
 source=[o for o in scene.objects if o.name.startswith('Copper roofs')]
 for s in (-1,1):
  for layer in range(3):
   for j in range(2):
    y=-61.221-10.34*j
    x=s*(21.36+10.11*layer)
    o=dup(source[(15+layer*4+j+2*s)%len(source)],(x,y,0),(0,0,-s*pi*.5))
    o.scale.z=.844
 D.pavers(-25.)
 D.horizon_haze(21.,.267);D.horizon_haze(44.,.386)
 D.masterlight(25.)
 if tag=='riffle':
  # The bright moving balconies silhouette against a cooler depth layer on the far side.
  o=D.horizon_haze(-11.04,.373);o.scale.z=1.773
  for s in [-1,1]:
   o=D.horizon_haze(21.184,.284);o.rotation_euler.z=s*pi*.5;o.scale.z=1.727
 area('Silver rim high',(16.,MID+3.71,47.352),(0,MID,28.836),7943,'8ccbff',13.3,23.7).visible_glossy=False
 area('Final arch',(-17.84,MID-15.,39.74),(0,MID,26.),7582,'ff9441',15.41,11.26).visible_glossy=False
 area('Moon wash',(-3.68,MID-28.,24.),(0,MID-2.,19.067),6238,'9fb9ff',17.52,23.3).visible_glossy=False
 mat,_=A.guide_foil(.989)
 paving()
 houses=[make_block(i,at,dur,mat,static) for i in range(14)]
 if tag in ['seam','land','neat']:
  hotel=H.house()
  particles=D.girandole((0,MID,.0),724,(7.825,30.589,23.41),seed=263)
 else:
  # The same footprint from the air, with a smaller draw distance for interiors.
  q=D.apartments(842,w=14.82,h=5.891,d=7.211,n=5,top=1,shadeid=4)
  q.make('The end of Crown Quay',loc=(0.,6.481,.0))
  hotel=lambda t:None
  particles=D.girandole((0,MID,2.316),1524,(14.37,26.411,38.12),seed=263)
 if not static:
  seam0=seam()
  sparks=steam()
  wells=golden_wells()
 def move(u):
  t=u+at
  if not static:
   for m in houses:m(t)
   seam0(t);sparks(t);wells(t)
  hotel(t+12.);particles(t)
 return move
def city_seam():
 at,d=timemap('seam')
 stage=setcity('seam')
 def move(t):
  stage(t)
  u=sm(-1.643,2.92,t)
  x=sm(.57,2.54,t)
  eye=(.682-.509*u,-64.617+1.394*u,.777+.167*u)
  tar=(0.,-50.514,3.711+5.283*x)
  lens(eye,tar,15.648-.668*x,.383,point=(0,-60.774+10.97*sm(-.04,1.543,t),.28+3.237*x),roll=(-1.937+2.774*x))
 animate(d,move)
def city_flight():
 at,d=timemap('flight')
 stage=setcity('flight')
 def move(t):
  stage(t)
  u=sm(-.496,2.881,t);b=sm(.116,2.992,t);z=sm(.639,3.23,t)
  eye=(-2.383+4.026*b,-58.067+11.241*u,1.713+16.381*z)
  tar=(-.651+1.473*u,-47.864+14.182*u,10.371+25.733*u)
  lens(eye,tar,14.171+1.961*z,.469,point=tar,roll=-13.41+21.716*u)
 animate(d,move)
def city_riffle():
 at,d=timemap('riffle')
 stage=setcity('riffle')
 def move(t):
  stage(t)
  u=sm(-.512,3.645,t);v=sm(.021,3.146,t)
  ang=.581-1.231*u
  rad0=39.636-10.007*v
  eye=(rad0*sin(ang),MID-rad0*cos(ang),73.91-46.854*u)
  tar=(0,MID,28.317+4.173*sin(pi*u)-5.378*u)
  lens(eye,tar,21.42-5.848*v,.681,point=(0,MID-3.,29.112-4.061*v),roll=-7.479+12.137*u)
 animate(d,move)
def city_fan():
 at,d=timemap('fan')
 stage=setcity('fan')
 def move(t):
  stage(t)
  u=sm(-.413,2.788,t);v=sm(.114,2.468,t)
  eye=(1.762-4.039*u,MID-17.736+12.417*u,3.527+5.719*v)
  tar=(-.061,MID-.913+2.214*u,23.412+3.283*u)
  lens(eye,tar,14.036+3.411*v,.419,point=(.41,MID-5,23.991+4.*v),roll=5.421-17.29*u)
 animate(d,move)
def city_land():
 at,d=timemap('land')
 stage=setcity('land')
 def move(t):
  stage(t)
  u=sm(-.517,2.198,t);v=sm(.918,1.978,t)
  eye=(.072-3.296*v,-55.686-9.997*u,1.046+1.718*v)
  tar=(-.113-7.478*v,-40.116-23.917*v,11.486-7.879*u-.15*v)
  a=0
  for i in range(14):
   q=clamp(t+at-drop(i))
   a+=.116*sin(29.45*q)*exp(-11.761*q)
  lens(eye,Vector(tar)+Vector((a*.7,.0,a)),15.173+11.091*v,.45,point=tar,roll=-2.98+4.131*u-1.317*v+a*4)
 animate(d,move)

def city_neat():
 import barware as T
 at,d=timemap('neat')
 D.palette();D.vault();D.pavers();D.masterlight();D.skyline(482,2)
 inn=H.house()
 # Beside the street entrance a gilded mechanical house number tumbles one last time.
 J.decor()
 pos=(-1.834,2.671,1.231)
 table=T.patio(pos,.696)
 cup,swirl=T.reserve((-1.831,2.564,1.231),d,.523,3.226,.536)
 stand=empty('Address lamp',(-1.854,3.079,2.116))
 s=.439
 a,p=plaque(14,stand)
 a.scale=(s,s,s)
 for f in (-1,1):
  cyl('Trunnion',(.583*f,0,0),.032,.151,D.venice,.004,(0,pi*.5,0),stand)
  cyl('Spindle',(.627*f,0,-.317),.021,1.134,gold,.003,par=stand)
  oval('End caps',(.627*f,0,.264),.037,pale,stand)
  for z0 in (.0,.193,-.227):cyl('Collar',(.627*f,0,z0),.041,.043,bronze,.004,par=stand)
 cart=empty('House name',(0.,-.004,.387),stand,(pi*.5,0.,0.))
 rounded('Brass',(0,0,0),1.267,.202,.048,.093,D.glint,.007,cart)
 rounded('Paint',(0,0,.043),1.238,.178,.034,.027,D.dark,.004,cart)
 text3('KING’S TABLE',(0,-.001,.059),.147,D.opal,'cinzel',cart,(0,0,0),.003,.001,1.083,width=1.013)
 artfan((0,.0,.478),.189,stand,D.venice,D.lantern,steps=13)
 area('Signboard',(-2.381,2.761,3.161),(-1.83,3.117,1.732),7.699,'ffb955',.422,.148)
 dust=D.girandole((-1.831,3.973,1.06),267,(1.654,1.34,1.977),164)
 def move(t):
  inn(t+13.);swirl(t);dust(t)
  p.rotation_euler.x=spin(t,.941);k(p,'rotation_euler')
  a=sm(1.037,3.146,t);b=sm(.96,3.764,t);u=sm(-1.,4.,t)
  eye=(-1.546-.426*u, .394+1.187*b,2.249-.599*a)
  tar=(-1.837,2.993-.491*a,2.014-.501*a)
  focus=path((-1.85,2.98,2.096),(-1.793,2.463,1.564),sm(1.342,2.591,t))
  lens(eye,tar,31.442-5.122*b,.266+.461*b,point=focus,roll=1.563-2.416*u)
 animate(d,move)

def golden_wells():
 # Fourteen inlaid road plates and light shafts. Transparent surfaces are only a proxy for illuminated air.
 g=Shader('Glow of the empty lots','162021')
 nd=g.node('NewGeometry')
 inc=nd.outputs['Incoming'];nor=nd.outputs['Normal']
 value=g.node('VectorMath');value.operation='DOT_PRODUCT'
 g.set(value,0,inc);g.set(value,1,nor)
 facing=g.calc('ABSOLUTE',value.outputs['Value'])
 x,y,z=g.split(g.coord('Generated'))
 trans=g.node('BsdfTransparent')
 e=g.node('Emission');g.set(e,0,g.mix(g.remap(z,.0,.7,.0,1.,True),'ff9e21','ef6043'))
 a=g.mul(g.remap(facing,.04,.946,0.,1.,True),g.remap(z,0.,.94,1.,0.,True))
 fog=g.noise(g.coord(),1.191,4,.463)
 strength=g.mul(g.mul(a,g.add(.451,g.mul(.824,fog))),g.remap(z,.0,.84,.316,.036,True))
 g.set(e,1,strength)
 add=g.node('AddShader');g.set(add,0,trans.outputs[0]);g.set(add,1,e.outputs[0]);g.set(g.out,'Surface',add.outputs[0])
 g.m.cycles.emission_sampling='NONE'
 ringmat=emission('Buried brass','ff941e',1.148)
 star=emission('Fountains','ffc252',8.934)
 ringmat.cycles.emission_sampling='NONE';star.cycles.emission_sampling='NONE'
 allm=D.Kit()
 shafts=[]
 rng=random.Random(519)
 for i in range(14):
  side=-1 if i%2==0 else 1
  x0=(SPREAD+.5*TH)*side;y0=MID+(i//2-3)*LOT
  well=empty('Foundation light %02d'%(i+1),(x0,y0,.054))
  q=D.Kit()
  for layer in range(2):
   o=lathe('Street light spill',(0,0,0),[(1.019,.0),(1.127,3.14),(1.226,9.67),(1.527,16.735)],g.m,26,cap=False,par=well)
   o.scale.x=1.073 if layer else 2.557
   o.scale.y=3.121 if layer else 4.678
   o.scale.z=1.253 if layer else .688
   o.visible_shadow=False;o.visible_diffuse=False;o.visible_transmission=False;o.visible_glossy=False
  for j in range(144):
   angle=tau*rng.random();f=rng.uniform(.163,1.361)
   x=2.154*cos(angle)*f;y=4.11*sin(angle)*f;z=rng.uniform(.01,12.678)*(1.67-f)
   r=.003+rng.random()**3*.038;h=.033+rng.uniform(.021,.21)
   q.face([(x-r,y,z),(x,y,z-h),(x+r,y,z),(x,y,z+h)],star if j%4==0 else D.lantern)
  motes=q.make('Heat plumes',well);motes.visible_shadow=False
  shafts.append((well,motes))
  def mark(u,v,b,m0):
   allm.box(x0,y0,.041,u,b,.009,m0)
   for s0 in [-1,1]:
    allm.box(x0,y0+s0*v/2,.048,u,b,.013,m0);allm.box(x0+s0*u/2,y0,.048,b,v,.013,m0)
  mark(TH-.491,W-.574,.063,ringmat)
  mark(TH-.831,W-.919,.036,D.glint)
  for j in range(28):
   def loc(a,r):return (x0+1.612*r*cos(a),y0+3.751*r*sin(a),.057)
   a=tau*j/28
   allm.face([loc(a,.131),loc(a-.083,.493),loc(a,.943 if j%2 else .817),loc(a+.083,.493)],ringmat if j%4==0 else D.venice)
   for n in [.985,1.139]:
    b=a+tau/28
    allm.face([loc(a,n),loc(b,n),loc(b,n-.011),loc(a,n-.011)],ringmat)
 allm.make('The gold beneath the streets')
 def move(t):
  for i,(col,m) in enumerate(shafts):
   f=sm(roll(i)+.09,roll(i)+1.243,t)*(1.-sm(drop(i)-.916,drop(i),t))
   col.scale=(.0001+f,.0001+f,.0001+f*(.79+.214*sin(3.48*t+i)+.147*sin(t*5.15)))
   m.rotation_euler=(.020*cos(t*4.),.073*sin(t*4.74),.8*t+1.654*i)
   m.location.z=1.168+sin(t*2.391+i)+f*.738
   k(col,'scale');k(m,'rotation_euler','location')
 return move
