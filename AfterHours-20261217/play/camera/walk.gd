extends Node3D
# The Last Turn. All real-time meshes and shader inputs are loaded from this directory.
const Library=preload("res://catalogue.gd")
var lib:=Library.new()
var traffic:=preload("res://traffic.gd").new()
var stage:=Node3D.new()
var vault:=preload("res://vault.gd").new()
var tour:=preload("res://tour.gd").new()
var guest:=preload("res://guest.gd").new()
var venue:=preload("res://venue.gd").new()
var rehearsal
var following:=true
var cine_index:=0
var magazine
var aperture:Array=[]
var micro:=0
var shutter_started:=false
var zoomode:=false
var coda
var timecodes:Array=[]
var gate:=.0
var waiting:bool=false
var capture_started:int=0
var riglog:Array=[]
var camera:=Camera3D.new()
var env:=Environment.new()
var args:={}
var elapsed:float=0.
var pool_view:SubViewport
var reflected:Camera3D
var ground:Array=[]
var hinged:Dictionary={}
var onset:float=-5.0
var check:=false
var reel:FileAccess
var plate:Viewport
var optical:CameraAttributesPractical
var mark_focus:Array=[
 [0.,6.311,.053],[.531,3.117,.076],[1.317,5.231,.061],[2.178,15.913,.036],[3.291,28.611,.014],
 [6.137,24.846,.019],[10.547,19.34,.019],[12.476,13.618,.03],[13.274,5.031,.054],
 [13.622,2.52,.064],[13.846,2.413,.071],[14.523,7.411,.041],[15.381,8.321,.027],
 [17.367,5.928,.028],[18.927,3.617,.047],[20.458,1.282,.071],[21.37,.722,.097],
 [21.649,.717,.102],[21.894,.873,.144],[22.128,1.683,.106],[22.467,4.542,.041],[22.916,7.317,.019],
 [24.113,6.372,.019],[25.376,4.228,.023],[26.371,3.393,.039],[27.348,2.577,.064],[28.81,2.079,.086]]
var tall:=false
var film:=false
var silent:=false
var path:=""
var proof_id:=0
var passes:=0
var tick:=0
var views:Array=[
 [[5.871,1.603,.024],[10.526,1.878,.027],51.,0.],
 [[6.447,1.681,5.437],[10.526,2.121,.317],56.,0.],
 [[8.493,1.689,.127],[10.52,1.701,.018],59.,.29],
 [[7.443,1.731,.026],[11.745,1.738,-.014],57.,1.],
 [[9.723,1.631,.139],[14.472,1.68,-.065],61.,1.]]
func vec(a:Array) -> Vector3:
 return Vector3(a[0],a[1],a[2])
