"""Nocturne 14 • a steel touring saloon for the street. Measured in metres, +Y is the direction of travel.
The same four independently animated wheel pivots carry all body finishes.
"""
from atelier import *
import numpy as np
import district as D,transfer as E,walk as W
AXLES=(-1.398,1.421)
RADIUS=.341
def materials():
 global body,glass1,alum,chrome,steel,chrome2,piano,amber,red,sidelight,frost,amber2,rubber,matte,tread,headcore,ref1,cast,meshmat
 body=E.element(surface('Oxford • base coat','471021',.624,.178,.936),group=8)
 glass1=E.element(surface('Smoked glass','050d17',.648,.084,.637),group=9)
 alum=alloy('Bright alloy','e5e2d7',.229,.881)
 chrome=surface('Narrow chrome','c8d5df',.932,.135,.462,'80a3c0',.033)
 chrome2=surface('Antique aluminium','8d846e',.834,.256,.312,'cd7f39',.047)
 steel=alloy('Satin grey','2d3340',.28,.813)
 piano=surface('Polished black','050610',.513,.176,.483)
 matte=surface('Underbody','07090b',.172,.467,.137)
 meshmat=surface('Radiator','030405',.314,.298,.172)
 rubber=surface('Sidewalls','101116',.051,.616,.104)
 tread=surface('Rain treads','161822',.12,.396,.149)
 red=surface('Tail lights','ae011a',.323,.211,.431,'ff0414',5.894)
 frost=surface('Arc lamps','d4e1fb',.312,.159,.34,'bde5ff',5.416)
 headcore=surface('Dipped beams','fff1dc',.347,.103,.48,'fff2df',9.431)
 sidelight=surface('Parking','67111f',.412,.231,.438,'fd151c',1.786)
 amber=surface('Bulb lenses','ff9237',.364,.151,.471,'ff8018',2.579)
 amber2=surface('Old engines','bf621a',.359,.244,.136)
 ref1=alloy('Machined alloy','959aa1',.226,.969)
 cast=surface('Carbon discs','292a31',.471,.379,.063)
class Curve:
 def __init__(self,values):
  vals=np.array(values);x=vals[:,0];y=vals[:,1:];dx=np.diff(x);m=np.diff(y,axis=0)/dx[:,None]
  deriv=np.zeros_like(y);deriv[0]=m[0];deriv[-1]=m[-1]
  for i in range(1,len(x)-1):
   a=m[i-1];b=m[i];k=a*b>0.
   deriv[i,k]=2.*a[k]*b[k]/(a[k]+b[k])
  self.x=x;self.y=y;self.d=deriv
 def __call__(self,t):
  j=min(len(self.x)-2,max(0,int(np.searchsorted(self.x,t))-1))
  h=self.x[j+1]-self.x[j];u=clamp((t-self.x[j])/h)
  return self.y[j]*(1.+2.*u)*(1.-u)**2+self.y[j+1]*u*u*(3.-2.*u)+self.d[j]*u*(1.-u)**2*h+self.d[j+1]*(u-1.)*u*u*h
hood=Curve([(-2.48,.817,.788,.714),(-2.411,.89,.843,.79),(-2.242,.941,.902,.836),(-1.869,.953,.938,.861),(-1.53,.956,.963,.881),(-1.17,.941,.952,.854),(-.728,.919,.936,.837),(.0,.896,.927,.814),(.869,.876,.938,.804),(1.392,.873,.96,.819),(1.86,.822,.938,.771),(2.314,.768,.891,.716),(2.467,.715,.836,.651),(2.491,.688,.737,.61)])
roof=Curve([(-1.892,.944,.741),(-1.711,1.051,.751),(-1.069,1.389,.668),(-.777,1.467,.636),(-.193,1.507,.613),(.303,1.467,.607),(.521,1.386,.612),(.844,1.179,.711),(1.121,.957,.774),(1.268,.852,.789)])
def arch(y):
 dist=min(abs(y-x)for x in AXLES)
 if dist<.384:return .341+sqrt(.384**2-dist**2)
 return .159+.182*(1.-sm(.384,.427,dist))
