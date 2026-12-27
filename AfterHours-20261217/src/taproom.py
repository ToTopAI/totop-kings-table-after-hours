"""The Last Turn • fittings, upholstery and brasswork.
Coordinates in this module are measured in metres from the first brass threshold.
"""
from atelier import *
import club as U,grand as G,belle as B,district as D,transfer as E
import walk as W
def duplicate(original,loc,parent,angle=0,scale=1.):
 if type(scale) in [int,float]:scale=(scale,)*3
 o=E.prototype(original,loc,(0.,0.,angle),scale);o.parent=parent
 return o
def materials():
 global art,metal,champ,ivory,soft,ten,blacklead,liquor,glassware,labels,ruby,teal,rim,fine,glaze,shelf,backlight,vinyl
 from jewels import foil
 art=E.element(surface('The classic pack','b83518',.213,.332,.167),group=12)
 metal=E.element(alloy('Brushed bell metal','d59754',.269,.911),e='fd9d35',power=.073)
 champ=E.element(surface('Deco beading','ecb867',.851,.287,.137,'ff983a',.227),power=.147)
 fine=surface('Antique cream','ebdbb6',.296,.277,.163,'ffc674',.116)
 ivory=E.element(surface('Brass-lit lettering','ffda8e',.523,.243,.177,'ffb24b',1.734),power=2.723)
 soft=surface('Amber dimmers','ff9743',.267,.319,.214,'ff8831',1.316)
 ten=surface('Inner burners','ffe6ae',.07,.287,.156,'ffb745',4.191)
 blacklead=surface('Recessed jet','130e18',.249,.329,.174)
 ruby=surface('Red stems','940512',.16,.247,.326,'bc0b13',.13)
 teal=surface('Peacock green','021816',.491,.232,.463,'00785f',.069)
 rim=alloy('Antique rim','cf9448',.193,.857)
 liquor=[E.element(surface('Cellar glass %d'%i,c,.316,.155,.814,e,k),group=17) for i,(c,e,k) in enumerate([
  ('1a0a07','9c3c06',.61),('300604','b8490b',.292),('001714','1b7132',.296),('1e0f0d','fc9c31',.289),('040615','273055',.21),('463c2b','b8964c',.62),('160803','ff5327',.169),('0a0c06','162314',.136)])]
 glassware=E.element(surface('Cut crystal • honey','cba965',.241,.144,.472,'ff9f3d',.292,trans=.814),group=11)
 shelf=E.element(surface('Weathered back bar','38230d',.38,.296,.418,'f17d1b',.178),group=14)
 backlight=E.element(surface('Cabinet pin light','f7b767',.18,.252,.329,'ff9d34',1.021),group=15)
 vinyl=E.element(surface('Cloth in shadow','062c22',.077,.318,.067),group=5)
 glaze=E.element(surface('Mottled wall green','10342d',.384,.396,.228,'0b633b',.049),group=16)
 labels=[bronze,wall,fine,G.greenstone,champ,blacklead,mahog,fine,metal]
 E.element(G.linen,power=.973)
 E.element(wall,group=1,rgb='451707')
 E.element(G.lincoln,rgb='09533d',group=5,rough=.337,metal=.129)
 E.element(mahog,group=1,rgb='481909')
 E.element(G.jasper,rgb='191617',group=4,rough=.164)
def panel(q,x,y,z,w,h,b,m,d=.029):
 for s in (-1,1):
  q.box(x+s*.5*(w-b),y,z,b,d,h,m)
  q.box(x,y,z+s*.5*(h-b),w-b,d,b,m)
def tower(q,x,y,z,scale,seed):
 rng=random.Random(seed)
 h=scale*rng.uniform(.257,.43)
 r=scale*rng.uniform(.033,.061)
 k=rng.choice([8,10,12,14])
 shoulder=rng.uniform(.494,.693)
 pts=[(.846,.0),(1.,.064),(1.,shoulder-.017),(.819,shoulder+.043),(.453,shoulder+.112),(.361,.896),(.481,.921),(.461,.964),(.369,.986)]
 q.pillar(x,y,z,[(p*r,f*h) for p,f in pts],rng.choice(liquor),k,polish=k!=8)
 q.rod(x,y,z+.973*h,r*.473,h*.082,rng.choice([metal,ruby,bronze,blacklead,champ]),k)
 if rng.random()>.104:
  t=.142+.128*rng.random()
  q.rod(x,y,z+.318*h,r*1.019,h*t,rng.choice(labels),k)
  if rng.random()>.32:
   q.rod(x,y,z+h*(.318-t*.5),r*1.033,h*.018,champ,k)
   q.rod(x,y,z+h*(.318+t*.5),r*1.033,h*.018,metal,k)
   q.rod(x,y-r*1.022,z+h*.318,h*.049,.002,rng.choice([bronze,ruby,teal]),7,'Y')
