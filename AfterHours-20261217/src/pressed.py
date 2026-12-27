"""Bespoke title type, gilding, laminated card stocks and typographic game ranks.
No court figures. The back uses the game's supplied card artwork.
"""
from atelier import *
from jewels import card,foil,diamond
def inks():
 global paper,ink,merlot,gilt,stock,mid,reveal,ivory
 g=Shader('Engravers’ ivory','ffe9c4',.026,.49,.055)
 uv=g.coord('UV')
 F=g.noise(uv,354,3.2)
 g.p('Base Color',g.mix(g.remap(F,.1,.92),'e0c09a','fffadd'))
 g.p('Specular IOR Level',.23)
 g.bump(F,.17,.00056)
 paper=g.m
 ink=surface('Pacific ink','031321',.083,.417,.16)
 merlot=surface('Carmine ink','930218',.12,.352,.17)
 mid=surface('Wild · midnight lacquer','0b0619',.121,.326,.161)
 gilt=surface('Gold tooling','e6aa39',.67,.306,.163,'ffad23',.132)
 ivory=surface('Enamel','fff1c9',.083,.331,.22,'ffe8b2',.248)
 reveal=surface('Struck gold','ffce5d',.57,.22,.27,'ffc34e',1.62)
 stock,_=foil('Royal Casino • original rose')
def printline(s,x,y,w,m,par,h=.009,font='cinzel',angle=0,depth=.00062,b=.00018,tracking=1.0):
 return text3(s,(x,y,h),.1,m,font,par,(0,0,angle),depth,b,tracking,width=w)
def emblem(loc,r,m,par,angle=0,count=8):
 p=empty('Compass',loc,par,(0,0,angle))
 xy=lambda a,w:(w*cos(a),w*sin(a),0)
 mesh('Polaris',[xy(pi*j/count,(r*(.274 if j%2 else .665 if j%4 else 1))) for j in range(count*2)],[tuple(range(count*2))],m,parent=p)
 return p
def pip(name,loc,r,m,par=None,ang=0):
 p=empty('Suit • '+name,loc,par,(0,0,ang))
 if name in ['heart','spade']:
  vs=[]
  for i in range(72):
   t=-i*tau/72
   vs.append((r*sin(t)**3,r*(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t)+2)/16,0))
  if name=='spade':
   vs=[(x,-y+r*.11,z) for x,y,z in reversed(vs)]
  mesh('Suit',vs,[tuple(range(72))],m,parent=p)
 elif name=='club':
  for i in range(3):
   a=tau*i/3
   cyl('Trefoil',(r*.526*sin(a),r*(.518*cos(a)+.113),0),r*.52,.00026,m,par=p,res=32)
 elif name=='diamond':
  mesh('Lozenge',[(0,1.16*r,0),(-.79*r,0,0),(0,-1.16*r,0),(.79*r,0,0)],[(0,1,2,3)],m,parent=p)
 if name in ['club','spade']:
  mesh('Stem',[(-r*.117,0,.00012),(-r*.154,-r*.588,.00012),(-r*.422,-r*.972,.00012),(r*.422,-r*.972,.00012),(r*.154,-r*.588,.00012),(r*.117,0,.00012)],[tuple(range(6))],m,parent=p)
 return p
def rosette(par,m,center=(0,0,.0094),r=.329,detail=1):
 x0,y0,z=center
 for i in range(2 if detail else 1):
  pts=[]
  for j in range(320):
   a=tau*j/320
   b=r*(1+.078*cos(16*a+pi*i))
   pts.append((x0+b*cos(a),y0+b*sin(a),z))
  tube('Guilloché',pts,r*.0052,m,par,True,res=1)
 for a in [.883,1.13]:
  ring('Annular rule',center,r*a,r*.005,m,par,res=96)
def clone(root,par=None,name=None):
 out=dup(root,root.location.copy(),root.rotation_euler.copy(),par)
 if name:out.name=name
 for c in root.children:clone(c,out)
 return out
