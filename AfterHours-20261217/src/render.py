import sys,os,time,argparse,importlib,bpy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import atelier as A
p=argparse.ArgumentParser()
p.add_argument('shot')
p.add_argument('--w',type=int,default=360)
p.add_argument('--samples',type=int,default=8)
p.add_argument('--blur',type=float,default=.34)
p.add_argument('--deep',action='store_true')
p.add_argument('--replace',action='store_true')
p.add_argument('--save',action='store_true')
p.add_argument('--build',action='store_true')
p.add_argument('--frames',default='')
p.add_argument('--out',default='tests')
p.add_argument('--start',default=0,type=int)
p.add_argument('--end',default=0,type=int)
p.add_argument('--step',default=1,type=int)
p.add_argument('--v',default=1,type=int)
a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
A.init(a);A.preset()
# Preview shots can move between devices at camera cuts without mixing devices inside a shot.
import json
use_cpu=os.environ.get("KT_STUDY_CPU","0")=="1" and not a.save
rules=A.ROOT/'edit'/'preview-devices.json'
if a.out=='previews' and rules.exists() and not a.save:
 override=json.loads(rules.read_bytes()).get(a.shot)
 if override in ['GPU','CPU']:use_cpu=override=='CPU'
if use_cpu:
 A.scene.cycles.device='CPU'
 if hasattr(A.scene.cycles,'denoising_use_gpu'):A.scene.cycles.denoising_use_gpu=False
 print('CPU design proof',flush=True)
t0=time.time()
mod=importlib.import_module(a.shot.split('_')[0])
s=A.scene
s.name=a.shot
getattr(mod,a.shot)()
# The two macro inserts see both walls of multiple curved vessels. Keep all
# ten transmission bounces and full pixel density, use spatial adaptation.
if a.w>=1400 and a.samples==32 and a.shot in ('house_fees','house_cut'):
 s.cycles.samples=26
 s.cycles.adaptive_min_samples=5
 s.cycles.adaptive_threshold=.022
if a.w>=1400 and a.samples==32:
 if a.shot.startswith(('kings_', 'queens_')):
  # Foil highlight shots keep the original limits. Felt and face printing converge earlier.
  macro=a.shot in ('kings_deal','kings_claim')
  s.cycles.samples=32 if macro else 24
  s.cycles.adaptive_min_samples=5
  s.cycles.adaptive_threshold=.020 if macro else .024
 if a.shot.startswith(('theft_', 'nope_', 'witness_', 'escape_', 'quick_', 'invite_', 'idle_', 'demand_', 'encore_')):
  s.cycles.samples=24
  s.cycles.adaptive_min_samples=5
  s.cycles.adaptive_threshold=.023
 if a.shot.startswith(('ice_', 'crystal_')):
  # The loop seam and the scale transition share identical sampling.
  s.cycles.samples=26
  s.cycles.adaptive_min_samples=5
  s.cycles.adaptive_threshold=.022
if a.w>=1000:
 print('SAMPLING',s.cycles.samples,s.cycles.adaptive_min_samples,s.cycles.adaptive_threshold,'rays',s.cycles.max_bounces,flush=True)
if a.w>=1000 and not use_cpu and os.getenv('KT_DENOISE','gpu')=='processor':
 # Same OIDN model and albedo/normal guides. The GPU is free to cool down as soon as path tracing finishes.
 if hasattr(s.cycles,'denoising_use_gpu'):
  s.cycles.denoising_use_gpu=False
  print('OIDN on CPU | path tracing',s.cycles.device,flush=True)
if s.frame_start!=1:s.frame_start=1
s.frame_set(1)
if not s.camera:raise ValueError('camera')
name=a.shot
base=A.ROOT/a.out/name;base.mkdir(exist_ok=True,parents=True)
s.render.filepath=str(base/'f')
s.render.use_file_extension=True
print('BUILT',a.shot,len(s.objects),'objects',s.frame_end,'frames',time.time()-t0,flush=True)
if a.save:
 bpy.ops.file.pack_all()
 bpy.ops.wm.save_as_mainfile(filepath=str(A.ROOT/'project'/(name+'.blend')),compress=True)
if a.build:sys.exit(0)
if a.frames:
 for val in a.frames.split(','):
  f=round(float(val)*A.FPS)+1 if not val.startswith('f') else int(val[1:])
  extension='.exr' if s.render.image_settings.file_format=='OPEN_EXR' else '.png'
  s.frame_set(f);s.render.filepath=str(base/('f%04d'%f+extension));t=time.time()
  bpy.ops.render.render(write_still=True)
  print('FRAME',f,'took',round(time.time()-t,2),flush=True)
else:
 s.frame_start=a.start or s.frame_start;s.frame_end=a.end or s.frame_end;s.frame_step=a.step
 s.render.use_overwrite=a.replace;s.render.use_placeholder=False
 if a.w>=1000 and not use_cpu and sys.platform=='win32':
  import headroom
  reader=headroom.sensor()
  headroom.gate(reader,True,a.start or 1)
  def wait_between_frames(sc,*unused):
   if sc.frame_current<sc.frame_end:headroom.gate(reader,False,sc.frame_current+1)
  bpy.app.handlers.render_write.append(wait_between_frames)
 elif os.environ.get("KT_COOL_RENDER","1")=="1":
  # Keep a little headroom for interactive use on a shared machine.
  import subprocess
  wait=[.18]
  def temperature():
   return int(subprocess.check_output(['nvidia-smi','--query-gpu=temperature.gpu','--format=csv,noheader,nounits'],creationflags=0x08000000,timeout=3).strip().splitlines()[0])
  def breathe(sc,*unused):
   if (a.w>=1000 or sc.frame_current%8==1):
    try:
     temp=temperature()
     # A hot reading needs a fresh measurement after cooling, not a fixed sleep for several future frames.
     if temp>=88:
      for m in range(10):
       time.sleep(3.)
       temp=temperature()
       if temp<=82:break
      # While another application is keeping the adapter hot, give it the device.
      while temp>86:
       time.sleep(6.)
       temp=temperature()
     wait[0]=(.18 if temp<77 else .48 if temp<80 else .86 if temp<83 else 1.56 if temp<85 else 2.16 if temp<87 else 3.45)
     if a.w<1000:wait[0]=0 if temp<78 else .071 if temp<82 else .147 if temp<84 else .21 if temp<86 else .519 if temp<87 else .818
     if temp>=88:wait[0]=max(wait[0],3.61 if a.w>=1000 else 1.283)
     if use_cpu and temp<=87:wait[0]=min(wait[0],.185)
     if temp>=90:wait[0]=24.
     if sc.frame_current%40==1:print('HEADROOM',temp,wait[0],flush=True)
    except Exception:wait[0]=.55
   time.sleep(wait[0])
  if a.w>=1000 and not use_cpu:
   try:
    while temperature()>=87:time.sleep(4.)
   except Exception:time.sleep(2.)
  bpy.app.handlers.render_write.append(breathe)
 bpy.ops.render.render(animation=True)
print('COMPLETE',name,round(time.time()-t0,2),flush=True)
