"""The Grand Cygne • exterior and interior architecture.
The doorway follows the local game's chapter-one art. Real and mirror doors are independently rigged.
"""
from atelier import *
from club import drinkshelf, table, felt
import belle
from belle import palatial as chandelier
def goldstrip(name,x,y,z,w,h,m=0,par=None):
 return block(name,(x,y,z),(w,.013,h),m or gold,min(.004,w*.35,h*.35),par=par,segments=2)
def upright(name,x,y,z,w,h,b,m,r=.009,par=None):
 return rectwire(name,(x,y,z),w,h,r,b,m,par,rot=(pi/2,0,0))
def mosaic(name='Rainy Bath stone',a='221921',b='735649',rough=.47):
 g=Shader(name,a,.085,rough,.06)
 v=g.coord()
 n=g.noise(v,3.7,6,.18);n2=g.noise(v,67.,2)
 g.p('Base Color',g.mix(g.add(g.mul(n,.73),g.mul(n2,.27)),a,b))
 g.bump(g.add(g.mul(n,.36),g.mul(n2,.64)),.39,.0024)
 g.p('Roughness',g.remap(n,.23,.82,rough-.108,rough+.14))
 return g.m
def stained():
 g=Shader('Frosted amber','f08119',.12,.388,.12)
 v=g.coord()
 n=g.noise(v,73,3)
 g.p('Emission Color',g.mix(n,'ff621d','fff0aa'));g.p('Emission Strength',g.remap(n,.16,.87,.347,1.34))
 g.bump(n,.23,.018);g.m.cycles.emission_sampling='NONE'
 return g.m
def init_pal():
 global cream,deco,basalt,bois,cherry,jasper,greenstone,stain,lincoln,sun,halo,sable,patina,wrt,haze,linen
 cream=mosaic('Bath limestone','452f2d','b7896d',.42)
 deco=mosaic('Portland stone','110910','604036',.51)
 basalt=mosaic('Basalt','07090f','2e2b33',.28)
 bois=lacquer('Rosewood door','1c0807','752b10',(6.1,3.22,.597),.312)
 cherry=lacquer('Cherry inlay','150306','51250e',(7.14,4.661,.61),.24)
 jasper=marble('Noir Saint Laurent','070a13','723621')
 greenstone=belle.terrazzo('Verde Alpi','05100f','182219','957e63',.192)
 stain=belle.weathered_glass()
 lincoln=surface('Bottle green leather','063025',.023,.40,.072)
 sun=emission('Sunset in gold','ffb43f',2.26)
 halo=emission('Pale neon','ffda81',6.16)
 sable=surface('Lacquered enamel','0f0b15',.22,.231,.46)
 patina=alloy('Aged brass','c67635',.34,.82)
 wrt=surface('Under the lamp','ffdf94',.82,.244,.11,'ff9c44',.48)
 haze=emission('Window glow','ef8e4c',.58)
 linen=surface('Parchment','eeac62',0,.56,.025,'ff994d',1.45)
