"""01 • Paper Palace. An actual working façade with wind curling its fifth storey.
The building, its back, balconies, lights and overhang share a single lattice.
"""
from atelier import *
import district as D, grand as G, rain as A, belle as B, numpy as np
from jewels import foil,card,twinkle
W=17.462;H=W*642/444
def capital(q,x,y,z,h,r,detail=1):
 r0=r
 for v,z1,r1,m in [(0,.168,1.58,D.dark),(.151,.14,1.536,D.venice),(.281,.228,1.279,D.alabaster),(h-.473,.238,1.377,D.alabaster),(h-.248,.072,1.64,D.glint),(h-.163,.161,1.761,D.venice)]:
  q.box(x,y,z+v+z1*.5,2*r*r1,2*r*r1,z1,m)
 q.pillar(x,y,z,[(r*1.26,.491),(r,.516),(r*.943,.661),(r*.869,h-.681),(r*1.274,h-.461)],D.hazel,18)
 for i in range(9 if detail else 4):
  a=pi*(i+.5)/(9 if detail else 4)
  q.rod(x+r*.875*cos(a),y-r*.875*sin(a),z+h*.5,r*.063,h-1.256,D.glint if i%2 else D.venice,6)
 for v,r1,h1,m in [(.56,1.109,.041,D.glint),(.644,1.072,.052,D.venice),(h-.721,1.012,.051,D.venice),(h-.651,1.139,.071,D.glint),(h-.412,1.424,.068,D.glint)]:
  q.rod(x,y,z+v,r*r1,h1,m,16)
 if detail:
  for s in (-1,1):q.flower(x+r*.717*s,y-r*1.419,z+h-.373,.105,D.glint,D.dark,7)
def arcaded(q,x,y,z,w,h,n=18,amount=1):
 # Interior flood through vestibule curtains, real depth to each archivolt.
 r=w/2;head=z+h-r
 q.box(x,y+.086,z+.5*(h-r),w,.192,h-r,D.casement)
 q.quad(x,y-.018,z+(h-r)/2,w-.127,h-r-.112,D.chiffon[1 if x==0 else 0])
 D.ironfan(q,x,y-.146,head,r*.947,16,D.cobalt,D.opal)
 for dr,dt,b,m in [(.0,.062,.116,D.venice),(.061,.121,.025,D.glint),(.142,.136,.045,D.hazel),(.211,.169,.068,D.dark),(.274,.171,.012,D.sodium)]:
  q.arc(x,y-dt,head,r+dr,b,m,42)
  for f in [-1,1]:
   q.box(x+f*(r+dr),y-dt,z+(h-r)*.5,b*2,.18,h-r,m)
 for i in range(n+1):
  a=pi*i/n
  xx=x+(r+.211)*cos(a);zz=head+(r+.211)*sin(a)
  q.bulb(xx,y-.191,zz,.025,D.white if i%4==0 else D.lantern)
 for i in range(5):
  dx=(i-2)*w*.181
  q.box(x+dx,y-.147,z+(h-r)*.5,.066,.076,h-r,D.casement)
  q.box(x+dx,y-.188,z+(h-r)*.5,.011,.009,h-r-.172,D.venice)
 for hv in [.063,.261,.723,.824,.958]:
  q.box(x,y-.137,z+(h-r)*hv,w,.083,.052 if hv!=.261 else .138,D.casement)
 for s in [-1,1]:
  xx=x+s*r*.896
  q.face([(xx,y-.031,head),(xx-s*r*.626,y-.031,head),(xx-s*.141,y-.031,head-.94),(xx,y-.031,head-1.6)],D.royal)
  q.box(x+s*r*.51,y-.128,z+(h-r)*.117,r*.896,.091,(h-r)*.226,D.royal if x==0 else D.dark)
  q.flower(x+s*r*.51,y-.191,z+(h-r)*.117,min(.27,r*.196),D.glint,D.venice,11)
  q.rod(x+s*.141,y-.229,z+(h-r)*.453,.034,1.261,pale,9)
  for dz in [-.56,.56]:q.rod(x+s*.141,y-.195,z+(h-r)*.453+dz,.055,.164,D.glint,10,'Y')
