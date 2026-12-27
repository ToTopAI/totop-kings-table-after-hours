"""One Request • final offer in a Chapter I branch.
The doors are physical analogues of Continue match / Make a demand. Neither option is selected.
"""
from atelier import *
import pressed as B, grand as G, house as H, club as C, idle as L, jewels as J, belle, suite as S
def init():
 G.init_pal();B.inks();H.decor()
 world('332646',.154)
def animate_lamp(name,c,amt):
 g=Shader(name,'0d0507',.239,.228,.271,c,amt)
 g.m.cycles.emission_sampling='NONE'
 return g.m,g.bs.inputs['Emission Strength']
def demand_last():
 init()
 # At the end of the hand the stock is collected. No free-text mechanic is implied.
 C.table(r=2.396)
 C.cabinet_scene(6.391,-.091,24,False)
 for q in [-1,1]:
  curtains((q*2.626,3.71,-1.793),1.917,5.876,deep,folds=9,d=.149,bulge=.175)
  G.chair((q*1.38,1.926,-1.137),-q*.65,1.634)
  lamp((q*1.784,2.419,1.071),1.037)
 lights=[]
 for x,z in [(-1.683,.164),(.017,.413),(1.617,.641)]:
  lit,s=animate_lamp('Swinging sconces','ff9323',6.7)
  lamp((x,1.773,z+1.491),.687,m=lit)
  lights.append((area('Beam',(x,-.11,2.417),(x*.434,-.191,.017),73,'ffbc74',.951,1.618),s))
 for f in [-1,1]:
  area('Back edge',(f*2.851,1.826,1.427),(-.25,-.419,.0),28,'2f6dce',.877,1.61)
 front=area('Scoop',(-.196,-2.181,2.368),(.0,-.369,.139),54,'fff3e1',1.878,1.114)
 actors=[]
 for i in range(13):
  o=J.card('Called',B.stock,.757,th=.01)
  a=tau*i/13+.171
  actors.append((o,1.416*cos(a),1.271*sin(a),a-pi*.5))
 # The last beat is a single ace, shown without court figures.
 hero=B.rank('A','spade',.757)
 def act(t):
  for j,(o,x,y,a) in enumerate(actors):
   u=sm(-.221+j*.038,.553+j*.038,t)
   v=sin(pi*u)
   o.location=(x*(1.-u)+.499*y*v,y*(1.-u)-.523*x*v,.011+.011*j+.041*v)
   o.rotation_euler=(.0,.0,a*(1.-u)-.061*u)
   k(o,'location','rotation_euler')
  delay=sm(.453,1.116,t)
  hero.location=(.098-.098*delay,-.164+.164*delay,.278+.419*sin(delay*pi)-.123*delay)
  hero.rotation_euler=(.141*(1.-delay)+.39*sin(pi*delay),.036*sin(pi*delay),-.308+.247*delay)
  k(hero,'location','rotation_euler')
  a=sm(-.03,1.233,t);b=sm(.697,1.733,t)
  for i,(o,q) in enumerate(lights):
   amp=1.-sm(.903+i*.19,1.017+i*.19,t)
   o.data.energy=73*amp;k(o.data,'energy')
   q.default_value=6.7*amp;k(q,'default_value')
  front.data.energy=45*(1.-sm(1.227,1.492,t))
  k(front.data,'energy')
  target=path(hero.location,(.036,2.277,.47),.307*b)
  lens((.017+.587*a,-1.698-1.016*a,2.817-1.473*a),target,41.36-10.13*a,.437+.223*a,hero.location,roll=-8.123+13.389*a)
 animate(49/30,act)
