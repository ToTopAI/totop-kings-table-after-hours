"""The Last Turn • lamps, grates, rain gardens and London planes in late October."""
from atelier import *
import numpy as np
import walk as W,district as D,grand as G,transfer as E
H=W.H
LAMPS=[-43.61,-32.72,-21.11,-9.047,2.97,14.987,27.18,39.624,51.31,63.37,75.718,88.137,100.501,112.93,125.019]
TREES=[-40.33,-28.731,-17.173,-5.48,6.473,18.433,30.91,43.61,55.31,70.23,85.397,99.418,112.13]
def stock():
 global iron,burnished,edge,flame,stem,leaves,bark,soil,stain,petals,ink,wet,red,cream,kissed,receipt,leafwarm,coin
 iron=surface('Blued iron','132131',.719,.279,.321)
 burnished=alloy('Copper weathering','bc8149',.332,.813)
 edge=surface('Copper gleam','d5985d',.811,.277,.341,'ff9d3c',.121)
 stem=surface('Botanical green','113914',.123,.421,.073)
 flame=E.element(surface('Flecked opal','faae37',.126,.243,.249,'ffb657',3.613),group=7,power=5.413)
 leaves=[]
 for col in ['394721','193417','967222','63380b','542b0e','8d6a2b','0f2e1c','0e2818','30421d','7b461e','122b18','081912','70541e']:
  leaves.append(E.element(surface('Autumn leaf',col,.043,.493,.037,col,.021),group=21))
 bark=E.element(surface('Furrowed trunk','804538',.17,.549,.184),group=20)
 soil=surface('Soil','121110',.227,.711,.033)
 stain=E.element(surface('Waterlogged leaves','733004',.16,.319,.476),group=4)
 red=surface('Signal red','68110d',.204,.351,.216,'ff3711',.778)
 ink=surface('Storm drain','0f0f19',.668,.329,.616)
 wet=E.element(G.mosaic('Wet concrete','383e42','696665',.317),group=2,rgb='636266',metal=.381)
 petals=[E.element(surface('Wild roses',c,.16,.32,.198,c,.373),group=10) for c in ['ad0023','ff2741','e25056','c88720','cf153d','f3d78d','d40511','e8695e','cf0222']]
 cream=E.element(surface('Floral gilt','ffda71',.378,.327,.139,'ffda70',.164),group=10)
 kissed=surface('Frayed gold leaf','b37534',.287,.327,.131,'ff9725',.157)
 receipt=surface('A silver receipt','afa19b',.121,.439,.116)
 leafwarm=surface('Wet gold','bc7110',.176,.341,.416,'ff981f',.048)
 coin=surface('Paving gold','a16a35',.611,.213,.291,'ffae46',.127)
def branch(q,p,w,m,n=8,twist=.14):
 # Parallel transport keeps the narrow trunk sections smooth where the limb bends.
 tang=(p[1]-p[0]).normalized();ref=Vector((.91,.224,.247))
 b=tang.cross(ref).normalized()
 start=len(q.v);idx=q.paint(m)
 for j,pt in enumerate(p):
  tangent=(p[min(j+1,len(p)-1)]-p[max(j-1,0)]).normalized()
  u=b.cross(tangent).normalized();b=tangent.cross(u).normalized()
  for i in range(n):
   a=tau*i/n+twist*j
   rad=w[j]*(1.+.071*sin(i*17.33+1.317*j)+.062*cos(i*14.713+.617*j))
   q.v.append(tuple(pt+u*(rad*cos(a))+b*(rad*sin(a))))
   if j>0:
    v=start+(j-1)*n;t=(i+1)%n
    q.f.append((v+i,v+t,v+t+n,v+n+i));q.mi.append(idx);q.norm.append(True)
