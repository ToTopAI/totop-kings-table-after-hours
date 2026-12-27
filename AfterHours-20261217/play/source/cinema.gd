extends Node
# Fixed route for the native theatre. The score is the clock, including after a seek.
# All images are rendered from the scene and the game meshes.
const duration:=49.
const last:=duration-1./60.
const steps:=[0.,5.02,18.74,21.86,37.98]
var host
var sound:AudioStreamPlayer
var coda
var latency:=.0
var waiting:=true
var hold:=false
var at_end:=false
var clock:=.0
var active:=false
var audit:=false
var images:=0
var frames:Array=[]
func prepare(h):
 host=h
 audit="cinemacheck" in host.args
 coda=preload("res://arrival.gd").new()
 host.add_child(coda)
 coda.setup(host,false)
 sound=AudioStreamPlayer.new()
 sound.stream=AudioStreamWAV.load_from_file("res://sound/screening.wav")
 if not sound.stream or absf(sound.stream.get_length()-duration)>.001:
  push_error("Please extract the full edition.")
  host.get_tree().quit(12)
  return
 add_child(sound)
 latency=clampf(AudioServer.get_output_latency(),.0,.15)
 sound.finished.connect(done)
 pose(.0)
 if audit:print("Native theatre checking ",sound.stream.get_length()," s stereo performance")
func pose(t:float):
 host.shot(clampf(t,.0,last))
 coda.perform(host.elapsed)
 if not coda.visible:
  coda.pin.visible=false
  coda.glow.visible=false
  coda.key.visible=false
func go(t:float):
 var resume:=hold and not at_end
 waiting=false
 at_end=false
 clock=clampf(t,.0,last)
 pose(clock)
 if not audit:
  sound.stop()
  sound.stream_paused=false
  sound.play(clock)
  sound.stream_paused=resume
 hold=resume
 active=true
func done():
 if at_end:return
 at_end=true
 hold=true
 clock=last
 pose(last)
 Engine.max_fps=12
func command(e):
 if not(e is InputEventKey and e.pressed and not e.echo):return
 match e.keycode:
  KEY_ESCAPE:host.get_tree().quit()
  KEY_F11:
   var win=host.get_window()
   win.mode=Window.MODE_WINDOWED if win.mode==Window.MODE_FULLSCREEN else Window.MODE_FULLSCREEN
  KEY_R,KEY_HOME:
   hold=false
   go(.0)
  KEY_SPACE:
   if at_end:
    go(.0)
   else:
    hold=not hold
    sound.stream_paused=hold
  KEY_LEFT:go(clock-3.)
  KEY_RIGHT:go(minf(clock+3.,48.5))
  KEY_1, KEY_2, KEY_3, KEY_4, KEY_5:go(steps[e.keycode-KEY_1])
 Engine.max_fps=12 if hold else 60
func play_frame():
 if audit:
  # Offline test runs through every recorded camera mark at the original rate.
  pose(float(images)/60.)
  var p:Vector3=host.camera.position
  var a:Vector3=host.camera.rotation
  frames.append([host.elapsed,p.x,p.y,p.z,a.x,a.y,a.z,host.camera.fov,host.gate])
  images+=1
  if images==2940:
   if "logposes" in host.args:
    var log_file=FileAccess.open(host.args.logposes,FileAccess.WRITE)
    log_file.store_string(JSON.stringify(frames))
    log_file.close()
   print("NATIVE THEATRE FINISHED ",images," poses, door ",host.gate," cards ",coda.cards.size())
   var end_eye=host.camera.position
   go(40.)
   go(4.)
   var valid=not coda.visible and not coda.pin.visible and not coda.glow.visible and not coda.key.visible
   go(last)
   if not valid or not coda.visible or end_eye.distance_to(host.camera.position)>.0001:
    push_error("The projection did not reset cleanly")
    host.get_tree().quit(11)
    return
   host.get_tree().quit()
  return
 if hold:return
 if waiting:
  go(.0)
  return
 if not active or not sound.playing:return
 var audible:=sound.get_playback_position()+AudioServer.get_time_since_last_mix()-latency
 # A seek can straddle one audio block. Keep the lens from stepping backwards.
 clock=clampf(audible,clock,last)
 pose(clock)
