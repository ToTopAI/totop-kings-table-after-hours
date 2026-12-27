from atelier import *
def foil(name,back='classic.png',magic=False,raw=False):
 g=Shader(name,'340808',.3,.26,.155)
 g.p('Specular IOR Level',.245)
 uv=g.coord('UV');x,y,z=g.split(uv)
 c=g.image(back,uv).outputs[0]
 cursor=None
 if magic:
  dark=g.image('after-dark.png',uv).outputs[0]
  cursor=g.val(-1,'Gilding front')
  pos=g.add(g.add(y,g.mul(x,.24)),g.mul(g.noise(uv,7,5,.7),.18))
  dis=g.sub(pos,cursor);edge=g.calc('ABSOLUTE',dis)
  c=g.mix(g.remap(dis,-.011,.011,1.,0.,True),c,dark)
  g.p('Emission Color',color('ffbd51'))
  hot=g.remap(edge,0,.016,5.6,0,True)
  halo=g.remap(edge,0,.072,.78,0,True)
  g.p('Emission Strength',g.add(hot,halo))
  g.m.cycles.emission_sampling='NONE'
 r,a,b=g.split(c);i=g.remap(a,.025,.42)
 # Color-baked foil is modulated by the photographic strip lights.
 g.p('Base Color',g.mix(g.mul(i,.27),c,'ffbb45'))
 g.p('Metallic',g.add(.09,g.mul(i,.72)))
 g.p('Roughness',g.sub(.32,g.mul(i,.11)))
 if not raw:
  normal=g.bump(g.noise(uv,380,2),.11,.0007)
  g.bump(g.add(g.mul(i,.84),g.mul(r,.16)),.34,.0028,normal)
 return g.m,cursor
def card(name,mat,w=1.5,par=None,th=.014,side=None):
 h=w*642/444
 o=rounded(name,(0,0,0),w,h,.062*w,th,mat,0,par)
 o.data.materials.append(side or pale)
 for i,p in enumerate(o.data.polygons):
  if i>=2:p.material_index=1
 bevel(o,.0022,2)
 return o
def diamond(name,loc,scale,par=None):
 root=empty('Ruby mount',loc,par);root.scale=(scale,)*3
 garnet=surface('Ruby · deep','a40014',.32,.18,.38)
 fire=surface('Ruby · fire','ed0a2f',.38,.14,.38,emit='ff061f',power=.25)
 light=surface('Ruby · facet','ff6167',.4,.19,.45)
 # aspect matches the embedded diamond
 vs=[];fs=[]
 for w,h,z in [(1.,1.31,.0),(.89,1.21,.27),(.46,.61,.63)]:
  vs.extend([(w,0,z),(0,h,z),(-w,0,z),(0,-h,z)])
 for j in range(2):
  for i in range(4):
   k=j*4+i;l=j*4+(i+1)%4
   fs+=[(k,l,k+4),(l,l+4,k+4)]
 fs.append((8,9,10,11))
 o=mesh(name,vs,fs,garnet,parent=root);o.data.materials.append(fire);o.data.materials.append(light)
 for f,i in zip(o.data.polygons,[0,0,2,1,1,0,1,0,2,1,1,0,0,1,0,0,1]):f.material_index=i
 tube('Knife edge',[(1.03,0,.08),(0,1.38,.08),(-1.03,0,.08),(0,-1.38,.08)],.068,pale,root,True)
 return root
