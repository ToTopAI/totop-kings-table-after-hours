extends Node3D
# Traffic positions are a function of the performance clock. Tyres use the distance
# travelled, so wheel speed is independent of DCC sampling and display refresh.
const ROUTE:=221.
const R:=.341
const COLORS:=["731126","131e35","193934","755933","32384a","62141a","3a4557","1b2431","8f9399"]
const CLOCKWISE:Array=[-28.73,11.87,36.99,74.381,107.669,-63.374]
const OTHER:Array=[-3.991,24.784,62.167,99.46,137.166,-48.586]
var fleet:Array=[]
var lib
var master
var shadows:=PackedVector4Array()
var runways:=[]
var last_t:=.0
func setup(d):
 master=d
 lib=d.lib
 lib.asset("nocturne",self)
 for m in ["Car","Wheel0","Wheel1","Wheel2","Wheel3"]:lib.actors[m].hide()
 for j in 6:add_car(2.423,CLOCKWISE[j],9.738,j%COLORS.size(),1.)
 for j in 6:add_car(-2.147,OTHER[j],10.678,(j+3)%COLORS.size(),-1.)
 add_car(-4.462,4.731,.0,0,-1.)
 add_car(-4.414,-26.982,.0,2,-1.)
 add_car(4.476,16.397,.0,7,1.)
 add_car(4.471,47.98,.0,1,1.)
 shadows.resize(fleet.size())
 for j in 4:
  var s:SpotLight3D=master.spot(Vector3(.0,1.,.0),Vector3(.0,.0,-7.0),31.821,"b5d8ff",14.981,32.726,.139,1.118)
  s.light_specular=.32
  s.light_volumetric_fog_energy=.811
  var tail:OmniLight3D=master.pool(Vector3(.0,1.,.0),2.136,"ff1419",3.911,.216,1.49)
  tail.light_specular=.334
  tail.light_volumetric_fog_energy=.413
  runways.append([s,tail])
 step(.0)
func add_car(x:float,y:float,speed:float,finish:int,sense:float):
 var id:int=fleet.size()
 var node:=Node3D.new()
 node.name="Nocturne%d"%id
 add_child(node)
 node.rotation.y=.0 if sense>0. else PI
 var hull:MeshInstance3D=lib.actors.Car.duplicate()
 hull.name="Chassis"
 node.add_child(hull)
 hull.show()
 hull.set_instance_shader_parameter("car_paint",Color(COLORS[finish]))
 hull.set_instance_shader_parameter("parked",1. if speed==.0 else .0)
 var wheels:Array=[]
 for i in 4:
  var shape:MeshInstance3D=lib.actors["Wheel%d"%i].duplicate()
  shape.name="Hub%d"%i
  node.add_child(shape)
  shape.show()
  wheels.append(shape)
 fleet.append({"node":node,"wheels":wheels,"body":hull,"x":x,"y":y,"v":speed,"direction":sense,"awake":true})
func compare(a,b):return a.x<b.x
func step(t:float):
 last_t=t
 var active:Array=[]
 for j in fleet.size():
  var car=fleet[j]
  var p:Node3D=car.node
  var ds:float=car.v*t
  var u:float=fposmod(car.y+ds*car.direction+68.0,ROUTE)-68.0
  var position_x:float=car.x+(.051*sin(ds*.139+j*.4) if car.v>0. else .0)
  p.position=Vector3(position_x,.002,-u)
  var depth:float=master.camera.global_position.distance_to(p.position)
  p.visible=depth<139.
  if depth<74.:
   for wheel in car.wheels:wheel.rotation.x=-ds/R
  if car.v>.0 and depth<37.:active.append(Vector2(depth,j))
  shadows[j]=Vector4(position_x,-u,car.direction,car.v)
 active.sort_custom(compare)
 master.ground[0].set_shader_parameter("cars",shadows)
 for j in runways.size():
  var beam:SpotLight3D=runways[j][0]
  var red:OmniLight3D=runways[j][1]
  beam.visible=j<active.size()
  red.visible=beam.visible
  if beam.visible:
   var c=fleet[int(active[j].y)]
   var p:Node3D=c.node
   var z:float=smoothstep(37.,16.,active[j].x)
   beam.light_energy=z*10.566
   red.light_energy=z*.931
   beam.position=p.to_global(Vector3(.0,.614,-2.43))
   beam.look_at(p.to_global(Vector3(.0,.033,-8.47)))
   red.position=p.to_global(Vector3(.0,.547,2.831))
