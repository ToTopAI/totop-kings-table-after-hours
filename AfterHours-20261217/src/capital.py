"""The Last Turn • Crown Quay, exterior.
Each block is generated in local street frontage coordinates, then placed onto the same street centreline.
"""
from atelier import *
import numpy as np
import district as D,grand as G, walk as W,transfer as E
WID=13.342
R=W.FRONT
H=W.H
def color_chart():
 global mortar,chamfer,bricks,trim,ony,window,night,light,br,claret,sky,skin,west,patina,windowshade,amethyst,sea,jade,flash,prussian,velvet,white,chrome,tint,gilt
 mortar=[]
 for a,b,r in [('33343c','645d59',.463),('5b453c','b58e6e',.436),('292435','686181',.517),('3e494d','798375',.412),('6c574c','ba9675',.443),('606872','b0a99d',.469)]:
  mortar.append(E.element(G.mosaic('Carved rough stone',a,b,r),group=2,rgb=b,ao=.898))
 chamfer=E.element(surface('Soapstone tablet','655954',.18,.527,.112),group=2)
 bricks=[E.element(surface('Building brick',col,.04,.674,.018),group=3)for col in ['82564a','4a393e','423948','75584b']]
 trim=surface('Window enamel','0a0a18',.28,.32,.427)
 patina=surface('Verdigris','122c37',.694,.247,.366)
 ony=E.element(surface('Vert Antique','06161c',.387,.23,.576),group=4)
 gilt=surface('Brass highlight','d1a64e',.728,.294,.368,'ff9c33',.079)
 window=[E.element(surface('Paper lanterns %d'%j,b,.127,.261,.314,c,e),group=18) for j,(b,c,e) in enumerate([
 ('ad6446','ff8d37',.956),('512715','ff8a32',.452),('704124','ffb763',1.14),('766342','ffc46f',.462),('4e3228','ff993f',.126),('322e42','90c1ff',.534),('234d76','43b3ff',.746),('230a25','322b54',.251),('0c111b','254484',.212),('091325','111935',.211)])]
 sky=surface('Office shadow','0e172b',.217,.232,.221,'0b3369',.159)
 night=surface('Blue shadows','071021',.297,.317,.327,'0c1d4d',.254)
 light=surface('Silk backlighting','ffba69',.131,.316,.044,'ffc351',1.88)
 white=surface('Pearl letters','fff1bd',.361,.232,.146,'ffde93',3.11)
 br=surface('Old bronze','724028',.804,.341,.117)
 claret=E.element(velvet('Maroon canvas','590716','8c2435'),rgb='741025',group=5)
 velvet=E.element(velvet('Ivy canvas','0b252d','0b5c51'),rgb='104842',group=5)
 amethyst=surface('Amaranth sign','e70754',.417,.297,.173,'ff1462',5.191)
 sea=surface('Arctic sign','0b6ecc',.416,.237,.128,'18d8ff',4.582)
 jade=surface('Aquamarine letters','228faf',.471,.27,.168,'41dded',2.742)
 flash=surface('White neon','ffd7bc',.32,.197,.128,'ffedb5',6.13)
 prussian=surface('Prussian blue','092341',.156,.273,.245,'215597',.091)
 chrome=alloy('Handrail','aa8b66',.38,.662)
 tint=surface('Shelves','764310',.049,.473,.237,'ffa33b',.859)
 skin=[surface('Tower side '+str(j),c,.336,.47,.131,c,.293)for j,c in enumerate(('122036','0c1e38','1e2740','152039','0d1834','252233'))]
 west=E.element(surface('Black marble','070c1e',.36,.19,.413),group=4)
def params(side,k):
 # Deliberate zoning around the circular corner house.
 i=k+4
 n=[4,3,2,3,5,3,4,6,3,4,4,4,4,4][i%14] if side==1 else [3,5,4,6,3,5,3,3,5,5,4,3,5,4][i%14]
 code=(i*3+int(side>0))%7
 scale=[1.,.881,1.045,.813,.983,1.091,.964][code]
 return n,code,scale
def station(side,k):
 return k*WID+(9.612 if k>=3 else 0.)-(6.567 if k<=-4 else 0.)
