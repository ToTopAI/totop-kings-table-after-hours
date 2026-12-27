extends RefCounted
# Transport the kinetic model, its pivots and the real camera back to the corresponding Blender set.
func matrix(p:Node3D)->Array:
 var t=p.global_transform
 var a=[]
 for axis in [t.basis.x,t.basis.y,t.basis.z,t.origin]:
  a.append_array([axis.x,axis.y,axis.z])
 return a
func send(scene,path):
 var lead=scene.vault
 var rotating:Array=[lead.rose,lead.core,lead.circle,lead.wheel]+lead.cards
 var stream=FileAccess.open(path+"arrangement.bin",FileAccess.WRITE)
 var parts={}
 for i in range(5):
  var piece=rotating[i]
  var data=piece.mesh.surface_get_arrays(0)
  var channels:=[]
  for n in [Mesh.ARRAY_VERTEX,Mesh.ARRAY_TEX_UV,Mesh.ARRAY_COLOR,Mesh.ARRAY_INDEX]:
   var array=data[n]
   var bytes:PackedByteArray=array.to_byte_array() if array!=null else PackedByteArray()
   channels.append([n,stream.get_position(),bytes.size()])
   stream.store_buffer(bytes)
  parts[piece.name]=channels
 stream.close()
 var clock=[]
 for j in range(864):
  var t=j/30.
  scene.shot(t)
  var wheels=[]
  for m in rotating:
   if m.visible:wheels.append(matrix(m))
   else:wheels.append(null)
  var cars=[]
  for ob in scene.traffic.fleet:cars.append(matrix(ob.node))
  var doors=[matrix(scene.lib.actors.LeafL),matrix(scene.lib.actors.LeafR)]
  var rig=matrix(scene.camera)
  rig.append(scene.camera.fov)
  clock.append([t,rig,doors,cars,wheels])
 var output=FileAccess.open(path+"staging.json",FileAccess.WRITE)
 output.store_string(JSON.stringify({"tracks":clock,"geo":parts,"version":1}))
 output.close()
 print("Native DCC transfer ",parts," ",clock.size())
