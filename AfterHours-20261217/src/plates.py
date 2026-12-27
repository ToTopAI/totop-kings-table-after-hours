"""Localisation negatives. Same colour, edit points and soundtrack as the mix, without non-diegetic type or VO."""
import os,sys,json,subprocess as sp,time,hashlib,shutil
from pathlib import Path
import numpy as np, cv2 as cv
import finish as F
from finish import ROOT,slug,frames,props,shots
from contextlib import contextmanager
from fractions import Fraction
import soundfile as sf
DEST=ROOT/'masters'/'plates'
AUDIO=ROOT/'edit'/'audio'
DUB={'house','idle','encore','demand'}
def inspect(p,n,w,h,check=True):
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-print_format','json',p]))
 v,a=info['streams']
 assert v['width']==w and v['height']==h and v['codec_name']=='prores' and v['codec_tag_string']=='apch' and v['pix_fmt']=='yuv422p10le'
 assert all(v[f]=='bt709' for f in ('color_transfer','color_primaries','color_space'))
 assert int(v['nb_frames'])==n and Fraction(v['avg_frame_rate'])==30
 assert a['codec_name']=='pcm_s24le' and int(a['sample_rate'])==48000 and a['channels']==2
 assert abs(float(a['duration'])-n/30.)<.0001,(a['duration'],n)
 if check:
  sp.run(['ffmpeg','-v','error','-xerror','-nostdin','-threads','5','-i',p,'-map','0:v:0','-map','0:a:0','-f','null','-'],check=True)
 with p.open('rb') as fp:digest=hashlib.file_digest(fp,'sha256').hexdigest()
 return dict(streams=info['streams'],full_decode=check,sha256=digest,length=p.stat().st_size)
class CleanEdit(F.Edit):
 # Preserve the colour effects, optical whips and fades.
 clean_plate=True
 def grad(self,*args,**kw):pass
 def paste(self,*args,**kw):pass
 def line(self,*args,**kw):pass
 def brand(self,*args,**kw):pass
 def kings(self):pass
@contextmanager
def pictures(tag,small=False,wide=False,dual=None):
 assert tag=='walk' or not wide
 w,h=(360,640) if small else (1440,2560)
 if wide:w,h=h,w
 ed=CleanEdit(w,h,tag)
 if tag=='walk':
  import walkcut as W
  take='carmine' if wide else 'ivory'
  sw,sh=W.files(take)[:2]
  src=ROOT/'play'/'capture'/(take+'-edit')/'f.rgb'
  span=sw*sh*3
  import negatives as neg
  assert neg.exists(src,510)
  extra=ROOT/'play'/'capture'/(take+'-radio')/'f.rgb'
  if frames(tag)==720:assert neg.exists(extra,210)
  class NoCopy(F.Edit):
   def grad(self,*args,**kw):pass
   def line(self,*args,**kw):pass
   def walk(self):pass
  ed=NoCopy(w,h,tag)
  ed.coda=frames(tag)==720
  with neg.source(src) as stream, neg.source(extra if ed.coda else src) as lastpart:
   def getframe(i):
    srcfile=stream if i<510 else lastpart
    srcfile.seek((i if i<510 else i-510)*span)
    piece=srcfile.read(span)
    rgb=np.frombuffer(piece,dtype='uint8').reshape((sh,sw,3))
    raw=cv.cvtColor(cv.resize(rgb,(w,h),interpolation=cv.INTER_AREA),cv.COLOR_RGB2BGR)
    return W.filmstill(raw,ed,i,not wide)
   yield getframe
  return
 folder=ROOT/('previews' if small else 'renders')
 ls=props(tag)
 def read(s,f):
  path=folder/s/('f%04d.png'%f)
  from neg16 import camera_read
  r=camera_read(path)
  if r is None:raise FileNotFoundError(path)
  if not small:assert r.shape==(h,w,3) and r.dtype==np.uint16,(path,r.shape,r.dtype)
  if r.shape[:2]!=(h,w):r=cv.resize(r,(w,h),interpolation=cv.INTER_AREA)
  return r
 def getframe(i):
  s,f=ls[i]
  raw=read(s,f)
  if s=='ice_hall' and f>=153:
   z=read('ice_resolve',f-152)
   a=F.ease(152,165,f)
   raw=cv.addWeighted(raw,1-a,z,a,0)
  if dual:
   intermediate=ed.grade(raw)
   title=dual.overlay(intermediate.copy(),i)
   opt=ed.overlay(intermediate,i)
   return title,opt
  return ed.set(raw,i)
 yield getframe
def make(tag,wide=False,replace=False):
 DEST.mkdir(exist_ok=True)
 n=frames(tag)
 name=slug(tag)+('-Wide' if wide else '')+'-Clean'
 target=DEST/(name+'.mov')
 report=ROOT/'proof'/(name+'-mezzanine.json')
 if not replace and target.exists() and report.exists() and json.loads(report.read_bytes())['length']==target.stat().st_size:
  print('Kept',name,flush=True);return
 if shutil.disk_usage(ROOT).free<25*1024**3:raise OSError('Check disk E before adding clean plates')
 if not (ROOT/'masters'/(slug(tag)+'.mov')).is_file():raise OSError('Make release first')
 which=tag+('_fx' if tag in DUB else '')
 audio=AUDIO/(which+'-master.wav')
 if not audio.exists():F.master_audio(which)
 assert sf.info(str(audio)).frames==n*1600,(name,sf.info(str(audio)).frames,n*1600)
 w,h=(2560,1440) if wide else (1440,2560)
 out=ROOT/'edit'/'work'/(name+'.mov')
 cmd=['ffmpeg','-hide_banner','-v','error','-nostdin','-y','-filter_threads','4','-f','rawvideo','-pix_fmt','bgr48le','-video_size',f'{w}x{h}','-framerate','30','-i','-','-i',str(audio),'-map','0:v:0','-map','1:a:0','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd,setsar=1,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709','-threads','5','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-ar','48000','-pix_fmt','yuv422p10le','-c:v','prores_ks','-profile:v','3','-vendor','apl0','-c:a','pcm_s24le','-metadata','title=King’s Table | '+name,'-movflags','+write_colr',str(out)]
 t=time.time()
 print('Begin',name,n,audio.name,flush=True)
 with pictures(tag,wide=wide) as frame,sp.Popen(cmd,stdin=sp.PIPE) as proc:
  for i in range(n):
   img=frame(i)
   proc.stdin.write(memoryview(np.ascontiguousarray(img)))
   if i%75==0:print('Progress',name,i,n,round(time.time()-t,2),flush=True)
  proc.stdin.close()
  if proc.wait()!=0:raise RuntimeError('Encode failed')
 record=inspect(out,n,w,h)
 record.update(treatment=2,source=target.relative_to(ROOT).as_posix(),input_audio=audio.relative_to(ROOT).as_posix(),shots=shots(tag),arguments=cmd)
 out.replace(target)
 report.write_text(json.dumps(record,indent=2,ensure_ascii=False),encoding='utf8')
 print('Checked',name,n,round(time.time()-t,2),flush=True)
if __name__=='__main__':
 if os.name=='nt':
  import ctypes
  ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
 cv.setNumThreads(3)
 for job in sys.argv[1:]:
  if job.startswith('-'):continue
  make('walk' if job=='wide' else job,job=='wide','--replace' in sys.argv)