func _ready():
 for i in OS.get_cmdline_user_args():
  var kv=i.split("=",true,1)
  if kv.size()>1:args[kv[0]]=kv[1]
  else:args[i]=true
 check="proof" in args
 film="take" in args
 silent="mute" in args
 plate=get_viewport()
 if "canvas" in args and (film or check):
  var dims=args.canvas.split("x")
  var v=SubViewport.new()
  v.size=Vector2i(int(dims[0]),int(dims[1]))
  v.world_3d=get_viewport().world_3d
  v.render_target_update_mode=SubViewport.UPDATE_ALWAYS
  v.positional_shadow_atlas_size=4096
  v.msaa_3d=Viewport.MSAA_4X
  v.screen_space_aa=Viewport.SCREEN_SPACE_AA_FXAA
  v.name="Negative"
  add_child(v)
  plate=v
  get_viewport().disable_3d=true
 tall=plate.size.x<plate.size.y
 path=args.get("path","user://")
 if not path.ends_with("/"):path+="/"
 print("Runtime files ",OS.get_user_data_dir()," output ",path)
 add_child(stage)
 stage.name="Street"
 if plate==get_viewport():add_child(camera)
 else:plate.add_child(camera)
 camera.name="Guest"
 camera.current=true
 camera.near=.049
 camera.far=617.
 camera.cull_mask=1|2|4
 camera.keep_aspect=Camera3D.KEEP_HEIGHT
 if 'msaa' in args:plate.msaa_3d=int(args.msaa)
 if "taa" in args:plate.use_taa=true
 if 'fxaa' in args:plate.screen_space_aa=int(args.fxaa)
 plate.use_debanding=true
 if "lens" in args:
  optical=CameraAttributesPractical.new()
  camera.attributes=optical
  optical.dof_blur_near_enabled=true
  optical.dof_blur_far_enabled=true
  RenderingServer.camera_attributes_set_dof_blur_quality(RenderingServer.DOF_BLUR_QUALITY_HIGH,false)
  RenderingServer.camera_attributes_set_dof_blur_bokeh_shape(RenderingServer.DOF_BOKEH_HEXAGON)
 lighting()
 lib.asset("door",stage)
 lib.asset("inn",stage)
 lib.asset("setting",stage)
 lib.actors.CutGlass.material_override=lib.paint("crystal",{})
 lib.asset("arcade",stage)
 lib.asset("horizon",stage)
 lib.asset("lane",stage)
 # Leave a break in the tree canopy at the entrance.
 for plant in stage.get_children():
  if plant is MeshInstance3D and plant.mesh==lib.actors.Jules.mesh and absf(plant.position.z-5.48)<.02:
   plant.mesh=lib.actors.RainGarden.mesh
   plant.transform=Transform3D(Basis.IDENTITY.scaled(Vector3(1.169,1.023,1.174)),plant.position)
 streetlamps()
 flood()
 pavements()
 add_child(traffic)
 traffic.setup(self)
 add_child(vault)
 vault.setup(self)
 light_bar()
 if "coda" in args:
  coda=preload("res://arrival.gd").new()
  add_child(coda)
  coda.setup(self,str(args.coda)=="radio")
 for n in ["LeafL","LeafR"]:hinged[n]=lib.actors[n].transform
 add_child(guest)
 guest.setup(self,tour)
 add_child(venue)
 if not silent or "audioaudit" in args:venue.open(self)
 if "verify" in args:
  rehearsal=preload("res://rehearsal.gd").new()
  restart(false)
  return
 print("Meshes ",lib.actors.size()," Triangles ",lib.total_triangles)
 if "post" in args:preload("res://handoff.gd").new().send(self,path)
 if "audit" in args:
  print("SCENE OK")
  get_tree().quit()
  return
 if "set" in args:views=JSON.parse_string(args.set)
 if "times" in args:views=JSON.parse_string(args.times)
 if film:
  if "raw" in args:
   reel=FileAccess.open(path+str(args.take)+".rgb",FileAccess.WRITE)
   if reel==null:
    push_error("Picture storage "+path)
    get_tree().quit(41)
    return
  var rate=float(args.get("rate","30.0"))
  if "expose" in args:
   aperture=JSON.parse_string(FileAccess.get_file_as_string("res://"+str(args.expose)+".json"))
   magazine=preload("res://print.gd").new()
   magazine.setup(self)
   for stack in aperture:timecodes.append(float(stack[stack.size()>>1][0]))
  elif "track" in args:timecodes=JSON.parse_string(FileAccess.get_file_as_string(args.track))
  else:
   for f in range(int(args.get("first",0)),int(args.get("last",roundi(tour.DURATION*rate)))):
    timecodes.append(float(f)/rate)
  cine_index=int(args.get("index",0))
  capture_started=Time.get_ticks_msec()
  shot(timecodes[cine_index])
  RenderingServer.frame_post_draw.connect(receive)
  return
 if check:
  plate.disable_3d=false
  inspect(proof_id)
  RenderingServer.frame_post_draw.connect(rendered)
 else:
  following=("auto" in args)
  Input.mouse_mode=Input.MOUSE_MODE_CAPTURED
  restart(following)