def rank(letter='K',suit='heart',w=1.,par=None,style='standard',back=None,simple=False):
 if 'paper' not in globals():inks()
 root=empty('Monogram • '+letter+' / '+suit,parent=par)
 root.scale=(w,)*3
 wild=letter=='JOKER'
 background=mid if wild else paper
 colour=merlot if suit in ['heart','diamond'] else ink
 o=card('Laminated stock',back or stock,1.,root,.012,pale)
 o.data.materials.append(background);o.data.polygons[1].material_index=2
 for ww,hh,rr,b in [(.953,1.397,.045,.0042),(.916,1.36,.037,.0016)]:
  rectwire('Double gilt rule',(0,0,.0068),ww,hh,rr,b,gilt,root)
 if not wild:
  if style!='covert':
   for f in [1,-1]:
    printline(letter,-.338*f,.544*f,.154,colour,root,angle=0 if f>0 else pi)
    pip(suit,(-.34*f,.385*f,.009),.049,colour,root,0 if f>0 else pi)
  for f in [1,-1]:
   pip(suit,(0,.466*f,.009),.09 if style=='covert' else .072,colour,root,0 if f>0 else pi)
   if not simple:
    for j in range(3):
     i=f*(.083+.017*j)
     tube('Cartouche',[(i,f*.445,.009,.12),(i*1.82,f*.556,.009),(i*2.2,f*.62,.009,.2)],.0021,gilt,root,res=1)
  rosette(root,gilt,detail=not simple)
  printline(letter,.0,.005,.407 if letter!='Q' else .394,colour,root,.0105,depth=.0011,b=.0006)
  for f in [1,-1]:
   emblem((f*.345,f*.566,.009),.058,gilt,root)
   if style=='covert':emblem((-f*.345,f*.566,.009),.058,gilt,root)
 else:
  for f in [1,-1]:
   for i in range(5):
    printline(letter[i],-.376*f,(.574-.0852*i)*f,.053 if i!=0 else .035,reveal,root,angle=0 if f>0 else pi,b=.00047)
   emblem((.364*f,.577*f,.009),.062,reveal,root)
  rosette(root,gilt,r=.296)
  for f in [1,-1]:
   e=empty('Fleuron',(0,.162*f,.0097),root,(0,0,0 if f>0 else pi))
   for j in range(13):
    a=(j/12-.5)*1.74
    d=.182+.104*abs(cos(a*5.393))**2+.06*cos(a)
    tube('Ray',[(.067*sin(a),.067*cos(a),0,.3),(d*sin(a),d*cos(a),0,1.)],.0034,gilt,e,res=1)
    cyl('Star',((d+.017)*sin(a),(d+.017)*cos(a),.00061),.008,.001,ivory,par=e,res=12)
   emblem((0,.134,.002),.131,reveal,e)
   diamond('Bloodstone',(0,.134,.004),.043,e)
  rounded('Cartouche',(0,0,.0117),.856,.284,.067,.004,mid,.001,root)
  for f in [-1,1]:
   tube('Cartouche',[(f*-.381,.132*f,.015,.154),(0,f*.132,.015),(.381*f,.132*f,.015,.154)],.0051,gilt,root)
  printline('JOKER',0,.0,.791,ivory,root,.016,depth=.0016,b=.0009,tracking=1.016)
 return root
def rotary(par,copy,w=1.9,h=.433,mat=None,line=None,edge=None,bulbs=False,font='cinzel'):
 # A real square drum on a spindle, with cut-back enclosure.
 root=empty('Departures',parent=par)
 d=w/2
 hold=h*.858
 block('Engine',(0,hold*.728,0),(w+.18,hold*.594,h*1.551),enamel,.064,par=root)
 for i in [-1,1]:
  x=i*(d+.061)
  block('Flank',(x,-.006,0),(.122,h*1.556,h*1.502),mahog,.036,par=root)
  for f in [-1,1]:
   cyl('Spindle',(x,-h*.779,f*h*.558),.028,.028,pale,.005,(pi/2,0,0),root)
   block('Rail',(0,-h*.743,i*h*(.598+.096*f)),(w+.123,.043,.026),edge or gold,.008,par=root)
  block('Visor',(0,0,i*h*.68),(w+.146,h*1.491,h*.282),bronze,.024,par=root)
  block('Trim',(0,-h*.739,i*h*.658),(w+.208,.018,h*.098),edge or gold,.007,par=root)
  if bulbs:
   for j in range(11):
    oval('Signal',((j-5)*w*.086,-h*.766,i*h*.672),.014,warm,root,12)
 rotor=empty('Drum',parent=root)
 block('Roll',(0,0,0),(w-.006,h,h),mat or enamel,.024,par=rotor)
 for j,s in enumerate(copy):
  r=empty('Cell',parent=rotor,rot=(j*pi*.5,0,0))
  block('Gilt field',(0,-.504*h,0),(w*.993,.007,h*.951),mat or enamel,.008,par=r)
  if s:
   text3(s,(0,-h*.533,0),h*.71,line or ivory,font,r,deep=.004,b=.0014,spacing=1.034,width=w*.827)
  else:
   for f in [-1,1]:
    tube('Dash',[(f*.053,-h*.518,0),(f*w*.25,-h*.518,0,.16)],.005,gilt,r)
 return root,rotor