def threshold(mode='split'):
 # A glossy ray hitting the water sees the hidden 'other' door.
 # The stationary pair casts no shadow. Moving leaves at the mirrors control the light leak.
 hinge=[]
 if mode=='split': pairs=['solid','phantom']
 else:pairs=['tangible']
 for kind in pairs:
  for s in [-1,1]:
   w=1.362
   root=empty(kind.capitalize()+' • pivot',(s*1.362,.01,.031))
   inside=empty('Door leaf',(-s*w/2,0,0),root)
   block('Joinery',(0,.027,1.793),(w-.006,.144,3.582),bois,.012,par=inside)
   for f in [-1,1]:
    block('Door stile',(f*.599,-.057,1.802),(.123,.076,3.55),cherry,.014,par=inside)
    goldstrip('Door stile',f*.542,-.102,1.799,.008,3.551,bronze,inside)
   for z in [.38,1.205,3.487]:
    block('Rail',(0,-.066,z),(1.087,.052,.131),bois,.018,par=inside)
   for z,h in [(.79,.714),(2.321,2.141)]:
    block('Recessed panel',(0,-.058,z),(1.044,.053,h),bois,.028,par=inside)
    for i,(r,b,m) in enumerate([(.006,.021,cherry),(.047,.0115,gold),(.066,.003,pale),(.103,.0125,patina),(.148,.009,cherry)]):
     upright('Inlay',0,-.092,z,1.072-r,h-r,b,m,.018,inside)
   # Four raked sunrise motifs threaded through stepped brass bands.
   for i,(x,z) in enumerate([(.462,2.719),(.459,3.062),(.319,3.173),(.223,3.314)]):
    a=.362-i*.073
    pts=[(-s*a,-.094,1.334),(-s*(a-.055),-.094,1.52),(s*x,-.094,z)]
    if i==0:pts.insert(2,(s*.212,-.094,1.82));pts[-1]=(s*x,-.094,2.037)
    if i==1:pts.insert(2,(s*.45,-.094,2.647))
    if i>=1:
     endpoint=[0.,.361,.297,.221][i]
     pts+=[(-s*endpoint,-.094,z),(-s*endpoint,-.094,1.332)]
    tube('Sunrise chevrons',pts,.0087,wrt,inside,res=2)
   for f in (-1,1):
    for h in [.545,1.014]:
     belle.rosette(f*.429,-.094,h,.027,inside)
   block('Kickplate',(0,-.079,.182),(1.344,.052,.294),patina,.019,par=inside)
   for x in [-.592,.592]:
    for z in [.086,.256]:cyl('Rivet',(x,-.116,z),.011,.012,pale,.001,(pi/2,0,0),inside,res=10)
   for z in [.412,1.99,3.278]:
    cyl('Hinge',(s*.659,-.087,z),.025,.219,bronze,.004,par=inside,res=14)
   x=-s*.554
   for z in [1.162,1.881]:
    cyl('Rose',(x,-.133,z),.074,.114,bronze,.012,(pi/2,0,0),inside,res=24)
    cyl('Return',(x,-.21,z),.042,.17,gold,.01,(pi/2,0,0),inside,res=18)
   lathe('Long pull',(x,-.285,1.083),[(.034,0),(.061,.021),(.062,.122),(.047,.138),(.047,.74),(.062,.764),(.061,.858),(.034,.881)],pale,28,par=inside)
   for z in [1.211,1.851]:
    ring('Rib',(x,-.285,z),.052,.009,bronze,inside,res=24)
   if kind=='phantom':
    for o in inside.children_recursive:o.visible_camera=False;o.visible_diffuse=False
   if kind=='solid':
    for o in inside.children_recursive:o.visible_glossy=False;o.visible_shadow=False;o.visible_diffuse=False
   if kind!='solid':hinge.append((s,root))
 return hinge
def swing(hinges,t):
 for s,o in hinges:
  a=sm(.72,2.81,t) if s==1 else sm(.834,2.67,t)
  u=max(0,t-2.43)
  o.rotation_euler.z=-s*(1.367*a+.076*sin(5.51*u)*exp(-2.56*u))
  k(o,'rotation_euler')
def canopy():
 # Burgundy sail with gold piping and a wave-scalloped valance.
 root=empty('Awning',(0,0,4.41))
 w=2.961
 silk2=velvet('Burgundy canvas','480615','bb0830')
 N=114
 def lip(x):
  return .048*cos(3*pi*x/w)+.036*cos(5*pi*x/w)+.119*cos(pi*x/w*.65)
 def xyz(x,j):
  v=[(-.115,1.032),(-1.71,.33),(-1.748,.306),(-1.766,.258),(-1.803,lip(x))]
  y,z=v[j]
  return (x,y+.005*cos(36*x),z+.008*cos(x*11))
 xs=[w*(2*i/N-1) for i in range(N+1)]
 v=[xyz(x,j) for x in xs for j in range(5)]
 f=[(i*5+j,i*5+j+1,i*5+j+6,i*5+j+5) for i in range(N) for j in range(4)]
 o=mesh('Cloth canopy',v,f,silk2,parent=root,smooth=True)
 mod=o.modifiers.new('Seam','SOLIDIFY');mod.thickness=.022
 for j,b,m in [(1,.018,sherry),(3,.009,pale),(4,.022,gold)]:
  tube('Braid',[xyz(x,j) for x in xs],b,m,root)
 for f in [-1,1]:
  x=w*f
  mesh('End panel',[xyz(x,j) for j in range(5)]+[(x,-.16,-.04)],[(0,1,2,3,4,5)],deep,parent=root)
  tube('Edge piping',[xyz(x,j) for j in range(5)]+[(x,-.157,-.04)],.023,gold,root)
  tube('Stay',[(x*.951,-.12,-.566),(x*.951,-1.714,.14)],.035,gold,root)
  cyl('Rose',(x*.951,-.14,-.566),.091,.135,gold,.01,(pi/2,0,0),root)
  for i in range(4):
   x1=f*(.359+.72*i)
   cyl('Downlight',(x1,-1.449,.145),.065,.048,halo,par=root,res=18)
 return root
