"""The Winter Garden. A twelve-metre vaulted supper club and a set of the same club in a lowball."""
from atelier import *
import numpy as np
import grand as G,club as U,belle as B,district as D
from jewels import foil,card
CUP=Vector((0.,7.733,1.422));S=.387
ORIGIN=Vector((0.,-.096,.968));M=.0226
def put_under(prev,root):
 scale=root.scale.x
 for o in set(P.objects)-prev-{root}:
  if not o.parent:o.parent=root
  if o.type=='LIGHT':
   o.data.energy*=scale*scale
   if o.data.type in ('POINT','SPOT'):o.data.shadow_soft_size*=scale
def setup():
 global peacock,blush,agate,brocade,glass2,opal,ink,pearl,blue,shade,rose,dawn
 D.palette()
 peacock=surface('Peacock tiles','032329',.654,.256,.362,'0b3a3c',.038)
 blush=surface('Moss enamel','073125',.647,.161,.416)
 agate=B.terrazzo('Connemara','030907','0e241d','645735',.227)
 brocade=velvet('Carmine brocade','4f010c','d5141b')
 glass2=surface('Flower prisms','fbe2ac',.38,.115,.498,'ffc879',.437,.396,1.51)
 opal=emission('Champagne lights','ffbe57',5.613);dawn=emission('Pendant bulbs','ffdf92',17.819)
 blue=emission('Blue penthouse','6abaff',2.463)
 rose=emission('Velvet theatre','fc1435',1.815)
 shade=surface('Smoked crystal','21091d',.524,.114,.514)
 ink=surface('Ink','090810',.137,.216,.387)
 pearl=surface('Cut hairlines','ffeece',.791,.26,.387,'ffc573',.257)
 for x in (opal,dawn,rose,blue,glass2):x.cycles.emission_sampling='NONE'
