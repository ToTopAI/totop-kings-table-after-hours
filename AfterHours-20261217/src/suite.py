from atelier import *
from jewels import foil,card,flourish,diamond
# Suite 07. Dark walnut wainscoting, patinated lever, hotel hanger.
def leather(name,base,high):
 g=Shader(name,base,0,.47,.13)
 v=g.coord();s=g.noise(v,6.4,5,.1);fine=g.noise(v,176,3)
 g.p('Base Color',g.mix(g.remap(s,.16,.87),base,high))
 g.bump(fine,.32,.004);g.p('Roughness',g.remap(fine,.22,.8,.38,.63))
 return g.m
def door(low=False):
 stage_world(.123)
 rosewood=lacquer('Broad Honduras mahogany','1a090c','5c2217',(6.5,4.12,.56),.38)
 trim=lacquer('Ebonised cherry','0a0409','291718',(6.,6.,.5),.37)
 for i,(x,w) in enumerate([(0.,3.4),(-3.34,3.28),(3.34,3.28)]):
  block('Slab',(x,.16,3.82),(w,.28,7.32),rosewood,.021)
  for z,h in [(1.31,1.67),(4.93,4.84)]:
   for dep,offset,mat,b in [(-.027,.287,trim,.042),(-.046,.335,bronze,.012),(-.055,.358,gold,.006),(-.036,.39,trim,.021),(-.048,.49,trim,.026),(-.057,.543,bronze,.01)]:
    rectwire('Raised panel',(x,dep,z),w-offset,h-(offset-.26),.041,b,mat,rot=(pi/2,0,0))
   block('Inset',(x,-.023,z),(w-.55,.082,h-.3),wall,.058)
  for f in [-1,1]:
   block('Door stile',(x+f*(w*.5-.08),-.014,3.81),(.062,.11,7.28),trim,.012)
   block('Edge brass',(x+f*(w*.5-.08),-.064,3.81),(.012,.011,7.25),gold,.003)
  block('Kickplate',(x,-.029,.26),(w-.016,.115,.2),bronze,.012)
  block('Gleam',(x,-.091,.313),(w-.019,.014,.013),pale)
  for f in range(5):
   cyl('Fastener',(x+(f-2)*.718,-.09,.238),.019,.008,gold,.002,(pi/2,0,0),res=16)
 for f in [-1,1]:
  block('Jamb',(f*1.76,-.172,3.65),(.18,.4,7.37),wall,.024)
  block('Edge',(f*1.735,-.378,3.65),(.027,.015,7.28),gold,.005)
  if not low:
   lamp((f*1.876,-.57,3.57),1.76)
   point('Honey lamp',(f*1.54,-.69,3.57),38,'ffaf4a',.24)
 block('Gap light',(0,.56,.24),(5.35,.046,.48),lightbulb)
 area('Gleam through door',(0,.49,.081),(0,-1.6,0),65,'ffac47',3.42,.104)
def doorlight(target=(0,0,3.3)):
 x,y,z=target
 area('Warm transom',(-1.63,-1.43,z+.99),target,64,'ffb467',.47,1.94)
 area('Teal return',(2.15,-1.48,z+.58),target,77,'70c6ff',.64,2.63)
 area('Downlight',(.18,-.85,z+2.43),target,28,'ffd794',1.19,.62)
 area('Bounce',(-.1,-3.33,z-.065),target,21,'ffd9ac',1.45,1.7)
 area('Low bounce',(-1.17,-1.83,z-1.43),target,37,'ef7341',.46,2.36)
def knob():
 loc=empty('Reeded brass escutcheon',(.53,-.079,4.28),rot=(pi/2,0,0))
 for r,z,d,m in [(.322,.05,.064,bronze),(.307,.1,.044,gold),(.273,.12,.035,enamel),(.22,.139,.05,bronze)]:
  cyl('Brass backplate',(0,0,z),r,d,m,.014,par=loc,res=80)
 for r,v in [(.301,.125),(.252,.143),(.2,.166)]:
  ring('Fillet',(0,0,v),r,.008,pale,loc)
 for a in range(4):
  cyl('Screw',(.262*sin(a*pi*.5),.262*cos(a*pi*.5),.149),.014,.01,gold,.004,par=loc)
 lathe('Door knob',(0,0,0),[(.212,.135),(.19,.178),(.149,.206),(.093,.231),(.088,.26),(.088,.43),(.11,.447),(.13,.46),(.135,.475),(.11,.499),(.117,.52),(.164,.539),(.182,.56),(.216,.63),(.239,.68),(.232,.727),(.199,.754),(.166,.781),(.103,.8),(.068,.807)],gold,96,par=loc,flutes=18,depth=.018)
 for r,z,d in [(.116,.458,.012),(.123,.519,.014),(.232,.646,.009),(.238,.685,.007),(.199,.763,.011),(.146,.79,.009),(.062,.808,.009)]:
  ring('Fine brass turn',(0,0,z),r,d,pale,loc)
 return loc