def gate():
 stage_world(.22)
 curtains((0,3.9,-1.2),12,9,deep,folds=23,d=.22)
 for i,mat in enumerate([gold,bronze,enamel,gold,bronze]):
  rr=1.3+i*.056;z=2.18;y=1.36+i*.047
  ps=[(-rr,y,-.35)]+[(-rr*cos(pi*k/96),y,z+rr*sin(pi*k/96)) for k in range(97)]+[(rr,y,-.35)]
  tube('Vault',ps,[.024,.029,.04,.016,.027][i],mat)
 for f in [-1,1]:
  for i in range(8):
   m=gold if i%2 else bronze
   x=f*(1.57+i*.14)
   cyl('Pillar',(x,1.33,1.82),.067,6.8,m,.015)
  lamp((f*1.18,1.48,1.84),1.07);lamp((f*2.1,.1,2.34),1.86)
  lamp((f*.88,3.45,2.36),.64)
  area('Rose kicker',(f*1.6,2.1,1.35),(f*.63,3.9,1.95),110,'ff3640',.44,2.8)
  point('Soft lamp',(f*1.22,1.21,1.85),18,'ffad48',.29)
 for r,b,m,h in [(2.7,.055,bronze,-.1),(2.58,.1,onyx,-.039),(1.,.06,gold,.026),(.973,.062,bronze,.044),(.96,.09,onyx,.087),(.93,.023,pale,.131),(.92,.035,enamel,.154)]:
  cyl('Onyx riser',(0,0,h),r,b,m,.008,res=120)
 for r,b,m in [(.85,.007,pale),(.82,.003,gold),(.52,.003,gold),(1.26,.014,gold),(1.34,.009,bronze)]:
  ring('Inlay',(0,0,.172 if r<1 else .012),r,b,m)
 bokeh(2.45,3.15,36,.25,4.23)
def beauty_lights():
 area('Overhead silk',(-.5,-.43,5.5),(0.,0,1.95),146,'ffdb9c',1.3,.54)
 key=area('Key',(-2.2,-2.,3.6),(0,0,1.9),166,'ffe2bf',1.3,2.75)
 edge=area('Rim',(1.12,.8,2.7),(0,0,1.82),108,'ffc668',.32,2.9)
 area('Blue rim',(-1.77,.86,1.58),(0,0,1.8),50,'a9e8ff',.24,2.5)
 area('Sapphire return',(2.4,-2.25,2.3),(0,0,1.55),76,'d7e5ff',.6,3.55)
 return key,edge
def jewels_test():
 gate();key,edge=beauty_lights()
 m,sh=foil('Two lives',magic=True)
 o=card('Midnight',m);gem=diamond('Refraction',(0,0,.008),.114,o)
 def pose(t):
  o.rotation_euler=(rad(89+6*sin(1.12*t)),rad(6*cos(1.31*t)),rad(24*sin(1.6*t)))
  o.location=(0,0,1.8+.07*sin(2*t));k(o,'location','rotation_euler')
  sh.default_value=mix(-.16,1.66,sm(.18,2.94,t));k(sh,'default_value')
  gem.scale=(.114*max(.0001,sm(1.3,1.6,t)),)*3;k(gem,'scale')
  lens((.2,-5.2,2.0),(0,0,1.79),47,.19,point=(0,0,o.location.z))
 animate(4.,pose)

def deco_tile(name,par,w,h,front=enamel):
 rounded(name,(0,0,0),w,h,.104,.066,bronze,.014,par)
 rounded(name+' · onyx',(0,0,.036),w-.046,h-.046,.085,.034,front,.009,par)
 rectwire('Polished edge',(0,0,.045),w-.046,h-.046,.089,.015,pale,par)
 rectwire('Pinstripe',(0,0,.054),w-.133,h-.133,.063,.0043,gold,par)
 rectwire('Pinstripe',(0,0,.054),w-.158,h-.158,.052,.0016,pale,par)
 for f in [-1,1]:
  for j in [-1,1]:
   x=f*(w/2-.123);y=j*(h/2-.123)
   oval('Rivet',(x,y,.058),(.029,.029,.018),gold,par)
   tube('Wings',[(x,y-j*.16,.056),(x+f*.04,y-j*.11,.056),(x-f*.11,y+j*.04,.056),(x-f*.16,y,.056)],.004,gold,par)
def flourish(par,x,y,w=.36):
 for d in [-1,1]:
  tube('Flourish',[(x+d*.067,y,.059,.6),(x+d*w*.55,y,.059,1.),(x+d*w,y,.059,.07)],.008,pale,par)
  tube('Flourish',[(x+d*.09,y-.022,.059,.3),(x+d*w*.4,y-.022,.059,.4),(x+d*w*.75,y-.022,.059,0.)],.005,gold,par)
 diamond('Accent',(x,y,.058),.04,par)