def guide():
 # Fan-light, sign and carved reveal. The same dimensions are used on both sides of the lens cut.
 root=empty('The proscenium',(0.,-5.239,0.))
 q=D.Kit()
 for s in (-1,1):
  q.box(s*5.949,0,5.291,4.064,.657,10.548,G.cherry)
  q.box(s*5.943,-.339,5.28,3.679,.191,10.303,peacock)
  for j in range(5):
   q.box(s*(4.02+j*.133),-.562,4.213,.081,.413,8.468,bronze if j%2 else D.glint)
   q.box(s*(4.02+j*.133),-.787,4.213,.018,.029,8.468,opal if j%2==0 else D.venice)
  x=s*5.374
  q.pillar(x,-.683,0,[(.494,0),(.493,.863),(.369,.967),(.268,1.221),(.256,7.264),(.462,7.479),(.531,7.733)],D.venice,20)
  for j in range(7):
   a=pi*(j+.5)/7
   q.rod(x+.271*cos(a),-.682-.271*sin(a),4.181,.019,6.193,D.glint,6)
  for z in [.639,1.093,7.284,7.613]:q.rod(x,-.683,z,.467,.083,gold,28)
  for j in range(12):q.bulb(3.879*s,-.551,.578+j*.596,.049,dawn,7)
  for z in [2.141,4.53,6.89,9.082]:
   q.flower(6.884*s,-.534,z,.913,D.venice,D.dark,16)
   q.bulb(6.884*s,-.693,z,.183,opal,14)
  q.pillar(3.752*s,-.149,0.,[(.338,.026),(.343,.117),(.271,.156),(.137,.42),(.133,1.169),(.22,1.238),(.23,1.423)],D.venice,18)
  q.bulb(3.752*s,-.143,1.744,.269,dawn,11)
 q.box(0.,0,9.196,15.931,.921,3.056,G.cherry)
 q.box(0.,-.514,9.337,15.67,.116,2.669,D.royal)
 for t in (-1,1):
  for j in range(4):
   q.box(0.,-.574,8.738+.816*t+t*j*.093,15.773,.267,.069,D.venice if j else D.glint)
 for j in range(31):
  q.bulb((j-15)*.406,-.682,7.639,.061,dawn,8)
 for z0,r0,n0 in [(8.674,1.623,23),(8.846,1.341,15)]:
  D.ironfan(q,0.,-.726,z0,r0,n0,D.dark,opal)
 q.make('The Winter Garden • doorway',root)
 legend=empty('The night entrance',(0.,-.845,8.337),root,(pi*.5,0,0))
 rounded('Brass cartouche',(0,0,0),8.573,1.561,.36,.281,D.glint,.037,legend)
 rounded('Enamel',(0,0,.139),8.418,1.413,.314,.119,peacock,.028,legend)
 rectwire('Enamel line',(0.,0.,.207),8.273,1.286,.284,.017,opal,legend)
 text3('KING’S TABLE',(0,-.028,.199),.94,dawn,'cinzel',legend,(0,0,0),.047,.0042,1.079,width=7.563)
 for s in (-1,1):
  area('Velvet uplight',(s*3.237,-2.043,2.144),(s*3.317,-.352,4.),63,'ff6731',.417,2.94,par=root).visible_glossy=False
  point('Portico',(3.817*s,-.257,1.953),13,'ff8e14',.194,root)
 area('Frieze',(0,-1.213,7.211),(0,-.686,8.492),71,'ffb647',6.412,.14,par=root)
 curtains0=[]
 for s in (-1,1):
  grip=empty('Velvet wing',(s*3.417,.514,.004),root)
  curtain=curtains((0.,0.,0.),2.753,7.996,brocade,grip,folds=11,d=.243,bulge=.263,seed=32+s)
  for i in range(3):
   x=s*(-1.384+.078*i)
   tube('Braid',[(x+.017*sin(.71*j),-.369,j*.414) for j in range(20)],.012 if i else .033,D.glint,grip)
  area('Folds',(0.,-1.344,.513),(.0,.0,2.671),59,'ff4813',.381,1.259,par=grip).visible_glossy=False
  curtains0.append((s,grip))
 def move(t):
  f=sm(1.211,3.627,t)
  for s,r in curtains0:
   r.location=(s*(2.689+.973*f+.089*sin(t*3.+s)),.52+.117*cos(3.306*t),.018)
   r.rotation_euler=(s*.018*sin(t*4.429),s*.018*cos(t*2.86),s*(.11-.18*f))
   r.scale.x=1.39-.352*f
   k(r,'location','rotation_euler','scale')
 return move