def vellum():
 # Letterpress across the back of the red-and-gold house invitation.
 g=Shader('Oxide • silk board','66051a',.172,.387,.243)
 v=g.coord();u=g.noise(v,142.8,3.37,.191)
 g.p('Base Color',g.mix(g.add(g.mul(g.noise(v,2.7,5.1),.76),g.mul(u,.24)),'300411','970620'))
 g.bump(u,.297,.00071)
 o=empty('The last red card')
 w=1.519;h=2.201
 rounded('Gilt edge',(0,0,0),w,h,.104,.016,gold,.005,o)
 rounded('Silk stock',(0,0,.009),w-.016,h-.016,.096,.007,g.m,.002,o)
 # Back is the game's own design. Thin layers on the front carry independent foil sweeps.
 rev=J.card('The royal rose',B.stock,w-.019,o,th=.003)
 rev.location.z=-.008;rev.rotation_euler.x=pi
 for d,r,b,m in [(.057,.069,.006,pale),(.088,.077,.0029,gold),(.149,.151,.0064,H.face),(.167,.145,.0016,gold)]:
  rectwire('Cover border',(0,0,.013),w-d,h-d,r,b,m,o)
 for f in [-1,1]:
  for v0 in [-1,1]:
   x=f*.56;y=v0*.899
   B.pip('heart',(x,y,.016),.043,H.brass,o,pi if v0<0 else .0)
   ring('Filigree',(x,y,.013),.071,.0027,gold,o,res=37)
   for i in range(9):
    a=i/8*pi*.5
    block('Edge tooling',(x+.129*f*cos(a),y+.129*v0*sin(a),.014),(.046,.008,.002),H.frame,par=o,rot=(0.,.0,-a if f*v0<0 else a))
  for j in range(-12,13):
   B.pip('diamond',(f*.641,.0614*j,.016),.016 if j%3 else .024,gold,o)
 for direction in [1,-1]:
  tube('Rule',[(-.391,.531*direction,.013,.16),(.0,.531*direction,.013),(.391,.531*direction,.013,.16)],.006,H.face,o)
  B.emblem((0,.531*direction,.015),.069,H.brass,o)
  for sign in [-1,1]:B.emblem((sign*.181,.531*direction,.015),.032,H.brass,o)
 fan=artfan((0,.654,.014),.293,o,H.face,H.brass,steps=10)
 fan.rotation_euler.x=-pi/2
 B.pip('heart',(0,.641,.017),.054,H.brass,o)
 L.label(o,'Vanessa',(.0,-.753,.017),.811,H.brass,'Allura-Regular.ttf',1.023,.00077)
 L.label(o,'K I N G ’ S    T A B L E',(.0,-.938,.017),.464,H.brass,'cinzel')
 letters=[]
 for j,(txt,y,width,font) in enumerate([('I’ll agree to',.36,.81,'serif'),('any one',.127,.838,'italic'),('request',-.12,.872,'italic'),('you make.',-.391,.733,'serif')]):
  col,v=animate_lamp('Foil inscription '+str(j),'fff3b4' if j in (0,3) else 'ffbb45',1.29)
  q=col.node_tree.nodes.get('Principled BSDF')
  q.inputs['Base Color'].default_value=color('ffdc77')
  q.inputs['Metallic'].default_value=.736
  tx=L.label(o,txt,(.0,y,.019),width,col,font,1.,.00133)
  letters.append(v)
 def glint(t):
  for j,m in enumerate(letters):
   v=t-[.293,1.147,1.591,1.994][j]
   m.default_value=.872+.493*(j in [0,3])+1.379*exp(-(v/.179)**2)
   k(m,'default_value')
 return o,glint
