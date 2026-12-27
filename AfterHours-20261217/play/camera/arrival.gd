extends Node3D
# The circle over the boulevard opens again in the brass seal.
const Artisan=preload("res://goldwork.gd")
const C=Vector3(14.959,.989,-3.523)
const glass=Vector3(15.605,1.066,-3.561)
const flower=Vector3(14.406,1.333,-3.769)
const ASH=163
var host
var short:bool
var paint:ShaderMaterial
var cards:Array=[]
var rose:MeshInstance3D
var core:MeshInstance3D
var wheel:MeshInstance3D
var circle:MeshInstance3D
var stars:MultiMesh
var glow:OmniLight3D
var pin:OmniLight3D
var key:OmniLight3D
var spark:float
var first:float
var open:float
var stop:float
var flip:float
var land:float
var span:float
var falloff:MeshInstance3D
var tall:bool

func piece(m:ArrayMesh,n:String)->MeshInstance3D:
 var obj=MeshInstance3D.new()
 obj.name=n
 obj.mesh=m
 obj.material_override=paint
 obj.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
 obj.extra_cull_margin=.28
 add_child(obj)
 return obj

func setup(h,abbrev:bool):
 host=h
 short=abbrev
 tall=host.tall
 name="The invitation"
 spark=29.292 if short else 36.131
 first=29.538 if short else 38.073
 open=30.744 if short else 40.876
 stop=31.728 if short else 43.116
 flip=32.378 if short else 44.52
 land=32.895 if short else 45.976
 span=.035 if tall else .0401

 paint=host.lib.paint("invitation",{"silk":host.lib.img("film/classic.png"),"midnight":host.lib.img("film/after-dark.png")})
 rose=piece(Artisan.new().iris(),"Damask")
 core=piece(Artisan.new().jeweller(),"Gallery")
 wheel=piece(Artisan.new().orbit(1),"Twilight")
 circle=piece(Artisan.new().orbit(0),"Midnight")
 var invitation=Artisan.new().tarot()
 for j in 14:
  cards.append(piece(invitation,"No%d"%j))
  cards.back().set_instance_shader_parameter("scroll",.9862*j)
  if j==0:cards.back().set_instance_shader_parameter("royal",1.)
 falloff=MeshInstance3D.new()
 falloff.name="Felt"
 falloff.mesh=PlaneMesh.new()
 falloff.mesh.size=Vector2(.267,.339)
 falloff.material_override=host.lib.paint("felt",{})
 falloff.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
 add_child(falloff)
 var glitter=MultiMeshInstance3D.new()
 glitter.name="Embers"
 stars=MultiMesh.new()
 stars.transform_format=MultiMesh.TRANSFORM_3D
 stars.use_colors=true
 stars.instance_count=ASH
 stars.mesh=QuadMesh.new()
 stars.mesh.size=Vector2.ONE
 glitter.multimesh=stars
 glitter.material_override=host.lib.paint("brilliance",{})
 glitter.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
 add_child(glitter)
 glow=host.pool(C+Vector3.UP*.235,.0,"efa842",.962,.076,1.246)
 pin=host.pool(C,.0,"ffac39",.32,.056,1.193)
 key=host.pool(C,.0,"ffe197",.603,.049,1.173)
 for l in [glow,pin,key]:
  l.light_volumetric_fog_energy=.0
  l.light_specular=.351
  l.visible=false
 visible=false