def main_wall(far=True):
 # Above the centre line the opening stays clear. Side windows look into the real room.
 block('Header',(0,.198,4.742),(7.62,.35,2.115),deco,.011)
 block('Transom',(0,-.033,4.139),(5.16,.243,.926),greenstone,.022)
 for f in [-1,1]:
  x=1.819*f
  block('Entrance pilaster',(f*2.587,.135,2.539),(2.412,.54,5.158),greenstone,.018)
  for i in range(5):
   block('Stone course',(3.179*f,-.149,(i+.5)*1.076),(.986,.263,1.072),cream,.009,segments=2)
  block('Socle',(f*3.179,-.203,.424),(1.069,.365,.848),deco,.012)
  for z in [.05,.831,.9,3.75,3.823]:
   block('Stepped frieze',(3.179*f,-.193,z),(1.143,.375,.061),deco,.009)
  for u in [1.398,2.208,2.344,2.582,3.696]:
   block('Buttress',(u*f,-.086,2.319),(.092,.227,4.633),jasper,.013)
   goldstrip('Fluting',u*f,-.204,2.319,.018,4.633,patina)
  block('Side light',(x,-.162,2.387),(.687,.062,2.501),stain,.012)
  for z,h in [(2.387,2.568),(.596,.957)]:
   upright('Transom frame',x,-.205,z,.711,h,.045,sable)
   upright('Transom trim',x,-.236,z,.721,h,.014,gold)
  for s in [-1,1]:
   u=x+s*.254
   goldstrip('Glazing bar',u,-.213,2.38,.031,1.974,sable)
  for u in [-1,0,1]:
   pts=[(x+dx*.252,-.211,2.393+u*.97+z) for dx,z in [(-1.35,0),(-.57,0),(-.57,.086),(.57,.086),(.57,0),(1.35,0)]]
   tube('Grille',pts,.017,jet)
  lamp((f*3.168,-.464,3.109),1.242)
  point('Lamplight',(3.163*f,-.611,3.11),31,'ffad52',.267)
  point('Glazing',(f*1.782,-.391,2.40),9,'ff9234',.29)
  block('Window apron',(5.564*f,.033,.425),(3.77,.372,.857),greenstone,.019)
  upright('Brass frame',5.56*f,-.174,.446,3.519,.59,.013,patina,.045)
  for z in [.069,.833,.895,4.47,4.782,5.1,5.326]:
   block('Window rail',(5.577*f,-.107,z),(3.792,.221,.081),patina if z in [.895,4.47] else cherry,.009)
  for k0 in range(6):
   x0=f*(3.743+.732*k0)
   goldstrip('Transom glazing',x0,-.11,4.922,.043,.841,patina)
   if not k0%5==0 and k0!=2:continue
   block('Mullion',(x0,-.038,2.669),(.113,.17,3.621),bois,.012)
   goldstrip('Glaze',x0,-.139,2.642,.023,3.596,gold)
  for x0 in (4.143,7.128):
   curtains((x0*f,.26,.73),1.014,4.621,deep,folds=8,d=.109,bulge=.143)
  block('Wall pier',(f*7.83,.139,2.639),(.898,.603,5.316),cream,.014)
  lamp((f*7.78,-.45,3.11),1.16)
  point('Wall pool',(f*7.78,-.674,3.084),26,'ffb660',.31)
  if far:
   for j in range(3):
    x0=f*(10.139+4.116*j)
    block('Flank',(x0,.209,2.817),(4.11,.678,5.732),deco,.012)
    block('Display window',(x0,-.163,2.713),(3.42,.061,3.717),haze,.015)
    for h in [.886,3.61,4.556]:goldstrip('Window rail',x0,-.244,h,3.56,.096,bronze)
    for u in [-1,0,1]:goldstrip('Window bar',x0+u*1.64,-.235,2.744,.077,3.782,bois)
    lamp((x0-2.01*f,-.379,3.269),1.118)
 for j,(z,w,h,m) in enumerate([(3.667,4.632,.145,cherry),(3.748,3.412,.118,gold),(3.854,3.216,.08,patina),(3.942,2.982,.073,gold)]):
  block('Transom rail',(0,-.158,z),(w,.177,h),m,.016)
 art=artfan((0,-.271,3.763),.866,mat=pale,glow=patina,ang=pi*.915,steps=12,inner=.154)
 art.scale.x=1.56
 point('Crown glow',(0,-.611,3.84),13,'ffc669',.241)
 belle.corbels();canopy()
 # Shopfront carpet. Crisp border and worn brass inlay.
 rounded('Doormat',(0,-.777,.016),4.163,1.463,.033,.026,sherry,.005)
 for a,b in [(.132,.015),(.215,.006),(.247,.004)]:
  rectwire('Braid',(0,-.777,.031),4.16-a,1.463-a,.018,b,patina)
 if far:
  block('Second floor',(0,.317,10.6),(39.4,.854,10.591),deco,.027)
  for z,w,h,m in [(5.3,.64,.223,jasper),(5.47,.822,.121,patina),(5.736,.531,.421,basalt),(6.047,.821,.164,deco),(6.236,.652,.122,patina),(9.97,.774,.163,basalt),(10.233,.623,.118,gold)]:
   block('Entablature',(0,-.045,z),(39.1,w,h),m,.014)
  for j in range(-8,9):
   x=j*2.318
   for z in [8.128,12.135]:
    block('Upper windows',(x,-.146,z),(1.668,.151,2.84),[haze,sable,sable,haze,linen][(j+int(z))%5],.012)
    upright('Surround',x,-.219,z,1.81,2.986,.079,basalt,.076)
    goldstrip('Vertical',x,-.226,z,.089,2.941,bois)
    for jj in [-1,0,1]:goldstrip('Horizontal',x,-.236,z+.663*jj,1.719,.07,bois)
   point('Grazing light',(x+.98,-.62,6.368),16,'ffb457',.312)

