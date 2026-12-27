"""Render shot ranges in the foreground using Blender. Source workspaces and caches reside on E:."""
from pathlib import Path
import os, sys, argparse, time, subprocess as sp, json, shutil, re
p=argparse.ArgumentParser()
p.add_argument('shots',nargs='+')
p.add_argument('--w',type=int,default=360);p.add_argument('--samples',type=int,default=8);p.add_argument('--step',default=1,type=int)
p.add_argument('--out',default='previews');p.add_argument('--blur',type=float,default=.38)
p.add_argument('--deep',action='store_true');p.add_argument('--save',action='store_true');p.add_argument('--build',action='store_true')
p.add_argument('--replace',action='store_true')
a=p.parse_args()
home=Path(__file__).resolve().parent.parent;os.chdir(home)
if Path(os.environ.get('TEMP','')).drive.upper()!='E:':raise SystemExit('Run from the E-drive studio environment')
exe=os.environ.get('KTBLENDER','C:/Program Files/Blender Foundation/Blender 5.2/blender.exe')
batchID=Path(a.out).name
for entry in a.shots:
 shot,*mods=entry.split(':')
 opt=['--w',str(a.w),'--samples',str(a.samples),'--out',a.out,'--step',str(a.step),'--blur',str(a.blur)]
 if a.deep:opt+=['--deep']
 if a.save:opt+=['--save']
 if a.build:opt+=['--build']
 if a.replace:opt+=['--replace']
 if len(mods)>0:opt+=['--start',mods[0]]
 if len(mods)>1:opt+=['--end',mods[1]]
 if len(mods)>2:opt[3]=mods[2]
 cmd=[exe,'-b','--factory-startup','-noaudio','-t',('10' if os.environ.get('KT_STUDY_CPU')=='1' else '12'),'--python-exit-code','5','-P','src/render.py','--',shot]+opt
 log=home/'logs'/f'{batchID}-{shot}.log'
 if shutil.disk_usage(home).free<14*1024**3:raise SystemExit('Check storage on E:')
 print('BEGIN',time.strftime('%T'),entry,flush=True)
 t=time.monotonic()
 with log.open('w',encoding='utf8') as out:
  print(sp.list2cmdline(cmd),file=out,flush=True)
  guarded=a.w>=1000 and not a.build and os.environ.get('KT_STUDY_CPU')!='1' and sys.platform=='win32'
  if guarded:
   import headroom
   headroom.admission(shot)
  with sp.Popen(cmd,stdout=out,stderr=sp.STDOUT,creationflags=sp.BELOW_NORMAL_PRIORITY_CLASS if sys.platform=='win32' else 0)as r:
   if guarded:
    import pace
    pace.watch(r,shot)
   else:r.wait()
 if r.returncode:
  print(log.read_text(encoding='utf8',errors='replace')[-1300:],flush=True)
  raise SystemExit(r.returncode)
 print('END',shot,round(time.monotonic()-t,1),'seconds',flush=True)