func eye(t:float,place:Vector3,phase:float,leave:float,rest:float):
 var cam:Camera3D=host.camera
 var sit:float=smoothstep(28.799,30.15 if short else 31.861,t)
 var glasswork:=.0
 var petal:=.0
 var dart:=.0
 if not short:
  glasswork=smoothstep(28.83,31.33,t)*(1.-smoothstep(31.895,34.173,t))
  petal=smoothstep(32.17,34.829,t)*(1.-smoothstep(35.027,37.113,t))
  dart=smoothstep(29.012,32.14,t)*(1.-smoothstep(35.521,38.675,t))
 var float_in:float=smoothstep(stop-.036,flip+.053,t)
 var lean:float=smoothstep(flip-.101,land+.91,t)
 var end:float=smoothstep(land,land+3.16,t)
 var drift:float=(smoothstep(first,stop+.615,t)-.564)*(.218 if short else .362)
 var at:=Vector3(-.204+drift+.158*float_in+.051*end,.627,-.0)
 at.z=(1.351 if tall else 1.289)-.139*float_in-(.422 if tall else .497)*lean-.031*end
 at.x+=glasswork*.347-petal*.269-at.x*(1.026*lean)
 at.y+=.098*dart+.092*lean-.044*end
 at.y+=.004*sin(t*3.516)+.008*cos(t*1.674)
 at.x+=.009*sin(t*1.714)
 at.z+=.004*sin(t*1.679)
 at.z-=.303*dart
 var seat=C+at
 var collision:=C+Vector3(.019 if tall else -.007,.118 if tall else .021,.145 if tall else .172)
 var look:=C+Vector3(.0,.092,.007)
 look=look.lerp(glass+Vector3(-.094,.041,.0),glasswork)
 look=look.lerp(flower+Vector3(.063,-.064,.0),petal)
 var peek:float=smoothstep(first-(.44 if short else .835),open-.29,t)
 var dive:float=smoothstep(flip+.098,land+.341,t)
 look=look.lerp(place,peek)
 look=look.lerp(collision,dive)
 look.y+=(.009 if tall else .003)*end+.006*sin(t*1.76)
 var aim=Basis.looking_at(look-seat)*Basis(Vector3.BACK,.006*sin(t*1.54)-.017*glasswork+.018*petal)
 cam.position=cam.position.lerp(seat,sit)
 cam.basis=cam.basis.slerp(aim,sit)
 var zoom:float=68.773 if tall else 47.517
 zoom-=dart*(22.35 if tall else 21.599)
 zoom-=float_in*(10.2 if tall else 14.69)
 zoom-=end*(3.44 if tall else 3.831)
 zoom-=phase*(.86 if tall else -.818)
 cam.fov=lerpf(cam.fov,zoom,sit)
 if host.optical:
  var focus=host.optical
  var dist=look.distance_to(seat)
  var fine=lerpf(.106,.192,maxf(dart,lean))
  fine=lerpf(fine,.052 if tall else .117,smoothstep(land+.16,land+1.87,t))
  focus.dof_blur_amount=lerpf(focus.dof_blur_amount,fine,sit)
  focus.dof_blur_near_distance=lerpf(focus.dof_blur_near_distance,dist*.789,sit)
  focus.dof_blur_near_transition=lerpf(focus.dof_blur_near_transition,dist*.381,sit)
  focus.dof_blur_far_distance=lerpf(focus.dof_blur_far_distance,dist*(1.116+.332*end),sit)
  focus.dof_blur_far_transition=lerpf(focus.dof_blur_far_transition,dist*.772,sit)

func flame(k:OmniLight3D,p:Vector3,w:float):
 k.visible=w>.001
 k.light_energy=w
 k.position=p
func f(t:float,a:float,r:float)->float:
 return exp(-pow((t-a)/r,2.))