def hanger(loc):
 obj=empty('Do not disturb swivel',(0,0,.35),loc)
 wine=leather('Oxblood leather','320511','930d1d')
 # Shaped loop, seam edging, blind emboss and genuine metal edges
 for r,b,m in [(.291,.112,wine),(.395,.008,gold),(.194,.009,pale),(.36,.003,pale)]:
  ring('Handle loop',(0,-.13,0),r,b,m,obj)
 for s in (-1,1):
  block('Tab',(s*.237,-.399,.045),(.21,.378,.079),wine,.027,par=obj)
  cyl('Gold stud',(s*.237,-.359,.083),.035,.016,pale,.006,par=obj)
 cardY=-1.248
 rounded('Hanger gilded trim',(0,cardY,.087),1.31,1.694,.158,.087,gold,.014,obj)
 rounded('Embossed leather',(0,cardY,.123),1.279,1.663,.14,.063,wine,.018,obj)
 rectwire('Edge',(0,cardY,.158),1.201,1.575,.094,.006,gold,obj)
 rectwire('Edge',(0,cardY,.158),1.158,1.532,.081,.002,pale,obj)
 for sx,sy in corners(1.188,1.564,.085,N=6)[::3]:
  oval('Impression',(sx,cardY+sy,.154),.007,pale,obj,10)
 for i in range(44):
  for d in [-1,1]:
   if i<32: block('Stitch',(d*.607,cardY+(i-15.5)*.043,.154),(.005,.024,.003),bronze,.001,par=obj)
   if i<24: block('Stitch',((i-11.5)*.043,cardY+d*.798,.155),(.024,.005,.003),bronze,.001,par=obj)
 artfan((0,-.944,.16),.351,obj,pale).rotation_euler.x=-pi/2
 text3('DO NOT',(0,-1.133,.16),.23,pale,'cinzel',obj,(0,0,0),.006,.0016,1.1,width=.859)
 text3('DISTURB',(0,-1.397,.163),.25,pale,'cinzel',obj,(0,0,0),.006,.0016,1.025,width=.992)
 for s in (-1,1):
  tube('Line',[(s*.058,-1.615,.16),(s*.41,-1.615,.16,.065)],.006,pale,obj)
 diamond('Tiny ruby',(0,-1.615,.161),.031,obj)
 text3("KING’S TABLE",(0,-1.791,.16),.13,pale,'cinzel',obj,(0,0,0),.002,.0008,1.22,width=.79)
 return obj
def shake(t,beats,rate=12.,d=6.5,phase=0):
 return sum(power*exp(-d*(t-pos))*sin(rate*(t-pos)+phase) for pos,power in beats if t>=pos)
def suiteseen(tag,small=False):
 beats=[(-.13,.98),(.28,1.1),(.84,1.3),(1.34,1.37),(1.77,1.5),(2.18,1.85),(2.46,.8)]
 if small:beats=[(-.08,1.1),(.17,1.44),(.386,1.4),(.564,1.56),(.712,1.98)]
 door();doorlight((.48,-.31,3.35))
 loc=knob();obj=hanger(loc)
 def move(t):
  e=sm(-.33,2.62,t)
  hop=shake(t,beats,13.,4.46);bang=shake(t,beats,41.,13.)
  obj.rotation_euler.z=.085*cos(4.53*t)+.13*hop
  obj.rotation_euler.x=-.025-.061*abs(bang)-.037*abs(hop)
  obj.location.y=.015*bang;obj.rotation_euler.y=.036*hop
  k(obj,'rotation_euler','location')
  eye=(1.98-1.94*e,-5.09+.62*e,3.61+.53*e)
  if small:
   eye=(-.63+1.83*sm(-.36,1.31,t),-4.32+.77*t,3.65+.22*t)
  roll=4.8-7*e+1.24*bang if not small else -9+7*t+bang
  aim=(.51+.023*bang,-.54,3.421-.106*e+.023*bang)
  if small:aim=(.535+bang*.026,-.55,3.11+.097*t+.037*bang)
  lens(eye,aim,40.7 if not small else 37,.224,(.53,-.55,3.2),roll=roll)
 animate(1.03 if small else 2.5,move)