def jewels_sign():
 stage_world(.16);curtains((0,1.86,-5.8),12,13,sherry,folds=30,d=.105)
 dark=velvet('Milled black velvet','020205','16121a')
 mount=empty('DRESS REGULATIONS',(0,0,2.06),rot=(pi/2,0,0))
 deco_tile('Door plaque',mount,2.25,1.62,dark)
 text3('DRESS CODE',(0,.226,.066),.28,pale,'cinzel',mount,(0,0,0),.009,.0028,1.18,width=1.70)
 text3('Black & Gold',(0,-.221,.069),.38,pale,'italic',mount,(0,0,0),.012,.002,1.005,width=1.78)
 flourish(mount,0,-.532,.44);flourish(mount,0,.01,.58)
 artfan((0,.414,.062),.233,mount,pale).rotation_euler=(-pi/2,0,0)
 for s in [-1,1]:
  for i in range(4):
   x=s*(1.25+i*.075);cyl('Pillar',(x,.01,2),.035,6,[bronze,gold,bronze,pale][i])
  for j in [-1,1]:
   x=s*.768
   ring('Suspension ring',(x,j*.818,0),.069,.017,pale,mount,(0,pi/2,0),40)
   for n in range(35):
    chain=ring('Suspension link',(x,j*(.947+n*.121),0),.047,.012,gold,mount,(0,pi*.5*(n%2)+.32,0),24)
    chain.scale=(.85,1.66,.85)
  lamp((s*1.52,.59,2.14),1.74)
  area('Scarlet curtain',(s*.73,.88,1.63),(s*1.1,1.76,2.04),32,'ff4e43',.38,1.89)
  area('Edge bounce',(s*2,-1.3,2.2),(0,0,2.15),48,'ffe0a1',.35,4)
 key=area('Glint',(-2,-3,3.1),(0,0,2),235,'fff2d4',.47,2.9)
 area('Brass bounce',(.13,-3.3,2.2),(0,0,2),76,'ffcf79',1.96,1.33)
 area('Kicker',(0,-.6,.16),(0,0,2.4),34,'ffe5ba',2.5,.47)
 def pose(t):
  u=sm(-.25,1.98,t);v=sm(1.51,1.92,t);w=1-(1-clamp(t/1.9))**3
  mount.rotation_euler.x=pi/2+.056*cos(t*6.2+.8)*exp(-.86*t)
  mount.rotation_euler.z=.087*math.sin(t*4.5-.6)
  k(mount,'rotation_euler')
  key.location.x=-3.+5.1*sm(-.35,1.84,t);k(key,'location')
  lens((mix(-1.14,.18,w),-5.24+.46*w+.36*v,2.53-.35*u-1.05*v),(0,0,2.01+.06*u-.95*v),38+2*w,.205,(0,-.075,2),roll=8*(1-w)-.7*w-7*v)
 animate(1.8,pose)
def jewels_red():
 gate();beauty_lights()
 m,sh=foil('Crimson foil')
 o=card('Classic',m)
 def pose(t):
  u=sm(-.05,.49,t);v=sm(.5,1.12,t);w=sm(1.05,1.49,t);f=sm(1.48,1.86,t)
  o.rotation_euler=(rad(79+10*u-12*v+23*w-58*f),rad(-13+20*u-14*v+10*w+26*f),rad(-60+45*u+41*v-34*w-32*f))
  o.location=(.024*cos(2*t),-.23*(1-u)+.02,1.49+.35*u+.073*sin(4*t)-.43*f);k(o,'rotation_euler','location')
  lens((.16*cos(2*t),-5.38+.37*t,1.82-.18*math.sin(t*3.3)+.2*f),(0,0,1.55+u*.23-.57*f),46-t*.36,.203,(0,0,o.location.z),roll=-5*(1-u)+f*13)
 animate(1.8,pose)
