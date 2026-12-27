extends SceneTree
func _initialize():
 print("User storage ", OS.get_user_data_dir())
 print("Runtime ", Engine.get_version_info()["string"])
 print("Asset directory ",ProjectSettings.globalize_path("res://"))
 print("Rate ",Engine.physics_ticks_per_second)
 quit(0)