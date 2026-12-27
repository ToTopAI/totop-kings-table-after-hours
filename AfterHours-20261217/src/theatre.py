"""UHD and social versions of The Last Turn.
The camera passes are recorded by the native engine, held on the E drive,
and archived with the separately mixed PCM before making the release encodes.
"""
import sys,time,os,json,subprocess as sp,shutil,math
from pathlib import Path
import numpy as np
import cv2 as cv
import finish as F
from finish import ROOT
from inspectcuts import inspect
import stroll
cv.setNumThreads(5)
def files(take):
 portrait=take=='ivory'
 w,h=(2160,3840) if portrait else (3840,2160)
 name='19-The-Last-Turn-'+('Portrait' if portrait else 'Wide')+'-60p'
 path=ROOT/'play'/'capture'/take
 raw=path/'f.rgb'
 return w,h,name,path,raw
def dcc(cmd,id):
 (ROOT/'logs'/('mux-'+id+'.json')).write_text(json.dumps([str(x) for x in cmd],indent=2,ensure_ascii=False),encoding='utf8')
 begin=time.time()
 sp.run(cmd,check=True)
 print('Completed',id,round(time.time()-begin,1),'s',flush=True)
FF=['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-stats_period','2','-y','-filter_threads','5']
COLOR=['-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv']
MASTER=['-pix_fmt','yuv422p10le','-c:v','prores_ks','-profile:v','3','-vendor','apl0','-threads','8','-c:a','pcm_s24le','-ar','48000','-movflags','+write_colr']
def h264(uhd=True):
 return ['-c:v','libx264','-profile:v','high','-level:v','5.2' if uhd else '4.2','-crf','16' if uhd else '15','-preset','medium' if uhd else 'slow','-maxrate','78000k' if uhd else '23500k','-bufsize','134000k' if uhd else '44000k','-pix_fmt','yuv420p','-g','120'if uhd else'60','-c:a','aac','-ar','48000','-ac','2','-b:a','288k' if uhd else'256k','-threads','9','-movflags','+faststart','-metadata','title=King’s Table  /  The Last Turn']
def check_timing(take):
 w,h,name,path,raw=files(take)
 n=raw.stat().st_size/(3*w*h)
 motion=json.loads((path/'fmotion.json').read_bytes())
 assert n==len(motion)==1728,(n,len(motion))
 times=np.array(motion)
 assert np.all(np.isfinite(times)) and np.allclose(times[:,0],np.arange(n)/60.,atol=1.e-6)
 distances=np.linalg.norm(np.diff(times[:,1:4],axis=0),axis=1)
 assert distances.max()<.065,distances.max()
 assert (np.diff(times[:,8])>=-.00001).all()
 prop=dict(take=take,canvas=[w,h],cadence=60,samples=1728,seconds=28.8,meters_at_eye=float(distances.sum()),max_frame_displacement_m=float(distances.max()),door_open=float(times[np.argmax(times[:,8]>=.999),0]))
 (ROOT/'proof'/(name+'-take.json')).write_text(json.dumps(prop,indent=2))
 print(prop,flush=True)
def film(take,flags=()):
 w,h,name,path,raw=files(take)
 if F.frames('walk')==720:
  from closing import DIR,publish,checkVideo
  from salute import media
  # Use the approved 49 s intermediate, which contains every frame of the second camera performance.
  master=ROOT/'masters'/(name+'.mov')
  checkVideo(master,2940,60,w,h,True)
  if '--mezzanine' not in flags:
   publish(take,True,master)
   media(take,True)
  return
 check_timing(take)
 if '--picture' not in flags:
  audio='walk-'+take
  stroll.atlas(take,False,audio)
  sound=F.master_audio(audio)
  tmp=ROOT/'edit'/(name+'.mov')
  file=ROOT/'masters'/(name+'.mov')
  cmd=FF+['-progress',ROOT/'logs'/('prores-'+take+'.txt'),'-f','rawvideo','-pix_fmt','rgb24','-video_size',f'{w}x{h}','-framerate','60','-i',raw,'-i',sound,'-map','0:v:0','-map','1:a:0','-vf','scale=out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,setsar=1,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709']+COLOR+MASTER+[tmp]
  dcc(cmd,'prores-'+take)
  tmp.replace(file)
 if '--mezzanine' in flags:return
 output=ROOT/'release'/'extended'/(name+'.mp4')
 source=ROOT/'masters'/(name+'.mov')
 draft=ROOT/'edit'/(name+'-candidate.mp4')
 cmd=FF+['-progress',ROOT/'logs'/('uhd-'+take+'.txt'),'-threads','7','-i',source,'-map','0:v:0','-map','0:a:0','-vf','scale=out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,setsar=1,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709']+COLOR+h264()+[draft]
 dcc(cmd,'uhd-'+take)
 F.verify_release('walk',draft,output,w,h,28.8,60)
 inspect('walk',False,output,[('sequence',1728)])
if __name__=='__main__':
 film(sys.argv[1],sys.argv[2:])