def palm(loc,scale=1,seed=23):
 rng=random.Random(seed)
 hold=empty('Entrance palm',loc);hold.scale=(scale,)*3
 lathe('Malachite planter',(0,0,0),[(.29,0),(.303,.037),(.283,.196),(.317,.61),(.383,.862),(.424,.951),(.422,1.061),(.374,1.065),(.346,.961)],greenstone,48,par=hold)
 for r,z in [(.303,.047),(.286,.148),(.299,.423),(.423,1.028)]:
  ring('Planter band',(0,0,z),r,.017,gold,hold)
 for j in range(12):
  a=j*pi/6
  tube('Planter rib',[(r*cos(a),r*sin(a),z) for r,z in [(.29,.042),(.302,.471),(.364,.814),(.425,1.024)]],.014,gold,hold,bez=True)
 fronds=[surface('Emerald leaf',c,.127,.39,.036) for c in ['194626','284213','47611a','102719']]
 # Feather blades fan out from a stem. Each half blade is a separate curved ribbon.
 for j in range(18):
  a=j*2.4+rng.uniform(-.21,.21);y=Vector((cos(a),sin(a),0));x=Z.cross(y)
  reach=rng.uniform(.716,1.146) if j<13 else rng.uniform(.43,.784)
  h=rng.uniform(.656,1.13) if j<13 else rng.uniform(1.11,1.61)
  drop=rng.uniform(.187,.561)
  def branch(q):
   return Vector((0,0,.973))+y*(reach*(.083+.886*q**1.35))+Z*(h*(1.-(1.-q)**2.14)-drop*q*q)
  tube('Central vein',[(*branch(i/12),max(.056,1-i/12)) for i in range(13)],.014,fronds[1],hold,res=1)
  v=[];faces=[]
  for i in range(14):
   for s in [-1,1]:
    u=.18+.059*i;w=.196*(sin(u*pi)**.75)
    a0=branch(u);end=branch(min(1.,u+.166))+x*(s*w)-Z*(.145+.058*cos(i*.6))
    N=len(v)
    for m in range(5):
     q=m*.25
     c=a0.lerp(end,q)+Z*(.127*sin(q*pi))
     d=(y*.031+Z*.017)*sin(.2+q*2.907)
     v.extend([c-d,c+Z*.011,c+d])
     if m:
      r1=N+3*m
      faces.extend([(r1-3,r1-2,r1+1,r1),(r1-2,r1-1,r1+2,r1+1)])
  mesh('Kentia frond',v,faces,rng.choice(fronds),parent=hold,smooth=True)
 return hold