def suite_knock():suiteseen(1)
def suite_rattle():suiteseen(2,True)
def satin():
 g=Shader('Duchess satin','b10522',.28,.268,.15)
 v=g.coord('UV');x,y,z=g.split(v)
 n=g.noise(g.vec('MULTIPLY',v,(22.,.9,1.)),46,3)
 g.bump(n,.192,.00074)
 g.p('Base Color',g.mix(n,'67020f','ef0227'));g.p('Anisotropic',.68) if g.bs.inputs.get('Anisotropic') else g.p('Anisotropic IOR Level',.68)
 g.p('Sheen Weight',.34);g.p('Sheen Tint',color('ff244f'));return g.m
def redribbon(duration):
 N=136;cols=[-.5,-.483,-.459,-.445,-.381,-.269,-.118,0,.118,.269,.381,.445,.459,.483,.5];M=len(cols)
 uv=[(f+.5,j/N) for j in range(N+1) for f in cols]
 def positions(t):
  out=[]
  p1=sm(-.06,.58,t);p2=sm(.74,1.15,t);p3=sm(1.36,2.24,t);travel=-2.76+.346*p1+.47*p2+2.79*p3
  for i in range(N+1):
   u=i/N
   y0=travel+4.32*u
   a0=1-sm(-.85,-.14,y0)
   xc=.03+.37*sin(u*10.8+1.9-.31*t)*(.56+.44*a0)+.137*cos(y0*2.62+t*2)*a0
   zc=.021+a0*(.038+.07*(.5+.5*cos(10.1*y0+3.6*t))**2+.222*(.5+.5*sin(8.7*y0+t*4))**4)
   zc+=.155*sm(.09,.0,u)*a0*abs(sin(4.6*t-2.3*y0))
   angle=a0*(.65*sin(7.14*y0+4*t)+.336*cos(17*u+9*t))
   for f in cols:
    dx=.38*f
    y=y0+max(0.,1.-i/2)*.151*(.5-abs(f))
    x=xc+dx*cos(angle)
    z=zc+dx*sin(angle)+.026*(f*2)**2*abs(cos(angle))+.019*a0*sin(f*6+t*8+y)
    out.append((x,y,max(.008,z)))
  return out
 faces=[(i*M+j,i*M+j+1,(i+1)*M+j+1,(i+1)*M+j) for i in range(N) for j in range(M-1)]
 obj=mesh('Silk tug',positions(0),faces,satin(),smooth=True,uv=uv)
 obj.data.materials.append(gold)
 for i,f in enumerate(obj.data.polygons):
  if (i%(M-1)) in [1,M-3]:f.material_index=1
 deformation(obj,positions,duration,step=1,label='Ribbon')
 mod=obj.modifiers.new('Silken thread','SUBSURF');mod.render_levels=1;mod.levels=1
 mod=obj.modifiers.new('Thickness','SOLIDIFY');mod.thickness=.004
 return obj
def foyer():
 door(True)
 # A parquet entryway. Irregular short planks with real bevels and a narrow reflected slit of light.
 colors=[('110911','74341c'),('180a0d','6a2813'),('0b050c','4a2317'),('210d08','773520')]
 mats=[lacquer('French walnut',a,b,(3.9,.16,4.4),.3) for a,b in colors]
 for i in range(-6,7):
  for j in range(-1,2):
   y=-1.2-3.72*j+(i%3-1)*1.152
   block('Parquet',(i*.59,y,-.061),(.588,3.72,.12),mats[(i*3+j*7)%4],.009,segments=2)
 area('Strip rising from floor',(-2.09,-1.04,.36),(0,-1.6,.14),31,'ffb876',.12,2.3)
 area('Moonlight on satin',(2.43,-1.64,1.98),(0,-1.29,0),54,'77adfc',1.4,1.5)
 area('Silk shine',(-.24,-1.62,2.8),(0,-1.12,0),33,'ffe6c1',2.1,.92)
 area('Sliver of light',(1.37,-.51,.24),(0,-1.4,.3),12,'ffba66',.24,.63)
