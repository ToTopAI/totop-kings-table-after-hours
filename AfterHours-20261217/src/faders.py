"""Audit master tails across the entire edition. Distinguish seamless loops and deliberate match cuts from conventional resolves."""
from pathlib import Path
from slate import ROOT,TITLES,NAMES
import numpy as np,soundfile as sf,json,sys
from scipy.signal import resample_poly
def db(level):
 return round(float(20*np.log10(max(float(level),1e-7))),2)
def rms(w):
 return db(np.sqrt(np.mean(w*w)))
def check(tag,src=None):
 f=src or ROOT/'edit/audio'/(tag+'-master.wav')
 with sf.SoundFile(str(f))as wave:
  n=wave.frames
  sr=wave.samplerate
  assert sr==48000 and wave.channels==2
  a=wave.read(sr//8)
  wave.seek(n-sr*3)
  x=wave.read(sr*3)
 mono=x.mean(axis=1)
 half=[rms(s) for s in np.array_split(x,6)]
 e=[rms(x[-k:])for k in [12000,4800,2400,480,48]]
 tail=db(abs(x[-1]).max())
 jump=db(abs(x[-1]-a[0]).max())
 front=db(abs(a[0]).max())
 mid=np.std(mono)
 lv=[rms(z)for z in np.array_split(mono,150)]
 last=np.where(np.array(lv)>-34)[0]
 close=round(3.-(int(last.max())+1)*.02,3)if len(last)else 3.
 return dict(file=f.relative_to(ROOT).as_posix(),tag=tag,duration=round(n/sr,5),rms_dbfs_last3s_half_second=half,ms=[250,100,50,10,1],rms_dbfs=e,sample_end_dbfs=tail,sample_start_dbfs=front,loop_seam_step_dbfs=jump,seconds_after_minus34dbfs=close)
def audit():
 names=[i[0] for i in TITLES]+['trailer','queens','walk-ivory','walk-carmine']
 if '--staged'in sys.argv:names=[n if n!='walk'else'walk-radio' for n in names[:-2]]+['walk-ivory-suite','walk-carmine-suite']
 rows=[]
 for name in names:
  a=check(name)
  rows.append(a)
  print('%-18s'%name,'Last half-seconds',*['%5.1f'%i for i in a['rms_dbfs_last3s_half_second'][-3:]],'Tail (100/10/1ms)',*['%5.1f'%i for i in a['rms_dbfs'][1::2]+[a['rms_dbfs'][-1]]], 'final', '%5.1f'%a['sample_end_dbfs'],'ring',a['seconds_after_minus34dbfs'])
 (ROOT/'proof'/'audio-endings.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':audit()