def element(q,x,z,level,style,mt,windowmat,rng,far=0):
 height=2.12 if far else 2.333
 w=1.417 if style%2==0 else 1.321
 y=-.113
 q.box(x,y+.047,z+height*.53,w+.216,.171,height+.213,trim)
 q.quad(x,y-.048,z+height*.53,w,height,windowmat)
 if far:
  q.box(x,y-.088,z+height*.574,.061,.081,height*.981,trim)
  q.box(x,y-.093,z+.5,w+.026,.048,.043,trim)
  return
 q.box(x,y-.13,z+.013,w+.381,.289,.094,mt)
 q.box(x,y-.199,z+.077,w+.32,.113,.027,br)
 q.box(x,y-.164,z+.129,w+.261,.179,.053,chamfer)
 for f in [-1.,1.]:
  u=x+w*f*.519
  q.box(u,y-.103,z+height*.533,.111,.094,height+.127,br)
  q.box(u-.044*f,y-.186,z+height*.533,.018,.037,height+.138,gilt)
  q.box(u+.123*f,y-.031,z+height*.52,.131,.182,height+.086,mt)
  if level<3:
   for h in [.316,1.905,2.209]:
    q.box(u+.088*f,y-.111,z+h,.192,.113,.027,chrome)
 q.box(x,y-.076,z+1.191,.041,.048,2.266,trim)
 q.box(x-.031,y-.107,z+1.176,.009,.012,2.208,gilt)
 for b in [.791,1.747,2.138]:
  q.box(x,y-.092,z+b,w+.034,.066,.044,br if b==2.138 else trim)
 if level==0 or level==2:
  q.box(x,y-.174,z+2.474,w+.293,.197,.087,mt)
  q.box(x,y-.206,z+2.531,w+.376,.249,.036,gilt)
  if style in [1,2,4]:
   for f in [-1,1]:
    q.ray(x+f*.841,y-.164,z+2.569,x,z+2.832,.048,mt)
   q.flower(x,y-.187,z+2.617,.111,gilt,br,8)
  else:
   for i in [-1,0,1]:q.box(x+.292*i,y-.208,z+2.671,.202,.134,.161,mt)
  if style%3!=2 and level==0:
   q.box(x,-.338,z+.018,w+.292,.604,.137,mt)
   q.box(x,-.577,z+.741,w+.313,.059,.073,br)
   q.box(x,-.577,z+.829,w+.316,.033,.017,gilt)
   for j in range(13):
    u=x+.131*(j-6)
    q.rod(u,-.578,z+.436,.014,.787,patina,6)
    if j%3==0:
     q.arc(u,-.598,z+.446,.119,.011,br,16,hi=tau,aspect=1.728)
     q.bulb(u,-.611,z+.444,.031,gilt)
def residential(root,side,k,n,code):
 rich=-2<=k<=2
 rng=random.Random(17107+k*89+side*7)
 q=D.Kit()
 height=4.292+n*3.29
 mt=mortar[code%len(mortar)]
 accent=[br,patina,gilt,chamfer,ony][code%5]
 front=bricks[code%4] if code in [0,2,6] else mortar[(code+3)%6]
 if k==0 and side==1:
  front=chamfer;mt=mortar[4];accent=gilt
 # One closed body with a lower skylight, belt courses and a roof cornice.
 q.box(.0,7.561,(height+4.227)*.5,WID-.024,14.989,height-4.227,front)
 for zz,ww,d,m in [(4.286,.267,.609,mt),(4.462,.081,.669,accent),(4.58,.137,.48,mt),(4.713,.067,.477,br),(height-.231,.172,.568,mt),(height-.144,.061,.613,bronze),(height+.013,.237,.761,mt),(height+.157,.041,.871,accent)]:
  q.box(0.,-.021,zz,WID-.009,d,ww,m)
 if rich:
  for j in range(49):
   q.box((j-24)*.266,-.206,height-.469,.128,.262,.222,mt)
 for j in range(n):
  z=4.837+3.291*j
  if j in [1,3]:
   q.box(.0,-.104,z-.326,WID-.011,.321,.139,mt)
   q.box(.0,-.279,z-.261,WID-.014,.069,.041,accent)
  for i in range(5):
   x=(i-2)*2.543
   idx=rng.choice([0,0,3,1,2,4,4,5,6,7,8,8,8,9,9])
   if j==0 and i==2:idx=2
   element(q,x,z,j,code,mt,window[idx],rng,far=0 if rich else 1)
 for j in range(6):
  x=(j-2.5)*2.54
  q.box(x,-.049,(height+4.774)*.5,.427,.292,height-4.713,mt)
  for f in [-1.,1.]:
   q.box(x+.184*f,-.204,(height+4.774)*.5,.016,.043,height-4.717,accent)
  if rich:
   for p in range(n):
    start=4.756+p*3.291
    q.box(x,-.064,start+2.91,.571,.331,.177,chamfer)
    q.box(x,-.066,start+.224,.456,.349,.241,mt)
    for f in [-1.,0.,1.]:q.box(x+f*.081,-.196,start+1.536,.021,.023,2.067,chamfer)
 if k==-1 and side==1 or k==1 and side==-1 or k==-2 and side==-1 or k==2 and side==1:
  line=sea if side<0 else amethyst
  for j in range(3):
   a=(j-1)*.127
   x0=4.918*(1 if k==1 or k==-2 else -1)
   q.box(x0+a,-.314,7.761,.077,.14,5.104,trim)
   q.box(x0+a,-.396,7.632,.041,.031,4.582,line)
   q.box(.0,-.428,height-.143-j*.14,WID-.166,.08,.029,line)
 if k==2 and side==-1 or k==1 and side==1:
  roofneon(q,side,mt,height)
 # Rooftop stair towers and handrails, deliberately off centre.
 q.box(-1.232,4.799,height+.842,6.8,5.321,1.574,front)
 q.box(-1.232,4.799,height+1.713,6.984,5.452,.173,accent)
 for i in range(3):
  q.box(.0,.107,height+.439+.279*i,WID-.137,.048,.036,br)
 for i in range(17):q.box((i-8)*.811,.09,height+.609,.056,.047,.929,mt)
 q.make('Hotel skyline',root)
 return height