func lighting():
 var node:=WorldEnvironment.new()
 node.environment=env
 add_child(node)
 env.background_mode=Environment.BG_SKY
 env.sky=Sky.new()
 env.sky.sky_material=lib.paint("dusk",{})
 env.background_energy_multiplier=.791
 env.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR
 env.ambient_light_color=Color("90b9f9")
 env.ambient_light_energy=.163
 env.reflected_light_source=Environment.REFLECTION_SOURCE_SKY
 env.tonemap_mode=Environment.TONE_MAPPER_ACES
 env.tonemap_white=3.986
 env.tonemap_exposure=1.036
 env.fog_enabled=true
 env.fog_light_color=Color("789bea")
 env.fog_light_energy=.167
 env.fog_density=.00713
 env.fog_aerial_perspective=.252
 env.fog_sky_affect=.07
 env.fog_sun_scatter=.058
 env.ssao_enabled=true
 env.ssao_intensity=3.151
 env.ssao_radius=.596
 env.ssao_power=1.53
 env.ssao_detail=.68
 env.ssao_light_affect=.764
 env.ssil_enabled=true
 env.ssil_radius=2.163
 env.ssil_intensity=.716
 env.glow_enabled=true
 env.glow_blend_mode=Environment.GLOW_BLEND_MODE_ADDITIVE
 env.glow_bloom=.003
 env.glow_normalized=true
 env.glow_hdr_threshold=.891
 env.glow_hdr_scale=.911
 env.glow_hdr_luminance_cap=10.37
 env.glow_intensity=.427
 env.glow_strength=.974
 for i in 7:env.set_glow_level(i,[.03,.231,.631,.861,1.,.826,.621][i])
 if not "dry" in args:
  env.volumetric_fog_enabled=true
  env.volumetric_fog_density=.00324
  env.volumetric_fog_albedo=Color("e2e9ff")
  env.volumetric_fog_emission=Color("2e4158")
  env.volumetric_fog_emission_energy=.691
  env.volumetric_fog_gi_inject=.0
  env.volumetric_fog_anisotropy=.314
  env.volumetric_fog_length=67.38
  env.volumetric_fog_detail_spread=2.357
  env.volumetric_fog_temporal_reprojection_enabled=false
  env.volumetric_fog_ambient_inject=.394
  env.volumetric_fog_sky_affect=.234
 env.adjustment_enabled=true
 env.adjustment_contrast=1.044
 env.adjustment_saturation=1.012
 var moon:=DirectionalLight3D.new()
 add_child(moon)
 moon.name="Cold edge"
 moon.rotation_degrees=Vector3(-42.,-36.,-15.)
 moon.light_color=Color("9bcfff")
 moon.light_energy=.477
 moon.light_specular=.814
 moon.shadow_enabled=true
 moon.shadow_bias=.049
 moon.directional_shadow_max_distance=51.
 moon.directional_shadow_fade_start=.76
 for side in [-1,1]:
  var f:float=side
  for item in [2.55,6.27]:
   pool(Vector3(9.891,2.603,f*item),3.893,"ffab4d",3.714,.136,1.5,item<3.)
  pool(Vector3(10.055,2.198,f*1.447),1.683,"ff9c32",2.563,.29,1.334)
  pool(Vector3(10.964,1.622,f*4.143),2.279,"ffb451",3.94,.31,1.344)
  spot(Vector3(8.72,.336,f*1.811),Vector3(9.334,4.018,f*1.473),8.516,"ff832e",5.771,34.,.115,1.926)
 pool(Vector3(9.792,3.191,.249),3.428,"ffad43",2.914,.168,1.386)
 pool(Vector3(8.714,1.928,.573),1.285,"ffbf89",3.614,.463,1.079)
func pool(p:Vector3,power:float,color:String,radius:float,sz:=.179,fall:=1.68,casts:=false)->OmniLight3D:
 var light:=OmniLight3D.new()
 add_child(light)
 light.position=p
 light.light_energy=power*.364
 light.light_size=sz*.139 if casts else 0.
 light.light_color=Color(color)
 light.light_specular=.283 if casts else .092
 light.omni_range=radius
 light.omni_attenuation=fall
 light.shadow_enabled=casts
 light.shadow_bias=.031
 light.shadow_normal_bias=.514
 light.shadow_blur=1.261
 light.shadow_opacity=.936
 return light
func spot(p:Vector3,end:Vector3,power:float,color:String,radius:float,angle:float,sz:=.084,fall:=1.68,casts:=false)->SpotLight3D:
 var light:=SpotLight3D.new()
 add_child(light)
 light.position=p
 light.light_energy=power*.364
 light.light_size=sz*.139 if casts else 0.
 light.light_color=Color(color)
 light.light_specular=.178
 light.spot_range=radius
 light.spot_angle=angle
 light.spot_angle_attenuation=1.041
 light.spot_attenuation=fall
 light.shadow_enabled=casts
 light.shadow_bias=.021
 light.shadow_normal_bias=.438
 light.shadow_blur=1.194
 light.look_at(end)
 return light