def shade(loc,scale=1,par=None):
 x=empty('Brass reading lamp',loc,par);x.scale=(scale,)*3
 lathe('Foot',(0,0,0),[(.134,0),(.141,.021),(.137,.044),(.095,.047),(.044,.09),(.027,.157),(.022,.373),(.06,.419),(.057,.531)],gold,32,par=x)
 lathe('Pleated silk',(0,0,.375),[(.251,0),(.244,.038),(.146,.313),(.137,.328)],linen,64,par=x,cap=False,flutes=22,depth=.046)
 for z,r in [(.392,.249),(.693,.137)]:ring('Lamp trim',(0,0,z),r,.007,pale,x,res=32)
 oval('Finial',(0,0,.722),.03,gold,x,res=12)
 point('Lamp pool',(0,0,.391),7.2,'ffbc63',.129,x)
def chair(loc,angle=0,scale=1,colour=None,par=None):
 root=empty('Club chair',loc,par,rot=(0,0,angle));root.scale=(scale,)*3
 colour=colour or lincoln
 def bend(t):return (.548*sin(t),.51*cos(t))
 for r,h,z,m in [(.497,.296,.26,cherry),(.563,.079,.392,bronze),(.59,.213,.511,colour),(.573,.196,.648,colour)]:
  cyl('Seat',(0,0,z),r,h,m,.062,par=root,res=44)
 for h,r in [(.173,.502),(.469,.589),(.674,.569)]:ring('Binding',(0,0,h),r,.012,patina,root,res=62)
 n=14
 for j in range(n+1):
  t=(j/n-.5)*3.57
  x,y=bend(t);h=1.139+.363*cos(t)
  b=block('Channel upholstery',(x,y,(.49+h)*.5),(.152,.229,h-.49),colour,.071,(0,0,-t),root,segments=4)
  if j%2==0:oval('Brass tack',(x*.786,y*.786,h-.081),.014,patina,root,res=10)
 for dz,r,m in [(-.018,.089,colour),(.034,.013,bronze)]:
  tube('Chair crest',[(*bend(t),1.139+.363*cos(t)+dz) for t in [(j/32-.5)*3.653 for j in range(33)]],r,m,root,res=2)
 return root
def stool(loc):
 r=empty('Bar seat',loc)
 lathe('Stand',(0,0,0),[(.32,.017),(.323,.046),(.185,.094),(.056,.158),(.041,.914),(.19,.97),(.276,.995)],gold,20,par=r)
 ring('Foot rest',(0,0,.41),.268,.028,gold,r,res=26)
 for j in range(3):
  a=j*2.094
  tube('Spoke',[(0,0,.43),(.268*cos(a),.268*sin(a),.41)],.023,gold,r,res=1)
 cyl('Seat',(0,0,1.059),.35,.18,sherry,.065,par=r,res=36)
 ring('Pipe',(0,0,1.066),.35,.01,patina,r,res=36)