def roofneon(q,side,m,height):
 color=amethyst if side>0 else sea
 for idx in range(4):
  z=5.529+.094*idx;u=4.777-.12*idx
  q.box(1.39,-.671,z,6.84,.061,.037,color)
  q.arc(-1.991,-.67,z+.996,.996,.021,color,17,lo=pi,hi=1.5*pi)
  q.box(-2.987,-.671,(z+height+1.52)*.5,.034,.082,height-z-.467,color)
 q.box(-3.179,-.39,(7.5+height)*.5,.531,.3,height-6.51,m)
 q.box(-3.04,-.629,(7.+height)*.5,.133,.142,height-6.079,color)
def awning(q,x,w,h,m,stripe=False):
 # Folded fabric, three-segment side panel, real scalloped hem.
 q.face([(x-w*.5,-.223,h+.445),(x+w*.5,-.223,h+.445),(x+w*.5,-1.213,h),(x-w*.5,-1.213,h)],m)
 for f in [-1.,1.]:
  x1=x+w*f*.5
  q.face([(x1,-.221,h+.443),(x1,-.221,h-.171),(x1,-1.213,h-.171),(x1,-1.213,h)],m)
  q.rod(x1,-.719,h-.228,.027,.983,br,8,'Y')
 q.box(x,-1.202,h,w+.028,.074,.027,br)
 for j in range(11):
  mid=x+w*((j+.5)/11.-.5)
  q.quad(mid,-1.219,h-.081,w/11.,.172,m)
  q.slab(mid,-1.219,h-.156,w/22.,m,8,lo=pi,hi=tau,aspect=.414)
  q.arc(mid,-1.223,h-.156,w/22.,.009,gilt,8,lo=pi,hi=tau,aspect=.414)
  if stripe and j%2==0:
   a=mid-w/22.;b=mid+w/22.
   q.face([(a,-.222,h+.457),(b,-.222,h+.457),(b,-1.212,h+.011),(a,-1.212,h+.011)],br)

