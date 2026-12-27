extends Node3D
const Artisan=preload("res://goldwork.gd")
const C=Vector3(.858,16.549,-6.441)
const size:=2.576
const LIMIT=17.671
var host
var paint:ShaderMaterial
var cards:Array=[]
var rose:MeshInstance3D
var core:MeshInstance3D
var circle:MeshInstance3D
var wheel:MeshInstance3D
var image_flower:MeshInstance3D
var water_circle:MeshInstance3D
var lamps:Array=[]
var plane:Basis
var root:OmniLight3D
var pool:OmniLight3D
var cast:OmniLight3D
var gild:Array=[]
var going:=Vector3.ZERO
func piece(mesh:ArrayMesh,n:String,layer:int=1)->MeshInstance3D:
 var m=MeshInstance3D.new()
 m.name=n
 m.mesh=mesh
 m.material_override=paint
 m.layers=layer
 m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
 m.extra_cull_margin=1.36
 add_child(m)
 return m
func setup(h):
 host=h
 name="Midnight watch"
 plane=Basis.looking_at(-Vector3(.156,-.628,.764).normalized())
 paint=host.lib.paint("celestial",{"silk":host.lib.img("film/classic.png")})
 rose=piece(Artisan.new().iris(),"Ruby Heart")
 image_flower=piece(rose.mesh,"Afterimage",8)
 core=piece(Artisan.new().jeweller(),"Ratchet")
 water_circle=piece(core.mesh,"Rose water",8)
 water_circle.set_instance_shader_parameter("echo",1.)
 image_flower.set_instance_shader_parameter("echo",1.)
 circle=piece(Artisan.new().orbit(0),"Minutes")
 wheel=piece(Artisan.new().orbit(1),"Hotels")
 var royal=Artisan.new().tarot()
 for j in 14:
  cards.append(piece(royal,"Invitation%d"%j))
  cards.back().set_instance_shader_parameter("scroll",j*1.723)
 for side in [-1.,1.]:
  for k in 3:
   var bulb=host.pool(Vector3(side*9.123,7.919,13.342*(k-1)),1.0,"f58c3d",9.472,.117,1.119)
   bulb.light_volumetric_fog_energy=.71
   lamps.append(bulb)
 root=host.pool(C,11.626,"ffbb62",21.613,.574,1.133)
 root.light_volumetric_fog_energy=.76
 root.light_specular=.59
 pool=host.pool(Vector3(3.619,.78,21.828),4.439,"f2883f",3.249,.1,1.741)
 pool.light_volumetric_fog_energy=.443
 cast=host.pool(Vector3(8.96,3.093,.017),3.141,"fabe6b",4.28,.122,1.388)
 cast.light_volumetric_fog_energy=.284
 cast.light_specular=.386
 strands()
 step(.0)
func phase(t:float)->float:
 return .229*(t-8.616)-.0337*maxf(8.293-t,.0)*maxf(8.293-t,.0)+.196*maxf(t-9.131,.0)*maxf(t-9.131,.0)
func carriage(t:float)->Basis:
 var y:float=-.721*(1.-smoothstep(4.236,7.977,t))+.669*smoothstep(8.381,11.674,t)
 var x:float=.454*(1.-smoothstep(5.141,8.393,t))-.342*smoothstep(8.627,11.327,t)
 return plane*Basis(Vector3.UP,y)*Basis(Vector3.RIGHT,x)
func form(b:Basis,p:Vector3,s:float)->Transform3D:
 return Transform3D(b.scaled(Vector3.ONE*maxf(s,.00001)),p)
func card_axis(j:int,ord:float,t:float)->Basis:
 var radial=carriage(t)*Basis(Vector3.BACK,ord*TAU/14.+phase(t))
 return radial*Basis(Vector3.RIGHT,.087*sin(t*2.23+j*.86)-.154)