func swing(t:float):
 gate=t
 var l:Transform3D=hinged.LeafL
 var r:Transform3D=hinged.LeafR
 lib.actors.LeafL.transform=Transform3D(Basis(Vector3.UP,1.464*smoothstep(.0,.953,t))*l.basis,l.origin)
 lib.actors.LeafR.transform=Transform3D(Basis(Vector3.UP,-1.531*smoothstep(.036,1.,t))*r.basis,r.origin)
func inspect(i:int):
 var v=views[i]
 if "times" in args:
  shot(float(v))
  return
 camera.position=vec(v[0])
 camera.look_at(vec(v[1]))
 camera.fov=v[2]
 swing(v[3])
 if v.size()>4:elapsed=float(v[4])
 update_world()
func update_world():
 reflect_view()
 traffic.step(elapsed)
 vault.step(elapsed)
 for s in ground:s.set_shader_parameter("moment",elapsed)
 for k in lib.source_sets:
  lib.source_sets[k].set_shader_parameter("moment",elapsed)
func rendered():
 passes+=1
 if passes<(int(args.get("settle",8)) if proof_id==0 else int(args.get("settle",5))):return
 passes=0
 var snap:=plate.get_texture().get_image()
 var file:String=path+str(args.proof)+"-%02d.png"%proof_id
 var result:=snap.save_png(file)
 print("Output ",file," ",result,"  ",snap.get_size()," ",Time.get_ticks_msec())
 proof_id+=1
 if proof_id>=views.size():
  RenderingServer.frame_post_draw.disconnect(rendered)
  get_tree().quit()
 else:inspect(proof_id)
func restart(ride:bool):
 following=ride
 elapsed=.0
 guest.reset()
 venue.reset()
 guest.interactive=not ride
 shot(.0)
 if not ride:
  guest.join(.0)
  guest.tilt=-.078
  guest.azimuth=-.137
  guest.gaze(.0,.0)
func shot(t:float):
 elapsed=t
 var info=tour.sample(t,tall)
 camera.position=info[0]
 camera.rotation=info[1]
 camera.fov=info[2]
 swing(info[3])
 if optical:
  var j=0
  while j<mark_focus.size()-2 and t>mark_focus[j+1][0]:j+=1
  var a=mark_focus[j]
  var b=mark_focus[j+1]
  var ratio=smoothstep(a[0],b[0],t)
  var dist=1./lerpf(1./a[1],1./b[1],ratio)
  optical.dof_blur_amount=lerpf(a[2],b[2],ratio)*float(args.lens)
  optical.dof_blur_near_distance=dist*.612
  optical.dof_blur_near_transition=dist*.451
  optical.dof_blur_far_distance=dist*1.206
  optical.dof_blur_far_transition=dist*1.06
 update_world()
 if coda:coda.perform(t)
func receive():
 passes+=1
 var stable=1 if shutter_started else int(args.get("settle",11)) if cine_index==int(args.get("index",0)) else int(args.get("samples",1))
 if passes<stable:return
 passes=0
 if magazine:
  if not shutter_started:
   shutter_started=true
   next_pose()
   return
  if micro<aperture[cine_index].size()-1:
   micro+=1
   next_pose()
   return
 var name=path+str(args.take)+"%05d.png"%cine_index
 var pic:Image=magazine.scan() if magazine else plate.get_texture().get_image()
 var r=OK
 if reel!=null:
  pic.convert(Image.FORMAT_RGB8)
  var bytes=pic.get_data()
  if not reel.store_buffer(bytes):r=ERR_FILE_CANT_WRITE
 else:r=pic.save_png(name)
 if r:
  push_error("Could not save "+name)
  get_tree().quit(40)
  return
 if cine_index%30==0:
  print("Frame ",cine_index," clock ",elapsed," px ",pic.get_size()," elapsed ms ",Time.get_ticks_msec()-capture_started)
 var p=camera.position
 var a=camera.rotation
 riglog.append([elapsed,p.x,p.y,p.z,a.x,a.y,a.z,camera.fov,gate])
 cine_index+=1
 if cine_index>=timecodes.size():
  RenderingServer.frame_post_draw.disconnect(receive)
  if reel:
   reel.close()
   reel=null
  var out=FileAccess.open(path+str(args.take)+"motion.json",FileAccess.WRITE)
  out.store_string(JSON.stringify(riglog))
  out.close()
  print("END TAKE ",cine_index," ",Time.get_ticks_msec()-capture_started)
  get_tree().quit()
 else:
  if "relax" in args:
   OS.delay_msec(maxi(int(args.relax),48))
   if cine_index%27==0:
    var msg:Array=[]
    for j in range(6):
     msg.clear()
     var ret=OS.execute("nvidia-smi",["--query-gpu=temperature.gpu","--format=csv,noheader,nounits"],msg,true,false)
     if ret!=0 or msg.is_empty():break
     var temp=int(str(msg[0]).strip_edges().split("\n")[0])
     if temp<88:break
     OS.delay_msec(2537 if temp<90 else 8900)
  if magazine:
   micro=0
   next_pose()
  else:shot(timecodes[cine_index])