def windowlife(q,x,seed,scene_id,par):
 # Shop interiors sit two to four metres behind the opening. No window is a flat screenshot.
 rng=random.Random(seed)
 q.box(x,3.549,1.617,4.376,.097,3.724,trim)
 q.box(x,1.799,.332,4.694,4.138,.119,ony)
 q.box(x,1.989,3.441,4.5,3.997,.142,br)
 for s in [-1.,1.]:
  q.box(x+s*2.139,1.857,1.968,.142,3.983,3.437,G.cherry)
  q.box(x+s*1.734,3.474,1.813,.418,.388,3.516,patina)
  q.rod(x+s*1.693,3.236,2.133,.097,1.387,light,9)
  q.rod(x+s*1.693,3.115,2.133,.013,1.473,gilt,6)
  for z in [1.359,1.468,2.841,2.916]:
   q.rod(x+s*1.693,3.236,z,.124,.067,br,11)
 q.rod(x,1.366,3.134,.017,.501,gilt,8)
 for j,(z,r) in enumerate([(2.844,.351),(2.709,.259),(2.597,.177)]):
  q.pillar(x,1.366,z,[(r*.926,-.06),(r,.05)],light if j!=1 else D.sodium,19)
  q.rod(x,1.366,z+.071,r+.019,.038,br,22)
  for n in range(9):
   a=tau*n/9
   q.rod(x+r*cos(a),1.366+r*sin(a),z,.011,.144,br,6)
 q.box(x,.393,.541,3.524,.919,.267,mortar[0])
 q.box(x,.334,.694,3.617,.993,.071,chrome)
 q.box(x,.274,.737,3.641,1.044,.032,ony)
 q.box(x,.294,.699,3.582,1.034,.012,light)
 if scene_id==0:
  # A strange clockmaker’s shop. Dials are sunk at three different depths.
  q.flower(x,3.21,1.89,1.29,gilt,trim,23)
  for j in range(5):
   xx=x+(j-2)*.629;r=.23+.343*(1.-abs(j-2)/2.)**2
   yy=.293+.099*(j%2);z=.81+r
   q.rod(xx,yy,z,r,.186,br,40,'Y')
   q.slab(xx,yy-.101,z,r*.94,night,38,hi=tau)
   q.arc(xx,yy-.107,z,r*.841,.008,light,39,hi=tau)
   q.arc(xx,yy-.108,z,r*.783,.004,gilt,31,hi=tau)
   for u in range(12):
    a=tau*u/12;co=cos(a);si=sin(a)
    q.ray(xx+r*.633*co,yy-.13,z+r*.633*si,xx+r*.766*co,z+r*.766*si,.009,gilt)
   for f in [-1.,1.]:q.ray(xx-.049*f,yy-.147,z-.034,xx+.47*f*r, .0+z+r*(.239 if f<0 else .457),.013,white)
   q.bulb(xx,yy-.162,z,.031,tint)
   q.box(xx,yy,.821,.332,.211,.137,trim)
 elif scene_id==1:
  # Glass, bottles, a row of ivory cases and the dark wall beyond.
  for j in range(4):
   q.box(x,3.,.794+j*.536,2.647,.674,.089,G.bois)
   q.box(x,2.919,.758+j*.536,2.61,.716,.013,light)
   for i in range(10):
    if rng.random()<.127:continue
    xx=x+(i-4.5)*.248;z=.839+j*.536
    hh=rng.uniform(.186,.372);r=rng.uniform(.046,.104)
    q.pillar(xx,2.989,z,[(r,0),(r,.63*hh),(r*.434,.748*hh),(r*.375,hh)],rng.choice([patina,br,ony,claret]),8)
    q.rod(xx,2.989,z+hh,r*.421,.049,gilt,8)
    q.rod(xx,2.989,z+.337*hh,1.014*r,.327*hh,rng.choice([gilt,tint,chrome]),8)
  for i in range(3):
   xx=x+(i-1)*.876
   q.pillar(xx,.334,.751,[(.24,0),(.241,.054),(.179,.098),(.124,.391),(.166,.521)],br,16)
   q.rod(xx,.334,1.316,.301,.09,chrome,20)
   q.box(xx,.326,1.436,.381,.294,.186,patina)
   q.box(xx,.326,1.521,.397,.312,.041,gilt)
   q.box(xx,.096,1.317,.251,.123,.057,trim)
 else:
  # Record shop. Repeated sleeve bands, spinning highlights and two warm table lamps.
  q.box(x,3.427,1.873,3.028,.131,2.961,G.cherry)
  for j in range(3):
   q.box(x,3.143,.661+j*.782,3.029,.491,.081,patina)
   for i in range(29):
    xx=x+(i-14)*.1;hh=rng.uniform(.386,.693)
    q.box(xx,3.088,.708+j*.782+.5*hh,.088,.169,hh,rng.choice([br,claret,gilt,trim,D.cobalt,G.greenstone,velvet]))
  for j,hh in enumerate([1.151,1.263,1.36,1.263,1.151]):
   xx=x+(j-2)*.697
   r=.261 if j!=2 else .517
   if j!=2:q.box(xx,.821,hh,.604,.082,.626,[prussian,claret,patina,br,ony][j])
   q.rod(xx,.736,hh,r,.083,trim,32,'Y')
   for a in [.79,.871,.942]:q.arc(xx,.674,hh,r*a,.006,chrome,38,hi=tau)
   q.slab(xx,.663,hh,.347*r,D.sodium if j==2 else gilt,17,hi=tau)
   q.bulb(xx,.618,hh,.02,white)
  for f in (-1,1):
   xx=x+1.489*f
   q.pillar(xx,.251,.755,[(.107,.0),(.119,.044),(.034,.089),(.023,.467)],br,18)
   q.pillar(xx,.251,1.222,[(.231,.0),(.141,.269)],light,14)
   q.rod(xx,.251,1.233,.229,.03,gilt,17)