def pavement(far):
 black=Shader('Hematite • floor','030510',.254,.164,.384)
 v=black.coord();m=black.noise(v,4.7,4.41,.91)
 t=black.calc('ABSOLUTE',black.sub(m,.5))
 black.p('Base Color',black.mix(black.remap(t,.0,.033,.67,.0),'060914','421a26'))
 black.bump(m,.127,.0013)
 tile=black.m
 block('Onyx floor',(0,-3.376,-.122),(8.971,10.231,.233),G.sable)
 for i in range(-4,5):
  for j in range(-7 if far else -4,2):
   block('Black mirror tile',(1.147*i,1.147*(j+.24),-.056),(1.146,1.146,.111),tile,.0046,segments=2)
 for s in [-1,1]:
  for h,b,m in [(.0,.016,gold),(.067,.007,G.patina),(.242,.021,G.patina),(.274,.004,pale)]:
   block('Marquetry',(s*(1.188+h),-3.946,.0),(b,8.2,.002),m)
  for j in range(18 if far else 9):
   y=-.389*j-.172
   B.pip('diamond',(1.341*s,y,.002),.078,G.patina)
   ring('Band',(1.341*s,y,.001),.086,.004,pale,res=20)

def portal(sign,lit,details=True):
 x=1.039*sign
 root=empty('Continue match' if sign<0 else 'Make a demand',(x,.0,.0))
 plate=velvet('Waterfall velvet','041125','044857') if sign<0 else velvet('Crimson plush','310517','7f0315')
 dark=G.greenstone if sign<0 else H.wheel
 block('Carved doors',(0,.057,1.943),(1.951,.193,3.762),dark,.013,par=root)
 for j in range(3):
  block('Threshold',(0,-.074,.102+.046*j),(1.891,.044,.061),H.frame if j==0 else gold if j==1 else dark,.009,par=root)
 block('Light under door',(0,.159,.054),(1.971,.016,.048),lit,par=root)
 for m,u in [(G.bois,-.79),(G.bois,.79)]:
  block('Stiles',(u,-.067,1.975),(.148,.111,3.669),dark,.026,par=root)
 for h in [.982,2.994]:
  block('Internal rails',(0,-.088,h),(1.802,.097,.107),dark,.019,par=root)
 for u in [-1,1]:
  for b,m0 in [(.896,.006),(.869,.004),(.733,.013),(.689,.004)]:
   G.goldstrip('Brass',u*b,-.131,1.982,m0,3.521,gold if b>.72 else H.face,root)
 for z,h0 in [(.571,.651),(1.997,1.817),(3.371,.653)]:
  block('Plush panel',(0,-.058,z),(1.261,.053,h0),plate,.017,par=root)
  for delta,r,M in [(0,.018,H.frame),(.068,.007,pale),(.114,.006,gold),(.151,.004,bronze)]:
   G.upright('Gilded frame',0,-.096,z,1.363-delta,h0+.061-delta,r,M,.077,root)
 for f in [-1,1]:
  for j in range(6):
   s=.193+j*.065
   tube('Sunburst',[(-f*s,-.101,.33),(.0,-.101,.51+j*.061),(f*s,-.101,.33)],.006,H.face,root)
  for j in range(5):
   s=.213+j*.079
   tube('Piping',[(f*s,-.103,1.191),(0,-.103,1.681+j*.177),(-f*s,-.103,2.784)],.006,H.frame,root)
  for j in range(12):
   x1=f*.785
   cyl('Upholstery nail',(x1,-.132,.342+.297*j),.018,.016,pale,.004,(pi/2,0,0),root,res=14)
 for f in [-1,1]:
  block('Brass stringer',(f*.937,-.092,1.936),(.018,.012,3.716),lit,.004,par=root)
 # Scalloped top window with a jewel at the apex.
 fan=artfan((0,-.101,3.143),.519,root,H.face,lit,steps=12)
 ring('Fanlight centre',(0,-.13,3.163),.137,.021,gold,root,(pi/2,0,0))
 cyl('Seal',(0,-.137,3.163),.134,.045,dark,.014,(pi/2,0,0),root)
 pip=B.pip('spade' if sign<0 else 'heart',(0,-.163,3.15),.091,H.brass,root)
 pip.rotation_euler.x=pi/2
 knob=S.knob()
 knob.parent=root;knob.scale=(.397,)*3;knob.location=(-.397*sign,-.122,1.259)
 # A brass flipper with the chapter options physically printed on the reverse.
 frame=empty('Placard',(0,-.486,2.121),root)
 for f in [-1,1]:
  block('Wall mount',(f*.787,.173,.0),(.123,.458,.143),gold,.033,par=frame)
  cyl('Bearing',(f*.781,-.018,.0),.105,.189,H.frame,.017,(0,pi/2,0),frame)
  cyl('Spindle',(f*.731,0,0),.049,.257,pale,.007,(0,pi/2,0),frame)
 flipper=empty('The choice',parent=frame)
 rounded('Folding plate',(0,0,0),1.482,.794,.099,.077,gold,.016,flipper,(pi/2,0,0))
 for k0 in range(2):
  obj=empty('Printed brass' if k0 else 'Suit',(0,(-1 if k0 else 1)*.039,.0),flipper,(pi/2 if k0 else -pi/2,0,0))
  rounded('Obsidian inlay',(0,0,.0),1.427,.742,.076,.018, G.sable if sign<0 else B.mid,.006,obj)
  rectwire('Gold lip',(0,0,.011),1.391,.689,.047,.008,H.face,obj)
  for q in [-1,1]:
   for y in [-1,1]:H.rivet(obj,(q*.644,.284*y,.017),.019,H.brass)
  if k0:
   for idd,(txt,w) in enumerate([[('CONTINUE',1.182),('MATCH',.827)],[('MAKE A',.901),('DEMAND',1.133)]][int(sign>0)]):
    L.label(obj,txt,(0,.123-.246*idd,.014),w,H.buff if idd==0 else H.brass,'bold',1.017,.00371)
  else:
   B.pip('spade' if sign<0 else 'heart',(0,0,.032),.212,H.brass,obj)
   for i in [-1,1]:B.emblem((i*.453,0,.026),.088,gold,obj)
 return flipper