def quilt(name,rows,m,par,reverse=False):
 v=[];f=[]
 k0=len(rows[0])
 for j,row in enumerate(rows):
  for i,point in enumerate(row):
   v.append(point)
   if j and i:
    k=j*k0+i;faces=(k-k0-1,k-k0,k,k-1)
    f.append(faces[::-1] if reverse else faces)
 return mesh(name,v,f,m,parent=par,smooth=True)
def hoodz(y,u):
 cz,w,h=hood(y)
 return (cz-(cz-h)*abs(u)**3.3+(.011*exp(-((abs(u)-.719)/.08)**2))*(sm(1.,1.43,y)+1.-sm(-1.5,-1.159,y)))
def pane(y,u):
 h,t=roof(y);z,w,shoulder=hood(y)
 return t*u,y,h-.059*abs(u)**3-.024*abs(u)**8
def edge(y,f,v):
 z,w,st=hood(y)
 x,_,top=pane(y,1.)
 base=hoodz(y,.924)
 g=.008*sin(v*pi)+.041*sin(v*pi*.761)
 return (f*mix(x,w*.919,v)+f*g,.0+y,mix(top,base,v))
def saloon(par):
 ys=sorted(set(list(np.linspace(-2.48,2.491,111))+[a+b for a in AXLES for b in [-.433,-.422,-.397,-.384,-.381,-.375,.375,.381,.384,.397,.422,.433]]))
 quilt('Pressed bonnet',[[(hood(y)[1]*u,y,hoodz(y,u))for u in np.linspace(-1.,1.,41)]for y in ys],body,par)
 block('Undertray',(0,.021,.278),(1.524,4.763,.238),matte,.088,par=par)
 for f in (-1.,1.):
  rows=[]
  for y in ys:
   z,w,h=hood(y);bottom=arch(y)
   row=[]
   for a,x in [(0.,1.),(.051,1.013),(.22,1.023),(.25,1.024),(.27,1.015),(.59,1.014),(.811,1.005),(.94,.981),(1.,.963)]:
    row.append((f*x*w,y,mix(h,bottom,a)))
   rows.append(row)
  quilt('Sculpted flank',rows,body,par,reverse=f<0)
  for fender in AXLES:
   for r,r0,w0,m in [(.394,.012,1.012,body),(.385,.007,1.,steel),(.374,.016,.937,matte)]:
    points=[]
    for theta in np.linspace(-.091,pi+.091,45):
     y=fender+cos(theta)*r
     x=hood(y)[1]*w0
     points.append((f*x,y,.341+r*sin(theta)))
    tube('Arch',points,r0,m,par,res=1)
   cyl('Wheel well',(f*.651,fender,.354),.36,.251,matte,rot=(0,pi*.5,0),par=par,res=37)
  for amount,tick,m in [(.055,.0084,chrome),(.077,.005,piano),(.874,.006,chrome2)]:
   line=[]
   ys0=ys if amount<.1 else np.linspace(-.961,.981,39)
   for y in ys0:
    z,w,h=hood(y)
    line.append((f*w*(1.018 if amount<.1 else 1.008),y,h-.657*amount))
   tube('Shadow line',line,tick,m,par,res=1)
  for a in [-1.,1.]:
   top=.848 if a<0 else .817
   yy=-.833 if a<0 else .201
   line=[]
   for u in np.linspace(.0,1.,23):
    y=yy+.061*sin(pi*u)
    z,w,h=hood(y)
    line.append((f*(w*(1.019-.01*sm(.717,.976,u))),y,top-.611*u))
   tube('Coach joint',line,.0042,matte,par,res=1)
   block('Door pull',(f*.962,yy+.193,.719),(.029,.177,.031),chrome,.014,par=par)
   block('Inset',(f*.955,yy+.193,.713),(.014,.204,.049),piano,.005,par=par)
  for y in [-1.979,1.968]:
   oval('Sidelight',(f*.961,y,.538),(.018,.124,.029),amber if y>0 else sidelight,par,res=12)
  block('Sill',(f*.901,.013,.19),(.117,2.03,.119),body,.048,par=par)
  block('Lower chrome',(f*.967,.0,.171),(.023,1.971,.019),chrome,.008,par=par)
  for y0,y1 in [(-1.892,-1.604),(-1.604,-1.032),(-1.032,.097),(.097,.19),(.19,1.021),(1.021,1.242)]:
   m=glass1 if y0 in [-1.604,-1.032,.19] else body if y0!=.097 else piano
   grid=[]
   for y in np.linspace(y0,y1,19):
    grid.append([edge(y,f,t) for t in np.linspace(0,1,10)])
   quilt('Side glass',grid,m,par,reverse=f<0)
   if m==glass1:
    for v in [0.,.981]:
     tube('Window channel',[edge(y,f,v)for y in np.linspace(y0,y1,26)],.0132,chrome,par,res=2)
    for y in [y0,y1]:
     tube('Door pillar',[edge(y,f,u)for u in np.linspace(.0,.96,12)],.021,piano,par,res=2)
     if y>.92 or y<-.991:tube('A pillar',[edge(y,f,u)for u in np.linspace(.0,1.,12)],.03,body,par,res=2)
  # Door mirror, foot and marker.
  tube('Mirror stem',[(f*.783,.846,.917),(f*.971,.807,.992)],.033,steel,par,res=2)
  oval('Mirror shell',(f*.981,.786,1.023),(.142,.091,.073),body,par,res=20)
  oval('Glass face',(f*.982,.728,1.022),(.119,.023,.056),glass1,par,res=17)
  oval('Blinker',(f*1.038,.857,1.027),(.056,.013,.009),amber,par,res=13)
  tube('Window bead',[edge(y,f,.985)for y in np.linspace(-1.84,1.217,55)],.012,chrome,par,res=2)
 for start,end,m in [(-1.892,-1.787,body),(-1.787,-1.042,glass1),(-1.042,.513,body),(.513,1.174,glass1),(1.174,1.268,body)]:
  yy=np.linspace(start,end,19)
  quilt('Touring roof',[[pane(y,u)for u in np.linspace(-1.,1.,29)]for y in yy],m,par)
  if m==glass1:
   for f in [-1.,1.]:
    tube('Windshield bead',[pane(y,f)for y in yy],.026,body,par,res=2)
   for y in [start,end]:
    tube('Rubber seal',[pane(y,u)for u in np.linspace(-1.,1.,29)],.014,piano,par,res=2)
 for s in [-1,1]:
  y=1.151
  tube('Rain sweep',[pane(y-.012*j,s*.041+j*.074-.531+s*.371)for j in range(9)],.009,matte,par,res=1)
 for f in [-1.,1.]:
  tube('Pressed seam',[(f*hood(y)[1]*.671,y,hoodz(y,.671)+.002)for y in np.linspace(1.134,2.469,23)],.003,piano,par,res=1)
 for f in (-1.,1.):
  y=2.394 if f>0 else -2.393
  block('Bumper beam',(0.,y,.399),(1.717,.178,.438),body,.077,par=par)
  block('Belt',(0.,y,.572 if f>0 else .637),(1.739,.174,.247 if f>0 else .443),piano,.076,par=par)
  for z0,r,tint in [(.177,.062,matte),(.232,.042,body),(.419,.032,chrome)]:
   block('Wraparound',(0.,y+f*.014,z0),(1.819,.218,r),tint,r*.473,par=par)
 # Billet grille, small emblem and projector optics.
 block('Radiator recess',(0.,2.488,.523),(.743,.061,.367),chrome,.049,par=par)
 block('Radiator core',(0.,2.519,.523),(.709,.029,.349),meshmat,.014,par=par)
 for i in range(-9,10):
  block('Fins',(i*.035,2.543,.523),(.011,.018,.314 if abs(i)<9 else .263),chrome2,.004,par=par)
 for f in (-1.,1.):
  for j in range(2):
   x=f*(.513+.222*j)
   cyl('Projector bezel',(x,2.48,.586),.106,.088,chrome,.006,rot=(pi/2,0,0),par=par,res=24)
   cyl('Headlamp',(x,2.529,.586),.093,.016,headcore if j else frost,.006,rot=(pi/2,0,0),par=par,res=25)
   ring('Chrome roundel',(x,2.544,.586),.091,.008,alum,par,(pi/2,0,0),res=36)
   oval('Optic',(x,2.562,.586),(.065,.039,.065),frost if j else headcore,par,res=12)
  block('Signal',(f*.676,2.497,.317),(.237,.039,.059),amber,.016,par=par)
  block('Wrap lens',(f*.621,-2.49,.611),(.436,.044,.159),sidelight,.019,par=par)
  for j in range(3):
   block('Ruby lens',(f*.623,-2.522,.611+(j-1)*.052),(.403,.042,.023),red,.011,par=par)
  for j in range(4):
   block('Tail flutes',(f*(.438+.126*j),-2.536,.613),(.011,.007,.149),chrome2,.003,par=par)
  cyl('Exhaust tip',(f*.643,-2.432,.154),.052,.196,chrome,rot=(pi/2,0,0),par=par,res=23)
  cyl('Exhaust',(f*.643,-2.537,.154),.041,.024,matte,rot=(pi/2,0,0),par=par,res=23)
 block('Plate holder',(.0,-2.493,.539),(.483,.048,.184),alum,.017,par=par)
 block('Black registration',(.0,-2.526,.539),(.466,.026,.169),piano,.012,par=par)
 text3('KT  014',(.0,-2.543,.54),.097,alum,'cinzel',par,deep=.002,b=.0004,width=.351)
 block('Rear red line',(.0,-1.679,1.028),(.36,.026,.024),red,.003,par=par)
 block('Deck lip',(0.,-2.391,.893),(1.65,.069,.061),body,.026,par=par)
 ring('Emblem',(.0,2.571,.551),.057,.009,chrome,par,(pi/2,0,0),res=28)
 cyl('Enamel jewel',(.0,2.566,.551),.048,.026,chrome2,rot=(pi/2,0,0),par=par,res=16)