def viewbox(x,y,z,w,h,m):
 q=D.Kit();panel(q,x,y,z,w,h,.042,m)
 panel(q,x,y-.014,z,w-.192,h-.192,.012,metal)
 q.make('Frame')
def cabinet(x0,y0,theta,par,n=3,seed=12,sign=False):
 root=empty('The back bar',(x0,y0,.0),par,(0.,0.,theta))
 q=D.Kit();rng=random.Random(seed)
 span=2.323
 q.box(0,0.,2.036,n*span+.49,.271,4.203,wall)
 for i in range(n):
  mid=span*(i-(n-1)*.5)
  q.box(mid,-.172,1.934,2.219,.112,3.551,G.bois)
  panel(q,mid,-.248,1.921,2.174,3.466,.036,metal)
  q.box(mid,-.242,1.977,2.131,.061,1.989,shelf)
  panel(q,mid,-.296,1.872,2.138,1.941,.036,champ)
  q.slab(mid,-.263,2.781,1.044,G.jasper,28,aspect=.698)
  for r,b,m in [(1.055,.028,bronze),(1.006,.017,champ),(.943,.008,metal),(.884,.008,soft)]:
   q.arc(mid,-.304,2.733,r,b,m,31,aspect=.803)
  D.ironfan(q,mid,-.334,2.762,.941,17,metal,champ,.769)
  if sign and i==int(n//2):
   q.box(mid,-.322,1.788,2.086,.162,1.849,G.greenstone)
   for j in range(2):panel(q,mid,-.421-j*.018,1.789,2.009-j*.091,1.719-j*.113,.017-j*.011,champ)
   q.flower(mid,-.464,2.198,.331,champ,bronze,18)
   text3('KING’S TABLE',(mid,-.489,1.728),.191,ivory,'cinzel',root,width=1.818)
   text3('AFTER HOURS',(mid,-.471,1.434),.066,champ,'cinzel',root,spacing=1.239,width=1.143)
   continue
  for j in range(4):
   z=1.139+j*.547
   q.box(mid,-.302,z-.044,2.124,.473,.091,G.bois)
   q.box(mid,-.546,z-.052,2.123,.019,.021,metal)
   q.box(mid,-.515,z-.113,2.037,.036,.016,soft)
   if j==3:continue
   q.box(mid,-.294,z+.023,2.05,.043,.051,backlight)
   q.box(mid,-.296,z+.427,2.013,.051,.017,ten)
   for point_x in range(6):q.bulb(mid+(point_x-2.5)*.317,-.407,z+.431,.018,ten)
   for k in range(13):
    if rng.random()<.164:continue
    tower(q,mid+(k-6)*.154+rng.uniform(-.012,.012),rng.uniform(-.448,-.397),z,rng.uniform(.853,1.09),rng.randrange(214963))
   q.rod(mid,-.567,z+.13,.008,2.093,metal,6,'X')
  for f in (-1,1):
   xf=mid+f*1.147
   if i==0 or f>0:
    q.box(xf,-.35,1.938,.151,.312,3.94,G.bois)
    q.rod(xf,-.543,2.132,.039,3.41,bronze,12)
    q.rod(xf,-.587,2.132,.011,3.41,champ,8)
    q.pillar(xf,-.682,2.231,[(.091,-.441),(.074,-.372),(.067,.369),(.096,.421)],ten,8)
    for term in [-.454,-.391,.358,.439]:q.rod(xf,-.682,term+2.231,.103,.044,bronze,10)
    for j in range(4):q.rod(xf+.069*cos(j*pi*.5),-.682+.069*sin(j*pi*.5),2.232,.009,.833,metal,7)
 for z,w,h,m in [(3.641,.447,.129,G.cherry),(3.738,.576,.081,bronze),(3.801,.61,.019,metal),(3.954,.48,.267,G.greenstone),(4.092,.681,.066,bronze),(.992,.713,.106,G.cherry),(.173,.736,.131,bronze)]:
  q.box(0.,-.123,z,n*span+.38,w,h,m)
 q.make('Bronze mullions and bottles',root)
 pre=empty('Counters and footrests',parent=root)
 w=n*span+.356
 end=-1.82 if not sign else -1.086
 rounding=.164
 rounded('Carved body',(0.,end,.513),w,.844,rounding,1.028,G.cherry,.01,root)
 for j in range(n*2):
  x=(j+.5-n)*span*.5
  cell=empty('Bar front',(x,end-.437,.504),root)
  block('Facing',(0.,0.,0.),(1.088,.068,.814),G.greenstone,.012,par=cell)
  G.upright('Evergreen',0,-.042,0.,1.037,.741,.012,champ,.021,cell)
  G.upright('Fillet',0,-.042,0.,.943,.649,.006,bronze,.027,cell)
  if j in [0,n*2-1,n-1]:
   qq=D.Kit();D.ironfan(qq,0.,-.067,-.238,.4,12,bronze,metal,1.397);qq.make('Fan',cell)
 rounded('Polished marble',(0.,end,1.054),w+.22,1.036,.211,.115,G.jasper,.019,root)
 for z,r,m in [(.949,.022,soft),(1.07,.017,champ),(1.034,.011,metal),(.093,.032,bronze)]:
  rectwire('Foot moulding',(0.,end,z),w+(.214 if z>.2 else .014),1.039 if z>.2 else .884,.196,r,m,root)
 tube('Footrail',[(-w*.413,end-.713,.253),(w*.413,end-.713,.253)],.021,champ,root,res=2)
 for j in range(5):tube('Support',[((j-2)*w*.197,end-.398,.128),((j-2)*w*.197,end-.703,.27)],.019,metal,root,res=2)
 for s in (-1,1):
  G.shade((s*(w*.5-.328),end-.023,1.113),.894,root)
 for j in range(8):
  x=(j-3.5)*.793;z=1.113
  if j%3==1:continue
  cyl('Coaster',(x,end-.211,z+.007),.099,.014,blacklead,.002,par=root,res=25)
  ring('Rim',(x,end-.211,z+.014),.084,.0025,champ,root,res=22)
  if j%2:continue
  lathe('Lowball',(x,end-.211,z+.014),[(.037,0),(.046,.01),(.051,.12),(.047,.124),(.044,.112),(.037,.03)],glassware,16,par=root,faceted=True)
  cyl('Contents',(x,end-.211,z+.067),.042,.067,liquor[5],par=root,res=14)
  ring('Lip',(x,end-.211,z+.136),.049,.002,fine,root,res=19)
 return root,end

def saloon():
 materials()
 root=E.kit('Saloon',(W.FRONT,0.,.139),(0.,0.,-pi/2))
 q=D.Kit()
 # Full room behind the portico. The glazing remains open all the way to the back bar.
 q.box(0.,7.791,4.317,13.723,15.814,.363,wall)
 q.box(0.,15.742,1.932,13.512,.327,4.924,G.bois)
 for s in (-1,1):
  q.box(s*6.66,7.86,2.13,.383,15.981,4.551,G.cherry)
  q.box(s*6.199,.167,2.082,.714,.289,4.234,G.cherry)
  for y in [1.246,3.192,5.644,8.18,10.717,13.251,15.449]:
   x=s*6.422
   q.box(x,y,2.062,.18,.294,4.118,G.bois)
   for f in (-1,1):q.rod(x-s*.095,y+f*.122,2.132,.018,4.091,metal,8)
   for z,h,m in [(1.084,.036,metal),(3.756,.111,bronze),(3.899,.068,champ),(.114,.091,metal),(.21,.061,bronze)]:
    q.box(x,y,z,.341,.412,h,m)
  # The left arcade carries the gaming rooms.
  for y in [2.467,5.023,7.564,10.139,12.683]:
   if s>0 and 3.<y<12.:continue
   x=s*6.383
   q.box(x,y,1.804,.16,2.193,3.27,glaze)
   for f in [-1.,1.]:
    q.rod(x-s*.093,y+f*1.021,1.875,.018,3.204,metal)
   for z in [.238,1.088,3.46]:q.rod(x-s*.093,y,z,.021,2.087,champ,8,'Y')
   q.rod(x-s*.264,y,2.333,.081,.994,soft,10)
   for z in [1.814,1.936,2.697,2.836]:q.rod(x-s*.264,y,z,.108,.054,bronze,12)
   for j in range(5):
    a=tau*j/5
    q.rod(x-s*.264+.079*cos(a),y+.079*sin(a),2.332,.009,.94,metal,6)
 for k0 in range(4):
  for j in range(3):
   x=(j-1)*4.251;y=1.901+3.841*k0
   q.box(x,y,4.121,4.237,3.786,.163,teal)
   for f in (-1,1):
    q.box(x+f*2.078,y,3.963,.104,3.78,.134,mahog)
    q.box(x,y+f*1.846,3.969,4.133,.133,.147,mahog)
    q.box(x+f*2.018,y,3.987,.032,3.691,.103,champ)
    q.box(x,y+f*1.776,3.966,4.08,.041,.137,champ)
    q.box(x+f*1.87,y,4.027,.019,3.17,.042,metal)
    q.box(x,y+f*1.578,4.026,3.761,.022,.048,metal)
   q.rod(x,y,4.024,.943,.084,G.cherry,42)
   q.rod(x,y,3.993,.877,.069,champ,39)
   q.rod(x,y,3.984,.831,.076,G.jasper,40)
 for left in (-1,1):
  for j in range(3):
   x=left*(.988+.065*j)
   q.box(x,6.904,.003,.012 if j!=1 else .036,13.374,.009,metal if j!=1 else G.greenstone)
 for f in [-1,1]:
  q.box(.0,1.751+f*.649,.004,1.961,.022,.009,metal)
  for x in [-.884,.884]:
   q.box(x,1.753,.004,.013,1.323,.008,metal)
 embellish(root,q)
 q.make('Millwork • saloon',root)
 # Portable chandelier pattern. Stored once per model, referenced at six positions.
 pend=B.palatial((.0,3.671,3.229),1.114,root,3)
 E.mark(pend,'Lustre')
 for x,y,s in [(.0,8.041,.838),(.0,12.6,.977),(-4.174,4.522,.823),(-4.223,9.352,.617),(4.316,1.837,.631),(-4.316,1.837,.574),(4.318,13.37,.69)]:
  duplicate(pend,(x,y,3.257),root,.0,s)
  cyl('Extension',(x,y,3.731),.022,.644,metal,par=root,res=12)
 # Back bar facing the door, with two linked bays to the right.
 br,end=cabinet(.0,15.174,.0,root,3,303,True)
 sr,wallend=cabinet(6.266,7.612,-pi/2,root,4,512)
 stool=None
 for holder,a,positions in [(sr,wallend,[-4.023,-2.927,-1.844,-.632,.49,1.617,2.877,4.079]),(br,end,[-2.393,-1.341,-.456,.471,1.314,2.353])]:
  for x in positions:
   pos=(x,a-1.047,.0)
   if stool is None:
    stool=empty('Bespoke stool',pos,holder);E.mark(stool,'Stool')
    lathe('Stool footing',(0.,0.,.0),[(.236,.009),(.261,.029),(.249,.045),(.147,.07),(.068,.101),(.04,.164),(.033,.526),(.063,.571),(.184,.646),(.263,.683)],metal,32,par=stool)
    ring('Leg rest',(0.,0.,.298),.211,.012,champ,stool,res=30)
    for j in range(4):
     a0=j*tau/4
     tube('Brace',[(0.,0.,.244),(.212*cos(a0),.212*sin(a0),.298)],.012,metal,stool,res=1)
    cyl('Forest leather',(0.,0.,.733),.294,.143,G.lincoln,.046,par=stool,res=42)
    ring('Welting',(0.,0.,.714),.295,.006,champ,stool,res=41)
    for j in range(25):
     c=tau*j/25
     oval('Nail',(.293*cos(c),.293*sin(c),.736),.009,metal,stool,res=6)
   else:duplicate(stool,pos,holder)
 # A real 14-card hand on the side table, visible through the curtains.
 position=(-3.523,4.433,.832)
 t=U.table(position,2.33,root,True);t.scale=(.463,)*3
 lathe('Pedestal',position,[(.416,-.831),(.431,-.779),(.327,-.733),(.201,-.641),(.178,-.306),(.341,-.192),(.48,-.114)],bronze,28,par=root)
 ctop=cyl('Medallion',(position[0],position[1],.836),.161,.005,metal,par=root,res=36)
 mark=cyl('Onyx inlay',(position[0],position[1],.839),.134,.006,teal,par=root,res=36)
 for j in range(14):
  a=-.881+1.762*j/13;z=.837+j*.00088
  o=rounded('Royal card',(position[0]+.751*cos(a),position[1]+.751*sin(a),z),.087,.126,.006,.0023,art,0.,root,(0.,0.,a-pi/2),N=4)
 for j in range(5):
  o=rounded('Stack',(position[0]-.573,position[1]+.376,.838+.003*j),.093,.132,.006,.0027,art if j==4 else fine,0.,root,(0.,0.,.321+.017*j),N=4)
 for s in [-1]:
  rounded('Room rug',(s*4.038,5.038,.009),4.321,5.91,.27,.011,deep,.002,root)
  for i in range(3):rectwire('Brocade piping',(s*4.038,5.038,.013),4.218-.09*i,5.853-.09*i,.249,.008 if i!=1 else .017,champ if i!=1 else G.cherry,root)
 # Cluster of independent curved chairs behind portières.
 chair=G.chair((-4.975,4.379,.02),pi/2,.761,G.lincoln,root)
 E.mark(chair,'ClubChair')
 for x,y,a,k in [(-3.75,5.874,.021,.766),(-3.942,3.12,3.187,.737),(-2.471,5.52,-.853,.713),
 (-3.344,1.416,2.543,.673),(3.377,1.521,-2.516,.663),(-4.886,1.744,-1.912,.633),(5.128,1.486,1.94,.641),
 (-4.972,9.83,1.35,.82),(-3.721,11.248,.0,.796),(-2.72,9.778,-1.46,.75),(-4.786,13.497,1.88,.76),(5.016,13.529,.762,.75)]:
  duplicate(chair,(x,y,.016),root,a,k)
 t2=duplicate(t if 'kt_part' in t else E.mark(t,'GreenBaize'),(-3.713,10.021,.818),root,-.93,.37)
 lathe('Pedestal',(-3.713,10.021,0),[(.32,.01),(.336,.047),(.143,.142),(.127,.582),(.298,.713)],bronze,24,par=root)
 # Cornice and tied drapes. View through the doorway remains completely clear.
 for k0,y in enumerate([2.434,7.441,12.171]):
  valance(root,y,k0)
 for f in [-1,1]:
  for x in [1.223,2.763]:
   tube('Jamb',[(x*f,.251,.002),(x*f,.251,3.855)],.018,champ,root,res=2)
  G.shade((f*4.876,12.131,.86),1.179,root)
  cyl('Lamp stand',(f*4.876,12.131,.432),.274,.86,G.bois,.021,par=root,res=23)
  curtains((f*5.579,14.977,.0),3.473,4.191,deep,root,11,.071,.227)
 for m in P.materials:
  if m.name.startswith('Alabaster') and 'inner' in m.name:E.element(m,e='ffad4b',power=2.146,group=7,rgb='cc8730')
  if 'Peacock baize' in m.name:E.element(m,rgb='02563e',rough=.741,group=5)
  if 'Auburn cushion' in m.name:E.element(m,rgb='561110',rough=.349,group=5)
  if 'Flower prisms' in m.name or 'Pendant' in m.name:E.element(m,e='ffe186',power=.781)
 return root
def valance(parent,y,seed):
 x=-3.792
 pole=empty('Curtained arcade',(x,y,.0),parent)
 cell=D.Kit()
 cell.box(.0,0.,3.723,5.342,.397,.631,G.bois)
 panel(cell,.0,-.211,3.718,5.214,.511,.027,metal)
 D.ironfan(cell,.0,-.274,3.511,.741,17,G.jasper,champ,.517)
 for side in [-1.,1.]:
  x=2.364*side
  cell.pillar(x,.0,.0,[(.187,.0),(.197,.236),(.151,.299),(.123,3.117),(.208,3.317),(.213,3.517)],G.bois,16)
  for i in range(7):
   a=tau*i/7
   cell.rod(x+.132*cos(a),.132*sin(a),1.691,.013,2.808,metal,6)
  for z,h in [(.16,.103),(.236,.042),(.38,.063),(3.112,.081),(3.214,.097),(3.28,.021)]:
   cell.rod(x,0.,z,.194,h,champ if h<.055 else bronze,14)
  tied(pole,x-side*.297,side,seed)
 cell.make('Portal',pole)
def tied(root,cx,f,seed):
 count=88;length=32;verts=[];faces=[]
 for j in range(length+1):
  z=3.438*j/length
  v=z/3.497
  if v>.376:w=.347+1.449*((v-.376)/.624)**1.427
  else:w=.347+.441*((.376-v)/.376)**1.248
  for i in range(count+1):
   u=i/count
   a=u*tau*7.+.583*sin(7.14*u+5.*v+seed)
   d=(.08+.023*cos(u*7.))*(.31+.69*w)*1.14
   y=d*(sin(a)+.24*sin(2.*a+.173)+.08*cos(a*4.113+.763))
   verts.append((cx+f*(.269-w*u),y-.251+.093*sm(.876,1.,v),z))
   if j*i:
    k=j*(count+1)+i;faces.append((k-count-2,k-count-1,k,k-1))
 mesh('Opera velvet',verts,faces,sherry,parent=root,smooth=True)
 for i in range(3):
  a=[(cx+f*(.309-.489*u/16),-.259-.161*sin(pi*u/16),1.391+.031*i-.066*sin(pi*u/16)) for u in range(17)]
  tube('Tie',a,.014,champ,root,res=2)
 tube('Twisted gold',[(cx-f*.116,-.321,1.423),(cx-f*.293,-.386,1.161),(cx-f*.301,-.343,.968)],.013,champ,root)
 lathe('Tassel',(cx-f*.301,-.343,.731),[(.046,.014),(.025,.133),(.041,.156),(.032,.218),(.008,.251)],gold,18,par=root,flutes=6,depth=.11)
def embellish(root,q):
 # Bookmatched wall panels, with engraved rosettes on tramlines.
 rng=random.Random(134431)
 for y in [2.467,5.023,7.564,10.139,12.683]:
  r=empty('Green panels',(-6.285,y,.0),root,(0.,0.,pi/2))
  x=D.Kit()
  for s in [-1,1]:
   x.box(.931*s,-.023,2.248,.016,.013,2.112,bronze)
   x.box(.886*s,-.023,2.248,.006,.009,2.071,metal)
   x.box(.418*s,-.021,2.246,.009,.013,.36,bronze)
   for h in [.293,1.147,3.332]:
    x.box(0.,-.026,h,1.861,.021,.013,bronze)
   for hh in [.914,-.865]:
    z=2.252+hh
    u=-.079 if hh>0 else .079
    for j in range(3):
     x.ray(s*(.841-.069*j),-.04,z,s*(.124-.013*j),z+u*(9.-j),.0034,metal)
     x.ray(s*(.139+.047*j),-.04,z,s*(.071+.021*j),z+u*(8.-j),.0041,bronze)
   x.flower(s*.669,-.039,.682,.121,bronze,metal,9)
   for j in range(5):
    x.box(s*(.372+j*.042),-.031,.682,.017,.033,.393-j*.051,bronze)
  for rad0,m in [(.623,bronze),(.557,champ),(.538,bronze)]:
   x.arc(0.,-.047,2.238,rad0,.006,m,43,hi=tau,aspect=1.378)
  x.flower(0.,-.065,2.238,.421,G.jasper,bronze,14)
  for z in [1.743,2.769]:x.rod(0.,-.099,z,.141,.172,bronze,12,'Y')
  x.make('Inlaid fan',r)
  G.upright('Panel beading',0.,-.03,.654,1.859,.632,.012,bronze,.018,r)
 # Lower the visual weight of the bar by letting light spill onto the floor under the brass footrail.
 for x in [3.543,3.617,3.653]:
  q.box(x,7.633,.005,.011,9.722,.006,champ)
 for h in [1.94,2.014,12.319,12.396]:
  q.box(4.334,h,.004,3.567,.017,.007,metal)
 for j in range(15):
  x=3.517;y=2.313+.759*j
  for s in [-1.,1.]:
   q.face([(x,y,.011),(x+.121*s,y+.058,.011),(x+.183*s,y,.011),(x+.121*s,y-.058,.011)],metal)
 # Shallow, concentric coffers and alternating blades of brass.
 for k0 in range(4):
  for j in range(3):
   x=(j-1)*4.251;y=1.901+3.841*k0
   q.rod(x,y,3.949,.781,.039,G.cherry,56)
   q.rod(x,y,3.934,.697,.037,metal,56)
   q.rod(x,y,3.913,.642,.036,G.greenstone,56)
   for i in range(20):
    a=tau*i/20
    def blade(r,a,z):return (x+cos(a)*r,y+sin(a)*r,z)
    q.face([blade(.127,a,3.89),blade(.477,a+.086,3.89),blade(.651,a,3.89),blade(.46,a-.103,3.89)],bronze if i%2 else metal)
   for s in (-1.,1.):
    q.box(x+s*1.961,y,4.004,.029,3.494,.018,soft)
    q.box(x,y+s*1.709,4.004,3.921,.031,.018,soft)
    for f in (-1.,1.):
     a=x+s*1.69;b=y+1.425*f
     q.rod(a,b,4.012,.216,.063,bronze,16)
     q.rod(a,b,3.981,.165,.043,blacklead,16)
     q.rod(a,b,3.969,.091,.057,champ,10)
 # Low, rounded upholstered rail along a wall and a series of low stem pieces.
 pos=[(-3.269,14.081,1.117,.817),(3.272,14.088,1.117,.794),(4.562,4.037,1.114,.86),
 (4.556,10.961,1.114,.741),(-3.527,10.114,.832,.941),(4.884,12.132,.869,.898),(-4.872,12.143,.864,.897)]
 prototype=None
 for num,(x,y,z,sc) in enumerate(pos[:5]):
  if not prototype:
   prototype=empty('Roses',(x,y,z),root)
   E.mark(prototype,'Roses')
   prototype.scale=(sc,)*3
   nosegay(prototype)
  else:duplicate(prototype,(x,y,z),root,num*1.113,sc)
 # One brass-ringed service tray on the nearer end. Automatic bar lamps leave a circular spot on its edge.
 q.rod(4.299,4.866,1.121,.184,.017,G.greenstone,38)
 for i in range(3):
  a=2.09*i;x=4.301+.071*cos(a);y=4.869+.071*sin(a)
  q.pillar(x,y,1.133,[(.037,.0),(.039,.006),(.007,.013),(.005,.124),(.049,.151),(.061,.184),(.049,.228)],glassware,13,polish=False)
  q.rod(x,y,1.272,.016,.031,champ,12)
 ring('Tray rim',(4.299,4.866,1.131),.184,.007,metal,root,res=46)
 for j in range(23):
  y=3.25+.427*j
  if j%4:continue
  x=3.989
  q.rod(x,y,1.118,.074,.009,metal,24)
  q.rod(x,y,1.135,.051,.023,bronze,20)
  q.rod(x,y,1.19,.043,.096,glassware,11)
  q.rod(x,y,1.206,.029,.089,soft,11)
def nosegay(p):
 q=D.Kit();rng=random.Random(906)
 q.pillar(0.,0.,0.,[(.097,0.),(.126,.043),(.097,.067),(.087,.134),(.14,.269),(.132,.272),(.116,.183)],metal,30)
 for z,r in [(.053,.122),(.112,.09),(.241,.135),(.272,.144)]:
  ring('Collar',(0.,0.,z),r,.006,champ,p,res=28)
 leaf=surface('Fern','194a29',.046,.491,.188,'184428',.093)
 petals=[surface('Petals '+str(i),c,.113,.433,.084,c,.204) for i,c in enumerate(['a20525','9a0313','d31526','8e0317','d53247','78122a'])]
 for i in range(27):
  a=2.4*i;r=.237*sqrt((i+.5)/27);x=cos(a)*r;y=sin(a)*r
  z=.631-.228*(r/.24)**2+rng.uniform(-.033,.054)
  m=rng.choice(petals)
  for j in range(9):
   t=a+j*2.399
   u=j/9.;l=.022+.073*u
   def v(d,k,h):return (x+l*k*cos(t+d),y+l*k*sin(t+d),z+h*(1.-.47*u))
   q.face([v(.0,.127,-.046),v(.824,.811,.042),v(.139,1.,.064),v(-.693,.814,.043)],m)
  q.pillar(x,y,z,[(.038,-.039),(.044,.007),(.021,.039),(.004,.05)],rng.choice(petals),7)
  tube('Stem',[(x*.16,y*.16,.157),(x*.57,y*.57,.355),(x,y,z)],.004,leaf,p,res=1)
  s=.342+.089*rng.random()
  def v(k,d,h):return (s*k*cos(a+d),s*k*sin(a+d),.324+h)
  q.face([v(.1,.0,-.041),v(.72,.239,.062),v(1.,.0,.117),v(.712,-.231,.079)],leaf)
 q.make('Flowers',p)