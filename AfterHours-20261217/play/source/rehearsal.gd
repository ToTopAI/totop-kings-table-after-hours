extends RefCounted
# Headless traversal test of the same CharacterBody3D used by manual control.
var marks=[Vector2(4.427,4.04),Vector2(7.022,.886),Vector2(9.34,.013),Vector2(13.515,-.123),Vector2(14.584,-1.933)]
var pointer:=0
var steps:=0
func update(world,dt:float):
 var player=world.guest
 var goal:Vector2=marks[pointer]
 var offset:Vector2=goal-Vector2(player.position.x,player.position.z)
 var aim=atan2(offset.x,-offset.y)
 player.azimuth=aim
 player.motion(dt,Vector2(0,1))
 world.elapsed+=dt
 player.gaze(world.elapsed,dt)
 world.venue.update(world.elapsed)
 steps+=1
 if steps%120==1:print("Walk ",player.position," heading ",rad_to_deg(aim)," angle ",world.gate)
 if offset.length()<.137:
  print("MARK ",pointer," ",player.position," ",world.elapsed)
  pointer+=1
  if pointer>=marks.size():
   print("REACHED TABLE. Door open ",player.gate," Footfalls ",world.venue.play_count)
   world.set_physics_process(false)
   world.get_tree().quit(0 if player.gate>.98 else 80)
 elif steps>2700:
  print("OBSTACLE ",pointer," ",player.position," ",player.get_last_slide_collision().get_collider() if player.get_last_slide_collision() else "none")
  world.set_physics_process(false)
  world.get_tree().quit(81)