def wheels():
 for i,f in enumerate([-1.,1.]):
  for j,y in enumerate(AXLES):
   root=E.kit('Wheel'+str(i*2+j),(f*.857,y,RADIUS))
   hub=empty('Hub',parent=root,rot=(0.,pi*f*.5,.0))
   # Tyre cross-section with two separate tread compounds.
   lathe('Rubber',(0.,0.,0.),[(.244,-.127),(.274,-.129),(.303,-.122),(.326,-.093),(.335,-.068),(.336,.074),(.326,.096),(.301,.109),(.247,.117),(.227,.106)],rubber,56,par=hub,cap=False)
   for z,w in [(-.077,.043),(-.021,.037),(.029,.034),(.071,.032)]:
    cyl('Grip',(0.,0.,z),.341,w,tread,.004,par=hub,res=52)
   for r,m in [(.323,tread),(.302,steel),(.276,rubber),(.247,alum),(.231,chrome),(.194,steel)]:
    ring('Face trim',(0.,0.,.109),r,.004,m,hub,res=42)
   cyl('Rim',(0.,0.,.054),.23,.077,piano,.009,par=hub,res=46)
   cyl('Brake disc',(0.,0.,.087),.184,.031,cast,.006,par=hub,res=40)
   block('Calliper',(.114,.0,.097),(.074,.159,.03),amber2,.014,par=hub)
   for k0 in range(12):
    a=k0*tau/12;c=cos(a);s=sin(a)
    for f0 in [-1.,1.]:
     u=a+.091*f0
     pts=[(.045*c,.045*s,.127),(.109*c,.109*s,.121),(.224*cos(u),.224*sin(u),.114)]
     tube('Split spoke',pts,.008 if f0<0 else .012,alum,hub,res=1)
   cyl('Hub cap',(0.,0.,.109),.078,.036,chrome2,.01,par=hub,res=29)
   cyl('Enamel',(0.,0.,.132),.039,.011,piano,.004,par=hub,res=24)
   for k0 in range(6):
    a=k0*tau/6
    cyl('Wheel bolt',(.056*cos(a),.056*sin(a),.131),.008,.018,chrome,par=hub,res=6)
def build():
 materials()
 hub=E.kit('Car')
 saloon(hub);wheels()
