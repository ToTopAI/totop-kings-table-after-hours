"""Single 16-bit read & optical pass for a title master and an international clean pass.
Both masters use the same colour transforms and random seed with independent sound mixes.
"""
from pathlib import Path
import time,os,sys,json,subprocess as sp,hashlib,shutil,contextlib
import cv2 as cv, numpy as np, soundfile as sf
import finish as F, plates
from finish import ROOT,slug,frames,props,shots
from inspectcuts import inspect as continuity
from contextlib import ExitStack
import archivecheck
WORK=ROOT/'edit/work'
MASTERS=ROOT/'masters'
PROOF=ROOT/'proof'
WIDTH,HEIGHT=1440,2560
STREAM='--stream'in sys.argv
def ready(paths,idx):
 # Read 16-bit PNGs only after Blender writes the terminal chunk.
 for name,frame in paths:
  path=ROOT/'renders'/name/('f%04d.png'%frame)
  begin=time.monotonic()
  from neg16 import archived
  while True:
   if not path.is_file() and archived(path):break
   try:
    with path.open('rb')as stream:
     stream.seek(-8,2)
     if stream.read()==bytes.fromhex('49454e44ae426082'):break
   except OSError:pass
   if time.monotonic()-begin>6*3600:raise TimeoutError(path)
   time.sleep(1.3)
  if time.monotonic()-begin>12.99:print('Fresh frame',idx,name,frame,flush=True)
def dump(p,v):
 q=p.with_suffix('.working.json')
 q.write_text(json.dumps(v,indent=2,ensure_ascii=False),encoding='utf8')
 q.replace(p)
def prores(audio,dst):
 return ['ffmpeg','-hide_banner','-nostdin','-loglevel','error','-y','-filter_threads','2','-f','rawvideo','-pix_fmt','bgr48le','-video_size',f'{WIDTH}x{HEIGHT}','-framerate','30','-i','pipe:0','-i',str(audio),'-map','0:v:0','-map','1:a:0','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd,setsar=1,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709','-threads','2' if STREAM else '3','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-ar','48000','-pix_fmt','yuv422p10le','-c:v','prores_ks','-profile:v','3','-vendor','apl0','-c:a','pcm_s24le','-movflags','+write_colr',str(dst)]
def setup(tag):
 if tag=='trailer':
  import midnight as T
  return T.cuts
 if tag=='queens':
  import rematch as R
  assert len(R.seq)==393
  assert json.loads((PROOF/'12-Chapter-One.json').read_bytes())['result'][-1]['winner']=='player'
  plates.props=F.props
  return [(s,n)for s,k,n in R.parts]
 return shots(tag)
@contextlib.contextmanager
def paired_shots(tag,edit):
 if tag=='trailer':
  import midnight as T
  seq=T.schedule()
  with ExitStack()as context:
   media={key:context.enter_context(plates.pictures(key,False)) for key in {s[0]for s in T.MAP}}
   series={key:F.props(key)for key in media if key!='walk'}
   def frame(i):
    key,f=seq[i]
    if STREAM and key!='walk':ready([series[key][f]],i)
    clean=media[key](f)
    return T.typeover(edit,i,clean),clean
   yield frame
 else:
  with plates.pictures(tag,dual=edit)as render:yield render
def record(tag):
 assert tag in F.NAMES and tag!='walk' and Path(os.environ['TEMP']).drive=='E:'
 assert shutil.disk_usage(ROOT).free>21*2**30
 n=frames(tag)
 t=time.time()
 title=slug(tag)
 master=MASTERS/(title+'.mov')
 clean=plates.DEST/(title+'-Clean.mov')
 a=F.master_audio(tag)
 b=F.master_audio(tag+'_fx') if tag in plates.DUB else a
 audio=[a,b]
 files=[master,clean]
 temp=[WORK/('dual-'+p.name)for p in files]
 for i,path in enumerate(files):
  assert sf.info(str(audio[i])).frames==n*1600 and sf.info(str(audio[i])).samplerate==48000
  path.parent.mkdir(parents=True,exist_ok=True)
  assert not path.is_file(),('A master already exists',path)
 cmd=[prores(a,temp[0]),prores(b,temp[1])]
 dump(ROOT/'logs'/('cut-'+tag+'.json'),cmd[0])
 edit=F.Edit(WIDTH,HEIGHT,tag)
 lineup=F.props(tag)
 print('Paired master',title,'frames',n,flush=True)
 with paired_shots(tag,edit) as picture, ExitStack()as stack:
  pipes=[stack.enter_context(sp.Popen(c,stdin=sp.PIPE)) for c in cmd]
  try:
   for i in range(n):
    if STREAM and tag!='trailer':
     name,frame=lineup[i]
     needed=[(name,frame)]
     if name=='ice_hall' and frame>152:needed.append(('ice_resolve',frame-152))
     ready(needed,i)
    imgs=picture(i)
    for data,proc in zip(imgs,pipes):
     assert data.shape==(HEIGHT,WIDTH,3) and data.dtype==np.uint16
     proc.stdin.write(memoryview(np.ascontiguousarray(data)))
    if i%50==0:print('Composite',tag,i,n,round(time.time()-t,1),flush=True)
    if STREAM and (ROOT/'edit/quiet.flag').is_file():time.sleep(.593)
  finally:
   for proc in pipes:
    with contextlib.suppress(BrokenPipeError):proc.stdin.close()
  for proc in pipes:assert proc.wait()==0
 prim=plates.inspect(temp[0],n,WIDTH,HEIGHT,False)
 alt=plates.inspect(temp[1],n,WIDTH,HEIGHT)
 alt.update(treatment=2,source=clean.relative_to(ROOT).as_posix(),input_audio=b.relative_to(ROOT).as_posix(),shots=setup(tag),arguments=cmd[1])
 for tmp,path in zip(temp,files):
  assert not path.exists()
  tmp.rename(path)
 dump(PROOF/(clean.stem+'-mezzanine.json'),alt)
 print('Dual render',title,n,round(time.time()-t,1),'seconds',flush=True)
 print('Checksums',prim['sha256'],alt['sha256'],flush=True)