def cabinet_bar(far=True):
 drinkshelf(y=11.896,origin=1.412,span=11.31,rows=3,seed=8,sign=True)
 for x in [-3.44,0.,3.44]:
  area('Backbar down',(x,10.75,5.081),(x,11.86,2.15),143,'ffc066',3.392,.279)
  area('Footlight',(x,11.648,1.634),(x,9.,3.63),35,'ff9526',2.91,.344)
 area('Backlit sign',(0,10.89,3.912),(0,11.74,3.42),37,'ffdd92',2.26,.26)
 rounded('Long marble bar',(0,9.627,1.487),10.736,1.062,.19,.138,jasper,.023)
 rounded('Bar front',(0,9.648,.709),10.404,.876,.131,1.423,bois,.022)
 for h,b,m in [(1.46,.028,gold),(1.322,.017,halo),(.163,.051,patina),(.114,.013,gold)]:
  rectwire('Bumper',(0,9.614,h),10.61,1.052,.174,b,m)
 for x in range(-4,5):
  upright('Panel',x*1.111,9.193,.773,1.08,1.033,.035,greenstone,.046)
  upright('Fillet',x*1.111,9.137,.773,.912,.862,.011,gold,.024)
  if x==0 or abs(x)==4:artfan((x*1.11,9.126,.395),.511,mat=gold,glow=bronze,ang=pi*.66,steps=8)
 tube('Rail',[(-5.02,8.794,.334),(5.02,8.794,.334)],.041,pale)
 for x in [-4.56,-3.19,-2.02,2.02,3.19,4.56]:
  stool((x,8.373,.013))
  if abs(x)>4.5:shade((x,9.55,1.558),1.24)
 for x in [-4.,-1.71,1.71,4.]:
  area('Pool on the bar',(x,8.873,4.967),(x,9.581,1.),71,'ffa749',1.457,.54)
 # Glints come from the bar lights.