func next_pose():
 var p=aperture[cine_index][micro]
 magazine.expose(micro==0,p[1])
 shot(p[0])
 if "dwell" in args:OS.delay_msec(int(args.dwell))
func _unhandled_input(e):
 if film or check:return
 if e is InputEventKey and e.is_pressed() and not e.echo:
  if e.keycode==KEY_ESCAPE:
   get_tree().quit()
   return
  if following and (e.physical_keycode in [KEY_W,KEY_A,KEY_S,KEY_D] or e.keycode in [KEY_UP,KEY_DOWN,KEY_LEFT,KEY_RIGHT]):
   following=false
   guest.join(elapsed)
  if e.keycode==KEY_R:restart(false)
  if e.keycode==KEY_P:
   if following:
    following=false
    guest.join(elapsed)
   else:restart(true)
  if e.keycode==KEY_E and not following:guest.touch()
  if e.keycode==KEY_TAB:Input.mouse_mode=Input.MOUSE_MODE_VISIBLE if Input.mouse_mode==Input.MOUSE_MODE_CAPTURED else Input.MOUSE_MODE_CAPTURED
  if e.keycode==KEY_F11:
   get_window().mode=Window.MODE_WINDOWED if get_window().mode==Window.MODE_FULLSCREEN else Window.MODE_FULLSCREEN
 if e is InputEventMouseMotion and not following and Input.mouse_mode==Input.MOUSE_MODE_CAPTURED:guest.aim(e.relative)
 if e is InputEventMouseButton and e.pressed:
  if Input.mouse_mode==Input.MOUSE_MODE_VISIBLE:Input.mouse_mode=Input.MOUSE_MODE_CAPTURED
  elif not following:guest.touch()
func _physics_process(dt:float):
 if rehearsal:
  rehearsal.update(self,dt)
  return
 if check or film or "audit" in args:return
 if not following:guest.motion(dt)
func _process(dt:float):
 if rehearsal:return
 if check or film or "audit" in args:return
 if tick<9:
  tick+=1
  return
 var inc=minf(.076,dt)
 elapsed+=inc
 if following:
  shot(elapsed)
  if elapsed>tour.DURATION:
   following=false
   guest.join(elapsed)
 else:
  guest.gaze(elapsed,inc)
  update_world()
 venue.update(elapsed)
func pavements():
 pool_view=SubViewport.new()
 pool_view.name="Standing water"
 pool_view.render_target_update_mode=SubViewport.UPDATE_ALWAYS
 pool_view.render_target_clear_mode=SubViewport.CLEAR_MODE_ALWAYS
 pool_view.disable_3d=false
 pool_view.size=target_size()
 pool_view.screen_space_aa=Viewport.SCREEN_SPACE_AA_FXAA
 pool_view.msaa_3d=Viewport.MSAA_DISABLED
 pool_view.positional_shadow_atlas_size=0
 add_child(pool_view)
 pool_view.world_3d=plate.world_3d
 reflected=Camera3D.new()
 reflected.name="Reversed view"
 reflected.current=true
 reflected.environment=env.duplicate()
 reflected.environment.ssao_enabled=false
 reflected.environment.ssil_enabled=false
 reflected.environment.glow_enabled=false
 reflected.environment.volumetric_fog_enabled=false
 reflected.environment.adjustment_enabled=false
 reflected.near=.108
 reflected.far=386.
 reflected.cull_mask=1|8
 pool_view.add_child(reflected)
 plate.size_changed.connect(resized)
 plane("Road",Vector3(0.,0.,-41.),Vector2(10.88,240.),0)
 for f in [-1.,1.]:
  plane("Sidewalk",Vector3(f*7.985,.113,-41.),Vector2(5.09,240.),1)
 plane("Parquet",Vector3(18.525,.14,0.),Vector2(16.018,13.478),2)
