"""Audition pickups in a private bin before promoting them to the edit."""
from pathlib import Path
import json,sys,os,shutil,soundfile as sf,hashlib,subprocess as sp
import score as S,finish as F
import numpy as np
from slate import ROOT,NAMES
from faders import check
SOURCE=ROOT/'edit/audio'
BIN=ROOT/'edit/cadence'
DEST=BIN/'edit/audio'
DEST.mkdir(parents=True,exist_ok=True)
KEEP=ROOT/'edit/history/before-cadence'
KEEP.mkdir(parents=True,exist_ok=True)
def gather(k):
 keys=[k]
 if (DEST/(k+'_fx-mix.wav')).is_file():keys.append(k+'_fx')
 return keys
def tryout(k):
 F.ROOT=BIN
 S.AUDIO=DEST
 S.rng=np.random.default_rng(2305)
 getattr(S,k)()
 for key in gather(k):
  media=F.master_audio(key)
  rep=check(key,media)
  print('Staged',key,rep['rms_dbfs_last3s_half_second'],rep['rms_dbfs'],flush=True)
  if (SOURCE/(key+'-words.json')).exists():
   assert json.loads((SOURCE/(key+'-words.json')).read_bytes())==json.loads((DEST/(key+'-words.json')).read_bytes())
  assert sf.info(str(media)).frames==F.frames(k)*1600
def upgrade(k):
 temp=ROOT/'edit'/'work'
 for key in gather(k):
  for f in DEST.glob(key+'-*'):
   match=SOURCE/f.name
   if match.exists() and not (KEEP/f.name).exists():shutil.copy2(match,KEEP/f.name)
   tmp=temp/f.name
   shutil.copy2(f,tmp)
   tmp.replace(match)
 preview=ROOT/'previews'/(NAMES[k]+'.mp4')
 if preview.exists():
  if not (KEEP/preview.name).exists():shutil.copy2(preview,KEEP/preview.name)
  src=SOURCE/(k+'-master.wav')
  out=temp/preview.name
  sp.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',preview,'-i',src,'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','224k','-ar','48000','-ac','2','-movflags','+faststart',out],check=True)
  out.replace(preview)
  import inspectcuts
  inspectcuts.inspect(k,True)
if __name__=='__main__':
 for key in sys.argv[1:]:
  if key.startswith('-'):continue
  if '--commit' in sys.argv:upgrade(key)
  else:tryout(key)