def crest(q,x,y,z,r):
 for rad0,b,m,d in [(1.08,.041,D.venice,.04),(1.019,.021,D.opal,.071),(.971,.047,D.dark,.075),(.91,.012,D.glint,.083),(.72,.026,D.venice,.077),(.564,.014,D.opal,.077)]:
  q.arc(x,y-d,z,r*rad0,b,m,64,0,tau)
 q.flower(x,y,z,r*.951,D.dark,D.glint,24)
 for j in range(24):
  a=tau*j/24
  q.bulb(x+r*.817*cos(a),y-.097,z+r*.817*sin(a),.036,D.lantern,7)
 q.flower(x,y-.132,z,r*.523,D.cobalt,D.sodium,13)
 q.flower(x,y-.193,z,r*.221,D.glint,D.royal,7)
def shell(root):
 q=D.Kit();rng=random.Random(7428)
 # The edge is there from the very first shot.
 q.ruled(0,.0,H/2,W,.147,H,D.glint,.449)
 q.ruled(0,-.099,H/2,W-.182,.096,H-.197,G.greenstone,.571)
 q.ruled(0,-.177,H/2,W-.41,.126,H-.39,D.dark,.547)
 # Vertical strips, stepped picture frame and cornices.
 for f in [-1,1]:
  for i,(dx,y,b,m) in enumerate([(.066,-.184,.058,D.venice),(.164,-.251,.023,D.sodium),(.318,-.319,.147,D.venice),(.367,-.399,.031,D.glint),(.473,-.361,.033,D.sodium),(.509,-.318,.052,D.casement)]):
   q.ruled(f*(W/2-dx),y,H*.5,b,.134,H-.052,m,.426)
  for j in range(76):
   q.bulb(f*(W*.5-.295),-.468,.29+j*(H-.58)/75,.041,D.white if j%4==1 else D.lantern)
 for i,h in enumerate([.178,5.466,9.864,14.092,18.171,22.348,H-.381]):
  for j,(w,b,d,m) in enumerate([(W-.572,.27,.416,D.venice),(W-.782,.124,.768,D.dark),(W-1.347,.037,.851,D.sodium if i in (1,5) else D.glint),(W-.671,.062,.472,D.glint)]):
   q.ruled(0,-.213-d*.5,h+(j-1.5)*.114,w,d,b,m,.573)
  if i>0:
   for j in range(42):
    xx=(j-20.5)*.381
    q.box(xx,-.576,h-.191,.127,.493,.194,D.hazel)
    q.bulb(xx,-.841,h-.147,.034,D.opal)
 # The two side bays project out of the vertical plane, the entrance stands between them.
 for s in [-1,1]:
  for j in [0,1]:
   x=s*(3.916+j*2.687)
   q.ruled(x,-.336,2.781,2.721,.296,5.151,G.cream)
   arcaded(q,x,-.584,.318,1.854,4.617)
  for j in range(3):capital(q,s*(2.557+j*2.706),-.928,.084,5.442,.166)
  for x in [3.916,6.603]:
   x*=s
   q.face([(x-1.061,-.659,3.983),(x-1.061,-1.626,3.399),(x+1.061,-1.626,3.399),(x+1.061,-.659,3.983)],D.royal)
   for k0 in range(8):
    x1=x-1.061+.1326+k0*.26525
    q.box(x1,-1.633,3.324,.264,.051,.16,D.royal)
    q.slab(x1,-1.658,3.258,.132,D.royal,8,pi,tau,.626)
    q.bulb(x1,-1.672,3.302,.033,D.opal)
    q.arc(x1,-1.675,3.251,.132,.012,D.glint,10,pi,tau,.659)
 for f in [-1,1]:capital(q,f*2.139,-.771,.026,5.584,.209)
 arcaded(q,0,-.437,.19,3.424,4.976,32)
 # Deep, rounded, luminous porte cochère.
 for r,z,h,m in [(2.63,3.788,.153,D.venice),(2.596,3.932,.287,D.royal),(2.69,4.127,.091,D.glint),(2.727,4.202,.048,D.sodium)]:
  for i in range(32):
   a=pi*i/32;b=pi*(i+1)/32
   def p(t,h0):return r*cos(t),-.731-r*.712*sin(t),z+h*h0
   q.face([p(a,-.5),p(b,-.5),p(b,.5),p(a,.5)],m)
   q.face([(.0,-.726,z-.5*h),p(a,-.5),p(b,-.5)],D.venice if z<3.8 else m)
   if z<3.8:q.bulb(*p(a,-.51),.056,D.white)
 for j in range(3):
  for i in range(24):
   a=pi*(i+.5)/24
   q.bulb((2.39-j*.27)*cos(a),-.748-(1.733-j*.223)*sin(a),3.676,.044,D.white if i%4==0 else D.lantern)
 # Storeys two to five, with paired terraces and a run of sculpted pilasters.
 for j,(z0,z1) in enumerate([(5.551,9.831),(9.966,14.013),(14.192,18.087),(18.267,22.251)]):
  h=z1-z0
  for i in range(-3,4):
   x=i*2.271
   extra=.289 if abs(i)==3 else (.178 if i==0 else .0)
   panel=D.hazel if abs(i)==3 else G.cream
   q.ruled(x,-.296-extra*.5,z0+h*.5,2.264,.245+extra,h-.124,panel,.531)
   ym=-.431-extra
   q.ruled(x,ym,z0+h*.5,2.142,.197,h-.268,D.dark if i%2==0 else G.greenstone,.478)
   if i==0 and j==0:
    crest(q,0,-.997,z0+2.381,1.156)
   else:
    m=rng.choice(D.chiffon[:4]+[D.chiffon[0],D.chiffon[4] if (i+j)%4==0 else D.chiffon[1]])
    D.fenestra(q,x,ym-.21,z0+.494,1.341,h-1.126,m,i%2,True)
    for f in [-1,1]:
     q.ruled(x+f*.965,ym-.189,z0+h*.497,.067,.071,h-.381,D.glint,.546)
     q.bulb(x+f*.944,ym-.268,z0+1.371,.046,D.lantern)
    q.flower(x,ym-.133,z0+.236,.151,D.glint,D.dark,8)
  for i in range(8):
   x=(i-3.5)*2.271
   q.ruled(x,-.584,z0+h*.5,.116,.329,h-.164,D.hazel,.627)
   if i in (0,3,4,7) or j in (0,3):
    capital(q,x,-.859,z0+.072,h-.092,.124,j in (0,3))
   else:q.ruled(x,-.831,z0+h*.5,.023,.138,h-.181,D.glint,.548)
  for s in [-1,1]:
   q.ruled(2.282*s,-.739,z0+.309,4.129,.277,.247,D.venice)
   for i in range(10):
    x=s*(.3+i*.433)
    q.bulb(x,-.911,z0+.326,.041,D.opal,7)
 # Crown rail of scalloped windows. Thin gilt art deco filigree above the attic lights.
 for i in range(-5,6):
  x=1.431*i
  q.ruled(x,-.418,H-1.555,1.378,.357,1.972,D.venice,.476)
  q.ruled(x,-.637,H-1.548,1.311,.112,1.836,G.greenstone,.491)
  q.flower(x,-.747,H-1.498,.507,D.dark,D.glint,16)
  q.arc(x,-.799,H-1.498,.57,.016,D.opal,30,0,tau)
  q.flower(x,-.806,H-1.498,.247,D.royal,D.sodium,8)
  q.bulb(x,-.856,H-1.471,.057,D.white)
  for s in [-1,1]:
   q.ruled(x+.664*s,-.819,H-1.423,.055,.136,1.874,D.glint)
   q.bulb(x+s*.548,-.844,H-.856,.045,D.white)
 for j in range(3):
  q.ruled(0,-.56-.147*j,H-.286+j*.061,W-.422,.458,.074,[D.dark,D.venice,D.glint][j],.46)
 # A red jewel over the canopy, framed in gilded shoulders.
 q.ruled(0,-1.209,5.621,5.768,.193,.828,D.venice)
 q.ruled(0,-1.327,5.621,5.587,.074,.685,D.royal)
 for f in [-1,1]:
  q.ruled(0,-1.391,5.621+.294*f,5.462,.016,.013,D.glint)
  q.flower(2.514*f,-1.403,5.619,.171,D.dark,D.glint,7)
  q.bulb(2.514*f,-1.49,5.619,.044,D.lantern)
 obj=q.make('The Palace • five-storey façade',root)
 legend=text3('PALACE',(0,-1.391,5.633),.518,D.white,'cinzel',root,deep=.012,b=.003,spacing=1.403,width=3.547)
 return [obj,legend]

