"""Finishing pass for the Grand Cygne tavern. Chased bronze, veined stone, glass and rain."""
from atelier import *
def terrazzo(name,a='0b0d14',b='453730',high='9a856e',tint=.127):
 # Polished Marquina with two scales of mineral seams and grey inclusions.
 g=Shader(name,a,.114,.177,.524)
 v=g.coord();p=g.vec('MULTIPLY',v,(.877,1.652,.913))
 v0=g.noise(p,.718,6,.282,.57);v1=g.noise(v,4.787,6,.417)
 m=g.noise(p,134,2,.067)
 h=g.add(g.add(g.mul(v0,.923),g.mul(v1,.074)),g.mul(m,.003))
 paleVein=g.remap(g.calc('ABSOLUTE',g.sub(h,.481)),.001,.007,1.,0.,True)
 haze=g.remap(g.calc('ABSOLUTE',g.sub(v0,.526)),.0,.04,.398,.0,True)
 thin=g.remap(g.calc('ABSOLUTE',g.sub(v1,.482)),.0007,.006,1.,0.,True)
 hue=g.mix(g.remap(v0,.316,.719),a,b)
 stratum=g.add(g.mul(paleVein,g.remap(v1,.386,.645,.121,.676)),g.mul(thin,.093))
 g.p('Base Color',g.mix(g.mul(g.add(stratum,g.mul(haze,.61)),.786),hue,high))
 g.p('Roughness',g.add(tint,g.remap(v1,.311,.789,0.,.117)))
 g.bump(g.add(g.mul(m,.29),g.mul(stratum,.67)),.107,.00181)
 return g.m
def lampshade():
 g=Shader('Alabaster • inner lamp','ffaf5c',.063,.317,.112)
 v=g.coord()
 n=g.noise(v,7.6,5,.143);fine=g.noise(v,221,2,.063)
 x,y,z=g.split(v)
 zgrad=g.remap(z,-.27,.27,.624,1.262,True)
 g.p('Emission Color',g.mix(g.remap(n,.242,.776),'ed762a','ffdd9e'))
 g.p('Emission Strength',g.mul(g.remap(fine,.1,.91,.778,1.164),zgrad))
 g.bump(n,.351,.00041)
 g.m.cycles.emission_sampling='NONE'
 return g.m
def pendants():
 g=Shader('Citrine pendant','fae8cc',.036,.075,.096,'ffb65b',.263,.746,1.472)
 g.m.cycles.emission_sampling='NONE'
 return g.m
def palatial(loc,scale=1,par=None,n=3):
 root=empty('Chandelier • model 1927',loc,par);root.scale=(scale,)*3
 alab=lampshade();beads=pendants()
 light=emission('Chandelier core','ffd06e',4.43)
 shell=alloy('Bronze stamens','c78933',.267,.783)
 cyl('Suspension',(0,0,1.178),.027,1.108,bronze,par=root,res=16)
 lathe('Crown',(0,0,.551),[(.147,.0),(.151,.043),(.089,.087),(.071,.172),(.096,.234),(.119,.277),(.065,.309)],gold,36,par=root,flutes=8,depth=.051)
 # Three stepped hoops of variegated alabaster. Capped vertical bars carry the weight.
 for j in range(n):
  r=.804-.198*j;h=.24-.016*j;z=.432-.242*j
  for u,b,m in [(h*.565,.031,gold),(-h*.481,.024,bronze),(.312*h,.006,bronze),(-.316*h,.006,gold)]:
   ring('Turned edge',(0,0,z+u),r,b,m,root,res=88)
  lathe('Alabaster band',(0,0,z),[(r*.91,-h*.59),(r*.991,-h*.474),(r,-h*.177),(r,h*.367),(r*.977,h*.531)],alab,128,par=root,flutes=24-4*j,depth=.009)
  cyl('Inner light',(0,0,z-.014),r*.871,h*.618,light,.011,par=root,res=30)
  count=24-j*4
  for i in range(count):
   a=tau*i/count
   x=r*cos(a);y=r*sin(a)
   block('Reed',(x,y,z),(.042,.022 if i%2 else .043,h*1.011),shell,.004,(0,0,a),root,segments=2)
   if not i%2:
    oval('Fastener',(x*1.028,y*1.028,z+.004),(.018,.018,.033),pale,root,10)
    oval('Citrine',(x*.856,y*.856,z-.153),(.029,.029,.067),beads,root,res=10,faceted=True)
   else:
    oval('Chip',(x*.823,y*.823,z-.126),(.026,.026,.037),light,root,res=8,faceted=True)
  if j==0:
   for u in range(6):
    a=tau*u/6
    tube('Crown arms',[(.116*cos(a),.116*sin(a),.766),(.433*cos(a),.433*sin(a),.676),(.789*cos(a),.789*sin(a),.567)],.018,gold,root,res=2)
   for u in range(6):
    a=tau*(u+.5)/6
    tube('Stepped arm',[(.126*cos(a),.126*sin(a),.773),(.254*cos(a),.254*sin(a),.772),(.432*cos(a),.432*sin(a),.622),(.683*cos(a),.683*sin(a),.564)],.011,shell,root,res=2)
 for j in range(3):
  ring('Tassel',(0,0,-.217-j*.041),.229-j*.047,.021,gold,root,res=44)
 oval('Drop',(0,0,-.328),(.103,.103,.145),beads,root,12,True)
 return root