func target_size()->Vector2i:
 var size:Vector2=plate.size
 var ratio:=float(args.get("glass",.72))
 var x:=size*ratio
 return Vector2i(max(32,roundi(x.x)),max(32,roundi(x.y)))
func resized():
 tall=plate.size.x<plate.size.y
 if pool_view:pool_view.size=target_size()
func plane(n:String,p:Vector3,size:Vector2,lane:int):
 var map_name:String=["asphalt_02","concrete_tiles_02","wood_floor_deck"][lane]
 var src:={"surface_map":lib.tile(map_name,"diff","1k" if lane==2 else "2k"),
 "heights":lib.tile(map_name,"nor_gl","1k" if lane==2 else "2k"),
 "rough":lib.tile(map_name if lane!=2 else "wood_table_001","rough","2k"),
 "dirt":lib.tile("asphalt_02","diff","2k"),
 "volume":lib.volume(),"contact":lib.img("film/contact.png"),"address":pool_view.get_texture(),"lane":lane,"reflection_gain":1.0}
 var coating:=lib.paint("rainstone",src)
 ground.append(coating)
 var mesh:=PlaneMesh.new()
 mesh.size=size
 mesh.material=coating
 var platform:=MeshInstance3D.new()
 platform.mesh=mesh
 platform.name=n
 platform.layers=2
 platform.position=p
 add_child(platform)
func reflect_view():
 if not reflected:return
 var p:=camera.global_position
 var az:=camera.global_transform.basis
 var sc:=Vector3(1.,-1.,1.)
 reflected.global_transform=Transform3D(Basis(az.x*sc,-az.y*sc,az.z*sc),Vector3(p.x,.226-p.y,p.z))
 reflected.fov=camera.fov
 reflected.keep_aspect=camera.keep_aspect

func inside(x:float,y:float,z:float)->Vector3:
 return Vector3(10.526+y,z+.139,x)
func lamp(x:float,y:float,z:float,power:float,c:String,radius:float,size=.17,fall=1.71,shadow=false) -> OmniLight3D:
 return pool(inside(x,y,z),power,c,radius,size,fall,shadow)
func light_bar():
 for item in [[.0,3.671,13.92,5.274,true],[.0,8.041,9.826,4.784,false],[.0,12.6,9.061,4.811,true],[-4.174,4.522,9.231,3.72,true],[-4.223,9.352,7.981,3.603,false],[4.316,1.837,5.214,3.492,false],[-4.316,1.837,5.261,3.492,false],[4.318,13.37,4.738,3.137,false]]:
  var key=lamp(item[0],item[1],2.576,item[2],"ffb260",item[3],.31,1.597,item[4])
  key.light_specular=.287
  lamp(item[0],item[1],3.946,2.774,"ff9e46",2.171,.421,1.339)
 for j in 4:
  var y:float=7.612+(float(j)-1.5)*2.323
  lamp(5.273,y,2.178,2.16,"ffb148",2.367,.211,1.382)
  lamp(3.444,y,.712,1.364,"ff8c29",2.414,.123,1.621)
  lamp(4.411,y,1.749,1.137,"ffcb7e",2.126,.136,1.643)
 for s in [-1.,1.]:
  lamp(4.251,7.612+s*4.38,1.506,1.632,"ffbd67",2.544)
  lamp(s*3.281,14.112,1.503,1.468,"ffaa53",2.328)
  lamp(s*2.373,14.188,2.406,2.271,"ffa846",2.368)
  lamp(s*4.77,12.121,1.336,1.613,"ffcd7f",2.463)
  lamp(s*4.029,.901,1.667,1.871,"ffbc65",2.788,.257,1.351)
  lamp(s*5.04,.81,1.634,1.473,"ffb655",2.345)
  lamp(s*1.361,.673,2.147,1.275,"ff9037",2.146)
 for y in [2.434,7.441,12.171]:
  for x in [-5.913,-1.613]:
   spot(inside(x,y-.761,.37),inside(x,y-.337,2.661),2.837,"ff8c3b",3.916,28.6)
  lamp(-5.817,y-.536,2.181,2.173,"ff9c4b",2.759)
 spot(inside(-3.574,4.41,2.963),inside(-3.523,4.433,.831),5.347,"ffe6ac",3.766,32.,.114,1.283,true)
 lamp(-3.574,3.512,1.384,1.116,"ffa645",2.521)
 lamp(.0,13.962,2.327,3.739,"ffc661",3.271)
 lamp(.0,1.712,1.271,1.481,"ffa458",3.361)
 if not "bare" in args:
  polish(Vector3(9.178,1.712,.0),Vector3(6.26,4.417,12.967),Vector3(.0,.0,.0),.746)
  polish(inside(.427,6.617,1.826),Vector3(15.312,4.263,13.672),Vector3(.0,.0,.0),.874)