def verso(root):
 m,strength=A.guide_foil(.452)
 pts=[];uv=[];faces=[]
 U=98;V=147
 for j in range(V+1):
  v=j/V
  for i in range(U+1):
   u=i/U
   pts.append(((u-.5)*(W-.091),.084,.066+(H-.132)*v));uv.append((1-u,v))
   if i*j:
    a=j*(U+1)+i
    faces.append((a-1,a,a-U-1,a-U-2))
 return mesh('Rose engraving • the real card reverse',pts,faces,m,parent=root,smooth=True,uv=uv)
def wind(t,v):
 # A developing conical corner easing into a single broad cylindrical turn.
 # The cross-section goes from staffed masonry to the thickness of gilded stock.
 x,y,z=v.T
 u=sm(.11,2.47,t);b=sm(1.164,3.364,t);rel=sm(3.116,5.716,t);fall=sm(4.264,7.018,t)
 n=.679+.033*sin(t*1.173);m=sqrt(1.-n*n)
 corner=((W/2-x)*n+(H-z)*m)
 bend=6.74*u+1.716*b-4.882*rel+(.18*sin(11*t))*u
 radius=3.028+.24*sin(t*1.71)+1.02*rel
 length=np.maximum(0.,bend-corner)
 a=length/radius
 depth=(1-sm(.041,2.383,t)*np.clip((7.531-corner)/4.3,0,1)*.939)*(1.-.986*b)
 depth=np.maximum(.0161,depth)
 dz=radius*np.sin(a)-length+y*depth*np.sin(a)
 yo=-radius*(1.-np.cos(a))+y*depth*np.cos(a)
 h=z/H
 s=(.106*np.sin(h*9.-t*2.6)+.549*np.sin(h*4.1+t*1.51))*(.96*b-.81*fall)*h
 d=1.-sm(5.74,7.111,t)
 yo+=s*1.42
 # A second, much larger wind front rolls down the face as it is laid flat.
 wave=sm(4.182,5.744,t)*(1-sm(5.816,7.131,t))
 yo+=np.sin(h*pi)*2.108*wave-.68*h*wave
 return np.stack((x+n*dz*d,yo*d+y*.019*(1-d),z+m*dz*d),axis=1)
