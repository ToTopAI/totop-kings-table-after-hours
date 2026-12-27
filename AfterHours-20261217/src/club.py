"""King's Table – the Grand Cygne. A bar set in real geometry.
Front faces -Y. All heights relative to a seated game table surface.
"""
from atelier import *
def drinkshelf(y=6.7,origin=-.28,span=10.8,seed=8,rows=3,par=None,sign=False):
 rng=random.Random(seed)
 root=empty('Cellar cabinets',(0,y,origin),par)
 colors=[('161417','644304'),('1b0b05','a42908'),('002221','188444'),('140507','b51f09'),('060608','153848'),('15211a','c2a964')]
 mats=[surface('Glazed body '+str(i),c,.16,.123,.65,e,.175) for i,(c,e) in enumerate(colors)]
 lbl=[surface('Parchment','cdab66',.13,.47),enamel,bronze,gold,wall]
 tint=emission('Marigold backlight','ff8025',1.32)
 k=span/10.8;root.scale=(k,k,k)
 block('Wall',(0,.35,1.4),(11.2,.21,9),wall,.035,par=root)
 for c in [-1,0,1]:
  x=c*3.5
  block('Mirrored recess',(x,.21,1.86),(3.33,.1,5.9),enamel,.03,par=root)
  for f in [-1,1]:
   cyl('Pilaster',(x+f*1.702,-.296,2.),.094,6.4,bronze,.01,par=root,res=20)
   cyl('Gilded column',(x+f*1.636,-.363,2.),.019,6.4,pale,par=root,res=12)
   if c==0:lamp((x+f*1.75,-.581,1.8),1.34,root)
  if sign and c==0:
   for r,b,m in [(1.46,.044,bronze),(1.41,.022,warm),(1.27,.027,gold),(1.21,.009,gold)]:
    ring('Cabinet arch',(x,-.15,1.99),r,b,m,root,(pi/2,0,0))
   artfan((0,-.263,2.1),.81,root,gold,warm)
   backlit=surface('Raised gilt','ffc16b',.63,.29,.07,'ffc157',1.16)
   text3('KING’S TABLE',(0,-.26,1.824),.33,backlit,'cinzel',root,spacing=1.057,width=2.38)
   text3('AFTER HOURS',(0,-.26,1.414),.16,gold,'cinzel',root,spacing=1.18,width=1.61)
   continue
  for j in range(rows+1):
   z=j*1.18
   block('Walnut sill',(x,-.163,z-.089),(3.352,.68,.166),mahog,.022,par=root)
   block('Reeded brass',(x,-.501,z-.079),(3.31,.013,.066),gold,.006,par=root)
   block('Counter light',(x,.12,z+.102),(3.37,.055,.21),tint,.013,par=root)
   block('Downlight',(x,-.476,z-.179),(3.32,.041,.016),warm,.006,par=root)
   if j==rows:continue
   # Different shoulders, closures, bottle labels and liquid colours. Leave occasional negative space.
   for i in range(9):
    if rng.random()<.135:continue
    h=rng.uniform(.58,1.112)
    r=rng.uniform(.081,.163)
    x1=x+(i-4)*.341+rng.uniform(-.024,.024)
    y1=rng.uniform(-.317,-.095)
    shoulder=rng.uniform(.53,.71)
    pr=[(.7,0),(.97,.017),(1,.059),(1,shoulder-.07),(.86,shoulder),(.47,shoulder+.11),(.35,shoulder+.138),(.35,.92),(.45,.94),(.45,.982),(.38,1)]
    lathe('Bottled cordial',(x1,y1,z),[(a*r,b*h) for a,b in pr],rng.choice(mats),16,par=root)
    cyl('Foil top',(x1,y1,z+.958*h),.475*r,.1*h,rng.choice([enamel,gold,bronze]),par=root,res=12)
    if rng.random()>.16:
     cyl('Label',(x1,y1,z+.308*h),1.017*r,rng.uniform(.14,.28)*h,rng.choice(lbl),par=root,res=16)
 for j in range(4):
  block('Cornice',(0,-.085,rows*1.18+.08+.132*j),(10.91,.831+.11*j,.129),mahog if j%2 else bronze,.012,par=root)
 return root