def suite_ribbon():
 foyer()
 redribbon(2.4)
 def move(t):
  k=sm(-.5,2.35,t);u=sm(1.38,2.35,t)
  lens((.72-.74*k,-4.59+.87*k,2.27-1.23*k),(.14-.13*k,-1.55+.8*u,.049+.104*u),40.+2.3*k,.5,(0,-1.67+1.47*u,.12),roll=-5.1+6*k)
 animate(2.4,move)
def suite_keyhole():
 stage_world(.26)
 knobPar=empty('Keyhole escutcheon',(0,0,2),rot=(pi/2,0,0))
 # Cut an actual opening in a chased brass plate, surrounded by fluting.
 q=rad(56);r=.227
 inner=[(r*cos(-q+(pi+2*q)*i/86),r*sin(-q+(pi+2*q)*i/86)) for i in range(87)]
 inner += [(-.169,-.597),(-.165,-.612),(.165,-.612),(.169,-.597)]
 n=len(inner);outer=[(cos(atan2(y,x))*3,sin(atan2(y,x))*3) for x,y in inner]
 v=[(x,y,z) for z in [-.193,.0] for ringPts in [inner,outer] for x,y in ringPts]
 f=[]
 for i in range(n):
  j=(i+1)%n
  f.extend([(i,j,j+n,i+n),(i+n*2,i+3*n,j+3*n,j+2*n),(i,i+2*n,j+2*n,j)])
 plate=mesh('Aperture',v,f,bronze,parent=knobPar)
 plate.data.materials.append(enamel);plate.data.materials.append(gold)
 for i,p in enumerate(plate.data.polygons):p.material_index=2 if i%3==2 else 1
 for mul,b,m in [(1.,.012,gold),(1.097,.005,pale),(1.19,.009,bronze)]:
  tube('Bezel',[(mul*x,mul*y,.005) for x,y in inner],b,m,knobPar,True)
 for r0,d,m in [(.635,.04,bronze),(.604,.02,pale),(.552,.012,gold),(.498,.019,gold),(.462,.005,bronze),(.75,.032,gold),(.795,.004,pale)]:
  ring('Border',(0,-.174,.01),r0,d,m,knobPar)
 ornament_rim(knobPar,(0,-.174,.009),.581,pale,dot=.012,count=96)
 for j in range(48):
  t=j*tau/48;ri=.811 if j%2 else .782
  tube('Rays',[(ri*cos(t),-.174+ri*sin(t),0,.45),(1.4*cos(t),-.174+1.4*sin(t),0,1.27)],.012,gold,knobPar)
 for f in [-1,1]:
  for j in range(5):
   a=(j-2)*.26
   oval('Inlay',(f*.395*cos(a),-.16+.52*sin(a),.0),(.024,.042,.015),gold,knobPar)
 curtains((0,3.6,-1),10,8,deep,d=.16);bokeh(1.95,2.91,86,.86,3.16)
 for f in [-1,1]:
  lamp((f*.61,2.43,2.01),.87)
  area('Warm light',(f,1.63,1),(0,3.4,2),36,'ff6023',1.5,1.9)
 area('Metal glint',(-1.12,-.67,2.45),(0,0,2),23,'ffbc62',.35,1.6)
 area('Metal glint',(.8,-1.0,2.51),(0,0,2),19,'8bd3fc',.49,2.2)
 area('Return',(0,-1.38,.52),(0,0,2),44,'ffd482',2,.3)
 def move(t):
  u=sm(-.65,1.54,t);sw=clamp((t-.678)/.69)**2.4
  dist=2.9-1.08*u-2.39*sw
  lens((.323*(1-u)*(1-sw),-dist,1.842+.162*max(u,sw)),(0,0 if dist>.45 else (1.-dist/.45)*1.2,1.83+.17*max(u,sw)),44,.118+.16*sw,(0,sw*2.61,2.),roll=8.4-7*u-14*sw)
 animate(41/30,move)