def building(dur,at):
 root=empty('The house of cards')
 front=shell(root);back=verso(root)
 if at+dur>.174:
  D.lattice('Corner curl',root,front+[back],(0.,-1.123,H*.5),(W+.328,3.596,H+.282),(41,2,57),dur,lambda t,v:wind(t+at,v),3)
 def move(t):
  age=t+at
  g=sm(4.102,6.948,age);after=max(0,age-6.924)
  t0=.031*abs(sin(19.31*after))*exp(-5.863*after)
  a=(pi*.5*g)-.058*sm(3.343,4.002,age)*(1.-sm(4.011,4.853,age))-t0
  root.location=(0,.0,.016+.076*g)
  root.rotation_euler=(a,0.,.028*sm(2.163,3.987,age)*(1.-g))
  k(root,'location','rotation_euler')
 return move
def entrance(last=False):
 # Transition from flocked carpet to an immaculate wet street.
 r=empty('Premiere carpet')
 a=velvet('Royal runner','690013','bd0625')
 block('Velour',(0,-14.67,.031),(3.411,29.624,.052),a,.014,par=r)
 rails=[]
 for s in [-1,1]:
  for i in range(3):
   block('Braid',(s*(1.631-i*.038),-14.679,.058),(.008 if i else .022,29.549,.0024),gold,.001,par=r)
  side=empty('Rolling aisle',parent=r);rails.append((s,side))
  for j in range(12):
   y=-.359-2.456*j;x=s*1.87
   lathe('Stanchion',(x,y,.0),[(.187,0),(.189,.061),(.086,.128),(.046,.163),(.028,.963),(.049,1.017),(.047,1.082)],gold,24,par=side)
   oval('Globe',(x,y,1.117),.089,pale,side,res=20)
   ring('Keeper',(x,y,.982),.054,.013,bronze,side,res=24)
   if j<11:
    tube('Velvet rope',[(x,y,.98),(x,y-1.228,.632),(x,y-2.456,.98)],.04,sherry,side,bez=True)
  for i in range(6):
   light=D.lightstaff(s*3.114,-3.479-i*5.425,1.024,True,side)
   light.rotation_euler.z=pi/2
 def draw_aside(t):
  f=sm(3.628,6.128,t)
  for sign,o in rails:
   o.location.x=sign*7.267*f;k(o,'location')
 return draw_aside if last else r
