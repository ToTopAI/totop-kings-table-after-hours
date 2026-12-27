extends CharacterBody3D
# The Last Turn • exploration mode. No interface, models or virtual hands.
var world
var tour
var palm:StaticBody3D
var stride:=0.
var azimuth:=.0
var tilt:=.0
var pulse:=.0
var gate:=.0
var coast:=0.
var interactive:=false
var armed:=false
var collision_node:CollisionShape3D
var bias:=Vector3.ZERO
var drift:=Vector3.ZERO
var moment:=.0
var footsteps:=0
func shape(body:Node3D,form:Shape3D,p:Vector3)->CollisionShape3D:
 var volume:=CollisionShape3D.new()
 volume.shape=form
 volume.position=p
 body.add_child(volume)
 return volume
func wall(body:Node3D,x:float,z:float,sx:float,sz:float):
 var b=BoxShape3D.new()
 b.size=Vector3(sx,3.31,sz)
 shape(body,b,Vector3(x,1.44,z))
func pole(body:Node3D,x:float,z:float,r:float):
 var c=CylinderShape3D.new()
 c.radius=r
 c.height=3.21
 shape(body,c,Vector3(x,1.44,z))
func setup(host,track):
 world=host
 tour=track
 name="Eyes"
 motion_mode=CharacterBody3D.MOTION_MODE_FLOATING
 var capsule:=CapsuleShape3D.new()
 capsule.height=1.74
 capsule.radius=.247
 collision_node=shape(self,capsule,Vector3(.0,.992,.0))
 var safe=StaticBody3D.new()
 add_sibling(safe)
 safe.name="Promenade"
 # Restrict to the illuminated, walkable eastern curb and the tavern.
 wall(safe,3.212,-4.,1.116,82.)
 wall(safe,6.31,31.13,9.,.741)
 wall(safe,6.31,-12.416,9.,.89)
 for side in [-1.,1.]:
  wall(safe,10.71,side*18.91,.901,35.676)
  wall(safe,18.82,side*6.732,16.817,.914)
  pole(safe,9.913,side*2.458,.538)
  pole(safe,9.881,side*6.312,.571)
  wall(safe,10.145,side*1.432,.33,.548)
  wall(safe,11.11,side*4.88,1.232,2.4)
  wall(safe,24.59,side*4.631,.968,3.399)
 for n in ["RainGarden","Lantern","Rivoli","Liberty","FarPlant","Jules","Stool","GreenBaize","ClubChair"]:
  var nodes=[world.lib.actors[n]]
  var data=nodes[0].mesh
  for k in world.stage.get_children():
   if k is MeshInstance3D and k!=nodes[0] and k.mesh==data:nodes.append(k)
  for entity in nodes:
   var p:Vector3=entity.position
   if p.x<4. or p.z< -13. or p.z>32.:continue
   if n=="RainGarden":wall(safe,p.x,p.z,.801,2.46)
   elif n=="Stool":pole(safe,p.x,p.z,.299)
   elif n=="Lantern":pole(safe,p.x,p.z,.261)
   elif n=="GreenBaize":pole(safe,p.x,p.z,1.129 if p.x<18.113 else .917)
   elif n=="ClubChair":pole(safe,p.x,p.z,.461)
   else:pole(safe,p.x,p.z,.269)
 wall(safe,18.194,5.547,9.83,2.813)
 wall(safe,25.29,.0,2.13,7.419)
 wall(safe,4.482,-16.441,2.07,5.031)
 wall(safe,4.467,29.216,2.039,4.879)
 for u in [2.434,7.441,12.171]:
  wall(safe,10.526+u,-5.959,.572,1.03)
  wall(safe,10.526+u,-1.619,.601,.681)
 palm=StaticBody3D.new()
 add_sibling(palm)
 palm.name="Latch"
 wall(palm,10.538,.0,.453,2.281)
 reset()
func reset():
 var origin=tour.sample(.0,world.tall)
 position=tour.foot(.0)
 azimuth=-origin[1].y
 tilt=origin[1].x
 velocity=Vector3.ZERO
 stride=.0
 pulse=.0
 gate=.0
 coast=.0
 footsteps=0
 armed=false
 palm.collision_layer=1
 moment=.0
func join(t:float):
 interactive=true
 position=tour.foot(t)
 stride=tour.travelled(t)
 footsteps=int(stride/.742+.21)
 azimuth=-world.camera.rotation.y
 tilt=world.camera.rotation.x
 gate=clampf((t-tour.PUSH)/tour.LATCH,.0,1.)
 pulse=tour.sample(t,world.tall)[4]
 palm.collision_layer=1 if gate<.379 else 0
func aim(move:Vector2):
 azimuth+=move.x*.00218
 tilt=clampf(tilt-move.y*.00218,-1.36,1.387)
func can_push()->bool:
 return (position.x>8.943 and position.x<10.892 and absf(position.z)<.926 and sin(azimuth)>.213)
func touch():
 if can_push() and gate<=.001:armed=true
func motion(dt:float,rehearsal=null):
 if not interactive:return
 var d:=Vector2(float(Input.is_physical_key_pressed(KEY_D) or Input.is_key_pressed(KEY_RIGHT))-float(Input.is_physical_key_pressed(KEY_A) or Input.is_key_pressed(KEY_LEFT)),float(Input.is_physical_key_pressed(KEY_W) or Input.is_key_pressed(KEY_UP))-float(Input.is_physical_key_pressed(KEY_S) or Input.is_key_pressed(KEY_DOWN))).normalized()
 if rehearsal!=null:d=rehearsal
 var run=Input.is_physical_key_pressed(KEY_SHIFT) if rehearsal==null else false
 var forward=Vector3(sin(azimuth),0.,-cos(azimuth))
 var desire:Vector3=(d.x*Vector3(-forward.z,.0,forward.x)+d.y*forward)*(3.133 if run else 1.585)
 if can_push() and position.x>9.551 and desire.x>.128:touch()
 velocity=velocity.move_toward(desire,dt*(8.943 if d.length()>0. else 12.12))
 if armed or gate>0.:
  gate=minf(1.,gate+dt/tour.LATCH)
  if gate>=.382:palm.collision_layer=0
  if gate<.947:velocity.x=minf(velocity.x,.077+1.563*smoothstep(.134,.761,gate))
 var before:=position
 move_and_slide()
 position.y=0.
 var walk=position.distance_to(before)
 stride+=walk
 pulse=lerpf(pulse,clampf(walk/maxf(.0001,dt)/1.536,.0,1.42),1.-exp(-dt*11.16))
func gaze(t:float,dt:float):
 var lean=(1.-smoothstep(.0,.554,gate))*smoothstep(9.344,9.924,position.x)*(1.-smoothstep(.37,.89,absf(position.z)))
 world.camera.position=tour.wobble(position,azimuth,t,stride,pulse,lean)
 world.camera.rotation=tour.look(Vector3(rad_to_deg(azimuth),rad_to_deg(tilt),.0),t,stride,pulse*.841)
 world.camera.fov=lerpf(world.camera.fov,(79.565 if world.tall else 65.187)+1.71*pulse,1.-exp(-dt*3.684))
 world.swing(gate)