from club import cabinet_scene,chandelier,table,game_light
def springdeck():
 from numpy import array,asarray,sin as nsin,cos as ncos,stack
 # Two curved packets, interleaved bottom first. The neutral surface follows 
 # arcs of fixed length, so the foil pattern stays registered through a bend.
 W=.927;L=W*642/444;r=.063*W;th=.01761
 foilmat,_=foil("Rose and star")
 vellum=surface("Vellum edges","fbd291",.32,.434)
 root=empty("Riffle and bridge")
 ls=[r*(1.-cos(pi*j/14)) for j in range(7)]
 ls+= [r+i*(L-2*r)/26 for i in range(27)]+[L-v for v in ls[::-1]]
 rows=[-.5,-.36,0.,.36,.5];m=len(rows)
 xs=[];ys=[]
 for u in ls:
  a=min(u,L-u,r)
  for f in rows:
   xs.append(u);ys.append(f*(W-2*(r-sqrt(max(0.,r*r-(r-a)**2)))))
 U=array(xs);V=array(ys)
 for i in range(14):
  side=(-1 if (i%2==0) else 1)
  faces=[(j*m+l,(j+1)*m+l,(j+1)*m+l+1,j*m+l+1)[::(-side)] for j in range(len(ls)-1) for l in range(m-1)]
  uv=[(.5-side*y/W,(u/L if side==1 else 1-u/L)) for u,y in zip(xs,ys)]
  def pos(t):
   release=.325+i*.0588
   relax=sm(release-.009,release+.118,t)
   bow=(1.181+.158*sm(-.1,.284,t)+.0064*i)*(1.-relax)
   bridge=sm(1.24,1.987,t)
   start=2.003+i*.0425
   merge=sm(start,start+.239,t)
   bend=1.25*bridge*(1.-merge)
   post=clamp(t-start-.226)
   sep=.137+(.5*L-.137)*merge
   a0=L-sep
   if bow>.0001:
    rr=L/bow
    x=side*(a0-rr*nsin(U/rr));z=rr*(1.-ncos(U/rr))
   elif bend>.0001:
    rr=a0/bend
    angle=(a0-U)/rr
    x=side*rr*nsin(angle);z=rr*(ncos(angle)-cos(bend))
   else:x=side*(a0-U);z=U*0.
   z+=.014+(.01882*i)*(1.-.36*(1.-relax))*(1.-.382*(.5+.5*ncos(pi*((U/L-.03)/.81).clip(0,1)))*(1.-merge))
   # Rebound after the last edge springs off and after the split deck closes.
   tau0=clamp(t-release-.105)
   z+=.045*(U/L)**2*abs(sin(35*tau0))*exp(-15*tau0)*(1.-bridge)
   x-=side*.049*exp(-13*post)*sin(post*31)
   z+=.025*abs(sin(36*post))*exp(-13*post)
   offset=(1-merge)*(.01*cos(2*i)+.012*side)
   twist=sin(i*9.41+2)*.007+.001*math.tanh(t)*i/14
   x+=offset*side
   return stack([x-V*twist,V+offset+x*twist,z],axis=1)
  o=mesh('Bridge card %02d'%(i+1),pos(0),faces,foilmat,parent=root,smooth=True,uv=uv)
  o.data.materials.append(vellum)
  deformation(o,pos,3.35,step=1,label='Flex')
  mod=o.modifiers.new('Pasteboard','SOLIDIFY');mod.thickness=th;mod.offset=0;mod.material_offset_rim=1
  mod=o.modifiers.new('Gilt edge','BEVEL');mod.width=.00176;mod.segments=2;mod.limit_method='ANGLE'
 return root