def magiclights():
 for f in [-1,1]:
  for i in range(3):
   x=f*(1.639+i*2.744)
   for z in [1.22,10.611,19.267]:
    area('Exterior uplight',(x,-2.171,z),(x,-.063,z+2.942),68 if i else 82,'ffb556',.786,1.226).visible_glossy=False
  area('Awning',(f*3.341,-2.94,3.477),(f*3.17,-.237,.136),229,'ff9f3f',1.687,3.523)
  area('Tree uplight',(f*6.541,-2.741,.761),(f*6.619,-.141,3.06),183,'ff8951',1.036,.881)
  area('Side trim',(f*8.943,-1.373,11.175),(f*7.231,-.148,11.12),232,'ffb23c',.554,13.711)
  point('Pearl',(f*1.629,-1.938,3.426),52,'ffb333',.191)
 area('Entrance glow',(0,-2.376,3.19),(0,-5.8,.131),147,'ffae43',1.984,.376)
def testset(clock,age):
 D.palette();D.vault((-28,76,80));D.skyline();D.avenue(12.778,4.869,5,True);D.pavers();D.masterlight()
 show=building(clock,age);magiclights();carpet=entrance()
 def perform(t):
  show(t)
  dist=sm(4.25,5.417,t+age)
  carpet.location.z=-5.362*dist;k(carpet,'location')
 return perform
def palace_check():
 show=testset(6.33,-.39)
 def move(t):
  show(t)
  eyes=[(2.41,-23.821,1.217),(.721,-9.054,1.724),(.541,-14.928,8.716),(6.082,-10.416,19.436),(14.376,-13.285,21.624),(19.763,.291,13.876),(13.61,-24.881,4.912)]
  aims=[(.0,.2,9.747),(.0,-1.,3.),(.0,-.666,8.638),(5.341,-.166,20.036),(4.17,-.168,20.782),(.0,0.,14.),(0.,.0,9.094)]
  j=max(0,min(6,round(t)))
  lens(eyes[j],aims[j],22,.57,roll=-1.31)
 animate(6.33,move)

def palace_proof():
 show=testset(7.31,0.)
 def move(t):
  show(t)
  eyes=[(-1.63,26.354,10.967),(11.942,5.447,21.174),(7.816,-13.012,23.117),(9.162,8.071,21.318),(10.801,.021,15.932),(9.31,-25.,21.1),(1.78,-28.,23.9),(0.,-28.646,20.31)]
  aims=[(0.,0.,12.),(6.,0.,22.),(5.8,-1.,21.663),(4.8,-.74,20.278),(0.,0.,12.),(.0,-2.,13.),(0.,-9.,8.),(0.,-12.,.0)]
  j=max(0,min(7,round(t)))
  lens(eyes[j],aims[j],17.8 if j==4 else 22.061,.516,roll=-1.73)
 animate(7.32,move)

def palace_bake():
 # An orthographic lightmap rendered directly from the ornate façade. 16-bit half RGB linear.
 import atelier as T
 D.palette()
 world('386bb8',.349);D.masterlight();magiclights()
 make=shell(empty('Front elevation'))
 lens((0,-41.606,H/2),(.0,.0,H/2),38,6)
 T.cam.type='ORTHO';T.cam.ortho_scale=H;T.cam.dof.use_dof=False
 r=scene.render;r.resolution_y=round(T.opt.w*642/444);r.use_motion_blur=False
 r.image_settings.file_format='OPEN_EXR';r.image_settings.color_depth='16';r.image_settings.color_mode='RGB'
 r.image_settings.exr_codec='PIZ'
 r.film_transparent=False
 scene.frame_end=1

times={'red':95,'ascend':74,'peel':73,'edge':69,'fall':83,'true':116}
def paper():
 # A physically closed, rounded, double-sided card with a linear-HDR bake of the actual five-storey building.
 g=Shader('Architectural lightmap','181010',.159,.397,.063)
 uv=g.coord('UV');im=g.image('palace_bake/f0001.exr',uv)
 c=im.outputs[0];g.p('Base Color',g.mix(.078,'000000',c));g.p('Emission Color',c);g.p('Emission Strength',.953)
 g.p('Specular IOR Level',.138)
 g.bump(g.noise(uv,517.,2),.138,.0031)
 g.m.cycles.emission_sampling='NONE'
 m,_=A.guide_foil(.631)
 pts=[];fs=[];tex=[]
 U,V=121,169
 r=.231
 for j in range(V+1):
  z=H*j/V
  d=max(.0,r-min(z,H-z))
  w=W-2.*(r-sqrt(r*r-d*d))
  for i in range(U+1):
   pts.append((w*(i/U-.5),.0,z));tex.append((i/U,j/V))
   if i*j:
    a=j*(U+1)+i;fs.append((a-U-2,a-U-1,a,a-1))
 obj=mesh('Double-sided palace stock',pts,fs,g.m,smooth=True,uv=tex)
 obj.data.materials.append(m);obj.data.materials.append(D.glint)
 return obj