def compare():
 import importlib.util
 # Original passes, evaluated as external modules before the common optical stage was factored out.
 def reference(name):
  spec=importlib.util.spec_from_file_location('separate_'+name,ROOT/'edit/history/finishing-pipeline'/(name+'.py'))
  q=importlib.util.module_from_spec(spec)
  spec.loader.exec_module(q)
  q.ROOT=ROOT
  return q
 old=reference('finish')
 old.FONT=F.FONT
 cv.setNumThreads(2)
 negative=reference('plates')
 negative.F=old
 results={}
 for tag in [q for q in F.NAMES if q!='walk']:
  small=True
  if tag=='house':
   small=False;ids=[0,103,213,270,367]
  else:
   ids=[0,frames(tag)//3,frames(tag)//2,frames(tag)-6]
   if tag=='ice':ids.extend([255,256,261])
   if tag=='demand':ids.extend([106,119,122,222])
  w,h=(360,640) if small else (WIDTH,HEIGHT)
  e=old.Edit(w,h,tag)
  points=F.props(tag)
  records=[]
  with negative.pictures(tag,small=small) as original,plates.pictures(tag,small=small,dual=F.Edit(w,h,tag))as new:
   for i in ids:
    s,j=points[i]
    from neg16 import camera_read
    r=camera_read(ROOT/('previews' if small else 'renders')/s/('f%04d.png'%j))
    if r.shape[:2]!=(h,w):r=cv.resize(r,(w,h),interpolation=cv.INTER_AREA)
    if s=='ice_hall'and j>=153:
     z=cv.imread(str(ROOT/'previews/ice_resolve'/('f%04d.png'%(j-152))),cv.IMREAD_UNCHANGED)
     r=cv.addWeighted(r,1.-F.ease(152,165,j),z,F.ease(152,165,j),0)
    exp=e.set(r,i)
    a,b=new(i)
    plate=original(i)
    assert np.array_equal(a,exp)and np.array_equal(b,plate),(tag,i,np.max(cv.absdiff(a,exp)),np.max(cv.absdiff(b,plate)))
    records.append([i,hashlib.sha256(a.tobytes()).hexdigest(),hashlib.sha256(b.tobytes()).hexdigest()])
  results[tag]=records
  print('Exact',tag,len(records),flush=True)
 dump(PROOF/'pipeline-match.json',results)
def assemble(tag):
 cuts=setup(tag)
 if not (MASTERS/(slug(tag)+'.mov')).exists():record(tag)
 assert (plates.DEST/(slug(tag)+'-Clean.mov')).is_file()
 folder='release/extended' if tag=='trailer' else 'release/alternates' if tag=='queens' else 'release'
 F.publish(tag,folder)
 continuity(tag,False,ROOT/folder/(slug(tag)+'.mp4'),cuts)
 if tag in plates.DUB:sp.run([sys.executable,ROOT/'src/variants.py',tag],check=True)
 archivecheck.master([MASTERS/(slug(tag)+'.mov'),plates.DEST/(slug(tag)+'-Clean.mov')])
 print('Delivery validated',tag,flush=True)
if __name__=='__main__':
 if os.name=='nt':
  import ctypes
  ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
 cv.setNumThreads(2)
 if '--compare'in sys.argv:compare()
 else:
  for tag in sys.argv[1:]:
   if not tag.startswith('-'):assemble(tag)