func polish(p:Vector3,span:Vector3,offset:Vector3,gain:float):
 var probe:=ReflectionProbe.new()
 probe.name="Brass cache"
 probe.position=p
 probe.box_projection=true
 probe.size=span
 probe.origin_offset=offset
 probe.cull_mask=1
 probe.max_distance=41.
 probe.blend_distance=1.271
 probe.intensity=gain
 probe.ambient_mode=ReflectionProbe.AMBIENT_DISABLED
 add_child(probe)

func flood():
 for side in [-1.,1.]:
  for k in range(-2,3):
   if k==0 and side==1.:continue
   var middle:float=-13.342*k
   var right:float=side
   for x in [-4.447,4.447]:
    var z:float=middle+side*x
    var light=pool(Vector3(side*10.254,1.996,z),4.416,"ffab57",4.282,.254,1.433)
    light.light_specular=.184
    light.distance_fade_enabled=true
    light.distance_fade_begin=28.0
    light.distance_fade_length=21.
    pool(Vector3(side*11.362,2.384,z),4.118,"ffba75",3.329,.294,1.362)
    pool(Vector3(side*10.044,2.413,z+side*2.181),1.816,"ffac54",3.641,.191,1.572)
   pool(Vector3(side*9.928,3.413,middle),3.174,"ffb24a",4.114,.284,1.425)
   for off in [-5.079,.0,5.079]:
    pool(Vector3(side*10.047,5.34,middle+off),2.681,"ffab6c",4.616,.274,1.431)
   if (k==-1 and side==1.) or (k==1 and side==-1.) or (k==-2 and side==-1.) or (k==2 and side==1.):
    var c:String="ff2e74" if side>0. else "40cfff"
    pool(Vector3(side*9.523,7.633,middle+side*(4.931 if k==1 or k==-2 else -4.931)),17.146,c,7.719,.282,1.318)
   if k in [-1,1] and side<0. or k in [-2,1] and side>0.:
    pool(Vector3(side*8.423,5.011,middle-3.281),17.967,"f5335f" if k==-1 or (k>0 and side==1.) else "30c7ff",6.216,.284,1.473)
 for f in [-1.,1.]:
  spot(Vector3(9.43,4.631,f*2.483),Vector3(10.48,8.423,f*2.527),14.56,"ffb974",6.641,29.3,.274,1.412)

func streetlamps():
 var places:Array=JSON.parse_string(FileAccess.get_file_as_string("res://models/lamps.json"))
 for p in places:
  var z:float=-p[1]
  var loc:=Vector3(p[0],3.604,z)
  if loc.x<.0:loc.y-=.132
  var key=pool(loc,16.899,"ffad4e",6.816,.186,1.793)
  key.distance_fade_enabled=true
  key.distance_fade_begin=47.
  key.distance_fade_length=27.
  key.light_specular=.301
  key.light_volumetric_fog_energy=1.639
  if abs(z)<36.:
   var glow=spot(loc-Vector3(0.,.39,.0),Vector3(loc.x*.997,.04,z+.113),28.168,"ffba65",5.414,57.,.161,1.569)
   glow.light_volumetric_fog_energy=.552
   glow.light_specular=.14
   var lift=pool(loc+Vector3(-.37,.533,-.861),1.527,"ffb95c",3.964,.14,1.641)
   lift.light_specular=.128
   lift.light_volumetric_fog_energy=.272
