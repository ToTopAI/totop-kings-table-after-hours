"""Playback checks for the numbered cuts selected in the screening room."""
import json,hashlib,subprocess as sp,sys
from slate import ROOT,TITLES,NAMES
from finish import frames
from pathlib import Path
from fractions import Fraction
import numpy as np
def verify(final=False,partial=False):
 p=ROOT/('release/index.html' if final else 'Screening.html')
 page=p.read_text(encoding='utf8')
 data=json.JSONDecoder().raw_decode(page.split('const films=',1)[1])[0]
 key='release' if final else 'screening'
 out=ROOT/'proof'/('playback-'+key+'.json')
 cache=json.loads(out.read_bytes()) if out.exists() else []
 known={m['file']:m for m in cache}
 records=[]
 assert len(set(r['id'] for r in data))==len(data)
 for x in data:
  tag=x['tag'];ident=x['id'];target=NAMES[tag]
  assert int(target[:2])==ident and x['ytTitle'] and x['instagram'] and x['pin']
  assert len(x['ytTitle'])<=100 and len(x['instagram'])<2200
  uncut=x['options'][0]
  assert uncut['key']=='main'
  f=p.parent/uncut['file']; assert f.stem==target and f.exists(),f
  exists=(p.parent/x['poster']).is_file()
  assert exists,x['poster']
  n=frames(tag)
  with f.open('rb') as fp:sha=hashlib.file_digest(fp,'sha256').hexdigest()
  proof=ROOT/'proof'/(target+('' if x['official'] else '-preview')+'-continuity.json')
  c=json.loads(proof.read_bytes())
  assert sha==c['sha256'] and c['frame_count']==n,(f,sha,c['sha256'])
  if x['official']:
   certified=json.loads((ROOT/'proof'/(target+'-validation.json')).read_bytes())
   assert certified['passed'] and certified['sha256']==sha and all(certified['checks'].values())
  else:assert not final
  rel=f.relative_to(ROOT).as_posix()
  if rel in known and known[rel]['sha256']==sha:records.append(known[rel]);continue
  v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
  assert int(v['nb_frames'])==n and abs(float(v['duration'])-n/30)<.001 and v['codec_name']=='h264'
  assert Fraction(v['avg_frame_rate'])==30 and v['pix_fmt']=='yuv420p'
  assert (v['width'],v['height'])==((1080,1920) if x['official'] else (360,640))
  assert a['channels']==2 and a['sample_rate']=='48000' and a['codec_name']=='aac'
  assert abs(float(v['duration'])-float(a['duration']))<.035
  pcm=sp.check_output(['ffmpeg','-hide_banner','-nostdin','-v','error','-xerror','-threads','2','-i',f,'-map','0:a:0','-c:a','pcm_f32le','-f','f32le','-'])
  samples=np.frombuffer(pcm,'<f4').reshape((-1,2))
  assert abs(len(samples)-1600*n)<=1024 and np.all(np.isfinite(samples))
  rms=20*np.log10(np.std(samples,axis=0)+1e-12)
  pk=float(20*np.log10(np.max(abs(samples))+1e-12))
  assert max(rms)<-5 and min(rms)>-40 and pk<0.0,(tag,rms,pk)
  records.append(dict(id=ident,file=rel,sha256=sha,frameCount=n,release=x['official'],decodedStereo=round(len(samples)/48000,6),digitalPeakDb=round(pk,3),rms=[round(float(q),2) for q in rms],qc=proof.relative_to(ROOT).as_posix()))
  print(ident,tag,n,'frames',round(pk,2),'dBFS')
 tmp=out.with_suffix('.temp')
 tmp.write_text(json.dumps(records,indent=2),encoding='utf8')
 tmp.replace(out)
 print(len(records),'cuts',sum(r['release'] for r in records),'official',sum(r['frameCount'] for r in records),'frames',round(sum(r['frameCount'] for r in records)/30,3),'seconds',flush=True)
 if not partial:assert [r['id'] for r in records]==list(range(1,20))
if __name__=='__main__':verify('--final' in sys.argv,'--partial' in sys.argv)