def corridor(lite=False):
 # Double gallery with late-Deco brass tracery, cool clerestory and amber loge lights.
 allq=D.Kit()
 for s in (-1,1):
  a=empty('Gallery',(7.368*s,2.766,0),rot=(0,0,-s*pi/2))
  q=D.Kit()
  q.box(0,.512,5.507,16.194,.471,11.04,peacock)
  for j in range(4):
   x=(j-1.5)*3.987
   for level in range(2):
    z=level*5.026
    q.box(x,.217,z+2.491,3.804,.354,4.838,ink)
    q.box(x,.024,z+2.491,3.627,.164,4.739,D.royal if not level else D.cobalt)
    q.box(x,-.162,z+.571,3.634,.347,1.11,G.cherry)
    q.quad(x,-.109,z+2.22,3.01,2.167,D.chiffon[4] if level else D.royal)
    D.ironfan(q,x,-.19,z+3.136,1.412,15,ink,blue if level else D.sodium,.96)
    for f in (-1,1):
     q.box(x+1.477*f,-.214,z+2.116,.116,.337,2.117,D.glint)
     q.box(x+1.481*f,-.383,z+2.116,.043,.038,2.017,D.lantern)
    q.arc(x,-.238,z+3.136,1.507,.061,D.venice,40,aspect=.96)
    q.arc(x,-.281,z+3.136,1.548,.024,D.glint,40,aspect=.96)
    for i in range(5):
     dx=(i-2)*.542
     q.box(x+dx,-.212,z+2.117,.046,.146,2.051,bronze)
    if not lite:
     for f in (-1,1):
      curtains((x+f*.957,-.343,z+1.066),1.021,2.084,deep,a,folds=5,d=.086,seed=j*4+f+17)
    if level==1:
     for i in range(7):
      xx=x+(i-3)*.523
      q.rod(xx,-1.413,z+.514,.031,.976,D.venice,7)
      q.bulb(xx,-1.413,z+.677,.089,D.glint,6)
      q.arc(xx,-1.413,z+.524,.172,.019,D.glint,16,0,tau,2.389)
  for i in range(5):
   x=(i-2)*3.987
   q.box(x,-.182,5.,.457,.876,10.33,G.jasper)
   for z in [0.,5.067]:
    q.pillar(x,-.571,z,[(.346,.0),(.322,.579),(.212,.638),(.183,.831),(.167,4.271),(.344,4.52),(.368,4.743)],D.venice,12)
    for n in range(6):
     b=(n+.5)*pi/6
     q.rod(x+cos(b)*.187,-.563-.187*sin(b),z+2.561,.016,3.366,D.glint,6)
    q.box(x,-.784,z+2.514,.227,.287,1.453,bronze)
    q.box(x,-.957,z+2.53,.107,.151,1.237,opal)
    q.box(x,-.946,z+2.542,.031,.239,1.283,D.glint)
    if i%2 and (not lite or z==0.):
     area('Cove',(x,-1.173,z+2.418),(x,-.245,z+4.877),98,'ff9541',.216,1.253,par=a).visible_glossy=False
  for z,w,d,h,m in [(4.836,1.78,.425,.388,G.jasper),(4.622,1.611,.472,.055,D.sodium),(5.043,1.872,.453,.086,D.glint),(6.111,.141,1.391,.113,bronze),(6.194,.131,1.391,.061,D.glint),(10.127,1.277,.433,.082,opal),(10.317,1.334,.415,.473,D.venice)]:
   q.box(0,-d,z,16.74,w,h,m)
  for j in range(42):q.bulb((j-20.5)*.39,-1.293,4.833,.042,dawn)
  q.make('Boxes and clerestory',a)
  for j in range(3):
   y=-2.816+j*4.473
   p=empty('Salon tables',(5.477*s,y,0.))
   lathe('Cafe pedestal',(0,0,0),[(.451,.021),(.492,.078),(.18,.17),(.098,1.007),(.381,1.141)],bronze,22,par=p)
   cyl('Marble',(0,0,1.21),.826,.143,G.greenstone,.037,par=p)
   ring('Rim',(0,0,1.241),.827,.025,gold,p)
   G.shade((0,0,1.291),1.511,p)
   if not lite:
    for t in (-1,1):G.chair((.0,1.317*t,.0),0 if t==1 else pi,1.147,par=p)
   else:
    q=allq
    for t in (-1,1):q.rod(5.477*s,y+1.317*t,.621,.643,1.164,D.royal,12)
  for j in range(5):
   y=-4.473+j*3.638
   allq.rod(6.054*s,y,4.718,.196,.399,bronze,12)
   allq.rod(6.054*s,y,4.384,.167,.796,opal,16)
   allq.rod(6.054*s,y,4.022,.219,.066,D.glint,16)
 allq.box(0.,2.53,-.158,15.551,16.512,.316,agate)
 for s in (-1,1):
  for i in [0,1,2]:
   allq.box(s*(3.518+i*.119),2.713,.001, .024 if i!=1 else .062,15.911,.002,D.glint if i==1 else D.venice)
 allq.make('An evening at the club')