def suite_shuffle():
 stage_world(.126)
 cabinet_scene(y=5.61,z=-.237)
 chandelier((2.21,3.49,2.82),.71);chandelier((-2.39,3.38,2.74),.73)
 block('Dark parquet',(0,3.5,-1.61),(30,14,.13),wall)
 table(r=2.39);game_light()
 for s in [-1,1]:
  lamp((s*2.73,2.17,.77),1.447)
  point('Pool',(s*2.47,2.145,1.24),28,'ff9d45',.18)
 obj=springdeck()
 top=bpy.data.objects['Bridge card 14']
 def move(t):
  u=sm(-.02,1.29,t);rise=sm(1.23,2.13,t);land=sm(2.07,3.43,t)
  push=sm(3.31,5.9,t);spin=sm(2.53,3.82,t)
  obj.rotation_euler.z=.16-.33*u+.223*rise+1.184*spin-.033*push
  obj.location.y=-.115*land;obj.location.x=-.019*land
  k(obj,'rotation_euler','location')
  u2=clamp((t-2.808)/.587)
  slide=sm(.075,1.083,u2)
  flight=sm(2.869,3.281,t)
  worldPos=flight*Vector((-.026,-1.664,3.39))
  top.location=obj.rotation_euler.to_matrix().inverted()@worldPos
  top.rotation_euler=(.56*slide,-.173*slide,-1.88*slide)
  k(top,'location','rotation_euler')
  rot=.45-.55*u-.21*rise+land*.343+.116*push
  d=4.25+1.69*u-.48*rise-1.50*land-.43*push
  el=.193+.166*u-.164*rise+.83*land+.086*push
  tar=(-.102*land,.01+land*.246,.664-.281*u+.43*rise-.455*land-.145*push)
  eye=Vector(tar)+d*Vector((sin(rot)*cos(el),-cos(rot)*cos(el),sin(el)))
  focusDist=mix(.827,.291,sm(.01,.31,t))
  pointOfFocus=(0,-.29+.15*u,.676-.413*u+.401*rise-.387*land)
  focal=path(eye,pointOfFocus,min(1.,.28+sm(-.05,.267,t)*.72))
  lens(eye,tar,40.2+.7*land,.133+.036*u+.011*rise+.089*land,focal,roll=-8+11*u-7*rise+4.7*land+1.82*push)
 animate(96/30,move)

def suite_tag():
 foyer()
 root=empty('Doorman’s response')
 m2,_=foil('Reverse')
 base=card('Visiting card',m2,1.127,root,.017,gold)
 rounded('Gilded line',(0,0,.011),1.101,1.601,.066,.008,bronze,.003,root)
 cover=leather('Merlot Morocco','18060c','560415')
 rounded('Printed surface',(0,0,.014),1.068,1.572,.056,.006,cover,.002,root)
 printgold=surface('Pale foil','ffdc7a',.664,.284,.086,'ffd063',.343)
 paper=surface('Warm print','fff5d4',.092,.37,.045,'ffe9b7',.91)
 for w,h,r,b,m in [(1.031,1.541,.043,.0056,printgold),(.977,1.486,.033,.0027,pale)]:
  rectwire('Border',(0,0,.019),w,h,r,b,m,root)
 a=artfan((0,.371,.021),.229,root,printgold,gold,steps=12)
 a.rotation_euler.x=-pi*.5
 for s in (-1,1):
  for j in range(3):
   x=s*(.331+j*.031);h=-.289-j*.039
   tube('Engraved',( (0,-.591,.023,.186),(x,h,.023),(s*.458,h+.03,.023,.145)),.0038,printgold,root)
  tube('Rule',((s*.041,-.297,.022),(s*.252,-.297,.022,.15)),.0035,gold,root)
 diamond('Garnet',(0,-.297,.023),.021,root)
 text3('Just',(0,.184,.022),.241,paper,'italic',root,(0,0,0),.002,.0008,1.,width=.368)
 text3('shuffling.',(0,-.069,.022),.194,paper,'italic',root,(0,0,0),.002,.0008,1.,width=.841)
 text3('K I N G ’ S   T A B L E',(0,-.651,.023),.073,printgold,'cinzel',root,(0,0,0),.001,.00045,1.024,width=.714)
 area('Light through keyhole',(-.822,-2.35,3.863),(.095,-2.141,0),33,'ffda93',.912,1.623)
 def move(t):
  u=1-(1-clamp((t+.014)/.93))**2.44
  ease=sm(-.61,3.751,t);v=sm(0,1.861,t)
  root.location=(.128*(1.-u)+.009*ease,1.12-3.583*u,.016+.012*abs(sin(24*t))*exp(-2.877*max(0,t)))
  root.rotation_euler.z=.52-.624*u+.048*ease;k(root,'rotation_euler','location')
  loc=(.263-.389*v+.057*ease,-5.561+2.484*v,2.15+1.262*v-.337*ease)
  target=(.065-.028*v,-1.461-.602*v,.024)
  focal=(0,-.656-1.756*sm(-.18,.56,t),.029)
  lens(loc,target,36.422+.931*ease,.56-.079*v,focal,roll=3.46-6.962*ease)
 animate(105/30,move)