def envelope():
 parent=empty('Invitation',rot=(0,0,.06))
 paper=velvet('Seal red','5b0819','b3081a')
 cardpaper=velvet('Black cotton paper','070711','17141b')
 w=2.24;h=1.48
 rounded('Heavy paper',(0,0,.038),w,h,.029,.034,paper,.002,parent)
 rectwire('Lining',(0,0,.056),w-.048,h-.048,.02,.005,gold,parent)
 layer=empty('Letter',(0,0,.089),parent)
 rounded('Gilt edges',(0,0,0),w-.11,h-.14,.038,.021,pale,.004,layer)
 rounded('Invitation',(0,0,.01),w-.124,h-.154,.038,.012,cardpaper,.005,layer)
 rectwire('Pinstripe',(0,0,.018),w-.204,h-.234,.022,.004,pale,layer)
 rectwire('Pinstripe',(0,0,.018),w-.238,h-.268,.018,.002,pale,layer)
 artfan((0,.253,.02),.25,layer,pale).rotation_euler=(-pi/2,0,0)
 text3('REFERRAL',(0,.066,.022),.24,pale,'cinzel',layer,(0,0,0),.004,.0017,1.20,width=1.64)
 text3('CODE',(0,-.21,.022),.28,pale,'cinzel',layer,(0,0,0),.003,.0017,1.20,width=.84)
 for d in [-1,1]:tube('Flourish',[(d*.53,-.21,.018,.72),(d*.82,-.21,.018,.05)],.007,gold,layer)
 def triangle(name,pts,p):
  o=mesh(name,pts,[(0,1,2)],paper,parent=p)
  mo=o.modifiers.new('Folded stock','SOLIDIFY');mo.thickness=.009
  return o
 for s in [-1,1]:
  pt=[(s*1.12,.74,.132),(s*1.12,-.74,.135),(-s*.024,-.156,.13)]
  triangle('Flap',pt,parent)
  tube('Piping',[pt[0],pt[2]],.006,gold,parent)
 pt=[(-1.12,-.74,.147),(1.12,-.74,.147),(0,.02,.147)]
 triangle('Front',pt,parent);tube('Trim',[pt[1],pt[2],pt[0]],.005,gold,parent)
 pivot=empty('Lid hinge',(0,.74,.16),parent)
 pt=[(-1.12,0,0),(1.12,0,0),(0,-.994,.01)]
 triangle('Flap',pt,pivot);tube('Trim',[pt[1],pt[2],pt[0]],.006,gold,pivot)
 wax=surface('Vermilion wax','b01113',.22,.28,.22)
 cyl('Seal',(0,-.89,.033),.215,.061,wax,.016,par=pivot,res=92)
 ring('Stamp reverse',(0,-.89,-.003),.173,.01,gold,pivot)
 ring('Stamp',(0,-.89,.059),.178,.014,wax,pivot)
 ring('Stamp',(0,-.89,.061),.147,.005,gold,pivot)
 text3('K',(0,-.888,.071),.28,pale,'cinzel',pivot,(0,0,0),.007,.0014)
 return parent,pivot,layer
def jewels_invite():
 stage_world(.27)
 block('Green baize',(0,0,-.2),(14,14,.4),velvet('Moss','062420','1c4944'))
 for i,r in enumerate([1.95,2.03,2.19,2.24]):ring('Gold foil',(0,0,.0001),r,.005 if i!=2 else .015,gold)
 parent,pivot,layer=envelope()
 classic,_=foil('Royal red',raw=True)
 for f in [-1,1]:
  for i in range(4):
   c=card('Discarded card',classic,.85,th=.008)
   c.location=(f*(1.56+.115*i),(-1.73-.19*i)*f,.008+.013*i)
   c.rotation_euler.z=-.4+.145*i
 for z in [-1,1]:
  cyl('Lamp base',(-1.62*z,1.33*z,.049),.32,.096,bronze,.033)
  ring('Reflection',(-1.62*z,1.33*z,.099),.26,.019,pale)
  cyl('Lantern',(-1.62*z,1.33*z,.23),.19,.3,warm,.028)
  point('Lantern bounce',(-1.54*z,1.33*z,.41),21,'ffba52',.32)
 area('Soft key',(-1,-.88,3.8),(0,0,0),96,'ffe6bc',2.25,2.4)
 area('Silver rim',(2.1,.32,2.1),(0,0,.2),65,'d2eeff',.45,2.9)
 narrow=area('Gold rake',(.22,1.4,2.6),(0,0,.2),59,'ffdf9b',.66,2.2)
 def pose(t):
  u=sm(-.07,.47,t);op=smoother(.52,1.37,t);reveal=smoother(1.17,2.04,t);tail=sm(2.12,2.65,t)
  parent.location=(1.94*(1-u),-1.27*(1-u)-.46*reveal,.004+.3*(1-u));parent.rotation_euler.z=.15-.1*reveal-.66*(1-u)
  k(parent,'location','rotation_euler')
  pivot.rotation_euler.x=-rad(179.35*op);pivot.location.z=.16-.107*sm(.97,1.34,t);k(pivot,'rotation_euler','location')
  layer.location.y=1.18*reveal+.09*tail;layer.location.z=.089+.26*sm(1.765,2.18,t)+.068*tail;layer.rotation_euler=((.03*reveal+.045*tail),.13*tail,-.156*reveal);k(layer,'location','rotation_euler')
  narrow.location.x=-1.6+t*.92;k(narrow,'location')
  lens((-.6+.23*t,-2.3+.27*t,4.46+.47*reveal),(0,.04+.21*reveal+.09*tail,.1),36.7+.76*t+1.0*tail,.38,(0,.25*reveal,.107+.24*sm(1.765,2.18,t)),roll=7-3.55*t)
 animate(3.2,pose)