def roof(lite=False):
 # Barrel vault of smoked glass. Every fan has a backlit centre tile and a chased brass spline.
 r=7.36
 rib=D.Kit()
 def loc(a,y,R=7.36):return (R*cos(a),y,10.117+.282*R*sin(a))
 for j in range(6):
  y=-5.337+j*2.731
  for i in range(24):
   a=pi*i/24;b=pi*(i+1)/24;c=pi*(i+.5)/24
   rib.face([loc(a,y),loc(b,y),loc(b,y+2.731),loc(a,y+2.731)],peacock if (i+j)%2==0 else ink)
   rib.face([loc(a+.027,y+1.366,7.23),loc(c,y+.131,7.23),loc(b-.027,y+1.366,7.23),loc(c,y+2.57,7.23)],D.lilac if i in [6,17] and j%2 else D.glint if i%7==0 else shade)
   rib.face([loc(a,y,7.26),loc(b,y,7.26),loc(b,y+.116,7.26),loc(a,y+.116,7.26)],D.glint)
   rib.face([loc(a,y,7.291),loc(a+.007,y,7.291),loc(a+.007,y+2.731,7.291),loc(a,y+2.731,7.291)],D.venice)
   if not lite:rib.bulb(*loc(c,y+.057,7.181),.036,dawn,6)
 rib.make('Ribs and tesserae • canopy')
 for j in range(7):
  z=-5.321+j*2.726
  for d0,m,w in [(7.14,gold,.044),(7.07,opal,.013)]:
   pts=[loc(i*pi/54,z,d0) for i in range(55)]
   tube('Radiant arch',pts,w,m,res=2)
def lustre(lite=False):
 # Faceted, prism-cut pendants, linked garlands and a solid electrolier core.
 mono=empty('The evening star',(0,2.081,7.231))
 cut=Shader('Champagne-cut pendants','ffde91',.52,.074,.32,'ffb14d',.145,.203,1.55)
 n=cut.node('LayerWeight');q=n.outputs['Facing']
 cut.p('Emission Strength',cut.remap(q,.258,.881,.073,1.217))
 cut.m.cycles.emission_sampling='NONE'
 selfglow=emission('Teardrop light','ffeabe',8.431)
 selfglow.cycles.emission_sampling='NONE'
 q=D.Kit()
 for j in range(5):
  R=2.098-.342*j;h=.664-.071*j;z=1.033-j*.563
  for a,b,m in [(h*.613,.052,D.glint),(h*.5,.018,pale),(.22*h,.018,bronze),(-.258*h,.018,bronze),(-.507*h,.041,D.venice)]:
   ring('Electrolier',(0,0,z+a),R,b,m,mono,res=92)
  q.rod(.0,.0,z,R*.913,h*.962,D.opal,52)
  nn=43-j*6 if lite else 76-j*10
  rng=random.Random(316+j)
  for k1 in range(nn):
   a=tau*(k1+.5*(j%2))/nn
   x=R*cos(a);y=R*sin(a)
   ht=h*(1.0 if k1%2 else 1.287)
   w=R*pi*.91/nn
   q.pillar(x,y,z,[(w*.043,-ht*.58),(w*.891,-ht*.378),(w,.147*h),(w*.919,ht*.33),(w*.576,ht*.459)],cut.m if k1%4 else glass2,7,polish=False)
   q.bulb(x,y,z+ht*.32,w*.354,selfglow if rng.random()>.417 else D.lantern,6)
   if k1%2==0:
    q.rod(x,y,z-ht*.534,w*.101,h*.271,D.glint,6)
    q.pillar(x,y,z-.844*h,[(.002,-w*1.443),(w*.594,-w*.231),(w*.378,w*.557),(.004,w)],cut.m,6,polish=False)
   if k1%3==0:q.rod(x*1.038,y*1.038,z+.059,.017,h*1.089,D.glint,6)
  for a in [k*pi*.25 for k in range(8)]:
   tube('Crystal stay',[(.191*cos(a),.191*sin(a),z+.479),(R*cos(a),R*sin(a),z+.237)],.021,D.glint,mono,res=1)
 for i in range(14):
  a=tau*i/14
  pts=[]
  for j in range(13):
   t=j/12
   r=.31+1.803*t
   x=r*cos(a);y=r*sin(a)
   z=1.428+2.144*(1.-t)**2
   pts.append((x,y,z))
   q.bulb(x,y,z,.042,pale if j%2 else D.lantern,6)
  tube('Garland',pts,.019,bronze,mono,res=2)
 q.rod(0,0,2.987,.068,4.153,D.glint,12)
 q.rod(0,0,-.983,.143,1.251,bronze,16)
 q.pillar(0,0,-1.673,[(.023,-.463),(.187,-.134),(.174,.229),(.042,.302)],glass2,10,polish=False)
 q.make('Hand-cut crystal and chased collars',mono)
 for z0,r in [(1.468,.361),(-1.48,.247),(3.36,.25),(4.617,.7)]:
  cyl('Gold leaf',(0,0,z0),r,.149,gold,.027,par=mono)
 point('Lamp within',(0,0,-1.761),59,'ffb354',.297,mono)
 point('Golden vault',(0,.283,1.957),361,'ff9345',1.071,mono)
 area('Pool',(0,.0,-1.741),(.0,.0,-6.0),291,'ffce87',2.692,par=mono).visible_glossy=False
 for i in [-1,1]:
  area('Prism strip',(i*3.1,-4.533,.061),(0.,0.,-.671),148,'ffdb96' if i==1 else 'b7d5ff',.193,3.01,par=mono)
 return mono