def platen(dur,at):
 root=empty('Turn the house over')
 sheet=paper();sheet.parent=root
 D.lattice('Corner curl',root,[sheet],(.0,.0,H*.5),(W+.311,.33,H+.311),(43,2,59),dur,lambda t,v:wind(t+at,v),2)
 mod=sheet.modifiers.new('Rolled edge','SOLIDIFY');mod.thickness=.052;mod.offset=0;mod.material_offset=1;mod.material_offset_rim=2
 def move(t):
  age=t+at
  g=sm(4.102,6.948,age);after=max(0,age-6.942)
  t0=.028*abs(sin(16.311*after))*exp(-4.814*after)
  a=(pi*.5*g)-.074*sm(3.183,4.069,age)*(1.-sm(4.084,4.897,age))-t0
  root.location=(0,.0,.073+.047*g)
  root.rotation_euler=(a,0.,.029*sm(1.731,3.987,age)*(1.-g))
  k(root,'location','rotation_euler')
 return move
def house(detailed=False):
 # The real place is built several metres behind the false front. Continuous camera sightlines from street to bar.
 p=empty('The real house',(0,6.481,.004))
 before=set(P.objects)
 G.main_wall(False);door=G.threshold('single')
 for f in [-1,1]:
  G.palm((f*3.139,-.859,.021),.96,39+f)
  G.palm((f*7.472,-.657,.023),1.263,163+f*2)
  for j in range(3):
   point('Lobby warmth',(5.753*f,.638,2.32+j*.362),12.,'ff9423',.316)
  curtains((5.498*f,1.417,.333),5.036,4.93,deep,folds=12)
  G.shade((f*5.174,.643,1.264),1.544)
  cyl('Pedestal',(5.174*f,.601,1.142),.74,.184,G.greenstone,.023)
  for i in range(2):G.chair((f*(4.341+i*1.931),.462,.007),(-1)**i*.816*f,.832)
  lamp((f*4.352,-.276,3.097),.92)
  area('Exterior practical',(2.911*f,-3.097,3.829),(.018,.0,1.327),114,'ffba6b',.654,2.691)
  area('Photo strip',(1.794*f,-.828,2.438),(.06,.0,.173),21,'ffd289',.192,1.819)
  for j in range(6):
   x=(8.422+j*1.457)*f
   block('Perimeter',(x,.36,1.296),(1.464,.791,2.59),D.shade,.043)
   block('Brick',(x,.29,2.588),(1.466,.883,.116),G.cream,.02)
   for i in range(3):
    block('Course',(x,-.042,.738+i*.66),(1.441,.041,.036),D.venice)
   if not j%2:
    cyl('Pier',(x,.071,1.719),.337,3.422,G.deco,.026,res=8)
    oval('Pillar glass',(x,.091,3.611),.21,D.lantern,res=14)
 q=D.Kit()
 q.box(0.,4.43,2.634,15.419,4.81,5.118,D.dark)
 # Roof and four chimneys.
 D.bandpass(q,15.646,5.274,7.4,71)
 for f in [-1,1]:
  q.box(f*6.236,2.38,6.73,.837,1.071,2.826,G.deco)
  q.box(f*6.236,2.38,8.039,1.053,1.236,.178,G.cream)
  for j in (-1,1):q.rod(f*6.236+j*.168,2.38,8.34,.116,.619,D.venice,10)
 q.make('Club tiles')
 block('Entablature',(0,-.158,5.389),(15.63,.861,.49),G.greenstone,.035)
 for j in range(4):
  block('Cornice',(0,-.523,5.466+.087*j),(15.656+.16*j,.381+.134*j,.078),[gold,bronze,G.bois,D.sodium][j],.011)
 # The carved street sign switches on after the paper has hit the street.
 panel=empty('True name',(.0,-1.282,5.922),rot=(pi/2,0,0))
 rounded('Enamel',(0,0,0),6.224,1.051,.213,.142,G.sable,.036,panel)
 for w0,h0,r0,m0,b0 in [(6.151,.987,.201,D.glint,.019),(6.031,.876,.136,G.sun,.014),(5.943,.791,.127,G.wrt,.004)]:
  rectwire('Letter box',(0,0,.079),w0,h0,r0,b0,m0,panel)
 light=Shader('The little club','e8ac54',.816,.289,.14,'ffce7f',.0)
 light.m.cycles.emission_sampling='NONE'
 text3('KING’S TABLE',(.0,-.026,.084),.816,light.m,'cinzel',panel,(0,0,0),.019,.0036,1.118,width=4.994)
 for f in [-1,1]:
  oval('Ruby screw',(2.736*f,.0,.096),.049,G.wrt,panel)
  cyl('Bracket',(f*2.,-.613,5.879),.087,1.291,bronze,.014,(pi/2,0,0))
 artwork=artfan((0,-1.263,6.441),.697,mat=G.wrt,glow=light.m,steps=14)
 artwork.scale.x=1.751
 area('Gilt bounce',(.0,-2.158,5.687),(0.,-1.317,6.041),15.361,'ffbc58',3.414,.541).visible_glossy=False
 for j in range(19):
  x=(j-9)*.797
  oval('Lantern bulb',(x,-.719,5.302),.047,D.lantern,res=10)
 for o in set(P.objects)-before:
  if not o.parent:o.parent=p
 def move(t):
  u=sm(6.836,7.336,t)
  e=max(0,t-7.164)
  val=.043+u*(4.663+1.511*cos(e*39.483)*exp(-4.*e))
  light.p('Emission Strength',val);k(light.bs.inputs['Emission Strength'],'default_value')
 return move