def unit(root,side,k,n,code):
 q=D.Kit();rng=random.Random(1517+side*11+k*39)
 rich=(-2<=k<=2)
 mt=mortar[(code+4)%6]
 bloc=WID/3
 rich0=rich and k!=0
 q.box(.0,6.743,1.934,WID-.012,5.822,4.791,mortar[3])
 q.box(.0,.312,3.887,WID,.817,.835,mt)
 q.box(.0,.021,3.491,WID,.632,.131,br)
 q.box(.0,-.099,3.568,WID,.571,.054,gilt)
 q.box(.0,-.123,4.194,WID,.538,.027,br)
 q.box(.0,-.083,4.237,WID,.623,.031,chrome)
 for i in range(3):
  x=(i-1)*bloc
  if i==1:
   q.box(.0,.416,1.779,4.318,.468,3.537,ony)
   for f in (-1.,1.):
    xx=.553*f
    q.box(xx,.107,1.478,1.096,.169,2.964,G.bois)
    q.box(xx,-.032,1.836,.853,.123,1.652,window[7 if code%2 else 1])
    for a in (-1.,1.):
     q.box(xx+a*.439,-.113,1.836,.043,.065,1.728,br)
     q.box(xx,-.106,1.836+.84*a,.891,.064,.039,chrome)
     q.box(xx+.491*a,-.103,1.381,.013,.065,2.741,gilt)
    q.box(xx,-.093,.469,.877,.041,.584,ony)
    q.box(xx,-.116,.47,.763,.043,.519,G.cherry)
    q.rod(f*.141,-.223,1.321,.024,.417,gilt,10)
    q.box(xx,-.129,.073,1.061,.084,.119,br)
    q.rod(f*1.417,-.211,1.546,.076,2.962,br,10)
    q.rod(f*1.417,-.301,1.613,.022,2.796,gilt,6)
    q.box(f*1.692,-.142,1.728,.144,.486,3.481,mt)
    q.box(f*1.773,-.152,1.729,.091,.493,3.496,br)
   q.box(0.,-.163,2.917,2.538,.241,.134,br)
   D.ironfan(q,0.,-.211,2.984,.888,16,ony,tint,.477)
   q.box(0.,-.231,.017,2.456,.886,.037,mt)
   q.box(0.,-.667,.021,2.479,.044,.048,br)
  else:
   q.box(x,.083,.194,4.41,.681,.496,ony)
   q.box(x,-.132,.432,4.31,.416,.055,gilt)
   if rich:windowlife(q,x,511+side*31+k*17+i,(code+i)%3,root)
   else:
    q.box(x,.087,1.821,4.273,.239,3.444,rng.choice(window[:5]))
   for j in range(5):
    xx=x+(j-2)*.98
    q.box(xx,-.143,1.981,.057,.164,3.016,br)
    q.box(xx-.018,-.232,1.983,.012,.017,2.956,gilt)
   for z in [.506,2.831,2.911,3.317]:
    q.box(x,-.173,z,4.249,.071,.059,trim)
   for j in range(4):
    xx=x+(j-1.5)*.974
    q.arc(xx,-.173,2.915,.479,.014,gilt,14,aspect=.717)
    q.flower(xx,-.201,3.07,.111,br,gilt,7)
   if (i+code)%3!=2:awning(q,x,4.146,3.143,velvet if code%3 else claret,code==4)
 for i in range(4):
  x=(i-1.5)*bloc
  x-=.113*(1 if i==3 else -1 if i==0 else 0)
  q.box(x,.171,2.141,.415,.691,4.288,mt)
  for j in range(5):
   q.box(x,-.129,.381+j*.749,.434,.237,.718,mt)
  for z,w,d,h,m in [(.12,.513,.477,.236,ony),(.368,.512,.521,.262,mt),(.532,.537,.481,.067,br),(3.31,.538,.469,.121,mt),(3.43,.551,.512,.071,br)]:
   q.box(x,-.047,z,w,d,h,m)
  if i==3:continue
  q.pillar(x,-.433,2.204,[(.071,-.439),(.111,-.391),(.111,.433),(.089,.469)],light,10)
  q.rod(x,-.246,2.23,.032,.477,br,8,'Y')
  for z in [1.722,1.791,2.624,2.707]:q.rod(x,-.433,z,.127,.071,br,10)
  for j in range(5):
   a=tau*j/5
   q.rod(x+.113*cos(a),-.433+.113*sin(a),2.236,.013,.867,br,6)
 q.box(.0,-.311,3.839,4.543,.313,.593,ony)
 for f in (-1,1):q.box(.0,-.459,3.839+f*.274,4.421,.029,.024,gilt)
 if rich:
  title={(1,-2):'ATELIER',(-1,0):'GRAND',(-1,-2):'MUSIC',(1,-1):'MAISON',(-1,1):'CLUB'}.get((side,k),'Nº '+str(37+k*2+(1 if side>0 else 0)))
  text3(title,(0.,-.481,3.848),.263,white if k%2 else tint,'cinzel',root,deep=.014,b=.0018,spacing=1.341,width=3.06 if len(title)>4 else 1.739)
  if k in [-1,1] and side<0 or k in [-2,1] and side>0:
   billboard(root,1 if side>0 else -1,side,k)
 q.make('Shopfront',root)
