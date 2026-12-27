"""Finish The Last Turn with two performances of the same ending.
Join compressed ProRes picture packets without transcoding the first act.
Use an interleaved PCM master with the final chord and the room decay intact.
Stage and audit the cuts away from all published files.
"""
import os,sys,json,hashlib,time,shutil,subprocess as sp
from pathlib import Path
import numpy as np, cv2 as cv, soundfile as sf
import finish as F,walkcut as W,theatre as T,plates,negatives as neg
from inspectcuts import inspect
from finish import ROOT
from fractions import Fraction
cv.setNumThreads(3)
DIR=ROOT/'edit'/'coda'
DIR.mkdir(exist_ok=True)
A=ROOT/'edit'/'audio'
OLD=ROOT/'edit'/'history'/'walk-original'
TAKE=ROOT/'play'/'capture'
LOG=ROOT/'logs'
PROOF=ROOT/'proof'
CLOCK=['-video_track_timescale','15360']
COLOR='out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int,setsar=1,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709'
MASTER=['-pix_fmt','yuv422p10le','-c:v','prores_ks','-profile:v','3','-vendor','apl0','-threads','6','-an','-movflags','+write_colr']+CLOCK
FF=T.FF
frames0=480
def read(p):return json.loads(Path(p).read_bytes())
def write(p,v):Path(p).write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf8')
def data(take,wide,long):
 base=F.slug('walk')+('-Wide' if wide else '')
 label=T.files(take)[2]if long else base
 where=Path('release')/('extended' if wide or long else '')
 sound='walk-'+take+'-suite' if long else 'walk-radio'
 return label,where,A/(sound+'-master.wav')
