extends RefCounted
# Blender mesh catalogue. Parts can be instanced or hinged independently in the running street.
var cache := {}
var shaders := {}
var actors := {}
var source_sets := {}
var total_triangles: int = 0
var tick: float = 0.
func shader_named(n: String) -> Shader:
 if not n in shaders:
  var sh:=Shader.new()
  sh.code=FileAccess.get_file_as_string("res://"+n+".gdshader")
  shaders[n]=sh
 return shaders[n]
func img(n: String) -> Texture2D:
 if not n in cache:
  var path:="res://"+n
  var data:=FileAccess.get_file_as_bytes(path)
  var im:=Image.new()
  var code = im.load_jpg_from_buffer(data) if n.ends_with(".jpg") else im.load_png_from_buffer(data)
  if code:
   push_error("Could not unpack "+path)
   return null
  im.generate_mipmaps()
  cache[n]=ImageTexture.create_from_image(im)
 return cache[n]
func tile(name: String,channel: String="diff",size: String="1k")-> Texture2D:
 return img("tile/"+name+"_"+channel+"_"+size+".jpg")
func paint(sname:String, data:Dictionary) -> ShaderMaterial:
 var m:=ShaderMaterial.new()
 m.shader=shader_named(sname)
 for key in data:m.set_shader_parameter(key,data[key])
 return m
func volume() -> Texture3D:
 if "indirect" in cache:return cache.indirect
 var stream=FileAccess.open("res://film/indirect.ktl",FileAccess.READ)
 var w:int=stream.get_32()
 var h:int=stream.get_32()
 var depth:int=stream.get_32()*3
 var layers:Array[Image]=[]
 for i in depth:
  var b=stream.get_buffer(w*h*8)
  layers.append(Image.create_from_data(w,h,false,Image.FORMAT_RGBAH,b))
 stream.close()
 var v=ImageTexture3D.new()
 if v.create(Image.FORMAT_RGBAH,w,h,depth,false,layers)!=OK:push_error("indirect transfer")
 cache.indirect=v
 return v
func set_palette(chart:Array) -> ShaderMaterial:
 var pix:=Image.create(chart.size(),3,false,Image.FORMAT_RGBAF)
 for i in chart.size():
  var a:Array=chart[i]
  for j in 3:
   pix.set_pixel(i,j,Color(a[j*4],a[j*4+1],a[j*4+2],a[j*4+3]))
 return paint("architecture",{"paint_chart":ImageTexture.create_from_image(pix),
 "volume":volume(),"contact":img("film/contact.png"),
 "bark":tile("bark_brown_01"),"bark_bump":tile("bark_brown_01","nor_gl"),
 "wood":tile("wood_table_001","diff","2k"),"wood_bump":tile("wood_table_001","nor_gl","2k"),
 "stone":tile("plastered_wall_02"),"stone_bump":tile("plastered_wall_02","nor_gl"),
 "brick":tile("brick_wall_001"),"brick_bump":tile("brick_wall_001","nor_gl"),
 "timber":tile("wood_floor_deck"),"timber_bump":tile("wood_floor_deck","nor_gl"),
 "cards":img("film/classic.png")})
func read_transform(a:Array)->Transform3D:
 return Transform3D(Basis(Vector3(a[0],a[1],a[2]),Vector3(a[3],a[4],a[5]),Vector3(a[6],a[7],a[8])),Vector3(a[9],a[10],a[11]))
func unpack_vectors(stream:FileAccess, n:int, terms:int) -> Variant:
 var b:=PackedByteArray()
 b.resize(8)
 b.encode_u32(0,TYPE_PACKED_VECTOR3_ARRAY if terms==3 else TYPE_PACKED_VECTOR2_ARRAY)
 b.encode_u32(4,n)
 b.append_array(stream.get_buffer(4*terms*n))
 return bytes_to_var(b)
func asset(n:String,house:Node3D)->void:
 var file:="res://models/"+n
 var doc:Dictionary=JSON.parse_string(FileAccess.get_file_as_string(file+".json"))
 var paintset:=set_palette(doc.materials)
 source_sets[n]=paintset
 var stream=FileAccess.open(file+".ktm",FileAccess.READ)
 for part in doc.parts:
  var k:String=part.id
  var amount:int=int(part.vertices)
  var isize:int=int(part.indices)
  var raw:Array=[]
  raw.resize(Mesh.ARRAY_MAX)
  stream.seek(int(part.at))
  raw[Mesh.ARRAY_VERTEX]=unpack_vectors(stream,amount,3)
  raw[Mesh.ARRAY_NORMAL]=unpack_vectors(stream,amount,3)
  raw[Mesh.ARRAY_TEX_UV]=unpack_vectors(stream,amount,2)
  raw[Mesh.ARRAY_TEX_UV2]=unpack_vectors(stream,amount,2)
  raw[Mesh.ARRAY_INDEX]=stream.get_buffer(4*isize).to_int32_array()
  var shape:=ArrayMesh.new()
  shape.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,raw)
  shape.surface_set_material(0,paintset)
  var module:=MeshInstance3D.new()
  module.name=k
  module.mesh=shape
  module.transform=read_transform(part.transform)
  if k.begins_with("Far") or k.begins_with("Lights"):module.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
  actors[k]=module
  house.add_child(module)
  total_triangles+=int(isize/3.0)
 stream.close()
 for inst in doc.instances:
  var node=actors[inst[0]].duplicate()
  node.transform=read_transform(inst[1])
  house.add_child(node)
func clone(src:String,id:String,parent:Node3D) -> MeshInstance3D:
 var node:MeshInstance3D=actors[src].duplicate()
 node.name=id
 actors[id]=node
 parent.add_child(node)
 return node
