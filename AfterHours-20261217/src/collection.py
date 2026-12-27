"""All public and review variants in a single directory, excluding personal-code exports and older edits.
The main 19-film folder is deliberately independent and keeps just one version per idea.
"""
from pathlib import Path
from slate import ROOT
from flat import sha
import json,shutil
FOLDER=ROOT/'全部视频'
WORK=ROOT/'edit'
MANIFEST=WORK/'all-view-copies.json'
SUFFIX={'main':('',''),'creator':('B','创作者版'),'again':('B','再战一局'),'instrumental':('B','纯配乐音效'),'wide':('B','横屏24秒'),'vertical4k':('C','竖屏4K60连续镜头'),'wide4k':('D','横屏4K60连续镜头')}
def listing():
 html=(ROOT/'Screening.html').read_text(encoding='utf8')
 dec=json.JSONDecoder()
 movies=dec.raw_decode(html.split('const films=',1)[1])[0]
 promo=dec.raw_decode(html.split(',trailer=',1)[1])[0]
 if promo:movies.insert(0,promo)
 for q in movies:
  for opt in q['options']:
   key=opt['key']
   letter,v=SUFFIX[key]
   if q['id']==0:v='30秒总预告'
   prefix=f"{q['id']:02}{letter}"
   final=opt.get('official',q['official'])
   name='-'.join(z for z in [prefix,q['cn'],v,'正式版' if final else '样片'] if z)+'.mp4'
   yield prefix,name,ROOT/opt['file'],final
def refresh():
 FOLDER.mkdir(exist_ok=True)
 assert FOLDER.resolve().parent==ROOT.resolve()
 table=json.loads(MANIFEST.read_bytes()) if MANIFEST.exists() else {}
 ids=set()
 for uid,fn,source,final in listing():
  assert uid not in ids
  ids.add(uid)
  assert source.is_file()
  old=table.get(uid)
  dst=FOLDER/fn
  assert dst.resolve().parent==FOLDER.resolve()
  sigfile=ROOT/'proof'/(source.stem+('-validation.json' if final else '-preview-continuity.json'))
  report=json.loads(sigfile.read_bytes())
  if final:assert report['passed'] and all(report['checks'].values())
  checksum=report['sha256']
  if old and old['sha256']==checksum and old['name']==fn and dst.exists() and dst.stat().st_size==source.stat().st_size and dst.stat().st_mtime_ns==source.stat().st_mtime_ns:continue
  if dst.exists() and sha(dst)!=checksum:
   if not old or old['name']!=fn or sha(dst)!=old['sha256']:
    print('Keep viewer copy unchanged',fn);continue
  assert sha(source)==checksum
  tmp=WORK/'work'/('collect-'+uid+'.mp4')
  shutil.copy2(source,tmp);assert sha(tmp)==checksum
  try:tmp.replace(dst)
  except PermissionError:print('Refresh after player closes',fn);continue
  if old and old['name']!=fn:
   former=FOLDER/old['name']
   if former.exists() and former.resolve().parent==FOLDER.resolve() and sha(former)==old['sha256']:
    archived=WORK/'history'/'retired-cuts'/old['name']
    archived.parent.mkdir(parents=True,exist_ok=True)
    if not archived.exists():
     try:former.rename(archived)
     except PermissionError:print('Refresh after player closes',old['name']);continue
  table[uid]=dict(name=fn,source=source.relative_to(ROOT).as_posix(),bytes=source.stat().st_size,sha256=checksum,release=final)
  b=MANIFEST.with_suffix('.next')
  b.write_text(json.dumps(table,indent=2,ensure_ascii=False),encoding='utf8')
  b.replace(MANIFEST)
 print('All versions',FOLDER.name,len(list(FOLDER.glob('*.mp4'))),'cuts',len(list(FOLDER.glob('*-正式版.mp4'))),'finals')
def verify(done=False):
 target={fn for uid,fn,source,final in listing()}
 assert target==set(p.name for p in FOLDER.glob('*.mp4')),(len(target),len(list(FOLDER.glob('*.mp4'))))
 rows=json.loads(MANIFEST.read_bytes())
 for uid,fn,src,final in listing():
  assert sha(FOLDER/fn)==sha(src)==rows[uid]['sha256'] and rows[uid]['name']==fn
  assert not done or final
 print(len(target),'verified documents',round(sum(p.stat().st_size for p in FOLDER.glob('*.mp4'))/1e6),'MB')
if __name__=='__main__':
 import sys
 refresh();verify('--final' in sys.argv)
