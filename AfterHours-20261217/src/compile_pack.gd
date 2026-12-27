extends SceneTree
# The scene uses original runtime meshes. None of its data files require editor conversion.
func _initialize():
 var argv=OS.get_cmdline_user_args()
 if argv.size()!=2:
  quit(2)
  return
 var paths=JSON.parse_string(FileAccess.get_file_as_string(argv[0]))
 var pack:=PCKPacker.new()
 if pack.pck_start(argv[1])!=OK:
  quit(3)
  return
 for item in paths:
  if pack.add_file("res://"+item,"res://"+item)!=OK:
   push_error(item)
   quit(4)
   return
 var cache=argv[0]+".cfg"
 var keys=FileAccess.open(cache,FileAccess.WRITE)
 keys.store_line("list=Array[Dictionary]([])")
 keys.close()
 if pack.add_file("res://.godot/global_script_class_cache.cfg",cache)!=OK:
  quit(6)
  return
 if pack.flush()!=OK:
  quit(5)
  return
 print('Windows release assets ',paths.size())
 quit(0)
