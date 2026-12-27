"""Launch trailer: in this city even the house bluffs. Cut against three bars of the deal and two beats of absolute quiet."""
from finish import ROOT,Edit,WHITE,BONE,GOLD,fade,dec,ease,FPS
from plates import pictures
import finish as F
import subprocess as sp
import cv2 as cv,numpy as np
from contextlib import ExitStack
import os,sys,time,json
from inspectcuts import inspect
from pathlib import Path
SLUG='00-After-Hours'
CUES=['street','seam','lift','shuffle','bridge','hand','claim','count','decide','bell','turn','edge','fall','rose','door','table']
MAP=[["walk",0,33],["city",11,45],["city",68,40],["city",149,64],["suite",258,57],["kings",0,65],["kings",69,47],["kings",121,56],["kings",222,78],["kings",186,36],["kings",300,12],["palace",260,39],["palace",304,76],["walk",64,112],["walk",361,60],["walk",430,80]]
total=sum(q[2] for q in MAP)
assert total==900
cuts=[('act_'+k,m) for k,(s,j,m) in zip(CUES,MAP)]
F.NAMES['trailer']=SLUG
F.DURATIONS['trailer']=cuts
def schedule():
 seq=[];release=[]
 for title,(clip,start,n) in zip(CUES,MAP):
  assert 0<=start and start+n<=F.frames(clip),(title,start,n)
  release.append(dict(beat=title,startFrame=len(seq),endFrame=len(seq)+n,source=F.slug(clip),sourceIn=start,sourceOut=start+n,sourcePlate='masters/plates/'+F.slug(clip)+'-Clean.mov'))
  seq.extend([(clip,start+j) for j in range(n)])
 data=dict(name=SLUG,total=total,rate=30,cut=release)
 (ROOT/'edit'/'trailer-timeline.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
 return seq
def typeover(e,f,img):
 e.f=f;t=e.t=f/30
 e.v=img.astype('float32')*(1/65535.)
 if f<114:
  # Hold the opening phrase across the two match cuts.
  a=fade(t,.124,3.701,.337,.269)
  if a>.01:
   e.grad(.297,False,.624*a,.097)
   e.line('At midnight,',.148-.017*dec(t,.112,.59),85,'italic',BONE,alpha=a,x=.479,stroke=.71)
 elif 126<=f<236:
  a=fade(t,4.284,7.85,.321,.263)
  if a>.01:
   e.grad(.338,True,.738*a,.117)
   e.line('the city deals.',.748+.026*(1-dec(t,4.279,4.791)),96,'italic',GOLD,alpha=a,stroke=.72,x=.484)
 elif 239<=f<304:
  a=fade(t,7.995,10.106,.131,.181)
  e.grad(.31,False,.812*a,.146)
  e.line('You hold all four kings.',.18+.014*(1-dec(t,7.995,8.327)),77,'italic',BONE,alpha=a,stroke=.63,x=.481)
 elif 304<=f<351:
  a=fade(t,10.13,11.666,.132,.101)
  e.grad(.31,False,.773*a,.151)
  e.line('Their claim',.159+.014*(1-dec(t,10.11,10.474)),56,'label',BONE,alpha=a,x=.481)
 elif 407<=f<485:
  a=fade(t,13.572,16.12,.14,.159)
  e.grad(.193,False,.859*a,.105)
  e.line('Call the bluff?',.124+.012*(1-dec(t,13.55,13.94)),89,'italic',GOLD,alpha=a,x=.483,stroke=.677)
 elif 622<=f<719:
  a=fade(t,20.778,23.846,.286,.327)
  e.grad(.36,True,.712*a,.159)
  e.line('Even the house bluffs.',.754+.02*(1.-dec(t,20.761,21.237)),78,'italic',BONE,alpha=a,stroke=.646,x=.482)
 elif 819<f:
  a=dec(t,27.344,27.872);b=dec(t,27.734,28.247)
  e.grad(.377,False,.842*a,.236)
  e.brand(.179+.016*(1.-a),685,a)
  e.line('We saved you a seat.',.262+.021*(1-b),63,'italic',BONE,alpha=b,x=.49,stroke=.57)
 return (np.clip(e.v,0,1)*65535.+.5).astype('uint16')
def board(sels=None,title='trailer-splice',w=139,cols=8):
 scheduleMap=schedule()
 if sels is None:sels=[0,12,30,35,58,76,89,104,119,144,161,181,182,195,213,235,239,261,283,306,327,350,365,398,420,455,479,496,520,528,532,539,554,571,572,594,616,634,647,648,669,691,716,732,758,760,776,790,808,820,828,837,848,865,882,899]
 ed=Edit(360,640,'trailer')
 results=[]
 with ExitStack() as stack:
  read={tag:stack.enter_context(pictures(tag,True)) for tag,_,_ in MAP}
  for i in sels:
   tag,j=scheduleMap[i]
   raw=typeover(ed,i,read[tag](j))
   results.append(cv.resize((raw>>8).astype(np.uint8),(w,round(w*16/9)),interpolation=cv.INTER_AREA))
 while len(results)%cols:results.append(results[-1]*0)
 cv.imwrite(str(ROOT/'proof'/(title+'.jpg')),np.vstack([np.hstack(results[i:i+cols]) for i in range(0,len(results),cols)]),[cv.IMWRITE_JPEG_QUALITY,94])

def export(small=False):
 w,h=(360,640)if small else(1440,2560)
 ed=Edit(w,h,'trailer')
 seq=schedule()
 audio=F.master_audio('trailer')
 target=ROOT/('previews' if small else 'masters')/(SLUG+('.mp4' if small else '.mov'))
 tmp=ROOT/'edit'/'work'/target.name
 filters='scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+full_chroma_int+accurate_rnd,setsar=1,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709'
 cmd=['ffmpeg','-y','-hide_banner','-v','error','-filter_threads','4','-f','rawvideo','-pix_fmt','bgr48le','-video_size',f'{w}x{h}','-framerate','30','-i','-','-i',str(audio),'-map','0:v:0','-map','1:a:0','-vf',filters,'-threads','6','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-ar','48000']
 if small:cmd+=['-pix_fmt','yuv420p','-c:v','libx264','-crf','14','-c:a','aac','-b:a','224k','-movflags','+faststart']
 else:cmd+=['-pix_fmt','yuv422p10le','-c:v','prores_ks','-profile:v','3','-vendor','apl0','-c:a','pcm_s24le','-movflags','+write_colr']
 cmd.append(str(tmp))
 (ROOT/'logs'/'trailer-cut.json').write_text(json.dumps(cmd,indent=2),encoding='utf8')
 t=time.time()
 with ExitStack() as stack,sp.Popen(cmd,stdin=sp.PIPE) as q:
  media={tag:stack.enter_context(pictures(tag,small)) for tag in {x[0] for x in MAP}}
  for i,(tag,k) in enumerate(seq):
   pic=typeover(ed,i,media[tag](k))
   q.stdin.write(memoryview(np.ascontiguousarray(pic)))
   if i%60==0:print('Trailer',i,len(seq),round(time.time()-t,2),flush=True)
  q.stdin.close()
  if q.wait()!=0:raise RuntimeError('Render failed')
 tmp.replace(target)
 if small:
  inspect('trailer',True,target,cuts)
 else:
  F.publish('trailer','release/extended')
  inspect('trailer',False,ROOT/'release'/'extended'/(SLUG+'.mp4'),cuts)
if __name__=='__main__':
 if '--board' in sys.argv:board()
 else:export('--preview' in sys.argv)