def twinkle(pos,root,mat):
 pt=[]
 for i in range(8):
  t=tau*i/8;r=(.07 if i%2 else 1)
  pt.append((cos(t)*r,sin(t)*r*.45,0))
 o=mesh('Star filter',pt,[tuple(range(8))],mat,pos,parent=root)
 return o
def dust(root,count,kind=0):
 rng=random.Random(58+kind);golden=emission('Gilding fragments','ffae38',5.9)
 sparkle=emission('Sparkle','fff6d7',19)
 objs=[]
 for i in range(count):
  x=rng.uniform(-.766,.766);y=rng.uniform(-1.08,1.08);z=rng.uniform(.026,.32)
  born=.38+(y/2.17+.5+.12*x)*1.77+rng.uniform(-.09,.09)
  if kind==1:born=rng.uniform(-.1,.46);x*=.64;y*=.5
  life=rng.uniform(.32,1.03)
  sz=rng.uniform(.0022,.009);vx=(rng.random()-.5)*.95;vy=rng.uniform(.21,.83);spin=rng.uniform(-8,8)
  if i%13==0:
   o=twinkle((x,y,z),root,sparkle);sz*=4.3
  else:
   m=rng.choice([pale,golden,sparkle,golden,gold])
   o=mesh('Foil fleck',[(-.9,0,0),(0,-1.21,0),(1,.21,0),(-.3,1.15,0),(0,0,.65)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],m,parent=root)
  o.visible_shadow=False;objs.append((o,x,y,z,sz,born,life,vx,vy,spin))
 def mover(t):
  for o,x,y,z,sz,born,life,vx,vy,spin in objs:
   u=clamp((t-born)/life)
   if u in (0.,1.) and (t-born<-.058 or t-born>life+.058) and t>0:continue
   o.scale=(max(1e-6,sz*sm(0,.12,u)*(1-sm(.29,1,u))*(.7+.3*sin(15*u+spin))),)*3
   o.location=(x+vx*u+.042*sin(spin*u),y+vy*u-u*u*.264,.023+z*u)
   o.rotation_euler=(u*spin*.59,u*spin*.23,u*spin);k(o,'location','scale','rotation_euler')
 return mover
def polish():
 key,edge=beauty_lights();key.data.energy=132
 strip=area('Travelling glint',(-2.2,-2.64,2.26),(0,0,1.89),56,'ffecd2',.16,2.55)
 return strip
