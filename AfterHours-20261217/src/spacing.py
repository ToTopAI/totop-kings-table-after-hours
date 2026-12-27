"""Apply measured phone-safe title spacing to existing local rough cuts. Retain the previous edit untouched in history."""
from pathlib import Path
import json,hashlib,os,sys,shutil,subprocess as sp
from slate import NAMES,ROOT
def run(tag):
 extra={'midnight':'00-After-Hours','rematch':'12-The-Fifth-King-Rematch','creator':'15-Two-Tables-Creator'}
 name=extra.get(tag,NAMES.get(tag))
 assert name,tag
 history=ROOT/'edit'/'history'/'pre-phone'
 history.mkdir(exist_ok=True,parents=True)
 film=ROOT/'previews'/(name+'.mp4')
 proof=ROOT/'proof'/(name+'-preview-continuity.json')
 def call(script,args):
  log=ROOT/'logs'/('spacing-'+tag+'.log')
  with log.open('a',encoding='utf8') as f:
   res=sp.run([sys.executable,'-u',str(ROOT/'src'/(script+'.py')),*args,'--preview'],stdout=f,stderr=sp.STDOUT)
  if res.returncode:
   print(log.read_text(encoding='utf8',errors='replace')[-560:],flush=True)
   raise OSError('Check preview spacing: '+name)
 for p in [film,proof]:
  if p.is_file() and not (history/p.name).exists():shutil.copy2(p,history)
 print('Title change',name,flush=True)
 if tag in extra:call(tag,[])
 else:
  call('finish',[tag])
  call('inspectcuts',[tag])
 q=json.loads(proof.read_bytes())
 assert q['sha256']==hashlib.sha256(film.read_bytes()).hexdigest()
 print('Passed',name,q['frame_count'],flush=True)
if __name__=='__main__':
 if os.name=='nt':
  import ctypes
  ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
 for job in sys.argv[1:]:run(job)
