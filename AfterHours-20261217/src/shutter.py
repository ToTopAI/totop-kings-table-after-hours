"""Shoot the social cut at the actual time of each exposure.
The guided camera is evaluated repeatedly during the shutter opening. This preserves changing occlusions, 
vehicle reflections and the trajectories of the cards without optical-flow retiming.
"""
from pathlib import Path
from walkcut import WARP
from scipy.interpolate import PchipInterpolator
from slate import ROOT
import json, math, sys, shutil
import numpy as np
stage=ROOT/'play'/'camera'
def exposure(f):
 # Vary the angle by shot. Freeze the print for the reveal and open as the car passes.
 u=np.array(next(part for part in WARP if part[0][0]<=f<part[-1][0]))
 sample=PchipInterpolator(*u.T)
 if f<5:N,width=3,.293
 elif f<31:N,width=11,.347
 elif f<54:N,width=7,.354
 elif f<105:N,width=5,.377
 elif f<186:N,width=3,.318
 elif f<236:N,width=5,.341
 elif f<260:N,width=7,.301
 elif f<266:N,width=7,.233
 elif f<292:N,width=7,.36
 elif f<372:N,width=5,.317
 elif f<392:N,width=3,.303
 elif f<415:N,width=9,.396
 elif f<464:N,width=7,.339
 else:N,width=3,.309
 x=(np.arange(N)+.5)/N-.5
 w=.95+.39*np.cos(2*np.pi*x);w/=np.sum(w)
 return np.column_stack((np.clip(sample(f+width*x),0.,28.7999),w)).tolist()
def tracks():
 seq=[exposure(j) for j in range(510)]
 data=dict(fps=30,source='play/camera/project.godot',resolution='3840 × 2160 or 2160 × 3840',exposures=seq+json.loads((stage/'closing.json').read_bytes()))
 path=ROOT/'edit'/'19-shutter.json';path.write_text(json.dumps(data,ensure_ascii=False,indent=1))
 allseq={'film':seq,'probe':[[[.85,1.]],[[.85,.3333333333]]*3,[[.85,.14285714286]]*7,[[13.74,1.]],[[13.74,.2]]*5,[[21.84,1.]],[[21.84,.25]]*4]+[seq[i] for i in [20,35,127,249,256,365,393,412,426,472,492]]}
 for k,items in allseq.items():
  (stage/(k+'.json')).write_text(json.dumps(items))
  print(k,len(items),sum(map(len,items)))
def sync():
 stage.mkdir(exist_ok=True)
 work=ROOT/'play'/'source'
 for f in work.rglob('*'):
  if not f.is_file() or '.godot' in f.parts:continue
  if f.name=='walk.gd':continue
  dst=stage/f.relative_to(work)
  if not dst.exists() or f.stat().st_mtime_ns>dst.stat().st_mtime_ns:
   dst.parent.mkdir(exist_ok=True,parents=True);shutil.copy2(f,dst)
 s=(work/'walk.gd').read_text(encoding='utf8')
 s=s.replace(' var stable=int(args.get("settle",11))',' var stable=1 if shutter_started else int(args.get("settle",11))')
 s=s.replace('var cine_index:=0','''var cine_index:=0
var magazine
var aperture:Array=[]
var micro:=0
var shutter_started:=false
var zoomode:=false''')
 s=s.replace('  if "track" in args:', '''  if "expose" in args:
   aperture=JSON.parse_string(FileAccess.get_file_as_string("res://"+str(args.expose)+".json"))
   magazine=preload("res://print.gd").new()
   magazine.setup(self)
   for stack in aperture:timecodes.append(float(stack[stack.size()>>1][0]))
  elif "track" in args:''')
 s=s.replace(' var name=path+str(args.take)+"%05d.png"%cine_index\n var pic:=plate.get_texture().get_image()', ''' if magazine:
  if not shutter_started:
   shutter_started=true
   next_pose()
   return
  if micro<aperture[cine_index].size()-1:
   micro+=1
   next_pose()
   return
 var name=path+str(args.take)+"%05d.png"%cine_index
 var pic:Image=magazine.scan() if magazine else plate.get_texture().get_image()''')
 s=s.replace('  shot(timecodes[cine_index])\nfunc _unhandled_input', '''  if magazine:
   micro=0
   next_pose()
  else:shot(timecodes[cine_index])
func next_pose():
 var p=aperture[cine_index][micro]
 magazine.expose(micro==0,p[1])
 shot(p[0])
 if "dwell" in args:OS.delay_msec(int(args.dwell))
func _unhandled_input''')
 if 'func next_pose()' not in s:raise ValueError(s[s.index('func receive'):s.index('func _unhandled_input')])
 (stage/'walk.gd').write_text(s,encoding='utf8')
 shutil.copy2(ROOT/'src'/'shutter.gd',stage/'print.gd')
if __name__=='__main__':
 sync()
 import stagehand
 stagehand.sync()
 stagehand.orders()
 tracks()