def baize(lite=False):
 base=empty('Single table',(0,1.963,1.296))
 U.table((0,0,0),2.123,base,not lite)
 lathe('Table leg',(0.,0.,0.),[(.918,-1.291),(.878,-1.173),(.482,-1.118),(.347,-.964),(.328,-.682),(.793,-.427),(.941,-.296)],G.cherry,56,par=base,flutes=21,depth=.017)
 for z,r in [(-1.211,.893),(-1.169,.856),(-.716,.347),(-.463,.772)]:ring('Brass rim',(0.,0.,z),r,.031,gold,base)
 for i in [-1,1]:
  for j in [-1,1]:
   G.chair((i*2.297,j*1.689,-1.291),-atan2(i*2.169,j*1.56),1.256,deep if j==1 else None,base)
 m,_=foil('The four cards')
 for j in range(14):
  a=(j%5-2)*.283
  if j<10:
   s=1 if j>=5 else -1
   x=1.247*s-s*.133*(a/.613)**2;y=a
   theta=-s*(pi*.5+.671*a)
  else:
   x=(j-11.5)*.361;y=-.069;theta=.163*cos(j+.721)
  c=card('Folded deal',m,.307,base,.009)
  c.location=(x,y,.009+(j%5)*.0036);c.rotation_euler.z=theta
 for i in [-1,1]:
  p=(.003,1.061*i,.011)
  cyl('Brass bell',p,.114,.046,D.glint,.009,par=base)
  lathe('Clouded dome',p,[(.107,.035),(.092,.085),(.053,.096),(.031,.123),(.049,.134)],gold,32,par=base)
 area('Baize light',(1.691,-1.177,2.971),(.04,.0,.0),59.3,'ffe8d0',1.531,par=base).visible_glossy=False
