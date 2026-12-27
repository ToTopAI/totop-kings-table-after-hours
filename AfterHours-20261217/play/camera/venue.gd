extends Node
# A small set of 48 kHz stems for the interactive version. The edited tracks
# have a second, separately mixed spatial render computed from the recorded path.
var waves:Dictionary={}
var tracks:Array=[]
var cars:Array=[]
var rain:AudioStreamPlayer
var city:AudioStreamPlayer
var gram:AudioStreamPlayer3D
var orchestral:AudioStreamPlayer
var heavenly:AudioStreamPlayer
var signal_clock:=.0
var door_noise:=false
var bell:=false
var clink:=false
var play_count:=0
var active:=false
var host
func wav(key:String,cycle:bool=false)->AudioStreamWAV:
 if not key in waves:
  var snd=AudioStreamWAV.load_from_file("res://sound/"+key+".wav")
  if not snd:
   push_error("Missing foley "+key)
   return null
  if cycle:
   snd.loop_begin=0
   snd.loop_end=roundi(snd.get_length()*snd.mix_rate)
   snd.loop_mode=AudioStreamWAV.LOOP_FORWARD
  waves[key]=snd
 return waves[key]
func layer(key:String,gain:float,cycle:=true)->AudioStreamPlayer:
 var track=AudioStreamPlayer.new()
 track.stream=wav(key,cycle)
 track.volume_db=gain
 add_child(track)
 tracks.append(track)
 return track
func source3d(key:String,p:Node3D,v:Vector3,gain:float,radius:float,max_r:float,cycle:bool)->AudioStreamPlayer3D:
 var a=AudioStreamPlayer3D.new()
 a.stream=wav(key,cycle)
 a.unit_size=radius
 a.max_distance=max_r
 a.volume_db=gain
 a.attenuation_filter_cutoff_hz=6400.
 a.attenuation_filter_db=-12.46
 a.max_db=-6.1
 a.position=v
 p.add_child(a)
 return a
func event(key:String,p:Vector3,gain:float,rate:=1.,start:=.0):
 var a=source3d(key,host,p,gain,1.26,24.931,false)
 a.pitch_scale=rate
 a.finished.connect(a.queue_free)
 a.play(start)
func open(h):
 host=h
 rain=layer("water",-21.591)
 city=layer("air",-21.717)
 orchestral=layer("rose",-8.61,false)
 heavenly=layer("gold",-13.811,false)
 gram=source3d("after",host,Vector3(17.913,2.127,1.016),-6.672,7.731,25.516,true)
 host.camera.doppler_tracking=Camera3D.DOPPLER_TRACKING_IDLE_STEP
 for k in 12:
  var p=host.traffic.fleet[k].node
  var s=source3d("motor%d"%(k%3),p,Vector3(.0,.38,.317),-12.511,2.035,31.106,true)
  s.doppler_tracking=AudioStreamPlayer3D.DOPPLER_TRACKING_IDLE_STEP
  s.pitch_scale=.932+.161*fposmod(k*.539,1.)
  cars.append(s)
 for i in 3:
  for j in 6:wav("step%d-%d"%[i,j])
 for k in ["glass-set-down","door-wood-open","arrival","card-deal","card-play","card-flip"]:wav(k)
func reset():
 if not host:return
 for s in tracks:s.stop()
 for s in cars:s.stop()
 gram.stop()
 signal_clock=.0
 active=false
 door_noise=false
 bell=false
 clink=false
 play_count=0
func update(t:float):
 if not host:return
 if not active:
  for s in tracks:s.play()
  for k in cars.size():cars[k].play(fposmod(k*1.474,5.))
  gram.volume_db=-48.
  gram.play(.024)
  active=true
 var cam:Vector3=host.camera.global_position
 var inside=smoothstep(9.827,12.331,cam.x)
 var approach=smoothstep(5.314,9.573,cam.x)
 var quiet=1.-.417*smoothstep(4.01,7.112,t)*(1.-smoothstep(14.391,16.571,t))
 var leak=smoothstep(.01,.66,host.gate)*approach
 var onset=lerpf(-51.,-25.,approach)
 for s in cars:s.volume_db=-12.413-inside*29.5-approach*3.18+linear_to_db(quiet)
 rain.volume_db=-21.591-inside*18.76-approach*4.613
 city.volume_db=-21.71-inside*24.571-approach*4.174
 gram.volume_db=lerpf(onset,-7.623,leak)
 gram.attenuation_filter_cutoff_hz=lerpf(498.,13968.,leak)
 orchestral.volume_db=-8.613-24.399*leak
 heavenly.volume_db=-13.863-17.332*leak
 if host.gate>.017 and not door_noise:
  event("door-wood-open",Vector3(10.401,1.579,-.128),-12.311,.882)
  gram.play()
  door_noise=true
 if host.gate>.401 and not bell:
  event("arrival",Vector3(10.774,2.521,.231),-13.86,1.091)
  bell=true
 if not clink and cam.distance_to(Vector3(14.959,1.112,-3.523))<3.914:
  event("glass-set-down",Vector3(15.613,1.115,-3.584),-11.216,1.031)
  event("card-play",Vector3(14.959,1.112,-2.686),-14.401,.89,.052)
  clink=true
 var travel:float=host.tour.travelled(t) if host.following else host.guest.stride
 var n=floori(travel/.742+.356)
 if play_count<n:
  var p=0 if cam.x<5.448 else 1 if cam.x<10.588 else 2
  var f=Vector3(.14 if n%2 else -.14,.0,.0).rotated(Vector3.UP,host.camera.rotation.y)
  event("step%d-%d"%[p,n%6],Vector3(cam.x,.153,cam.z)+f,-16.33 if p else -18.127,.968+.077*fposmod(n*.573,1.))
  play_count=n
