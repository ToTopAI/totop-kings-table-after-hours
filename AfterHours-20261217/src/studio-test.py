import bpy,os,warnings
warnings.simplefilter('ignore',DeprecationWarning)
sc=bpy.context.scene
sc.render.fps=30;sc.render.fps_base=1.0
sc.render.resolution_x=1440;sc.render.resolution_y=2560
seq=sc.sequence_editor_create()
v=seq.strips.new_movie('scene',os.path.join(os.environ['KTROOT'],'masters','01-Paper-Palace.mov'),channel=6,frame_start=1)
a=seq.strips.new_sound('au',os.path.join(os.environ['KTROOT'],'edit','audio','palace-master.wav'),channel=1,frame_start=1)
print("channels",seq.channels[1].number,sc.render.image_settings.media_type,sc.render.ffmpeg.ffmpeg_preset)
print("s",list(seq.bl_rna.properties.keys()))
print("strips",seq.strips.new_movie.__doc__[:720],v.left_handle,v.right_handle)
print("settings",sc.render.ffmpeg.audio_channels,sc.render.ffmpeg.audio_mixrate)
print("seq",v.colorspace_settings.name,a.name, v.filepath)
print("view",sc.display_settings.display_device)
print("copy",bpy.ops.wm.save_as_mainfile.get_rna_type().properties.keys())
print("open",bpy.ops.wm.open_mainfile.get_rna_type().properties.keys())
print(bpy.context.preferences.system.memory_cache_limit)
print([x.identifier for x in bpy.types.SpaceSequenceEditor.bl_rna.properties if "proxy" in x.identifier or "render" in x.identifier])