"""Prove re-opened editorial files play the right material. Compare actual Blender renders and mixes against source masters."""
import os,sys,numpy as np,json,soundfile as sf,subprocess as sp
from pathlib import Path
from flat import sha
from slate import NAMES,ROOT
import cv2 as cv
cv.setNumThreads(2)
edits=ROOT/'project'/'edits';tests=ROOT/'proof'
names={**NAMES,'trailer':'00-After-Hours','queens':'12-The-Fifth-King-Rematch'}
def qa(tag,rebuild=False):
 stem=names[tag]
 blend=edits/(stem+'.blend')
 exe=os.getenv('KTBLENDER',r'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe')
 cmd=[exe,'--factory-startup','--app-template','Video_Editing','--disable-autoexec','-b','-noaudio','-t','4','--python-exit-code','5']
 logs=ROOT/'logs'/('conform-'+tag+'.log')
 with logs.open('w',encoding='utf8')as log:
  if rebuild:
   sp.run(cmd+['-P','src/nle.py','--',tag],check=True,stdout=log,stderr=sp.STDOUT)
  assert blend.is_file(),blend
  validate=[exe,'--disable-autoexec','-b',str(blend),'-noaudio','-t','4','--python-exit-code','5','-P','src/checknle.py']
  sp.run(validate,check=True,stdout=log,stderr=sp.STDOUT)
  # Run each mix in a fresh process. A repeated background mixdown can return FINISHED with no output file.
  listing=json.loads((tests/(stem+'-edit-project.json')).read_bytes())
  if any(item['track']==2 for item in listing['clips']):
   sp.run(validate+['--','verify-instrumental'],check=True,stdout=log,stderr=sp.STDOUT)
 source=json.loads((tests/(stem+'-edit-project.json')).read_bytes())
 report=dict(project=source['project'],sha256=sha(blend),mixes=[],pictures=[])
 for t in [1,2]:
  track=next((q for q in source['clips']if q['track']==t),None)
  if not track:continue
  src=(edits/track['media'][2:]).resolve()
  target=ROOT/'edit'/'work'/(stem+'-'+str(t)+'-VSE.wav')
  base,sr=sf.read(src,dtype='float32');out,rate=sf.read(target,dtype='float32')
  assert sr==rate==48000 and len(base)==(track['end']-track['start'])*1600
  assert len(base)<=len(out)<=len(base)+1600,(len(base),len(out))
  # mixdown writes its last scratch buffer beyond the timeline. The delivered PCM tracks all stop at the picture out.
  diff=float(np.max(abs(out[:len(base)]-base)))
  assert diff<.000002,(stem,t,diff)
  report['mixes'].append(dict(channel=t,source=src.name,samples=len(base),max_difference=diff,scratch_padding=len(out)-len(base)))
 # Audit this run's actual Blender samples. Prior edits may have different frame counts.
 renders=[ln.split()[-2:] for ln in logs.read_text(encoding='utf8',errors='ignore').splitlines() if ln.startswith('Verified VSE ')]
 assert len(renders)==len(set(tuple(x)for x in renders))==3,renders
 for key in sorted(renders):
  path=tests/(stem+'-'+key[0]+'-VSE-'+key[1]+'.png')
  assert path.is_file(),path
  base,ch,_,f=path.stem.rsplit('-',3)
  assert base==stem and ch in ['3','4']
  at=int(f)
  ref=(ROOT/'masters'/('plates/'+stem+'-Clean.mov'if ch=='3'else stem+'.mov'))
  strip=next(q for q in source['clips']if q['track']==int(ch) and q['start']<=at<q['end'])
  assert (edits/strip['media'][2:]).resolve()==ref.resolve()
  raw=sp.check_output(['ffmpeg','-v','error','-nostdin','-ss',str((at-1)/30),'-threads','3','-i',str(ref),'-frames:v','1','-pix_fmt','bgr24','-f','rawvideo','-'])
  image=cv.imread(str(path))
  assert image.shape==(2560,1440,3)
  shot=np.frombuffer(raw,dtype='uint8').reshape(image.shape)
  error=cv.absdiff(shot,image)
  avg=float(np.mean(error));p95=int(np.percentile(error,95))
  assert avg<2.85 and p95<8,(stem,ch,at,avg,p95)
  report['pictures'].append(dict(channel=ch,frame=at,mean_error_8bit=avg,p95=p95,file=path.name))
 assert len(report['pictures'])==3 and len(report['mixes'])>0
 (tests/(stem+'-edit-conform.json')).write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf8')
 print(stem,'picture avg',round(max(m['mean_error_8bit']for m in report['pictures']),3),'max mix diff',max(m['max_difference']for m in report['mixes']),flush=True)
if __name__=='__main__':
 for tag in sys.argv[1:]:
  if not tag.startswith('-'):qa(tag,'--build'in sys.argv)