def celebration(t0,origin=(0.,0.,.261),seed=421,amount=8):
 rng=random.Random(seed)
 mats=[gold,D.glint,D.sodium,pale,D.royal,bronze]
 rigs=[]
 # Group individual streams of foil by different initial velocities.
 for j in range(amount):
  holder=empty('Burst',(0.,0.,0.))
  q=D.Kit()
  for i in range(41):
   x=rng.uniform(-.839,.839);y=rng.uniform(-.79,.79);z=rng.uniform(.181,1.)
   w=rng.uniform(.011,.032);h=rng.uniform(.027,.087)
   q.face([(x-w,y,z-h),(x+.81*w,y+.931*w,z-h*.81),(x+w,y+w*.722,z+h),(x-w,y-w,z+h)],rng.choice(mats))
  batch=q.make('Confetti',holder)
  batch.visible_shadow=False
  rigs.append((holder,t0+rng.uniform(-.182,.292),rng.uniform(-5.736,5.736),rng.uniform(4.81,8.71),rng.uniform(-.49,.49),rng.uniform(-.931,.931)))
 def move(t):
  for o,at,x,v,q,a in rigs:
   u=max(.0001,t-at)
   o.location=(origin[0]+x+u*(.688+.613*q),origin[1]-u*(2.328+q),origin[2]+v*u-3.416*u*u)
   w=sm(0.,.426,u);f=.0001+1.-sm(1.34,2.293,u)
   o.scale=((.328+1.263*w)*f,(.229+w)*f,(.134+1.467*w)*f) if u>.001 else (.00001,)*3
   o.rotation_euler=(a*u*2.9,q*u*2.782,3.63*u)
   k(o,'location','rotation_euler','scale')
 return move

def setup(shot,start,hero=False,small=False):
 dur=times[shot]/30
 D.palette();D.vault((-24.03,81.026,72.146),9.139);D.skyline()
 D.midcity(front=not small)
 D.horizon_haze(20.09,.161);D.horizon_haze(48.32,.301)
 if not small:D.avenue(12.857,4.129,5,True)
 D.pavers();D.masterlight()
 if hero:
  root=empty('The house of lights',(0,0,.027))
  shell(root);verso(root);magiclights()
  main=lambda t:None
 else:main=platen(dur,start)
 if not small:open_aisle=entrance(True)
 else:open_aisle=lambda t:None
 real=house() if not hero else lambda age:None
 dust=D.girandole((0,-5.968,.048),457,(11.,8.61,24.196),413)
 spray=A.downpour(x0=0,y0=-12.672,w=25.,d=28.,groups=12,n=112,speed=14.931,seed=836)
 high=A.downpour(x0=.39,y0=-5.291,w=19.142,d=11.267,groups=8,n=79,speed=12.43,seed=333)
 drops=[o for o in scene.objects if o.name.startswith('Summer rain')];drops[-1].location.z=18.951
 if shot in ('fall','true'):
  b=celebration(6.94,(0.,-.641,.188),304)
  c=celebration(6.89,(0.,-20.728,.181),739)
 else:b=c=lambda t:None
 def move(t):
  age=start+t
  main(t);open_aisle(age);real(age);dust(age);spray(t+1.06);high(t);b(age);c(age)
 return move
