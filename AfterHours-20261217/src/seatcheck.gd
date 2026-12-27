extends SceneTree
var host
func _initialize():
 call_deferred("test")
func key(k):
 var e=InputEventKey.new()
 e.pressed=true
 e.keycode=k
 host._unhandled_input(e)
func test():
 host=load("res://walk.tscn").instantiate()
 root.add_child(host)
 var run=host.cinema
 await create_timer(1.17).timeout
 if run.clock<=.12 or not run.sound.playing:
  print("clock stopped ",run.clock)
  quit(4)
  return
 print("start ",run.clock)
 key(KEY_SPACE)
 var stop=run.clock
 await create_timer(.5).timeout
 if not run.hold or absf(run.clock-stop)>.0001:
  quit(5)
  return
 key(KEY_4)
 await create_timer(.31).timeout
 if absf(run.clock-21.86)>.04 or not run.hold:
  print("bad frozen seek ",run.clock)
  quit(6)
  return
 key(KEY_SPACE)
 await create_timer(.79).timeout
 print("music ",run.clock)
 if run.clock<22.21 or run.clock>23.9:
  quit(7)
  return
 key(KEY_5)
 await create_timer(.74).timeout
 if run.clock<38.2 or not run.coda.visible:
  quit(8)
  return
 key(KEY_LEFT)
 await create_timer(.42).timeout
 if absf(run.clock-36.)>1.3:
  quit(9)
  return
 key(KEY_1)
 await create_timer(.58).timeout
 if run.coda.visible or run.clock>2.5:
  quit(10)
  return
 print("seek back ",run.clock)
 key(KEY_R)
 var start=Time.get_ticks_msec()
 var previous:float=.0
 while not run.at_end:
  await process_frame
  if run.clock<previous or Time.get_ticks_msec()-start>59000:
   print("interrupted ",run.clock," prev ",previous)
   quit(11)
   return
  previous=run.clock
 var elapsed_ms=Time.get_ticks_msec()-start
 print("end ",elapsed_ms," last ",host.elapsed," door ",host.gate)
 if elapsed_ms<48000 or host.elapsed<48.98 or host.gate<1. or not run.hold:
  quit(12)
  return
 key(KEY_SPACE)
 await create_timer(.86).timeout
 if run.at_end or run.clock>.99 or run.clock<.12 or run.coda.visible:
  quit(13)
  return
 print("PAUSE JUMPS REPLAY AND FULL AUDIO OK")
 quit()