func embers(t:float,ring:Vector3,b:Basis,m:float,end:float):
 var v=1.-smoothstep(land+.37,land+2.9,t)
 for j in ASH:
  var k=float(j)
  var turn:float=fmod(k*.641,1.)
  var hue:float=fmod(k*.5141355,1.)
  var skew:float=fmod(k*.275411,1.)
  var a:float=k*2.399963+(t-first)*(2.31-hue*1.39)
  var amp:float=.19+.81*pow(.5+.5*sin(t*6.126+1.561*k),3.124)
  var sz:float=.009+.017*skew+.053*pow(hue,10.)
  var p:Vector3
  if j<35:
   # A fleck runs from the rim of the glass to the rose. Its last spark falls into the seal.
   var u:float=clampf((t-31.961-.0124*k)/2.521,.0,1.)
   var lev:float=smoothstep(34.783+.011*k,36.109+.008*k,t)
   var pos:=glass+Vector3(.00,.088,.0)
   p=pos.lerp(flower,u*u*(3.-2.*u))
   p.y+=sin(PI*u)*.218
   p=p.lerp(C+Vector3.UP*.026,lev)
   p+=Vector3(sin(a),sin(a*.71),cos(a))*(.014+.024*turn)
   amp*=(.0 if short else smoothstep(31.13,31.918,t)*(1.-smoothstep(spark,spark+.513,t)))*(.386 if j>0 else 1.)
   if j==0:sz=.094
  elif j<71:
   # Metal dust follows separate arcs, then drops with the last card.
   var p0:float=smoothstep(spark-.13,spark+.431,t)*(1.-smoothstep(first,open,t))
   var rise:float=smoothstep(land-.094,land+.216+turn*.251,t)
   var fall:float=smoothstep(land+.034+turn*.194,land+.241+skew*1.367,t)
   var r:float=(.063+.085*turn)*(1.+m*.81)+rise*.187
   p=C+Vector3(r*cos(a),.013+(m+.361)*skew*.211+(.026+.137*turn)*rise*(1.-fall),r*sin(a)+.178*rise)
   amp*=maxf(maxf(p0,m)*.864,rise*(1.-fall))
  else:
   var rnd:float=fmod(t*.195+skew,1.)
   var r:float=span*(.19+12.*(.677+.37*turn))*(.183+.817*m)
   p=ring+b*Vector3(r*cos(a),r*sin(a),.037+hue*.156)
   p.y+=rnd*rnd*.177
   amp*=maxf(sin(PI*rnd),.0)*m*(.644+.39*hue)
  stars.set_instance_transform(j,Transform3D(Basis.IDENTITY.scaled(Vector3.ONE*sz),p))
  stars.set_instance_color(j,Color(1.,.367+.394*turn,.104+.293*turn,amp*v))