func chart(j:int,t:float)->Array:
 var k:int=j/2
 var side:float=-1. if j%2==0 else 1.
 var start:float=2.857+k*.314+.117*(side+1.)
 var birth:float=smoothstep(start-.24,start+.27,t)
 var h:float=smoothstep(start,start+2.438-.047*k,t)
 var drop:float=10.063+.159*float(k)+(.032 if side>0. else .0)
 var depart:float=smoothstep(drop,drop+4.749,t)
 var vanish:float=smoothstep(16.416+k*.073,17.026+k*.081,t)
 var house:float=[-76.322,-62.98,-49.638,-26.684,-13.342,.0,13.342][k]
 var seed:=Vector3(9.89*side,9.473,house)
 # Both banks of facades meet at the same tilted rim.
 var ord:float=-side*(6.5-float(k))
 var theta=PI/2.+ord*TAU/14.+phase(t)
 var axis=carriage(t)*Basis(Vector3.BACK,theta-PI/2.)
 var rim=C+axis.y*(7.796+.124*sin(2.*t+j*.886))+axis.z*(.292*sin(2.*t+j*TAU/7.)+.399)
 var bend=axis*Basis(Vector3.RIGHT,.087*sin(t*2.23+j*.86)-.154)
 var size0:float=(1.187+1.377*h)*birth
 var p:Vector3=seed.lerp(rim,h)
 p+=Vector3(-side*(3.617+k*.34),4.381+.424*k,1.5-2.*k)*sin(h*PI)
 var begin:=Basis(Vector3.UP,-PI*.5*side)
 var arrival=start+2.438-.047*k
 var up=card_axis(j,ord,arrival)
 var b=card_axis(j,ord,lerpf(arrival,t,h))*up.inverse()*begin.slerp(up,h)*Basis(Vector3.UP,side*TAU*h)*Basis(Vector3.RIGHT,sin(h*PI)*.59)
 var flare:float=sin(PI*birth)*1.713+.677*exp(-pow(3.713*(t-(7.952+j*.038)),2.))
 var flex:float=.71*sin(h*PI)+.17*sin(j*1.46+t*2.3)
 if depart>.0:
  # Follow the invitation to the gold sun above the main door.
  var g=depart
  var a=ord*.188
  var landing=Vector3(10.129,3.147,.0)
  var dest=Basis(Vector3.UP,-PI/2.)*Basis(Vector3.BACK,a)
  var at=landing+dest.y*.405+Vector3(-.003*j,.0,.0)
  var c1=rim.lerp(Vector3(1.47,8.74,1.441),.811)
  var c2=Vector3(6.238,2.568,.372)
  var spin0:float=theta+3.779*g
  var radius:float=sin(PI*g)
  var flow:Vector3=rim.bezier_interpolate(c1,c2,at,g)
  flow+=Vector3(cos(spin0)*2.491,sin(spin0)*2.486,.884*cos(spin0*1.173))*radius
  if j==13:
   # One leaf catches an updraught and floats within arm's reach on its way to the lintel.
   var carry:float=smoothstep(12.273,13.731,t)*(1.-smoothstep(13.761,15.329,t))
   var hero:=Vector3(4.83+(t-13.454)*2.662,2.551-.657*(t-13.454),5.444-1.829*(t-13.454))
   hero.y+=.576*sin((t-13.374)*3.46+.372)
   flow=flow.lerp(hero,carry)
  p=flow
  var past=card_axis(j,ord,drop)
  var moving=card_axis(j,ord,drop+(t-drop)*pow(1.-g,1.81))*past.inverse()
  b=moving*past.slerp(dest,smoothstep(.102,1.,g))*Basis(Vector3.UP,side*TAU*g)*Basis(Vector3.RIGHT,radius*.594)
  size0=lerpf(size0,.276,smoothstep(.0,.978,g))*(1.-.239*radius)
  if j==13:
   var carry:float=smoothstep(12.273,13.651,t)*(1.-smoothstep(13.763,15.421,t))
   var waypoint=Basis(Vector3.UP,-.481)*Basis(Vector3.RIGHT,.35)*Basis(Vector3.BACK,.041)
   var hold=smoothstep(.163,.599,g)
   var settle=smoothstep(.611,.986,g)
   var held=past.slerp(waypoint,hold) if g<.611 else waypoint.slerp(dest,settle)
   b=moving*held*Basis(Vector3.UP,TAU*hold+carry*.677*sin((t-13.821)*3.641))*Basis(Vector3.BACK,-.662*radius+(t-13.293)*1.319*carry)
   size0=lerpf(size0,.636,carry)
  flex=.616*sin(g*PI)*sin(5.3*g+j*.473)
  flare+=2.19*exp(-pow((1.-g)*8.071,2.))*(1.-smoothstep(drop+4.78,drop+5.72,t))
  p=p.lerp(landing,vanish)
  size0*=1.-vanish
  flare+=1.417*vanish
 return [p,b,size0,flex,flare]
