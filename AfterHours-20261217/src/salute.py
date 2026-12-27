"""Promote the four verified replacement edits. Original master files have an archival link under edit/history."""
from closing import *
def sha(p):
 with p.open('rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def safe(dest):
 if dest.exists() and not (OLD/dest.relative_to(ROOT)).is_file():
  keep=OLD/dest.relative_to(ROOT)
  keep.parent.mkdir(exist_ok=True,parents=True)
  shutil.copy2(dest,keep)
def from_stage(f,target,link=False):
 if target.exists() and os.path.samefile(f,target):return
 tmp=target.with_suffix(target.suffix+'.incoming')
 if tmp.exists():
  if not os.path.samefile(tmp,f) and sha(tmp)!=sha(f):raise FileExistsError(tmp)
 elif link:os.link(f,tmp)
 else:shutil.copy2(f,tmp)
 try:tmp.replace(target)
 except PermissionError:
  tmp.unlink()
  raise
def textswap(dest,body):
 tmp=dest.with_suffix(dest.suffix+'.incoming')
 tmp.write_text(body,encoding='utf8')
 tmp.replace(dest)
def insert(source,destination):
 target=PROOF/destination
 safe(target)
 from_stage(source,target)
def stage_files(take,long):
 wide=take=='carmine'
 name,where,sound=data(take,wide,long)
 staged=DIR/('Stage-'+name+'.mp4')
 sent=ROOT/where/(name+'.mp4')
 rate,n=(60,2940) if long else (30,720)
 reports={}
 for key in ('-validation','-continuity'):
  p=PROOF/(staged.stem+key+'.json')
  doc=read(p)
  terms=(str(staged).replace('\\','\\\\'),staged.relative_to(ROOT).as_posix(),staged.as_posix(),staged.name)
  updated=(str(sent).replace('\\','\\\\'),sent.relative_to(ROOT).as_posix(),sent.as_posix(),sent.name)
  src=p.read_text(encoding='utf8')
  for u,v in zip(terms,updated):src=src.replace(u,v)
  rpt=PROOF/(name+key+'.json')
  reports[rpt]=src
  assert doc['sha256']==sha(staged)
  if key=='-validation':assert doc['passed'] and doc['checks']['full_decode'] and doc['checks']['rec709']
  else:assert doc['frame_count']==n and all(not x['blank']for x in doc['shots'])
 ending=read(DIR/(name+'-ending.json'))
 assert ending['duration']==n/rate and ending['last_100ms_rms_dbfs']< -48
 suffixes=['']if long else ['','-Clean']
 for suffix in suffixes:
  d=ROOT/'masters'/('plates'if suffix else '')/(name+suffix+'.mov')
  w,h=T.files(take)[:2]
  checkVideo(DIR/d.name,n,rate,w if long else w*2//3,h if long else h*2//3,True)
  assert (OLD/d.relative_to(ROOT)).is_file()
 assert (OLD/sent.relative_to(ROOT)).is_file()
 return name,staged,sent,reports
def media(take,long):
 name,staged,sent,reports=stage_files(take,long)
 suffixes=['']if long else ['','-Clean']
 for suffix in suffixes:
  d=ROOT/'masters'/('plates'if suffix else '')/(name+suffix+'.mov')
  from_stage(DIR/d.name,d,True)
  if suffix:
   p=name+suffix+'-mezzanine.json'
   insert(DIR/p,p)
 if long:
  p=name+'-take.json'
  insert(DIR/p,p)
 p=name+'-ending.json'
 insert(DIR/p,p)
 from_stage(staged,sent,True)
 for empty in [name+'.mp4-rec709.json',name+'.mov-rec709.json']:
  p=PROOF/empty
  if p.is_file() and (OLD/'proof'/empty).is_file() and sha(p)==sha(OLD/'proof'/empty):p.unlink()
 for r,body in reports.items():
  safe(r)
  textswap(r,body)
 print('Updated',sent,flush=True)
def timecodes():
 src=OLD/'edit'
 base=read(src/'19-timing.json')
 base['changes'].append([[510,28.8],[720,35.8]])
 base['output']+=[28.8+i/30. for i in range(210)]
 base['recording']=[dict(first=0,last=509,folder='play/capture/{take}-edit'),dict(first=510,last=719,folder='play/capture/{take}-radio')]
 assert len(base['output'])==720
 aperture=read(src/'19-shutter.json')
 aperture['exposures']+=read(ROOT/'play/camera/closing.json')
 assert len(aperture['exposures'])==720
 for take in ['ivory','carmine']:
  poses=sum([read(TAKE/(take+'-'+cut)/'fmotion.json')for cut in ['edit','radio']],[])
  assert len(poses)==720 and max(abs(x[0]-y[-1][0])for x,y in zip(poses,aperture['exposures']))<.00001
 for k,v in [('timing',base),('shutter',aperture)]:
  textswap(ROOT/'edit'/('19-'+k+'.json'),json.dumps(v,indent=2,ensure_ascii=False))
 print('Cut & shutter sheets • 720 frames',flush=True)
def audio():
 for k,n in [('walk-radio','walk'),('walk-ivory-suite','walk-ivory'),('walk-carmine-suite','walk-carmine')]:
  for f in A.glob(k+'-*'):
   if f.suffix not in ['.wav','.json']:continue
   d=A/(f.name.replace(k,n,1))
   safe(d)
   if f.suffix=='.json':
    textswap(d,f.read_text(encoding='utf8').replace(k,n))
   else:
    from_stage(f,d)
    info=sf.info(str(d))
    assert info.frames==48000*(24 if n=='walk' else 49)
 print('Updated stereo masters and stems',flush=True)
def full():
 jobs=[(t,b)for b in [False,True] for t in ['ivory','carmine']]
 checked=[stage_files(*j)[0]for j in jobs]
 print('Preflight OK',checked)
 if '--commit' in sys.argv:
  for j in jobs:media(*j)
  audio()
  timecodes()
if __name__=='__main__':full()
