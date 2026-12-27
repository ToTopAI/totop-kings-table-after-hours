"""Conform original camera metadata to the colour space already used by the grade.
The video and audio stay in their original codecs. An exact hash comparison of decoded essence verifies each transfer."""
import json,subprocess as sp,sys,time,os,hashlib,shutil
from pathlib import Path
from fractions import Fraction
from slate import ROOT,NAMES
from finish import frames
DEST=ROOT/'proof'
def info(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p]))['streams']
def gid(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def identity(p):
 return sp.check_output(['ffmpeg','-y','-nostdin','-v','error','-xerror','-filter_threads','2','-threads','5','-i',p,'-map','0:v:0','-map','0:a:0','-c:v','rawvideo','-threads:v','3','-c:a','pcm_f32le','-f','streamhash','-hash','sha256','-']).decode().strip().splitlines()
def color(p):
 src=info(p);v,a=src;fields=['color_space','color_transfer','color_primaries']
 if all(v.get(k)=='bt709' for k in fields):
  print('Already tagged',p.name,flush=True);return
 assert v['codec_name'] in ['prores','h264'] and v['color_space']=='bt709'
 print('Conform',p.name,flush=True);t=time.time()
 mp=p.suffix=='.mp4'
 fps=int(Fraction(v['avg_frame_rate']));n=int(v['nb_frames'])
 assert fps in [30,60] and n in [510,540,522,420,1728,720,2940]
 tmp=ROOT/'edit'/'work'/('709-'+p.name)
 bsf='h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1' if mp else 'prores_metadata=color_primaries=bt709:color_trc=bt709:colorspace=bt709'
 flags='+faststart+write_colr' if mp else '+write_colr'
 cmd=['ffmpeg','-v','error','-nostdin','-y','-i',str(p),'-map','0','-map_metadata','0','-c','copy','-bsf:v',bsf,'-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags',flags,str(tmp)]
 sp.run(cmd,check=True)
 b=info(tmp)
 for q,r in zip(src,b):
  for k in ['codec_name','codec_tag_string','nb_frames','pix_fmt','duration_ts','sample_rate','time_base','channels','height','width','start_pts']:
   assert q.get(k)==r.get(k),(k,q.get(k),r.get(k))
 assert all(b[0].get(k)=='bt709' for k in fields),b[0]
 report=DEST/(p.name+'-rec709.json')
 old=gid(p)
 results=identity(p)
 assert len(results)==2 and 'v,' in results[0] and 'a,' in results[1]
 assert identity(tmp)==results,'Essence changed'
 print('Identical decoded video and audio',p.name,round(time.time()-t),flush=True)
 new=gid(tmp)
 if mp:
  f=DEST/(p.stem+'-continuity.json')
  r=json.loads(f.read_bytes());assert r['sha256']==old
  rpt=DEST/(p.stem+'-validation.json')
  val=tmp.with_suffix('.validation.json')
  check=ROOT/'tools/video_workbench.py'
  if not check.is_file():check=Path('E:/CodexData/CodexHome/skills/video-editing/scripts/video_workbench.py')
  validate=[sys.executable,str(check),'validate',str(tmp),'--report',str(val),'--width',str(v['width']),'--height',str(v['height']),'--duration',str(n/fps),'--duration-tolerance','.055','--fps',str(fps),'--audio-rate','48000','--video-streams','1','--audio-streams','1','--codec','h264','--pixel-format','yuv420p','--lufs','-15','--true-peak','-1']
  proc=sp.run(validate,capture_output=True,text=True)
  if proc.returncode:raise ValueError((proc.stdout[-1000:],proc.stderr[-512:]))
  vv=json.loads(val.read_bytes());assert vv['passed'] and vv['sha256']==new
  vv['checks']['rec709']=True
  r['sha256']=new
  r['verified_unchanged_decoded_essence']=results
  val.write_text(json.dumps(vv,ensure_ascii=False,indent=2).replace(json.dumps(str(tmp))[1:-1],json.dumps(str(p))[1:-1]),encoding='utf8')
 assert gid(p)==old
 tmp.replace(p)
 if mp:
  val.replace(rpt)
  f.write_text(json.dumps(r,indent=2,ensure_ascii=False),encoding='utf-8')
 report.write_text(json.dumps(dict(source=str(p),before=old,after=new,settings=cmd,decode_sha256_before=results,decode_sha256_after=results,streams=b),indent=2,ensure_ascii=False),encoding='utf8')
 print('Verified',p.name,round(time.time()-t),flush=True)
if __name__=='__main__':
 if os.name=='nt':
  import ctypes
  ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
 names=[NAMES[k] for k in ('palace','jewels','suite','rain','walk')]+[NAMES['walk']+'-'+k for k in ('Wide','Portrait-60p','Wide-60p')]
 errors=[]
 for mp in [True,False]:
  if ('--mp4' in sys.argv and not mp) or ('--mov' in sys.argv and mp):continue
  files=[ROOT/('release/extended' if mp and i>=5 else 'release' if mp else 'masters')/(name+('.mp4' if mp else '.mov')) for i,name in enumerate(names)]
  for path in files:
   if '--one' in sys.argv and path.stem!=names[0]:continue
   try:color(path)
   except Exception as e:
    print('Check',path.name,repr(e)[:550],flush=True)
    errors.append((path,e))
    if '--one' in sys.argv:raise
 if errors:raise ValueError(len(errors))