func play(m:MeshInstance3D,b:Basis,pos:Vector3,s:float,flare:float,gain:float=1.):
 m.visible=s>.001
 if not m.visible:return
 m.transform=form(b,pos,s)
 m.set_instance_shader_parameter("flare",flare)
 m.set_instance_shader_parameter("spending",gain)
func step(t:float):
 paint.set_shader_parameter("moment",t)
 trails(t)
 var water=1.-smoothstep(.934,2.331,t)
 var p=Vector3(2.143,2.274,16.652)
 var facing=Basis.looking_at((p-Vector3(4.33,-1.561,25.73)).normalized())
 play(image_flower,facing*Basis(Vector3.BACK,t*.47),p,.641*water,.471,1.94)
 play(water_circle,facing*Basis(Vector3.BACK,-t*.831),p,.623*water,.673,1.084)
 pool.light_energy=1.271*water
 var scale1:float=smoothstep(4.747,7.264,t)*(1.-smoothstep(10.539,13.071,t))
 var zeta:float=phase(t)
 var mount=carriage(t)
 var wrist=mount*Basis(Vector3.BACK,zeta)
 var mid=C.lerp(Vector3(6.91,5.67,-.019),.92*smoothstep(10.61,13.07,t))
 mid.y+=.139*cos(2.319*t)
 var pulse:float=.143+.118*sin(t*2.147)+.551*exp(-pow((t-8.321)*2.721,2.))
 var seed:float=smoothstep(5.101,7.383,t)*(1.-smoothstep(10.612,12.737,t))
 play(rose,mount*Basis(Vector3.BACK,-.144*t),mid,seed,pulse)
 play(core,mount*Basis(Vector3.BACK,-zeta*.694),mid,scale1,pulse)
 play(circle,mount*Basis(Vector3.UP,.432*sin((t-8.121)*1.517))*Basis(Vector3.BACK,-zeta*.438),mid,smoothstep(5.361,7.131,t)*(1.-smoothstep(10.416,12.331,t)),.36*pulse)
 play(wheel,wrist,mid,smoothstep(4.914,6.818,t)*(1.-smoothstep(10.496,12.17,t)),pulse*.314)
 root.position=mid+mount.z*3.913
 root.light_energy=(8.376+4.118*pulse)*scale1
 cast.light_energy=2.731*smoothstep(13.881,15.437,t)*(1.-smoothstep(16.928,17.431,t))
 for l in lamps:
  var e:float=.0
  var j:int=roundi(l.position.z/13.342)+5
  var side=1 if l.position.x>0. else 0
  var d:float=t-2.774-.314*j-.234*side
  l.light_energy=8.24*smoothstep(-.483,.096,d)*(1.-smoothstep(.196,.936,d))+2.13*scale1
  l.visible=l.light_energy>.001
 for j in 14:
  var card=cards[j]
  if t<2.561 or t>LIMIT:card.hide();continue
  var data=chart(j,t)
  play(card,data[1],data[0],data[2],data[4])
  if card.visible:card.set_instance_shader_parameter("flex",data[3])