def room(detailed=0,hero=False):
 belle.floor();belle.ceiling()
 for x in [-3.02,-2.93,-1.369,-1.316,1.316,1.369,2.93,3.02]:
  tube('Inlay',[(x,.064,.001),(x,9.593,.001)],.007,patina,res=1)
 block('Ceiling',(0,6.29,5.431),(16.8,14.43,.358),mahog)
 for k1 in range(5):
  y=1.19+2.35*k1
  for x in [-4.73,0.,4.73]:
   rectwire('Ceiling inlay',(x,y,5.228),4.615,2.248,.398,.056,patina)
   rectwire('Gold inlay',(x,y,5.231),4.463,2.106,.334,.016,gold)
 chandelier((0,3.47,4.327),1.0)
 point('Grand lustre',(0,3.46,3.839),101,'ffb359',.473)
 for x in [-5.73,5.73]:
  s=1 if x>0 else -1
  block('Side wall',(7.891*s,6.397,2.5),(.23,13.09,6.6),bois)
  curtains((x,12.059,-.018),5.249,5.533,deep,folds=13)
  for y in [1.846,5.117,8.381]:
   if y>4 and not detailed:continue
   chandelier((x,y,4.041),.775)
   point('Side light',(x,y,3.566),56,'ffb96c',.49)
   root=empty('Window table',(x,y,.0))
   lathe('Pedestal',(0,0,0),[(.398,0),(.401,.06),(.207,.113),(.132,.213),(.083,.387),(.076,.82),(.198,.981)],gold,24,par=root)
   cyl('Tabletop',(0,0,1.048),.729,.159,mahog,.041,par=root,res=52)
   ring('Brass trim',(0,0,1.089),.726,.016,gold,root,res=54)
   shade((0,0,1.128),1.207,root)
   for p in [-1,1]:chair((p*1.277,.15,0),p*1.406,.977,par=root)
   if detailed:
    lamp((7.312*s,y+.624,2.683),1.41)
    for q in [-1,1]:
     block('Pier',(7.61*s,y+.624+q*.286,2.614),(.427,.23,5.31),jasper,.041)
    point('Pool',(7.137*s,y+.582,2.79),43,'ffa949',.406)
   area('Spill onto seats',(x,3.87,2.02),(x,1.821,1.031),27,'ffa445',1.614,1.259)
  for y in [3.98,7.49]:
   if y>5.2 and not detailed:continue
   lamp((s*3.609,y,2.89),1.702)
   block('Rosewood pier',(s*3.83,y+.207,2.643),(.41,.402,5.22),jasper,.012)
   for a in [-1,1]:
    block('Inlay',(s*3.83+.188*a,y-.016,2.608),(.051,.034,5.191),gold,.011)
   point('Pillar light',(s*3.387,y-.11,2.845),36,'ff8e41',.291)
  area('Warmth from within',(s*2.944,2.967,2.36),(s*.82,.006,1.53),117,'ff8c42',2.294,3.747)
  chandelier((s*2.287,7.316,4.086),.721)
 cabinet_bar()
 for s in [-1,1]:
  area('Moonlit pillar',(s*4.422,3.194,3.76),(s*1.407,6.461,.872),135,'49c2e4',.528,3.863)
  area('Reflected accent',(s*2.041,2.967,.841),(.413*s,5.867,.317),46,'67cddd',.674,.267)
  area('Warm edge',(s*2.081,7.676,1.133),(s*.492,5.291,1.962),36,'ff9845',.346,2.297)
 if hero:
  tab=table((0,5.928,1.139),2.39);tab.scale=(.555,.555,.923)
  lathe('Table leg',(0,5.928,0),[(.67,.023),(.624,.094),(.429,.151),(.187,.381),(.141,.773),(.547,.796)],mahog)
  for s in [-1,1]:chair((s*1.95,6.041,0),s*1.41,1.06)
  chair((0,7.772,0),0,1.011)
  area('Game light',(-.333,5.841,4.176),(0,5.928,1.02),49,'ffc88d',1.836,1.415)
  area('Card back strip',(2.034,5.22,2.343),(.077,5.929,1.101),17,'9be3ff',.316,2.187)
  area('Card front strip',(-1.973,4.087,2.63),(-.165,6.096,1.121),18,'ffca85',.339,1.53)
 area('Bar spill',(0,7.775,2.821),(0,3.1,.11),133,'ffa645',3.972,2.146)
 area('Lustre pool',(0,3.57,3.762),(0,2.678,0.),94,'ffae69',1.481,1.651)
def facade(far=False,mirror=False,rich=False):
 init_pal()
 world('0a1f3e',.421)
 main_wall(far)
 gates=threshold('split' if mirror else 'single')
 for s in [-1,1]:
  palm((s*3.012,-.891,0),1.008,24+s)
 room(rich,True)
 # Night exterior. Wet amber practicals, cobalt overhead and reflected pink signage.
 area('Sodium',(-2.541,-3.036,3.507),(.084,.0,1.083),126,'ff9b45',1.33,3.917)
 area('Taxi rim',(3.133,-3.896,2.667),(.338,0.,1.981),88,'ffcf82',1.073,3.629)
 area('Door halo',(0,-1.464,4.537),(0,-.177,1.772),73,'ffb365',3.922,.572)
 area('Sky',(0,-4.371,9.127),(0,-2.275,0),631,'477cff',7.234,6.19)
 area('Neon spill',(-7.719,-2.193,3.867),(-.728,-4.217,.123),562,'e40e71',1.263,4.173)
 area('Blue hour',(7.719,-2.193,3.867),(.971,-4.217,.123),673,'056aff',1.863,4.973)
 area('Reflected shop window',(0,-9.689,2.611),(0,0.,1.127),146,'8295eb',4.369,3.013)
 for o in scene.objects:
  if o.type=='LIGHT':o.visible_glossy=False
 area('Brass catch',(-2.822,-2.026,3.352),(.071,0.,2.33),59,'ffaf5b',.267,2.458)
 area('Faint line',(3.436,-3.189,3.531),(0.,0.,1.416),96,'ffcc83',.413,2.918)
 return gates