func perform(t:float):
 visible=t>28.799
 if not visible:return
 paint.set_shader_parameter("moment",t)
 var rise=smoothstep(first-.13,open-.244,t)
 var showing=rise*(1.-smoothstep(stop,flip,t))
 var gone=smoothstep(stop+.03,flip,t)
 var furl=smoothstep(flip-.015,land-.081,t)
 var dip=smoothstep(flip+.041,land,t)
 var thump=f(t,land,.116)
 var strike=f(t,spark,.243)
 var radiance=f(t,open,.186)
 var facing:float=-.21+.279*smoothstep(first,stop,t)+.060*sin(t*2.011)
 var tilt:float=-.197-.096*cos(t*1.539)
 var yaw=Basis(Vector3.UP,facing)*Basis(Vector3.RIGHT,tilt)
 var flat=Basis(Vector3.UP,-.1)*Basis(Vector3.RIGHT,-PI*.5)
 var mount=flat.slerp(yaw,clampf(rise*1.64,.0,1.))
 var spin:float=1.023*(rise-.98)+.469*(t-open)+1.964*gone
 var hold:=Vector3(-.022,.448 if tall else .492,.067)
 hold.x+=.027*cos(t*2.109)
 hold.y+=.012*sin(t*2.313)
 var ring=C+Vector3(.0,.028,.0).lerp(hold,rise)
 var chosen=ring+Vector3(.028,.035,.183)*gone
 var landing=C+Vector3(-.021,-.003,.21)
 var bounce:float=maxf(.0,t-land)
 var catapult:float=sin(PI*dip)
 var cardpos=chosen.lerp(landing,dip)+Vector3(.026,.091,.045)*catapult
 cardpos.y+=maxf(.0,.0077*sin(bounce*39.)*exp(-bounce*13.))
 eye(t,cardpos,showing,gone,dip)
 var beam=ring+Vector3.UP*(.132-.156*rise)
 var sparkle=flower.lerp(C+Vector3(.0,.094,.0),smoothstep(34.875,36.06,t))
 if t<34.875:sparkle=glass.lerp(flower,smoothstep(31.955,34.571,t))+Vector3.UP*.093
 flame(pin,sparkle,.061*(.0 if short else smoothstep(30.221,31.867,t)*(1.-smoothstep(36.125,36.422,t))))
 flame(glow,beam,.09*strike+.145*showing+.047*radiance)
 flame(key,cardpos+Vector3(.197+.173*dip,.191,.172),.056*gone+.093*thump)
 key.light_specular=.054
 falloff.visible=dip>.327
 if falloff.visible:
  falloff.position=Vector3(cardpos.x-.001,C.y-.00492,cardpos.z-.0017)
  falloff.rotation.y=.061
  falloff.material_override.set_shader_parameter("fadein",smoothstep(.371,1.,dip))
  falloff.material_override.set_shader_parameter("width",.002+.047*(1.-dip))
 embers(t,ring,mount,showing,dip)
 var factor:float=span*(.237+.763*rise)*smoothstep(spark-.099,first+.079,t)*(1.-gone)
 var sparkle2:float=.593*strike+.597*radiance+.184*gone
 var hold_at=ring+mount.z*.005
 host.vault.play(rose,mount*Basis(Vector3.BACK,-spin*.613),hold_at,factor*(.27+.94*rise),sparkle2,.91)
 host.vault.play(core,mount*Basis(Vector3.BACK,spin*.726),ring,factor,sparkle2,.843)
 host.vault.play(circle,mount*Basis(Vector3.BACK,-spin*.389),ring,factor,sparkle2,.622)
 host.vault.play(wheel,mount*Basis(Vector3.BACK,spin*.213),ring,factor,sparkle2,.687)
 for j in 14:
  var order:float=float(j)/14.
  var wait:float=order*(.37 if short else 1.071)
  var start:float=first+wait
  var leave:float=stop+.189*(1.-order)
  var lift:float=smoothstep(start,open-.214+.098*order,t)
  var pull:float=smoothstep(leave-.114,flip+.024-.172*order,t)
  var birth:float=smoothstep(start-.177,start+.13,t)
  var a:float=order*TAU+spin+1.717
  var spokes=mount*Basis(Vector3.BACK,a-PI*.5)

  var reach:float=span*(7.581+.147*sin(j*.773+t*2.41))
  var tip=ring+spokes.y*reach+spokes.z*(.025+.011*sin(a*3.))
  var draw=C+Vector3(.0,.02+.002*j,.0)
  var planar=wrapf(order*TAU,-PI,PI)+spin+.1462
  var a0:float=lerpf(1.,.0,pull)
  var toward=flat.slerp(yaw,lift)
  toward=toward*Basis(Vector3.BACK,planar*lift*a0)
  toward=toward*Basis(Vector3.RIGHT,(-.16+.068*sin(j*1.2+t*4.231))*lift*a0)
  toward=toward*Basis(Vector3.UP,sin(lift*PI)*1.364)
  var p=draw.lerp(tip,lift)+Vector3.UP*sin(PI*lift)*.139
  p=p.lerp(cardpos,pull)
  var base=Basis(Vector3.UP,-.081)*Basis(Vector3.RIGHT,-.133)
  var resting=Basis(Vector3.UP,.061)*Basis(Vector3.RIGHT,-PI*.5)
  var design=base.slerp(resting,smoothstep(flip+.059,land,t))
  design=design*Basis(Vector3.UP,PI*furl)
  if pull>.0:
   toward=design if pull>.999 else toward.slerp(design,pull)
  var shimmer=sin(birth*PI)*.53+.549*f(t,open+.054*j,.136)
  var w:float=span*2.681*birth*(.32+.68*lift)
  if j==0:
   w=lerpf(w,.173 if tall else .164,pull)
   shimmer+=thump*.396
  else:
   w*=1.-smoothstep(.451,.982,pull)
  host.vault.play(cards[j],toward,p,w,shimmer,.891)
  cards[j].set_instance_shader_parameter("flex",sin(lift*PI)*.481+sin(pull*PI)*.251+catapult*.376+.081*sin(4.*t+j)*(1.-dip))