def leaf(q,p,az,tilt,width,length,m,full=False):
 d=Vector((cos(az)*cos(tilt),sin(az)*cos(tilt),sin(tilt)))
 side=Vector((-sin(az),cos(az),sin(az*8.74+tilt*5.21)*.914)).normalized()*width
 center=p+d*(length*.428)
 l=center+side;r=center-side
 tip=p+length*d+Vector((.0,.0,-length*.331))
 if full:
  # Raised rib and bent outer edges along a serrated oval.
  axis=d.cross(side).normalized()
  rib=center+axis*(.247*width)
  for f in [-1.,1.]:
   d1=side*f
   path=[p,p+d*.174*length+d1*.611,center+d1*.893,center+d1*.929+d*.133*length,tip-.218*length*d+d1*.391,tip]
   start=len(q.v);q.v.append(rib)
   q.v.extend(path)
   tail=1 if f>0 else -1
   q.f.extend([(start,start+j+1,start+j+2)[::tail] for j in range(5)])
   q.mi.extend([q.paint(m)]*5);q.norm.extend([True]*5)
 else:q.face([p,r,tip,l],m)
def plane_tree(key,seed,loc,reduced=False):
 rng=random.Random(seed)
 q=D.Kit()
 root=E.kit(key,loc)
 # Buried root flare and several divergent axes prevent mirrored silhouettes.
 shift=rng.uniform(-.129,.141)
 pts=[Vector(p)for p in [(0.,0.,-.063),(-.01,.014,.088),(.026,.004,.228),(.041,.036,.611),(.068,shift,1.152),(.123,shift*.63,1.847),(.079,shift*.544,2.303),(-.02,shift*.316,2.813),(-.046,.081,3.474),(.032,-.128,4.151),(.12,-.178,5.073),(.437,-.037,6.138)]]
 widths=[.249,.211,.176,.133,.131,.109,.101,.097,.073,.061,.043,.017]
 branch(q,pts,widths,bark,14,.071)
 def vein(p,q1,r,depth,steps,climb):
  nodes=[p];current=p
  bias=Vector((rng.uniform(-.267,.267),rng.uniform(-.267,.267),-rng.uniform(.027,.227)))
  for i in range(1,steps+1):
   u=i/steps
   current=p.lerp(q1,u)+bias*sin(pi*u)*climb+Vector((rng.uniform(-.042,.042),rng.uniform(-.042,.042),rng.uniform(-.054,.054)))*climb
   nodes.append(current)
  if depth<3 or (depth==3 and not reduced):
   widths=[r*(1.-.736*(i/steps)**.794) for i in range(steps+1)]
   branch(q,nodes,widths,bark,8 if depth==1 else 5 if depth==2 else 3,.128)
  return nodes
 for i in range(13 if not reduced else 10):
  start=pts[rng.choice([6,7,7,8,8,9,9,10])]
  a=i*2.39996+rng.uniform(-.61,.61)
  d=rng.uniform(1.161,2.424) if start.z<4.5 else rng.uniform(.469,1.629)
  end=start+Vector((cos(a)*d,sin(a)*d,rng.uniform(1.061,2.673)))
  end.z=min(7.12,end.z)
  primary=vein(start,end,.061 if start.z<4 else .043,1,6,.819)
  for j in range(5 if not reduced else 4):
   p=primary[2+j];b=a+(-1)**j*rng.uniform(.231,1.387)
   length=rng.uniform(.512,1.032)
   twig=p+Vector((cos(b)*length,sin(b)*length,rng.uniform(.278,1.196)))
   middle=vein(p,twig,.0245,2,4,.591)
   colors=rng.choices(leaves,k=3)+[rng.choice(leaves[:6]) if i%4==1 else leaves[6]]
   for k0 in range(5):
    p2=middle[k0//2+2]
    g=b+(-1)**k0*rng.uniform(.43,1.781)
    d=rng.uniform(.28,.728)
    t=p2+Vector((d*cos(g),d*sin(g),rng.uniform(-.367,.641)))
    axis=vein(p2,t,.0097,3,3,.366)
    for l in range(29 if not reduced else 10):
     u=.5+.5*rng.random()
     branchbase=axis[1].lerp(axis[-1],u)
     pos=branchbase.copy()
     az=a+l*2.39996+rng.uniform(-.472,.614)
     r=rng.uniform(.03,.329)
     pos+=Vector((r*cos(az),r*sin(az),rng.uniform(-.206,.378)))
     length=rng.uniform(.073,.161) if not reduced else rng.uniform(.17,.318)
     if not reduced and l%2==0:
      cross=(pos-branchbase).cross(Z).normalized()*.0031
      q.face([branchbase-cross,branchbase+cross,pos],bark)
     leaf(q,pos,az,rng.uniform(-.781,.881),length*rng.uniform(.18,.391),length,rng.choice(colors),not reduced)
 # Darker shaded leaves against the warm canopy.
 for i in range(48 if not reduced else 27):
  a=rng.uniform(0.,tau);r=rng.uniform(.63,2.141)
  p=Vector((cos(a)*r,sin(a)*r,rng.uniform(4.534,6.118)))
  for j in range(18 if not reduced else 6):
   d=j*2.39+a;sz=rng.uniform(.04,.631)
   pos=p+Vector((cos(d)*sz,sin(d)*sz,rng.uniform(-.427,.384)))
   leaf(q,pos,d,rng.uniform(-.346,.531),rng.uniform(.026,.054),rng.uniform(.096,.153),rng.choice(leaves[6:]),not reduced)
 q.make('Canopy',root)
 return root
def lantern():
 q=D.Kit()
 root=E.kit('Lantern',(6.071,LAMPS[0],H))
 q.pillar(0.,0.,0.,[(.233,.0),(.253,.024),(.248,.13),(.188,.166),(.156,.232),(.141,.769),(.156,.816),(.137,.876),(.079,.954),(.064,2.794),(.101,2.903),(.14,2.98),(.114,3.041),(.054,3.095)],iron,24)
 for j in range(12):
  a=j*tau/12
  q.rod(.135*cos(a),.135*sin(a),.498,.016,.509,iron,7)
  q.rod(.062*cos(a),.062*sin(a),1.91,.008,1.743,burnished if j%3 else iron,6)
 for z,r,h in [(.022,.252,.019),(.149,.224,.019),(.239,.172,.042),(.751,.158,.039),(.844,.167,.026),(.943,.108,.053),(2.717,.077,.019),(2.793,.084,.048),(2.969,.146,.017),(3.095,.132,.071)]:
  q.rod(0.,0.,z,r,h,edge if z>.8 else burnished,25)
 start=3.166;top=3.896
 q.rod(0.,0.,3.119,.147,.088,iron,8)
 q.pillar(0.,0.,0.,[(.118,start),(.169,top-.114),(.178,top-.036),(.176,top)],flame,6,polish=False)
 for j in range(6):
  a=j*tau/6
  p=Vector((.123*cos(a),.123*sin(a),start));b=Vector((.187*cos(a),.187*sin(a),top))
  branch(q,[p,b],[.013,.017],iron,6,.0)
  q.rod(.224*cos(a),.224*sin(a),top+.036,.013,.133,edge,6)
 q.pillar(.0,.0,top,[(.217,-.034),(.227,.0),(.239,.038),(.207,.069),(.091,.221),(.051,.236),(.044,.283),(.067,.316),(.037,.371),(.011,.471)],iron,6,polish=False)
 for z,r in [(start,.139),(start+.041,.136),(top-.137,.187),(top-.031,.201),(top+.046,.241),(top+.286,.051)]:
  q.rod(.0,.0,z,r,.023,edge,6)
 q.make('Arc light',root)
 return root
def boxgarden():
 q=D.Kit();rng=random.Random(8597)
 root=E.kit('RainGarden',(6.047,-26.241,H))
 for w,d,z,h,m in [(.613,1.451,.067,.129,iron),(.681,1.547,.321,.48,G.greenstone),(.691,1.553,.241,.027,burnished),(.728,1.631,.611,.121,iron),(.734,1.647,.634,.023,edge),(.671,1.54,.674,.017,soil)]:
  q.box(.0,.0,z,w,d,h,m)
 for s in [-1.,1.]:
  for i in range(10):
   q.rod(s*.351,(i-4.5)*.164,.372,.014,.43,burnished,6)
  for i in range(4):
   q.rod((i-1.5)*.17,s*.771,.37,.014,.451,iron,6)
 for i in range(71):
  x=rng.uniform(-.271,.274);y=rng.uniform(-.702,.694)
  p=Vector((x,y,.682))
  h=rng.uniform(.896,1.171)-abs(x)*.36
  for j in range(15):
   a=2.399*j+i
   pos=p.lerp(Vector((x,y,h)),j/19.)
   leaf(q,pos,a,rng.uniform(.186,1.479),rng.uniform(.018,.041),rng.uniform(.122,.191),rng.choice([leaves[t]for t in [0,1,6,7,8,10,11]]),True)
  if i%4:
   q.rod(x,y,(h+.662)/2.,.007,h-.661,stem,4)
   col=rng.choice(petals)
   for j in range(14):
    a=2.39996*j
    pos=Vector((x,y,h-.029))
    leaf(q,pos,a,1.38-.086*j,rng.uniform(.012,.023),rng.uniform(.039,.067),col,True)
   q.pillar(x,y,h-.01,[(.029,-.034),(.029,.0),(.011,.026)],cream,7)
 q.make('Roses and ferns',root)
 return root
def dressing():
 stock();rng=random.Random(243621)
 tree_a=plane_tree('Liberty',1834,(6.033,TREES[1],H))
 tree_b=plane_tree('Rivoli',5542,(6.076,TREES[2],H))
 tree_c=plane_tree('Jules',3709,(-6.021,-15.944,H))
 tree_far=plane_tree('FarPlant',7137,(-6.04,21.377,H),True)
 streetlight=lantern()
 garden=boxgarden()
 q=D.Kit();leaves0=D.Kit()
 scene=[]
 for s in [-1.,1.]:
  for j,y in enumerate(LAMPS):
   z=y if s>0 else y+1.971
   x=6.071*s;cut=1.014 if s>0 else .972
   if s<0 or j!=0:E.prototype(streetlight,(x,z,H),(0.,0.,j*.244),cut)
   scene.append((x,z))
   if z<39.1:q.rod(x,z,H+.009,.337,.019,burnished,26)
   if -33.<z<35.:
    for dd in [-1,1]:
     for k in range(3):
      xl=x+k*.058*dd
      q.rod(xl,z+.281*dd,H+.017,.011,.013,edge,6)
   y0=z-2.112
   if (s<0 or j not in [3,4]) and y0<61.:
    E.prototype(garden,(x,y0,H),(0.,0.,pi if j%2 else 0.),(1.,.937,.931+(.133 if j%2 else .0)))
  for j,y in enumerate(TREES):
   xx=s*6.03
   yy=y if s>0 else y+1.229
   if s<0 and j in [2,5]:continue
   if s>0 and j in [1,2]:continue
   if yy>68.:continue
   if s>0 and j==3:tree=tree_c
   else:tree=(tree_far if abs(yy)>30.281 else rng.choice([tree_a,tree_b,tree_c]))
   b=rng.uniform(.773,.997)
   E.prototype(tree,(xx,yy,H),(0.,0.,rng.uniform(-pi,pi)),(b,b,rng.uniform(.867,1.164)))
  for j,y in enumerate(TREES):
   x=s*6.033
   z=y if s>0 else (21.377 if j==5 else y+1.229)
   if z>68.:continue
   if z<34.:
    gl=D.Kit()
    gl.box(x,z,H+.004,.881,1.064,.017,ink)
    for i in range(26):
     a=(i-12.5)*.037
     if abs(a)<.147:
      for f in [-1.,1.]:gl.box(x+f*.311,z+a,H+.016,.246,.023,.012,iron)
     else:gl.box(x,z+a,H+.016,.866,.023,.012,iron)
    for f in [-1.,1.]:
     gl.box(x+f*.429,z,H+.022,.024,1.046,.014,burnished)
     gl.box(x,z+f*.519,H+.022,.858,.032,.014,burnished)
    for r in [.263,.341]:
     ring('Tree grate',(x,z,H+.019),r,.008,burnished,res=42)
    gl.make('Cast iron grating')
   if abs(z)<48.:
    for j0 in range(27):
     az=rng.uniform(0.,tau);r=rng.uniform(.541,2.778)
     x0=x+r*cos(az);y0=z+r*sin(az);a=rng.uniform(.0,tau)
     p=Vector((x0,y0,(H if abs(x0)>W.ROAD else 0.)+.007))
     w=rng.uniform(.026,.056);l=w*rng.uniform(1.8,2.47)
     b=Vector((cos(a),sin(a),.0))*l
     u=Vector((-sin(a),cos(a),.094))*w
     m=rng.choice([stain,leafwarm,kissed,leaves[4],leaves[12],burnished])
     leaves0.face([p,p+.33*b-u,p+.593*b-.71*u,p+b,p+.361*b+.021*Z],m)
     leaves0.face([p,p+.361*b+.021*Z,p+b,p+.712*b+.72*u,p+.46*b+u],m)
  for j in range(-60,155):
   # Separate sill stones catch the line of reflected headlights.
   x=W.ROAD*s
   q.box(x+.047*s,j+.5,.058,.172,.989,.116,wet)
   q.box(x+.076*s,j+.5,.117,.19,.991,.011,wet)
   q.box(x-.127*s,j+.5,.004,.167,.991,.008,ink)
   if j%6==0:
    q.box(x-.29*s,j+.163,.011,.272,.776,.017,ink)
    for i in range(21):q.box(x-.301*s,j+.031*i-.146,.02,.256,.016,.016,iron)
    for f in [-1.,1.]:q.box(x-.301*s+.114*f,j+.161,.016,.03,.761,.023,burnished)
  for i in range(-3,5):
   y=i*14.794-3.57
   x=4.138*s
   q.rod(x,y,.004,.423,.014,ink,40)
   for r in [.339,.384,.409]:ring('Utility cover',(x,y,.011),r,.008,iron,res=48)
   for j in range(-8,9):
    span=2.*sqrt(.32**2-(j*.037)**2)
    q.box(x+.037*j,y,.011,.014,span,.011,iron)
  if s<0:
   for i in range(-4,3):
    q.pillar(-5.71,1.284*i-3.,H,[(.114,.0),(.107,.042),(.071,.12),(.057,.716),(.089,.798),(.074,.871),(.032,.913)],iron,10)
    q.rod(-5.71,1.284*i-3.,H+.769,.081,.028,edge,10)
  if s>0:
   for i in [-32.571,-11.527,4.617,12.621,21.661]:
    if i==-11.527:continue
    E.prototype(garden,(9.984,i+2.7 if i==4.617 else i,H),(0.,0.,pi),(1.,1.13,1.038))
 q.make('Curb and channels',E.kit('Pavement'))
 leaves0.make('Gold on the road',E.kit('Fallen'))
 # Kneeling rather than shoulder height. The camera only ever passes the right-hand curb.
 for obj in P.objects:
  if obj.name.startswith('Tree grate')or obj.name.startswith('Utility cover')or obj.name.startswith('Cast iron grating'):obj.parent=next(o for o in P.objects if o.name=='Pavement')
 (W.ROOT/'play/source/models'/'lamps.json').write_text(json.dumps(scene),encoding='utf8')