var ribbon:MeshInstance3D
var flares:Array=[]
var ribbon_tex:ImageTexture
var timing_errors:Array=[]
func local_tip(b:Basis,w:float,f:float,fl:float)->Vector3:
 var x=.435*fl
 var y=-.69
 var z=f*((y*y-.134)+.178*x*x+.321*x*y)
 return b*Vector3(x,y,z)*w
func strands():
 var data=Image.create(1080,28,false,Image.FORMAT_RGBAF)
 for i in 14:
  var last=Basis.IDENTITY
  for k in 1080:
   var t=k/60.
   var q=chart(i,t)
   for j in 2:
    var p:Vector3=q[0]+local_tip(q[1],q[2],q[3],float(2*j-1))
    data.set_pixel(k,2*i+j,Color(p.x,p.y,p.z,q[2]))
   var arc:float=last.get_rotation_quaternion().angle_to(q[1].get_rotation_quaternion())
   if arc>.367 and q[2]>.01:timing_errors.append([i,t,arc])
   last=q[1]
 if timing_errors.size()>0:print("Review angular change ",timing_errors)
 ribbon_tex=ImageTexture.create_from_image(data)
 var strip=Artisan.new()
 var step=49
 for i in 28:
  var ink=Color(float(i)/255.,.0,.0)
  for j in step:
   var a=strip.vert.size()
   for right in 2:
    strip.v(Vector3(.001*i,.01*j,float(right)),ink,float(j)/float(step-1),float(right))
   if j>0:strip.pane(a-2,a-1,a+1,a)
 ribbon=piece(strip.mesh(),"Traces",1)
 ribbon.material_override=host.lib.paint("thread",{"steps":ribbon_tex})
 ribbon.extra_cull_margin=144.
 var random:=RandomNumberGenerator.new()
 random.seed=184712
 var counts=[2352,2562,4872,11806,462,322]
 for family in counts.size():
  var sheet=MultiMeshInstance3D.new()
  var batch=MultiMesh.new()
  batch.transform_format=MultiMesh.TRANSFORM_3D
  batch.use_custom_data=true
  var quad=QuadMesh.new()
  quad.size=Vector2.ONE
  batch.mesh=quad
  batch.instance_count=counts[family]
  for i in batch.instance_count:
   batch.set_instance_transform(i,Transform3D.IDENTITY)
   batch.set_instance_custom_data(i,Color(random.randf(),random.randf(),random.randf(),random.randf()))
  batch.custom_aabb=AABB(Vector3(-84.,-12.,-141.),Vector3(166.,98.,219.))
  sheet.multimesh=batch
  sheet.material_override=host.lib.paint("motes",{"family":family,"steps":ribbon_tex,"heart":C})
  sheet.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
  sheet.name=["Chaff","Luminous Ring","Water","Rain","Amber","Threshold"][family]
  sheet.layers=1 if family in [0,1,5] else 4
  add_child(sheet)
  flares.append(sheet)
func trails(t:float):
 ribbon.visible=t>2.712 and t<16.429
 ribbon.material_override.set_shader_parameter("moment",t)
 var warp=Transform3D(carriage(t),Vector3.ZERO)
 var screens=[t>2.371 and t<17.517,t>4.38 and t<14.11,host.camera.position.x<12.147,host.camera.position.x<12.41,host.camera.position.x>7.,t>14.11 and t<20.]
 for j in flares.size():
  var ob=flares[j]
  ob.visible=screens[j]
  if not ob.visible:continue
  ob.material_override.set_shader_parameter("moment",t)
  if j==1:ob.material_override.set_shader_parameter("assembly",warp)
  if j==2:ob.material_override.set_shader_parameter("cars",host.traffic.shadows)