def counter(offset,scale,lite=False):
 prev=set(P.objects)
 # Each set carries the exact same backbar, table grain and capsule lights for an optical match.
 shelf=U.drinkshelf(y=10.279,origin=.243,span=11.19,seed=462,rows=4,sign=False)
 for s in (-1,1):
  curtains((6.681*s,10.271,.0),2.516,10.4,brocade,folds=9,d=.181,seed=441+s)
  G.shade((s*2.486,7.866,1.416),1.386)
  for x in [1.156,1.291]:
   lathe('Bitter vial',(s*x,8.011,1.422),[(.074,.0),(.082,.034),(.084,.316),(.036,.359),(.034,.467),(.038,.478)],D.cobalt if s==1 else shade,18)
   cyl('Copper cap',(s*x,8.011,1.916),.036,.043,bronze,.006)
   cyl('Ivory label',(s*x,8.011,1.589),.087,.118,D.hazel,.009)
  cyl('Stirring stand',(s*1.637,7.964,1.632),.136,.413,bronze,.021,res=24)
  for j in range(7):
   a=tau*j/7
   cyl('Glass stirrer',(s*1.638+.068*cos(a),7.964+.068*sin(a),1.841+.036*sin(7*j)),.016,.557,D.glint,.003,(.296*sin(a),.276*cos(a),0),res=10)
  point('Shelf fill',(s*2.331,9.37,2.431),61,'ff9f38',.871)
  area('Light on counter',(s*1.182,7.322,2.893),(.0,7.618,1.183),31,'ffd291',.912,.137).visible_glossy=False
  if not lite:
   for j in range(3):G.stool((s*(1.739+1.457*j),6.29,0.))
 block('Black marble top',(0,7.977,1.334),(11.433,1.937,.176),G.jasper,.066)
 block('Fluted bar',(0,8.046,.631),(11.128,1.427,1.241),G.cherry,.091)
 for z in [1.268,1.301]:block('Raised inlay',(0,7.011,z),(11.293,.042,.019),D.glint,.005)
 for y in [7.163,7.197,8.523]:block('Inlay',(0,y,1.422),(11.182,.014,.0021),gold)
 q=D.Kit()
 for i in range(73):
  x=(i-36)*.151
  q.rod(x,7.321,.571,.061,1.132,D.venice if not i%6 else G.cherry,9)
 for j in range(17):
  x=(j-8)*.631
  q.box(x,7.324,1.17,.036,.166,.209,D.glint)
  q.bulb(x,7.242,1.104,.049,opal,8)
 q.make('The backbar')
 block('Crown',(0.,10.583,8.493),(15.477,.672,6.378),peacock,.097)
 q=D.Kit()
 q.flower(.0,9.973,8.343,2.883,D.venice,D.dark,34)
 for r,m,w in [(1.62,opal,.019),(2.836,opal,.027),(3.011,D.glint,.062),(3.191,gold,.037)]:
  q.arc(0.,9.911,8.347,r,w,m,92,0,tau,.836)
 for i in range(61):
  a=tau*i/61;q.bulb(3.191*cos(a),9.882,8.347+2.669*sin(a),.056,dawn)
 q.make('Celestial dial')
 for s in (-1,1):
  for i in range(6):block('Pilaster',(s*(3.513+i*.414),10.027,8.),(.171,.143,5.367),D.venice,.031)
 area('Dial',(0,9.33,5.741),(.0,9.91,8.26),216,'ffb34b',2.616,.417).visible_glossy=False
 root=empty('The long bar',offset);root.scale=(scale,)*3
 put_under(prev,root)
 return root
def shell(offset=Vector((0,0,0)),scale=1.,lite=False):
 prev=set(P.objects)
 move=guide();corridor(lite);roof(lite);hub=lustre(lite);baize(lite)
 counter(Vector((0,0,0)),1.,lite)
 area('Cove • peacock',(4.241,3.083,8.69),(-2.396,2.358,1.94),673,'59a6da',5.52,3.347).visible_glossy=False
 area('End fill',(-2.614,-3.272,5.52),(2.083,3.71,1.118),447,'ffb663',3.32,5.628).visible_glossy=False
 area('Reveal',(0.,5.716,5.637),(0.,2.719,1.077),383,'ffb097',3.166,2.278).visible_glossy=False
 dust=D.girandole((.0,2.451,.076),312 if lite else 734,(5.981,7.731,8.891),834)
 root=empty('A club inside a cube',offset);root.scale=(scale,)*3
 put_under(prev,root)
 def motion(t):
  move(t);dust(t)
  hub.rotation_euler=(.011*cos(2.506*t),.016*sin(1.517*t),.039*sin(t))
  k(hub,'rotation_euler')
 return motion
