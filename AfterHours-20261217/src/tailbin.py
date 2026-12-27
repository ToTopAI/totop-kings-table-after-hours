"""Lossless ProRes subclips. Verify every picture packet against the conformed master.
Only the disposable -end staging files inside edit/coda are eligible for release.
"""
import json,sys,subprocess as sp,hashlib,os
from pathlib import Path
from slate import ROOT
DIR=ROOT/'edit/coda'
PROOF=ROOT/'proof'
NAMES=['19-The-Last-Turn'+s for s in ('','-Wide','-Clean','-Wide-Clean','-Portrait-60p','-Wide-60p')]
FF=['ffmpeg','-hide_banner','-v','error','-nostdin','-xerror']
def hashes(file,seek=None):
 cmd=FF+(['-ss',str(seek)]if seek else[])+['-i',file,'-map','0:v:0','-c:v','copy','-f','framehash','-hash','sha256','-']
 lines=sp.check_output(cmd).decode('ascii').splitlines()
 rows=[s.split(',') for s in lines if s.strip() and s[0]!='#']
 return [(int(s[4].strip()),s[5].strip())for s in rows]
def fileSet(name):
 assert name in NAMES and DIR.resolve()==DIR and ROOT.drive.upper()=='E:'
 body=ROOT/'masters'/('plates'if name.endswith('-Clean')else '')/(name+'.mov')
 temp=DIR/(name+'-end.mov')
 proof=PROOF/(name+'-subclip.json')
 return body,temp,proof
def measure(name,commit=False):
 body,temp,proof=fileSet(name)
 long=name.endswith('-60p')
 count=1212 if long else 240
 seek=28.8 if long else 16.
 if not temp.exists():
  assert proof.is_file()
  return
 assert temp.resolve()==temp and not temp.is_symlink() and temp.stat().st_nlink==1 and temp.parent==DIR
 assert body.is_file() and body.resolve()==body and body.stat().st_size>temp.stat().st_size
 info=json.loads((PROOF/(name+'-archive.json')).read_bytes())
 assert info['full_decode'] and info['mtime']==body.stat().st_mtime_ns and info['bytes']==body.stat().st_size
 assert info['frames']==(2940 if long else 720)
 rows=hashes(temp)
 assert len(rows)==count and rows==hashes(body,seek) and all(len(d)==64 and n>1000 for n,d in rows),name
 rec=dict(master=body.relative_to(ROOT).as_posix(),video_packets=count,master_sha256=info['sha256'],start_s=seek,packets=rows)
 proof.write_text(json.dumps(rec,indent=1),encoding='ascii')
 print('All packets match',name,count,flush=True)
 if commit:
  assert body.stat().st_mtime_ns==info['mtime'] and body.is_file() and temp.resolve()==temp
  temp.unlink()
def restore(name):
 body,temp,proof=fileSet(name)
 if temp.is_file():return temp
 data=json.loads(proof.read_bytes())
 dest=temp.with_suffix('.extract.mov')
 cmd=FF+['-y','-ss',str(data['start_s']),'-i',body,'-map','0:v:0','-c:v','copy','-movflags','+write_colr','-video_track_timescale','15360',dest]
 sp.run(cmd,check=True)
 assert hashes(dest)==[tuple(x)for x in data['packets']]
 dest.replace(temp)
 return temp
if __name__=='__main__':
 if os.name=='nt':
  import ctypes
  ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
 targets=[k for k in sys.argv[1:] if k in NAMES]or NAMES
 for name in targets:
  if '--test' in sys.argv and not fileSet(name)[1].exists():restore(name)
  measure(name,'--release'in sys.argv)