def billboard(root,flip,side,k):
 x=(-3.417 if side>0 else 3.268)
 r=empty('Marquee',(x,-1.227,5.56),root,(0.,0.,flip*pi/2))
 q=D.Kit()
 led=amethyst if k==-1 or (k>0 and side==1) else sea
 q.box(.0,.0,.0,1.487,.328,2.868,trim)
 for j in [-1,1]:
  for row in range(3):
   w=.675-row*.036
   q.box(j*w,0.,0.,.022,.412-row*.018,2.814,led if row!=1 else br)
  q.box(.0,.0,j*1.416,1.439,.41,.044,led)
  q.box(.0,.0,j*1.348,1.336,.394,.017,led)
  q.box(-.201,.0,j*1.06,1.773,.213,.146,br)
  q.flower(0.,j*.201,.331,.661,led,br,16)
  q.arc(.0,j*.204,.327,.681,.013,gilt,31,hi=tau)
 q.make('Rose on the skyline',r)
 for t in (0.,pi):
  rot=empty('Blade sign',(.0,.0,.0),r,(0,0,t))
  text3({(-1,-1):'IV',(-1,1):'VII',(1,-2):'XI',(1,1):'IX'}.get((side,k),'VI'),(.0,-.225,-.791),.419,led,'cinzel',rot,b=.005,width=.893)
def highstreet():
 color_chart()
 # Door bay width is taken from the final wall pier in the Blender house model.
 for side in [-1,1]:
  base={}
  for k in range(-4,5):
   name='Shop'+('East' if side>0 else 'West')+str(k+4)
   pos=(side*R,station(side,k),H)
   n,code,l=params(side,k)
   root=E.kit(name,pos,(0.,0.,-side*pi/2))
   residential(root,side,k,n,code)
   if not (k==0 and side==1):unit(root,side,k,n,code)
   base[k]=root
  for k in list(range(5,11))+[-5,-6]:
   pos=(side*R,station(side,k),H)
   E.prototype(base[[4,-4,3,-3][(k*3+side)%4]],pos,(0.,0.,-side*pi/2),(1.,1.,.883+(k%3)*.131))
 # A cross street opens onto the hero avenue beyond the inn.
 q=D.Kit()
 for y,w in [(WID*2.5+4.806,9.621),(-3.5*WID-3.283,6.571)]:
  for side in [-1.,1.]:
   q.box(side*(R+8.129),y,-.091,17.132,w,.183,D.dark)
   for f in [-1.,1.]:
    q.box(side*(R+8.127),y+f*w*.5,.012,16.392,.852,.167,mortar[1])
    for j in range(6):
     q.box(side*(R+1.599+2.285*j),y+f*w*.519,2.06,2.329,.331,4.4,mortar[0])
 q.make('Cross roads',E.kit('CrossRoads'))
def skylights():
 global office,haze,beacon,ivory,stream,crownshine
 office=[]
 for i,(col,k) in enumerate([('65afff',2.16),('42caff',3.42),('85c1ea',.649),('ffdfab',3.45),('ff9a44',1.29),('fea564',2.267),('fecb6d',4.839),('d74470',1.74),('672b62',.811),('324c7a',.789),('365896',.378)]):
  office.append(E.element(surface('High rise light %d'%i,col,.231,.317,.067,col,k),group=19,power=.582*k))
 ivory=surface('Sign in the sky','ffc685',.192,.227,.324,'ffa04a',8.319)
 stream=surface('Rose glow','fa143a',.137,.204,.213,'fc164c',7.53)
 crownshine=surface('Electric blue','46d4ff',.131,.291,.133,'21cfff',6.25)
 haze=surface('Blue octaves','10182a',.257,.219,.313,'182f62',.231)
 beacon=surface('Navigation light','d90032',.167,.319,.149,'ff0634',9.18)