def gallery(far):
 init()
 pavement(far)
 lamps=[];panels=[];conduits=[];cloth=[]
 colors=['4adfff','ff7532']
 for f in [-1,1]:
  c=colors[f>0]
  lit,n=animate_lamp('Backlit lead glass',c,3.2)
  conduits.append(n)
  root=portal(f,lit,far)
  panels.append(root)
  for x1 in (.0,2.132):
   if x1==0 and f<0:continue
   x=x1*f
   block('Door frame',(x,.119,1.974),(.139,.713,3.974),G.jasper,.026)
   for j in range(3):
    cyl('Reeded shaft',(x+(j-1)*.057,-.251,1.951),.038,3.687,H.face if j!=1 else pale,.004,res=18)
   for z,h,r,m in [(.081,.162,.118,G.jasper),(.189,.054,.133,gold),(.231,.083,.089,pale),(3.722,.053,.124,H.face),(3.824,.184,.211,bronze)]:
    cyl('Threshold',(x,-.213,z),r,h,m,.012,res=33)
  # Side panel and proscenium.
  block('Return wall',(f*3.381,.163,2.72),(2.432,.576,5.449),G.bois,.037)
  block('Upper wall',(f*1.128,.142,4.878),(2.257,.432,2.011),G.bois,.037)
  block('Wing wall',(f*3.417,-3.356,2.701),(.142,7.261,5.47),G.cherry)
  for z in [3.888,4.009,4.031,4.384]:block('Frieze',(f*1.642,-.207,z),(3.28,.064,.039),G.patina,.006)
  for y in [-.147,-2.493,-4.383]:
   lamp((f*2.779,y-.133,2.487),1.531,m=lit)
   block('Pillar',(f*2.883,y,2.698),(.516,.297,5.442),G.jasper,.036)
   for j in [-1,1]:cyl('Gold',(f*2.701,y+j*.153,2.697),.037,5.396,gold,.006,res=18)
  obj=curtains((f*2.527,-.896,.026),1.872,5.648,sherry,folds=11,d=.196,bulge=.178,seed=39+f)
  cloth.append(obj)
  for j in range(4):
   x=f*(2.201+j*.067)
   tube('Swag',[(x,-.751,4.03),(x-.466*f,-.791,3.92),(x-.781*f,-.753,4.163)],.017 if j%2 else .009,H.face,bez=True)
  # The colored kickers leave two bands in the onyx.
  for y in [-1.453,-.297]:
   p=area('Side light',(f*2.583,y,2.143),(f*1.38,-.726,1.193),74,c,.463,2.694)
   lamps.append((p,53 if y<-.4 else 86,f))
  lamps.append((area('Warm face',(f*.721,-2.671,3.361),(f*.843,-.317,1.573),97,'ffbd7d',1.417,2.071),108,f))
  lamps.append((area('Vertical line',(f*.093,-1.338,1.867),(f*.991,-.145,1.796),34,c,.148,2.123),16,f))
  lamps.append((area('Under door',(f*1.071,.028,.056),(f*1.142,-.773,.042),6,c,1.493,.056),9,f))
  lamps.append((point('House light',(f*2.487,-.578,2.461),18,'ff6a19',.281),39,f))
 if far:
  block('Vault',(0,-2.817,5.516),(7.511,7.731,.144),G.bois,.023)
  for j in range(3):
   rectwire('Mirrored ceiling',(0,-2.773,5.423),5.518+.122*j,4.79+.123*j,.14,.013,G.patina)
  belle.palatial((0,-1.576,4.971),.661,n=2)
  area('Pendant light',(0,-1.197,4.23),(0,-.042,.171),119,'ffb061',.971,1.338)
 motes=belle.lamp_dust((0,-2.263,2.013),202,31)
 def play(t):
  motes(t)
  opening=sm(7.327,9.423,t)
  for i,sgn in enumerate([-1,1]):
   o=panels[i]
   j=t-(8.241+i*.446)
   u=sm(.0,.716,j);v=max(.0,j-.682)
   o.rotation_euler.x=sgn*(pi*(1.-u)+.169*sin(21*v)*exp(-6.28*v));k(o,'rotation_euler')
   strength=sm(7.612+i*.396,7.937+i*.396,t)
   conduits[i].default_value=.169+3.776*strength if i==0 else 1.473+2.439*strength
   k(conduits[i],'default_value')
   c=cloth[i]
   c.location.x=sgn*(2.949+.448*opening+.046*sin(max(t-8.7,0)*4.57))
   c.scale.x=1.272-.481*opening
   k(c,'location','scale')
  for o,p,f in lamps:
   u=sm(7.351+.414*(f>0),7.728+.479*(f>0),t)
   o.data.energy=p*(.064+.936*u)
   if o.location.z<.08 and f>0:o.data.energy=4.171+3.231*sm(1.593,2.328,t)
   k(o.data,'energy')
 return play