def jewels_change():
 gate();strip=polish()
 m,sh=foil('Magic rising',magic=True);o=card('Invitation card',m)
 gem=diamond('Radiant cut',(0,0,.012),.113,o)
 shine=twinkle((.009,.093,.099),o,lightbulb)
 fly=dust(o,216);spark=point('Filament inlay',(0,0,.22),2.2,'ff750b',.39,o)
 def pose(t):
  u=sm(.04,.97,t);v=sm(.82,2.37,t);w=sm(2.18,3.18,t)
  o.location=(.019*sin(t*3),0,1.79+.071*sin(t*2))
  o.rotation_euler=(rad(82+7*u-8*v+7*w),rad(-12+18*u-11*v+8*w),rad(54-58*u+17*v-31*w));k(o,'rotation_euler','location')
  sh.default_value=mix(-.077,1.49,sm(.15,2.53,t));k(sh,'default_value')
  a=sm(1.18,1.45,t);b=sm(1.45,1.67,t)
  gem.scale=(.113*max(.00001,1.26*a-.26*b),)*3
  gem.location.z=.012+.126*(a-b);gem.rotation_euler.z=.5*(a-b);k(gem,'scale','location','rotation_euler')
  shine.scale=(max(.00001,.295*exp(-((t-1.58)/.104)**2)),)*3;shine.rotation_euler.z=3*t-.35;k(shine,'scale','rotation_euler')
  strip.location.x=-3.18+5.65*sm(.34,2.48,t);strip.rotation_euler=(Vector((0,0,1.8))-strip.location).to_track_quat('-Z','Y').to_euler();k(strip,'location','rotation_euler')
  spark.location.y=(sh.default_value-.71)*2.17;k(spark,'location')
  spark.data.energy=3.15*sm(.2,.54,t)*(1-sm(1.95,2.45,t));k(spark.data,'energy')
  fly(t)
  lens((-.68+.81*u+.17*v,-4.81+.36*v+.43*w,1.57+.18*u+.48*w),(0,0,o.location.z-.11+.13*v),45+3.2*v+7*w,.15,(0,-.022,o.location.z),roll=7-9*u+1.5*v+8*w)
 animate(2.9,pose)
def jewels_macro():
 gate();strip=polish()
 m,sh=foil('Midnight enamel','after-dark.png')
 o=card('Macro',m);gem=diamond('Heart of Midnight',(0,0,.013),.113,o)
 shine=twinkle((-.06,.055,.084),o,lightbulb)
 def pose(t):
  u=sm(-.44,2.16,t)
  o.location=(0.,.0,1.76);o.rotation_euler=(rad(93),0,rad(1.-5*u));k(o,'rotation_euler','location')
  shine.scale=(max(.00001,.15*exp(-((t-.84)/.11)**2)),)*3;shine.rotation_euler.z=1.4*t-.74;k(shine,'scale','rotation_euler')
  strip.location.x=-3.92+6.06*u;k(strip,'location')
  lens((-1.16+2.57*u,-2.25-.13*u,1.22+1.22*u),(-.08+.19*u,-.031,1.64+.27*u),81,.61,(0,-.061,1.76),roll=-28+41*u)
 animate(1.6,pose)
def jewels_fan():
 gate();strip=polish()
 m,_=foil('End sheet','after-dark.png')
 root=empty('Fan')
 stack=[]
 for i in range(-3,4):
  c=card('Flyout',m,par=root);stack.append((i,c))
  if not i:gem=diamond('Ruby',(0,0,.013),.113,c)
 shine=twinkle((.042,.06,.093),gem.parent,lightbulb)
 fly=dust(root,96,1)
 def pose(t):
  u=1-(1-clamp(t/1.18))**4;v=sm(-.59,4.26,t);tail=sm(3.81,4.47,t)
  root.location=(0,0,1.796+.102*u+.026*sin(2.48*t))
  root.rotation_euler=(rad(96-8*u+2*v),rad(-5+8*u-5*v),rad(-33+41*u-17*v));k(root,'location','rotation_euler')
  for i,c in stack:
   f=sm(.35+.056*abs(i),1.08+.067*abs(i),t)+.04*exp(-((t-1.19)/.11)**2)
   q=rad(8.45*i)*f
   c.rotation_euler.z=-q;c.location=(1.39*sin(q),1.49*(cos(q)-1)-.042*f*abs(i),-.036*abs(i))
   k(c,'rotation_euler','location')
  shine.scale=(max(.00001,.195*exp(-((t-2.17)/.135)**2)),)*3
  shine.rotation_euler.z=.9*t-1.6;k(shine,'scale','rotation_euler')
  strip.location.x=1.72-5.48*v;strip.data.energy=clamp(1-t*.44)*38+8;k(strip,'location');k(strip.data,'energy')
  fly(t)
  lens((.22+v*.19,-3.17-4.28*u+.16*v+.35*tail,1.87+.28*u-.11*v),(0,0,1.83-.26*u),53-13.1*u+.45*v,.23+.092*u,(0,-.009,root.location.z),roll=9*(1-u))
 animate(4.3,pose)