def facade_piece(q,x,y,w,d,z,steps,sy,n1,n2,seed,lit,spandrel,style,key,band=1,tier=0):
 # Historical Manhattan-derived proportions, honey window bays and red warning pinpoints.
 rng=random.Random(seed);wall=skin[seed%len(skin)]
 h=steps*sy
 q.box(x,y,z+h*.5,w,d,h,wall)
 q.box(x,y,z+h-.27,w+.331,d+.332,.41,spandrel)
 q.box(x,y,z+h-.11,w+.512,d+.517,.073,lit if key or style==2 else br)
 q.box(x,y,z+.27,w+.23,d+.212,.171,spandrel)
 q.box(x,y,z+h+.25,w-.594,d-.641,.631,wall)
 for side in range(4):
  if side==2 and not key and seed%2==1:continue
  c=1. if side in [0,1] else -1.
  isx=side%2==1
  n=n2 if isx else n1
  width=(d if isx else w)/n
  def p(u,v,t):
   return (x+(w*.5+v)*c,y+u,t) if isx else (x+u,y-(d*.5+v)*c,t)
  def box(u,v,t,b,s,h,m):
   xx,yy,zz=p(u,v,t)
   q.box(xx,yy,zz,s if isx else b,b if isx else s,h,m)
  def litpane(a,b,z1,z2,val,v0=.086):
   q.face([p(a,v0,z1),p(b,v0,z1),p(b,v0,z2),p(a,v0,z2)],val)
  if key or style in [1,2,3]:
   for i in range(n+1):
    u=(i-.5*n)*width
    box(u,.051,z+h*.5,.293,.19,h+.44,spandrel)
    if i%3==1 or i in [0,n]:
     box(u,.123,z+h*.5,.341,.171,h+.464,wall)
     box(u,.227,z+h*.661,.071,.033,h*.682,lit if tier>0 else office[0] if key and i%4==1 else office[9])
     box(u,.241,z+h-.066,.152,.058,.214 if tier else 1.648,ivory if key else lit)
  for j in range(steps):
   zz=z+j*sy+sy*.53
   if j%5==4 and style!=2:box(.0,.089,zz-.47*sy,n*width,.322,.224,spandrel)
   if not key and rng.random()<.142:continue
   hh=sy*(.651 if style in [1,2] else .517)
   light_id=rng.choice(list(range(7)))
   sweep=rng.uniform(.371,.736)
   for i in range(n):
    if style==2 and (i==0 or i==n-1):continue
    u=(i+.5-.5*n)*width
    v=width*(.273 if style!=1 else .261)
    if key:
     q0=rng.random()
     shade=(rng.choice([office[3],office[4],office[5],office[6],office[3]]) if q0<.576 else office[9 if q0<.874 else 10])
     if tier>0 and j>=steps-2:shade=lit
    else:
     if rng.random()>sweep:continue
     shade=office[light_id] if rng.random()<.619 else rng.choice(office)
     if tier==2 and j>steps-4:shade=lit
    if (not isx and key) or (key and tier>0):
     for t in [-1,1]:litpane(u-v if t<0 else u+.034,u+v if t>0 else u-.034,zz-hh*.47,zz+hh*.47,shade)
    else:litpane(u-v,u+v,zz-hh*.5,zz+hh*.5,shade)
    if key:box(u,.143,zz-hh*.471,width*.798,.211,.061,gilt)
  if key or style==2:
   for f in [-1.,1.]:
    xx=(n*.5-.119)*width*f
    for g in range(2 if key else 1):
     m=spandrel if g==0 else wall
     box(xx-f*.29*g,.191,z+h*.561,.433,.361,h*.919,m)
     box(xx-f*.318*g,.391,z+h*.559,.13,.059,h*.886,lit if not key else office[0 if tier==0 else 6])
    if key:
     box(xx,.492,z+h-.216,.113,.043,1.871,ivory)
     for j in range(4):
      box(xx,.502,z+h-1.322-.527*j,.26-j*.046,.04,.249,office[6])
  if style==3:
   for j in range(3):
    box(0.,.156,z+h-.66*j-.316,n*width,.119,.144,lit)
 return z+h+.041
