"""Validate editable timelines by rendering their actual movie layers at the beginning and inside the second scene."""
import bpy,os,sys,json
from pathlib import Path
root=Path(os.environ['KTROOT'])
sc=bpy.context.scene
seq=sc.sequence_editor
sc.render.resolution_percentage=100
sc.render.image_settings.media_type='IMAGE'
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_depth='8'
sc.render.image_settings.color_mode='RGB'
sc.render.image_settings.compression=4
sc.render.use_file_extension=True
sc.render.use_sequencer=True
n=sc.frame_end
base=sc.name
timeline=sorted([ (v.left_handle,v.right_handle-1) for v in seq.strips if v.channel==3 ])
assert timeline[0][0]==1 and timeline[-1][1]==n
mix_id=2 if 'verify-instrumental' in sys.argv else 1
for ch,pos in ([(4,19),(3,timeline[1][0]),(3,n-4)] if mix_id==1 else []):
 seq.channels[4].mute=(ch==3)
 sc.frame_set(pos)
 sc.render.filepath=str(root/'proof'/(base+'-'+str(ch)+'-VSE-'+str(pos)+'.png'))
 bpy.ops.render.render(write_still=True)
 assert Path(sc.render.filepath).is_file()
 print('Verified VSE',ch,pos,flush=True)

for ch in (mix_id,):
 snd=next((v for v in seq.strips if v.channel==ch and v.type=='SOUND'),None)
 if not snd:continue
 seq.channels[1].mute=ch!=1
 seq.channels[2].mute=ch!=2
 sc.frame_set(1)
 output=root/'edit'/'work'/(base+'-'+str(ch)+'-VSE.wav')
 wav=output.with_name(output.stem+'-'+str(os.getpid())+'.wav')
 v=bpy.ops.sound.mixdown(filepath=str(wav),check_existing=False,accuracy=64,container='WAV',codec='PCM',channels='STEREO',format='F32',mixrate=48000)
 print('Mixdown return status',v,flush=True)
 import time
 for _ in range(200):
  if wav.is_file() and wav.stat().st_size>=n*1600*8:break
  time.sleep(.05)
 time.sleep(.115)
 print('Size',wav.stat().st_size if wav.is_file() else 0,n*1600*8)
 assert wav.is_file() and wav.stat().st_size>=n*1600*8-8
 for _ in range(60):
  try:
   wav.replace(output)
   break
  except PermissionError:time.sleep(.1)
 assert not wav.exists()
 print('VSE audio',ch,output.stat().st_size,flush=True)
