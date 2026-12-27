"""A single Windows folder holding exactly one playable, named video per approved brief.
A private manifest protects any copy the viewer may have edited in place."""
import hashlib,json,os,shutil
from pathlib import Path
from slate import ROOT
DIR=ROOT/'19条视频'
REG=ROOT/'edit'/'view-copies.json'
STAGE=ROOT/'edit'/'work'
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def update():
 page=(ROOT/'Screening.html').read_text(encoding='utf8')
 films=json.JSONDecoder().raw_decode(page.split('const films=',1)[1])[0]
 if len(films)!=19:return
 DIR.mkdir(parents=True,exist_ok=True)
 assert DIR.is_dir() and DIR.resolve().parent==ROOT.resolve()
 d=json.loads(REG.read_bytes()) if REG.is_file() else {}
 for item in films:
  num=str(item['id']).zfill(2)
  short=item['cn']
  path=ROOT/item['options'][0]['file']
  part='正式版' if item['official'] else '样片'
  file=f'{num}-{short}-{part}.mp4'
  target=DIR/file
  assert target.resolve().parent==DIR.resolve()
  before=d.get(num)
  if before and before['name']==file and target.exists() and before['bytes']==target.stat().st_size and before['source_mtime']==path.stat().st_mtime_ns:continue
  c=ROOT/'proof'/(path.stem+('' if item['official'] else '-preview')+'-continuity.json')
  sig=json.loads(c.read_bytes())['sha256']
  if target.exists() and sha(target)!=sig:
   if not before or before['name']!=file or sha(target)!=before['sha256']:
    print('Keep viewer copy unchanged',target.name);continue
  t=STAGE/f'watch-copy-{num}.mp4'
  shutil.copy2(path,t)
  assert sha(t)==sig
  t.replace(target)
  if before and before['name']!=file:
   old=DIR/before['name']
   if old.is_file() and old.resolve().parent==DIR.resolve() and sha(old)==before['sha256']:
    tmpdir=ROOT/'edit'/'history'/'initial-view'
    tmpdir.mkdir(exist_ok=True,parents=True)
    archived=tmpdir/old.name
    if not archived.exists():
     try:old.rename(archived)
     except PermissionError:print('Previous version open',old.name)
  d[num]=dict(name=file,source=path.relative_to(ROOT).as_posix(),sha256=sig,bytes=target.stat().st_size,source_mtime=path.stat().st_mtime_ns)
  stage=REG.with_suffix('.temp')
  stage.write_text(json.dumps(d,indent=2,ensure_ascii=False),encoding='utf8')
  stage.replace(REG)
 print('Windows',DIR.name,len(list(DIR.glob('*.mp4'))),'films',len(list(DIR.glob('*-正式版.mp4'))),'finals',flush=True)
if __name__=='__main__':update()