def palace_red():
 dur=times['red']/30
 world_move=setup('red',-5.,True)
 splashes=[B.splay((x,y,.044),t,duration=.566,radius=r,seed=i*362+7) for i,(x,y,t,r) in enumerate([(2.238,-21.993,.064,.261),(-2.167,-15.34,.741,.169),(2.328,-12.103,1.038,.161)])]
 def move(t):
  world_move(t)
  for fn in splashes:fn(t)
  u=sm(-1.714,4.784,t);b=sm(-.251,1.932,t);w=sm(1.613,3.721,t)
  eye=(2.531-2.932*b+.443*w,-27.77+18.496*u,.461+2.674*b-.779*w)
  tar=(.0,-1.083+.49*b,7.479+3.041*b-6.34*w)
  lens(eye,tar,19.091+2.521*w,.286+.188*b,(0,-1.177,6.937),roll=-3.411+5.497*u)
 animate(dur,move)
def palace_ascend():
 dur=times['ascend']/30
 world_move=setup('ascend',-dur+.316,True)
 def move(t):
  world_move(t)
  u=sm(-.173,dur+.416,t);a=sm(.061,2.682,t);b=sm(.718,2.762,t)
  eye=(.28-1.693*sin(pi*u)+5.496*b,-8.381-.053*u+1.168*sin(pi*a),2.246+15.562*u)
  tar=(.014+5.573*b,-.853,5.361+16.164*u)
  lens(eye,tar,25.418+1.168*u,.332,point=tar,roll=1.901-10.417*sin(pi*u)+2.961*b)
 animate(dur,move)
def palace_peel():
 dur=times['peel']/30
 world_move=setup('peel',.316,small=True)
 def move(t):
  world_move(t)
  u=sm(-.496,2.948,t);v=sm(-.121,1.382,t)
  eye=(5.416-3.82*u,-8.304-3.313*u,17.641+3.292*u)
  tar=(5.974-.293*u,-.421-2.013*u,21.343+.459*u)
  focal=path((6.741,-.061,22.391),(4.809,-5.894,21.651),sm(.438,2.369,t))
  lens(eye,tar,23.17-.361*u,.311+.174*v,focal,roll=4.779-8.*v)
 animate(dur,move)
def palace_edge():
 dur=times['edge']/30
 world_move=setup('edge',2.749333)
 def move(t):
  world_move(t)
  u=sm(-.513,2.512,t);b=sm(-.051,1.672,t)
  # Ease on the knife edge, then accelerate out into the embossed rose.
  q=t-1.637
  u-=.347*q*exp(-(q/.369)**2)
  angle=.104+u*1.871
  eye=((10.951+.358*exp(-(q/.519)**2))*sin(angle),-15.765*cos(angle)-2.003*(1.-u),21.754-8.426*u)
  tar=(3.781-4.014*b,-.537+.652*b,17.513-4.362*b)
  lens(eye,tar,17.759-6.741*u-1.634*exp(-(q/.344)**2),.33+.397*b,point=(4.467,-.353,15.281),roll=-6.456+9.147*u)
 animate(dur,move)
def palace_fall():
 dur=times['fall']/30
 world_move=setup('fall',5.049333)
 def move(t):
  world_move(t)
  u=sm(-.512,2.914,t);b=sm(-.261,1.839,t)
  eye=(8.872-10.413*u,-31.241+4.024*u,12.394+13.429*b-2.733*sm(1.604,3.011,t))
  tar=(.0,-5.124-5.963*b,9.174-8.02*b)
  k0=max(0,t-1.846)
  shake=exp(-4.367*k0)*sin(23.417*k0)
  lens(eye,Vector(tar)+Vector((.027,0,.139))*shake,18.491+.442*u,.451,(0,-10.616,6.416-5.71*b),roll=7.641-8.287*u+.64*shake)
 animate(dur,move)
def palace_true():
 dur=times['true']/30
 world_move=setup('true',7.816)
 def move(t):
  world_move(t)
  v=sm(-.328,3.447,t);u=1.-(1.-clamp((t+.12)/3.81))**2.442
  eye=(-1.552+1.957*u,-26.817+21.792*u,23.223-20.63*u+.364*v)
  tar=(0.,-10.876+16.367*sm(-.547,2.894,t),1.249+3.217*sm(-.372,2.417,t))
  lens(eye,tar,18.98+6.393*v,.572-.169*v,path((.0,-10.413,1.),(0.,5.066,5.342),sm(.364,2.068,t)),roll=-.673+3.287*sin(pi*u))
 animate(dur,move)