def tower(keyname,w,d,h,seed,style,x,y,key=False):
 root=E.kit(keyname,(x,y,0.))
 q=D.Kit()
 rng=random.Random(seed)
 levels=int(h/(2.351 if key else rng.uniform(1.983,2.524)))
 if key: levels=34
 sets=([21,8,5] if key else [levels-int(levels*.23),int(levels*.23)] if style in [0,2,3] and levels>10 else [levels])
 z=.0
 lit=ivory if key else rng.choice([office[0],office[5],amethyst,sea,crownshine])
 if not key and x<-10. and y<96.:lit=office[1] if style!=3 else amethyst
 if not key and x>10. and y<122.:lit=amethyst if style!=1 else office[0]
 base0=patina if not key else prussian
 for j,qty in enumerate(sets):
  a=1.-(.241 if key else .188)*j
  z=facade_piece(q,.0,.0,w*a,d*a,z,qty,h/levels,max(4,int(w*a/1.538)),max(4,int(d*a/1.472)),seed+j*153,lit,base0,style,key,tier=j)
 if key:
  for i in range(4):
   b=9.114-1.943*i
   q.box(0,0,z+.731,b,b,.0+1.5,haze)
   for v in [-1.,1.]:
    for j in range(5):
     xx=j*1.42-2.84
     if abs(xx)>b*.51:continue
     q.box(xx,v*(b*.5+.176),z+.961,.407,.461,1.845,ivory if i%2==0 else office[6])
     q.box(v*(b*.5+.161),xx,z+.961,.421,.416,1.837,office[3])
   z+=1.373
  q.pillar(.0,.0,z,[(1.43,.0),(.92,3.276),(.317,5.067),(.173,8.673),(.097,10.464)],ivory,10)
 elif rng.random()<.54:
  q.box(0.,0.,z+.733,w*.371,d*.483,1.671,patina)
  q.box(0.,0.,z+1.628,w*.396,d*.496,.091,lit)
  for v in [-1.,1.]:
   q.rod(v*w*.134,.0,z+3.251,.117,4.626,chrome,7)
   q.rod(v*w*.134,.0,z+5.618,.133,.238,beacon,6)
 q.make('Tower',root)
 return root
def skyline():
 color_chart();skylights()
 rng=random.Random(33078)
 tower('FarCrown',21.26,23.68,72.53,713,1,4.91,179.88,True)
 a=[(-36.,20.,58.,14.7,2),(-36.,44.,61.4,16.,1),(-29.,68.,47.6,16.,3),(-31.5,94.,69.,17.,0),(-19.,135.,43.,12.,3),(-39.7,156.,61.3,15.,1),
 (31.37,21.73,47.9,16.9,1),(37.,50.,43.1,22.,3),(31.49,84.,66.,14.,2),(36.7,112.,42.,21.,3),(27.7,131.4,61.8,16.,1),(26.7,167.,54.,20.,2),
 (-11.,159.,34.,13.9,3),(-4.91,210.,53.2,16.8,0)]
 models=[]
 for j,(x,y,h,w,style) in enumerate(a):
  ob=tower('FarEast%02d'%j,w,w*rng.uniform(.826,1.191),h,134+j*79,style,x,y)
  models.append(ob)
 # The long lenses at the intersection need a third plane of movement behind the roofs.
 for f in [-1.,1.]:
  for i in range(3):
   for j in range(-3,7):
    x=f*(54.+i*26.84+rng.uniform(-2.,3.))
    y=j*29.381+rng.uniform(-3.,4.)
    E.prototype(models[rng.randrange(len(models))],(x,y,0.),(0.,0.,rng.uniform(-.096,.096)),(1.138,1.16,rng.uniform(.661,1.638)))
 for yy in [-113.,245.,281.]:
  for xx in range(-5,6):
   E.prototype(models[rng.randrange(len(models))],(xx*26.162,yy+rng.uniform(-4.,4.),0.),scale=rng.uniform(.94,1.35))
 for i in range(4):
  for side in [-1.,1.]:
   E.prototype(models[2*i],(side*(34.+i*.817),-11.-25.*i,.0),scale=.946+.123*i)
 # A covered gallery at the far end keeps every line and reflected beam grounded.
 q=D.Kit()
 for dd in [-96.,191.]:
  q.box(.0,dd,6.89,65.,5.981,13.891,skin[1])
  for j in range(-6,7):
   x=j*4.587
   q.box(x,dd-3.112,2.911,4.541,.256,6.311,mortar[2])
   q.quad(x,dd-3.286,2.492,3.759,4.68,window[j%6])
   q.box(x,dd-3.381,5.71,4.463,.276,.231,office[6])
   for k in range(3):
    q.quad(x+(k-1)*1.36,dd-3.199,9.969,.99,3.116,window[(j+k)%9])
  for h in [6.291,6.839,12.674]:q.box(.0,dd-3.081,h,72.337,.773,.172,gilt)
 q.make('Gallery',E.kit('FarEnd'))