def chandelier(loc=(.3,4.7,3.82),scale=1,par=None,n=3):
 root=empty('Lustre',loc,par);root.scale=(scale,)*3
 cyl('Chain',(0,0,1.44),.024,2.16,bronze,par=root)
 for j in range(n):
  r=.82-.21*j;z=.55-.316*j
  for a,b in [(0,.052),(.087,.015)]:
   ring('Frame',(0,0,z+a),r,b,bronze if not a else gold,root)
  for i in range(int(29-6*j)):
   a=tau*i/int(29-6*j);x=r*cos(a);y=r*sin(a)
   lathe('Amber pendant',(x,y,z),[(.04,-.389),(.073,-.295),(.065,-.061),(.046,-.04)],lightbulb if i%4==0 else warm,6,faceted=True,par=root)
   cyl('Pendant cap',(x,y,z-.011),.052,.088,gold,par=root,res=8)
 oval('Drop',(0,0,.45-n*.316),(.078,.078,.17),lightbulb,root,res=12)
 return root
def cabinet_scene(y=6.2,z=-.455,seed=8,sign=False):
 drinkshelf(y,z,11.0,seed,rows=3,sign=sign)
 for f in [-1,1]:
  curtains((f*6.17,y-.38,-2.11),3.61,8.,deep,folds=15,d=.164,bulge=.31)
  lamp((f*4.61,y-1.256,1.18),2.)
 for x in [-3.33,0,3.33]:
  area('Light over the shelves',(x,y-1.25,z+3.11),(x,y,z+.89),26,'ffb562',2.7,.28)
  area('Light behind the shelf',(x,y-.03,z+.32),(x,y-1.5,z+1.61),14,'ff8628',2.2,.27)
 bokeh(6,y-.75,65,.38,3.3,seed=6)
def felt():
 g=Shader('Peacock baize','0a382c',0,.823,.002)
 v=g.coord();n=g.noise(v,4.71,5,.15);micro=g.noise(v,106,3)
 g.p('Base Color',g.mix(g.add(g.mul(n,.64),g.mul(micro,.36)),'041916','177660'))
 g.p('Specular IOR Level',.065);g.p('Sheen Weight',.32);g.p('Sheen Tint',color('205043'))
 g.bump(micro,.29,.0018)
 return g.m
def table(loc=(0,0,0),r=2.41,par=None,ornaments=True):
 root=empty('The king’s table',loc,par)
 baize=felt();lthr=velvet('Auburn cushion','120605','46110b')
 gild=surface('Worn gold leaf','dfaf59',.65,.42)
 cyl('Mahogany bullnose',(0,0,-.18),r+.171,.29,mahog,.05,par=root,res=192)
 cyl('Cloth',(0,0,-.041),r,.082,baize,.005,par=root,res=192)
 for R,z,b,m in [(r+.014,-.008,.091,lthr),(r-.076,.0,.018,gold),(r+.098,-.015,.019,pale),(r+.17,-.13,.022,bronze),(r+.17,-.18,.009,gold),(r+.12,-.325,.042,gold)]:
  ring('Moulding',(0,0,z),R,b,m,root,res=170)
 for R,b in [(r-.16,.012),(r-.24,.005),(r-.26,.004),(r-.585,.008),(r-.642,.004)]:
  ring('Table foil',(0,0,-b*.58),R,b,gild,root,res=170)
 if ornaments:
  for j in range(24):
   a=tau*j/24;R=r-.416
   diamond=[(0,-.155),(.126,0),(0,.155),(-.126,0)]
   def xy(x,y):return ((R+y)*cos(a)-x*sin(a),(R+y)*sin(a)+x*cos(a),.0017)
   tube('Gold lining',[xy(x,y) for x,y in diamond],.005,gild,root,True,res=1)
   mesh('Diamond foil',[xy(x*.61,y*.81) for x,y in diamond],[(3,2,1,0)],gild,parent=root)
   for s in [-1,1]:tube('Sprig',[xy(s*x,y) for x,y in [(.084,.123),(.179,.0),(.084,-.123)]],.0038,gild,root,res=1)
   oval('Spot',xy(.254,0.),(.015,.015,.0017),gild,root,12)
 return root
def game_light(z=0):
 area('Chandelier',(-.62,-.92,z+3.24),(0,0,z),102,'ffe6bd',2.18,2.24)
 area('Gold edge',(-2.119,.47,z+1.66),(.3,-.21,z),77,'ffaf58',.42,2.12)
 area('Edge',(2.56,1.33,z+1.32),(0,0,z+.32),86,'7bd5ff',.46,1.86)
 area('Front bounce',(.04,-3.44,z+1.49),(0,0,z),53,'fff0c9',1.3,1.96)
 area('Amber skies',(.62,2.51,z+3.136),(0,0,z),52,'ffb469',2.87,.39)