def jewels_pair():
 # Beauty insert. A physical sliding jewel box under two different cuts of the foil.
 stage_world(.184)
 tray=empty('Collection drawer')
 cover=velvet('Garnet tray','230308','660318')
 satin=velvet('Inset velvet','01020b','0e1520')
 rounded('Case',(0,0,-.21),3.69,3.49,.131,.381,mahog,.042,tray)
 rounded('Silk',(0,0,-.049),3.591,3.421,.101,.079,cover,.018,tray)
 for q,b,m in [(.134,.021,pale),(.232,.011,gold),(.271,.003,pale)]:
  rectwire('Braid',(0,0,.0),3.69-q,3.49-q,.092,b,m,tray)
 ink=surface('Label foil','ffdb85',.617,.316,.11,'ffb544',.548)
 arts=[]
 for s in [-1,1]:
  anchor=empty('Recess',(.803*s,-.071,0),tray)
  rounded('Recess',(0,0,.011),1.493,2.566,.133,.046,bronze,.007,anchor)
  rounded('Suede',(0,0,.032),1.438,2.503,.104,.029,satin,.008,anchor)
  rectwire('Inlaid brass',(0,0,.052),1.373,2.433,.083,.0046,gold,anchor)
  text3('CLASSIC' if s<0 else 'MIDNIGHT',(0,-1.01,.056),.132,ink,'cinzel',anchor,(0,0,0),.0022,.00087,1.102,width=.812 if s<0 else 1.008)
  art,_=foil('Gold ink','classic.png' if s<0 else 'after-dark.png')
  stack=empty('Display',(.0,.144,.136),anchor)
  for i in range(4):
   show=card('Display deck',art,1.19,stack,th=.012,side=pale)
   show.location=(.0032*sin(4*i),0,.015*i)
   show.rotation_euler.z=.003*cos(i)
  if s==1:
   jewel=diamond('Garnet',(0,0,.009),.0897,show)
   shine=twinkle((.048,.065,.044),show,lightbulb)
  arts.append((stack,s))
 artfan((0,1.274,.019),.243,tray,gold,pale,steps=9).rotation_euler.x=-pi/2
 flourish(tray,0,-1.466,.76)
 # Damask under the tray
 block('Plush',(0,0,-.527),(11,14,.251),deep,.075)
 for s in [-1,1]:
  for j in range(7):
   y=(2.182+.086*j)*s
   tube('Silk piping',[(-4,y,-.385),(4,y,-.385)],.011,bronze if j%2 else gold)
  f=artfan((0,2.95*s,-.411),.785,None,gold,bronze,steps=16,ang=pi*1.021)
  f.rotation_euler=(-pi*.5,0,pi*.5*(s-1))
 area('Book light',(2.277,-.742,3.138),(.551,.011,.115),119,'ffdeab',1.27,2.186)
 area('Softbox',(-1.93,-2.74,3.58),(0,0,0),198,'ffce8c',1.58,2.004)
 area('Two glass panels',(3.74,1.329,2.117),(0,0,0),99,'83d2ff',.387,3.213)
 strip=area('Sweep',(2.631,1.531,3.482),(0,0,.1),79,'fff1d6',.321,2.692)
 def move(t):
  u=sm(-.156,.532,t);v=sm(.729,2.131,t)
  for o,s in arts:
   p=sm(-.073+.074*s,.516+.067*s,t);q=sm(1.333+.131*s,2.02,t)
   o.location.z=.065+.563*(1.-p)+(.74*q if s>0 else .036*q)
   o.location.x=((1-p)*.236-.031*t)*s if s<0 else .154*(1-p)-.357*q
   o.rotation_euler.z=s*(.226*(1-p)+.11*q)
   o.rotation_euler.y=s*(-.94*(1.-p)+.257*q)
   k(o,'location','rotation_euler')
  shine.scale=(max(.00001,.151*exp(-((t-1.127)/.138)**2)),)*3;shine.rotation_euler.z=1.334*t+.35;k(shine,'scale','rotation_euler')
  strip.location.x=3.146-5.247*sm(.186,1.876,t);k(strip,'location')
  lens((.072+.015*v,-1.968+1.34*u-.071*v,5.583+1.684*u-.922*v),(.46*(1-u)+.138*v,.044,.05),37.918+.71*u,.48,(.281,.012,.14),roll=-11.388+6.368*u+4.291*v)
 animate(1.8,move)