def ceiling():
 root=empty('Ceiling medallion',(0,3.47,5.186))
 inlay=terrazzo('Coffering','0f0811','3b1912','8c5951',.285)
 cyl('Recess',(0,0,.0),1.582,.117,inlay,.017,par=root,res=128)
 for r,b,m in [(1.542,.033,bronze),(1.463,.018,gold),(1.349,.039,bronze),(1.298,.008,pale),(.74,.006,gold),(.678,.033,bronze),(.426,.018,gold)]:
  ring('Moulding',(0,0,-.056),r,b,m,root)
 for j in range(40):
  a=tau*j/40
  tube('Ray',[(.423*sin(a),.423*cos(a),-.061,.278),(1.288*sin(a),1.288*cos(a),-.061)],.008,bronze,root,res=1)
  if j%2==0:
   oval('Rosette',(1.415*sin(a),1.415*cos(a),-.054),(.026,.026,.026),pale,root,res=12)
 return root
def floor():
 m=terrazzo('Marquina','09070b','28141a','8a6455',.091);m2=terrazzo('Foyer panels','0b1316','362221','725440',.108)
 for k in range(8):
  y=1.597*(k+.5)
  block('Dark flagstone',(0,y,-.046),(2.779,1.594,.091),m2 if k%2 else m,.004)
  for f in [-1,1]:
   block('Side flagstone',(4.746*f,y,-.046),(6.709,1.594,.091),m2,.003)
 for s in [-1,1]:
  for i in range(19):
   y=(i+.5)*.456
   x=1.256*s
   c=[(x,y+.176,.001),(x-.044,y,.001),(x,y-.176,.001),(x+.044,y,.001)]
   tube('Brass tessera',c,.004,bronze,cyclic=True,res=1)
   oval('Dot',(x,y,.001),(.01,.01,.0013),gold,res=10)
def rosette(x,y,z,r=.057,par=None):
 o=empty('Button',(x,y,z),par,rot=(pi/2,0,0))
 cyl('Beading',(0,0,0),r,.016,bronze,.003,par=o,res=20)
 ring('Small twist',(0,0,.01),r*.91,.008,gold,o,res=24)
 oval('Cabochon',(0,0,.019),(r*.652,r*.652,r*.286),gold,o,16)
 return o
def corbels():
 for s in [-1,1]:
  x0=s*2.52
  for i in range(5):
   h=3.251+i*.051
   block('Fluting',(x0+(.04*i-.087)*s,-.168,h*.5+.182),(.033,.043,h),bronze if i%2 else gold,.013,segments=2)
  for h in [.167,3.914]:rosette(x0,-.191,h,.088)
  for v in [1.252,1.964,2.764,3.481]:
   o=rosette(1.403*s,-.248,v,.039)
  for v in [.37,1.086]:
   block('Sill',(s*1.817,-.231,v),(.759,.061,.042),bronze,.008)
  # Inlaid shell in the base of each sidelight
  f=artfan((s*1.819,-.231,.432),.524,mat=gold,glow=bronze,ang=pi*.344,steps=7,inner=.094)
def weathered_glass():
 g=Shader('Mottled amber hammered glass','df8427',.163,.256,.218)
 v=g.coord();x,y,z=g.split(v)
 n=g.noise(v,7.9,5,.138);micro=g.noise(v,114,2)
 c=g.node('TexVoronoi');c.feature='DISTANCE_TO_EDGE';g.set(c,'Vector',v);g.set(c,'Scale',28.9)
 d=c.outputs[0]
 center=g.add(g.calc('ABSOLUTE',g.mul(x,1.63)),g.calc('ABSOLUTE',g.mul(z,.61)))
 mask=g.remap(center,.021,1.148,1.768,.422,True)
 g.p('Base Color',g.mix(micro,'7a2913','bb5919'))
 light=g.mix(g.remap(g.add(g.mul(n,.63),g.mul(micro,.37)),.217,.771),'ff620a','ffe89f')
 g.p('Emission Color',light)
 g.p('Emission Strength',g.mul(mask,g.remap(d,0.,.15,.267,1.,True)))
 g.bump(d,.231,.009);g.m.cycles.emission_sampling='NONE'
 return g.m