def perf(j):
 n=[66,111,134][j];offset=[49,115,226][j]/30
 activate=gallery(j==2)
 o,glint=vellum()
 o.scale=(.317,)*3
 catch=area('Sea-blue strip',(2.193,-.983,.421),(1.037,-1.112,.011),6.731,'5bc7ff',.114,.841)
 key=area('Wing',(.936,-.919,1.369),(1.063,-1.257,.0),11.13,'ffdf93',.247,.877)
 q=area('Slit across the marble',(.231,-1.004,.559),(.96,-1.213,.033),8.52,'ff894a',.171,.733)
 a=area('Foil',(.194,-2.239,1.293),(1.041,-1.415,.664),9.152,'ff9a42',.286,1.441)
 b=area('Foil return',(1.647,-2.928,1.132),(.993,-1.546,.737),12.483,'ffcf81',.227,.688)
 p=point('The deal',(.741,-1.362,.36),.241,'ff961a',.157)
 sparkle=[]
 rng=random.Random(1434)
 for i in range(77):
  h=rng.uniform(.0,1.26)
  obj=oval('A mote',(0,0,.0),.00311,H.lit,res=8)
  sparkle.append((obj,h,rng.choice([-1,1]),rng.uniform(-1,1),rng.uniform(.0,.921),rng.uniform(.0012,.0047)))
 def act(local):
  t=local+offset
  activate(t);glint(t-4.263)
  # First, clear the threshold completely. Then swing up around the trailing edge.
  slide=1-(1-sm(1.977,3.377,t))**1.482
  tip=smoother(3.369,4.317,t)
  asc=sm(3.479,4.568,t)
  angle=-pi-(.5*pi+.063)*tip
  drift=sm(4.241,7.383,t);flight=sm(7.044,8.389,t)
  x1=1.051+.057*sin(slide*pi)-.092*asc-.828*flight
  y1=.617-2.237*slide+.279*tip-.097*asc+.026*sin(t*1.311)-3.981*flight
  z1=.006+.349*sin(angle)+.531*asc+.09*drift+.019*sin(t*3.224)*asc+1.073*flight
  o.location=(x1,y1,z1) if j<2 else (.14,-11.731,3.621)
  o.rotation_euler=(angle+.07*drift-.513*flight,.017*tip+.058*sin(t*1.8)*asc+.617*flight,-.19+.313*slide-.173*asc+.113*drift+.239*flight)
  k(o,'location','rotation_euler')
  spill=sm(2.631,4.351,t)-sm(7.32,8.1,t)
  q.data.energy=14.733*(1.-tip);k(q.data,'energy')
  catch.data.energy=12.411*(1.-tip);k(catch.data,'energy')
  key.data.energy=12.26*(1.-tip);k(key.data,'energy')
  a.data.energy=4.911*spill;k(a.data,'energy')
  b.data.energy=9.684*spill;k(b.data,'energy')
  p.location=(x1-.223+.44*drift,y1-.226-.23*tip,z1+.312-.614*drift);k(p,'location')
  p.data.energy=.717*spill;k(p.data,'energy')
  for star,h,f,r,v,size in sparkle:
   u=sm(3.241+h,4.839+h+v,t)
   star.location=(.951+f*(.264+.253*r*u),-1.38+.44*r,.034+u*1.434)
   star.scale=(.0001+sin(u*pi)*size,)*3
   k(star,'location','scale')
  if j==0:
   dolly=sm(1.861,3.474,t)
   eye=path((.926,-1.263,.123),(1.212,-2.807,.626),dolly)
   focus=Vector(o.location) if t>2.417 else Vector((1.013,-.113,.057))
   target=path((1.033,-.092,.129),(1.056,-1.582,.039),dolly)
   target.z+=sm(3.384,4.283,t)*.664
   lens(eye,target,34.116-5.77*dolly,.251+.251*dolly,focus,roll=-1.117+2.716*dolly)
  if j==1:
   target=Vector((.953,-1.419,.819+.104*drift))
   target.z-=.203*(1.-tip)
   eye=(.906+.092*drift,-2.773+.041*drift,.836+.197*drift)
   accel=sm(7.16,7.738,t)
   eye=path(eye,(.319,-2.476,.839),accel)
   lens(eye,target,42.279-1.471*drift,.316+.047*drift,tuple(o.location),roll=3.194-4.331*drift-11.834*accel)
  if j==2:
   move=1-(1-sm(7.131,9.783,t))**1.97
   dolly=sm(8.523,12.017,t)
   eye=path((.236,-2.516,1.173),(-.017,-6.716,1.861),move)
   eye.y+=.671*dolly
   target=Vector((-.071+.048*dolly,-.469,2.173+.094*dolly))
   lens(eye,target,25.683-1.283*dolly,.342+1.793*move,(.037,-.519,2.031),roll=13.074*(1.-move)+.151)
 animate(n/30,act)
def demand_slit():perf(0)
def demand_promise():perf(1)
def demand_choice():perf(2)