def start(take,long):
 w,h,name,p,raw=T.files(take)
 label,where,sound=data(take,w>h,long)
 n=2940 if long else 720
 rate=60 if long else 30
 source=TAKE/(take+('-album' if long else '-radio'))
 t=read(source/'fmotion.json')
 if not long:assert neg.exists(source/'f.rgb',len(t))
 elif (source/'f.rgb').exists():assert source.joinpath('f.rgb').stat().st_size==w*h*3*len(t)
 else:
  import tailbin
  assert (source/'recording.json').is_file()
  tailbin.restore(name)
 assert np.isfinite(t).all()
 assert sf.info(str(sound)).frames==n*(48000//rate)
 if long:
  assert len(t)==1212
  eyes=np.asarray(read(p/'fmotion.json')+t)
  assert len(eyes)==n and np.allclose(eyes[:,0],np.arange(n)/60.,atol=1.e-6)
  distances=np.linalg.norm(np.diff(eyes[:,1:4],axis=0),axis=1)
  assert distances.max()<.066 and (np.diff(eyes[:,8])>=-.00001).all()
  speed=np.linalg.norm(np.diff(eyes[1726:,4:7],axis=0),axis=1)
  assert speed.max()<.064,speed.max()
  rec=dict(take=take,canvas=[w,h],cadence=60,samples=n,seconds=n/rate,meters_at_eye=float(distances.sum()),max_frame_displacement_m=float(distances.max()),door_open=float(eyes[np.argmax(eyes[:,8]>=.999),0]),new_frames=1212,source=[p.relative_to(ROOT).as_posix()+'/fmotion.json',source.relative_to(ROOT).as_posix()+'/fmotion.json'],last_chord=45.976)
  write(DIR/(label+'-take.json'),rec)
 else:
  assert len(t)==210
  order=read(ROOT/'play/camera/closing.json')
  assert all(abs(x[0]-k[-1][0])<.0001 and abs(sum(v[1]for v in k)-1.)<1.e-5 for x,k in zip(t,order))
  assert neg.exists(TAKE/(take+'-edit')/'f.rgb',510)
 print('Capture verified',label,n,rate,flush=True)
 return source/'f.rgb'
def checkVideo(source,n,fps,w,h,audio=False):
 streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',source]))['streams']
 v=streams[0]
 assert (v['codec_tag_string'],v['width'],v['height'],v['pix_fmt'])==('apch',w,h,'yuv422p10le')
 assert v['time_base']=='1/15360' and int(v['nb_frames'])==n and Fraction(v['avg_frame_rate'])==fps,(source,v)
 assert all(v[key]=='bt709' for key in ['color_space','color_transfer','color_primaries']),source
 if audio:
  a=streams[1]
  assert a['codec_name']=='pcm_s24le' and a['sample_rate']=='48000'and a['channels']==2
  assert abs(float(a['duration'])-n/fps)<.00001
 return streams
def tail(take,long,rawfile,suffix=''):
 w,h=T.files(take)[:2]
 label,where,sound=data(take,w>h,long)
 rate=60 if long else 30
 n=1212 if long else 720-frames0
 target=DIR/(label+suffix+'-end.mov')
 if not target.exists() and (PROOF/(label+suffix+'-subclip.json')).is_file():
  import tailbin
  tailbin.restore(label+suffix)
 if target.exists():
  checkVideo(target,n,rate,w if long else w*2//3,h if long else h*2//3)
  return target
 temp=target.with_suffix('.new.mov')
 arg=FF+['-progress',LOG/('coda-'+label+suffix+'.txt'),'-f','rawvideo']
 if long:
  cmd=arg+['-pix_fmt','rgb24','-video_size',f'{w}x{h}','-framerate','60','-i',rawfile,'-vf','scale='+COLOR]+T.COLOR+MASTER+[temp]
  T.dcc(cmd,'coda-'+label)
 else:
  W0,H0=w,h
  w,h=w*2//3,h*2//3
  ed=F.Edit(w,h,'walk')
  ed.coda=True
  if suffix:
   ed.walk=lambda:None
   ed.grad=ed.line=lambda *args,**kw:None
  cmd=arg+['-pix_fmt','bgr48le','-video_size',f'{w}x{h}','-framerate','30','-i','-','-vf','scale='+COLOR]+T.COLOR+MASTER+[temp]
  write(LOG/('coda-'+label+suffix+'-edit.json'),[str(x)for x in cmd])
  span=W0*H0*3
  then=time.time()
  with sp.Popen(cmd,stdin=sp.PIPE)as proc,neg.source(rawfile) as closing,neg.source(TAKE/(take+'-edit')/'f.rgb') as head:
   head.seek(frames0*span)
   inherit=suffix and (DIR/(label+'-end.mov')).is_file()
   for j in range(frames0,540 if inherit else 720):
    img=np.frombuffer((head if j<510 else closing).read(span),np.uint8).reshape(H0,W0,3)
    bgr=cv.cvtColor(cv.resize(img,(w,h),interpolation=cv.INTER_AREA),cv.COLOR_RGB2BGR)
    buf=W.filmstill(bgr,ed,j,w<h)
    proc.stdin.write(memoryview(np.ascontiguousarray(buf)))
    if j%30==0:print(label+suffix,j,int(time.time()-then),'s',flush=True)
   proc.stdin.close()
   if proc.wait()!=0:raise ValueError('ProRes generation failed')
  # The text clears by frame 533. Share the remaining graded frames losslessly.
  if inherit:
   checkVideo(temp,60,30,w,h)
   bare=DIR/(label+suffix+'-bare.mov')
   T.dcc(FF+['-ss','2','-i',DIR/(label+'-end.mov'),'-map','0:v:0','-c:v','copy','-movflags','+write_colr']+CLOCK+[bare],'coda-bare-'+label)
   checkVideo(bare,180,30,w,h)
   listfile=DIR/(label+suffix+'-bare.ffconcat')
   listfile.write_text("ffconcat version 1.0\nfile '"+temp.name+"'\nfile '"+bare.name+"'\n",encoding='ascii')
   con=DIR/(label+suffix+'-newfull.mov')
   T.dcc(FF+['-f','concat','-safe','0','-i',listfile,'-map','0:v:0','-c:v','copy','-movflags','+write_colr']+CLOCK+[con],'coda-plate-'+label)
   checkVideo(con,240,30,w,h)
   con.replace(temp)
   bare.unlink()
 checkVideo(temp,n,rate,w,h)
 temp.replace(target)
 return target
def mux(take,long,tailfile,suffix=''):
 w,h=T.files(take)[:2]
 label,where,sound=data(take,w>h,long)
 name=label+suffix
 if not long:w,h=w*2//3,h*2//3
 n=2940 if long else 720
 fps=60 if long else 30
 head=1728 if long else frames0
 src=Path('masters')/('plates' if suffix else '')/(name+'.mov')
 origin=OLD/src
 output=DIR/src.name
 if not output.exists():
  if not origin.is_file() and origin.with_suffix('.mov.history.zip').is_file():
   from splices import expand
   expand(name)
  # The concat demuxer can copy a ProRes head GOP-for-GOP, without duplicating multi-GB files.
  first=DIR/(name+'-head.mov')
  if long:
   checkVideo(origin,head,fps,w,h,True)
   first=origin
  else:
   T.dcc(FF+['-i',origin,'-map','0:v:0','-frames:v',str(head),'-c:v','copy','-movflags','+write_colr']+CLOCK+[first],'coda-head-'+name)
   checkVideo(first,head,fps,w,h)
  listfile=DIR/(name+'.ffconcat')
  listfile.write_text("ffconcat version 1.0\nfile '"+first.as_posix()+"'\nfile '"+tailfile.name+"'\n",encoding='ascii')
  temp=output.with_suffix('.join.mov')
  cmd=FF+['-f','concat','-safe','0','-i',listfile,'-i',sound,'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','pcm_s24le','-ar','48000','-metadata','title=King’s Table | '+name,'-movflags','+write_colr']+CLOCK+[temp]
  T.dcc(cmd,'coda-join-'+name)
  checkVideo(temp,n,fps,w,h,True)
  temp.replace(output)
  if not long:first.unlink()
 info=checkVideo(output,n,fps,w,h,True)
 # Verify PCM is sample-identical throughout, especially at and after the cue.
 pcm=sp.check_output(FF+['-i',output,'-map','0:a:0','-c:a','pcm_s24le','-f','s24le','-'])
 assert pcm==sp.check_output(FF+['-i',sound,'-c:a','pcm_s24le','-f','s24le','-'])
 if suffix:
  result=plates.inspect(output,n,w,h)
  result.update(treatment=3,source=src.as_posix(),input_audio='edit/audio/walk-master.wav',shots=timeline(),arguments=read(LOG/('mux-coda-join-'+name+'.json')))
  write(DIR/(name+'-mezzanine.json'),result)
 print('ProRes + identical 24-bit audio',name,flush=True)
 return output
def timeline():
 seq=[q for q in F.shots('walk') if q[0]!='walk_invitation']
 return seq+[('walk_invitation',210)]

def publish(take,long,master):
 w,h=T.files(take)[:2]
 label,where,sound=data(take,w>h,long)
 if not long:w,h=w//2,h//2
 rate=60 if long else 30
 duration=49. if long else 24.
 target=DIR/('Stage-'+label+'.mp4')
 draft=DIR/('Draft-'+label+'.mp4')
 marker=PROOF/(target.stem+'-validation.json')
 if not (target.exists() and marker.exists() and all(read(marker)['checks'].values())):
  cmd=FF+['-progress',LOG/('release-'+label+'.txt'),'-threads','5','-i',master,'-map','0:v:0','-map','0:a:0','-vf',f'scale={w}:{h}:'+COLOR]+T.COLOR+T.h264(long)+[draft]
  T.dcc(cmd,'release-'+label)
  F.verify_release('walk',draft,target,w,h,duration,rate)
 inspect('walk',False,target,[('sequence',2940)] if long else timeline())
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',target]))['streams']
 v,a=info
 assert int(v['nb_frames'])==rate*duration and Fraction(v['avg_frame_rate'])==rate
 assert abs(float(a['duration'])-duration)<=.023
 y=np.frombuffer(sp.check_output(FF+['-i',target,'-map','0:a:0','-ar','48000','-ac','2','-c:a','pcm_f32le','-f','f32le','-']),np.float32).reshape(-1,2)
 x,_=sf.read(sound,dtype='float32')
 assert len(y)>=len(x)-384
 y=y[:len(x)]
 x=x[:len(y)]
 ending=48000*4
 # Preserve the stereo phase as well as the final downward slope.
 corr=float(np.corrcoef(x[-ending:].flatten(),y[-ending:].flatten())[0,1])
 db=lambda z: round(10.*np.log10(1.e-14+float(np.mean(z*z))),3)
 fade=[db(y[-48000*i:-48000*(i-1) if i>1 else None]) for i in range(4,0,-1)]
 tail=db(y[-4800:])
 assert corr>.978 and fade[0]>fade[-1]+14 and tail< -48,(corr,fade,tail)
 kc={'file':(where/(label+'.mp4')).as_posix(),'duration':duration,'picture_frames':int(v['nb_frames']),'original_track_s':23.996 if long else 8.,'ringout_s':3.024 if long else 2.905,'update':'2026-12-17','source_master_wav':sound.relative_to(ROOT).as_posix(),'last_4_seconds_correlation':round(corr,6),'last_4s_rms_dbfs_by_second':fade,'last_100ms_rms_dbfs':tail,'master_audio_bit_exact':True}
 print('Ending check',label,fade,tail,round(corr,4),flush=True)
 write(DIR/(label+'-ending.json'),kc)
def run(take,long,options):
 raw=start(take,long)
 suffixes=['-Clean'] if '--clean' in options else [''] if long or '--main' in options else ['','-Clean']
 for s in suffixes:
  end=tail(take,long,raw,s)
  out=mux(take,long,end,s)
  if not s and '--mov' not in options:publish(take,long,out)
if __name__=='__main__':
 if os.name=='nt':
  import ctypes
  ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
 for take in sys.argv[1:]:
  if take in ('ivory','carmine'):run(take,'--album'in sys.argv,sys.argv)