def pinlights(seed=91):
 # A few beads collect on the lip and underside seam. 
 g=Shader('Rain • clear beads','d2ddea',.213,.069,.619,'c9d9fb',.047,.538,1.332)
 return g.m
def rain_beads(par,seed=91):
 rng=random.Random(seed);m=pinlights()
 for j in range(86):
  x=rng.uniform(-1.019,1.019);z=-1.892 if j<20 else (-.021 if j<53 else rng.uniform(-1.799,-.065))
  if j>=53 and abs(x)<.91:continue
  r=rng.uniform(.0027,.0164)
  oval('Mist bead',(x,-.116,z),(.82*r,.71*r,r*rng.uniform(.88,1.61)),m,par,10)
 drops=[]
 for j in range(4):
  x=(-1)**j*rng.uniform(.19,.968);d=oval('Drip',(x,-.132,-1.899),(.015,.015,.036),m,par,12)
  drops.append((d,j*.586+rng.uniform(.1,.311)))
 def flow(t):
  for o,ts in drops:
   f=t-ts;r=.019*sm(-.706,0.,f)
   o.scale=(r,r,r*(1.181+.76*sm(-.275,.064,f)));o.location.z=-1.919-17.*max(0.,f)**2
   k(o,'location','scale')
 return flow
def splay(loc,t0,duration=.857,radius=.516,seed=112):
 # Short mesh-driven water crowns catch glints as the playing card enters the mirror.
 rng=random.Random(seed);group=empty('Impact',loc)
 m=surface('Wet rim','5782a4',.689,.059,.582,'bfe2f4',.193,.132,1.332)
 hi=surface('Warm rim','d99031',.732,.103,.725,'ffe3aa',1.061,.04,1.331)
 drops=[]
 for i in range(36):
  a=rng.uniform(-pi,pi);size=rng.uniform(.004,.019)
  o=oval('Ejecta',(0,0,0),size,hi if i%3==0 else m,group,10)
  o.rotation_euler=(rng.uniform(-.316,.316),rng.uniform(-.268,.268),a)
  drops.append((o,t0+rng.uniform(-.037,.081),rng.uniform(.167,.434),a,rng.uniform(.057,.242),size,rng.uniform(.238,.691)))
 waves=[]
 for i in range(3):
  pts=[]
  for j in range(120):
   a=tau*j/120;r=1+.011*cos(22*a+i*2)*sin(a*8.271)
   pts.append((r*cos(a),r*sin(a),.0,.133+.767*(cos(a*11.137+i*.362)*sin(a*6.22+.445)*.5+.5)))
  o=tube('Ripple',pts,.0132,m,group,True,res=2)
  o.location.z=.002;waves.append(o)
 def update(t):
  for o,ts,d,a,h,s0,r in drops:
   f=clamp((t-ts)/d);p=s0*(sin(pi*f)**.461)
   x=(.088+r*f)*radius
   o.location=(x*cos(a),x*sin(a),4*h*f*(1-f))
   o.scale=(p,p,p*1.416)
   k(o,'location','scale')
  for j,o in enumerate(waves):
   f=clamp((t-t0-.061*j)/duration)
   p=1-(1-f)**2.4
   o.scale=(radius*p,radius*p,.837)
   o.location.z=.0027-.0165*sm(.15,1.,f)
   k(o,'scale','location')
 return update
def lamp_dust(loc=(0,4,2.2),amount=165,n=73):
 rng=random.Random(n);vs=[];fs=[]
 for i in range(amount):
  c=Vector((rng.uniform(-2.9,2.9),rng.uniform(-2.69,3.),rng.uniform(-1.77,1.74)))
  d=rng.uniform(.0016,.0063);q=len(vs)
  for s,t in [(1,0),(0,1),(-1,0),(0,-1)]:vs.append(c+Vector((s*d,0,t*d)))
  fs.append((q,q+1,q+2,q+3))
 m=emission('Gold dust','ffd776',2.217)
 o=mesh('Specks of dust',vs,fs,m,loc)
 o.visible_shadow=False
 def move(t):
  o.location=Vector(loc)+Vector((.14*sin(t*.711),.126*t,.252*sin(.345*t)))
  o.rotation_euler=(.03*t,.039*t,.043*cos(.527*t));k(o,'location','rotation_euler')
 return move
