"""Build the portable screening copy exclusively from verified release files."""
from pathlib import Path
import json,hashlib,zipfile,csv,sys,shutil,re
from slate import ROOT,NAMES
from archivecheck import proof,release,read,dump,check,sha
from collection import listing,verify
from flat import DIR,REG
from urllib.parse import unquote
def report():
 index=read(proof/'all-release-checks.json')
 rows={d['id']:d for d in index}
 assert len(index)==29
 menu=json.JSONDecoder().raw_decode((release/'index.html').read_text(encoding='utf8').split('const films=',1)[1])[0]
 assert len(menu)==19 and all(x['official']for x in menu)
 assert sum(len(x['options'])for x in menu)==28
 opts={opt['file']for m in menu for opt in m['options']}|{'extended/00-After-Hours.mp4'}
 assert opts==set(d['file']for d in index)
 entries=read(REG)
 assert len(entries)==len(list(DIR.glob('*.mp4')))==19
 for i,e in entries.items():
  assert sha(DIR/e['name'])==e['sha256']==rows[i]['sha256'] and '-正式版' in e['name']
 for p in sorted(release.rglob('*.md')):
  for ref in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf8')):
   if not ref.startswith(('https://','http://','#')):assert (p.parent/unquote(ref)).exists(),(p,ref)
 for p in sorted((ROOT/'project'/'edits').glob('*.blend')):
  q=read(proof/(p.stem+'-edit-conform.json'))
  assert sha(p)==q['sha256'] and len(q['pictures'])==3 and len(q['mixes'])>=1,p
 assert len(list((ROOT/'project'/'edits').glob('*.blend')))>=21
 plan=read(ROOT/'edit'/'editorial-plan.json')
 for s in plan['selects']+['project/queens_show.blend']:
  assert (ROOT/s).is_file(),s
 for tr in plan['tracks']:assert (ROOT/tr['source']).is_file(),tr
 with (release/'Films.csv').open('w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp)
  w.writerow(['编号','中文片名与版本','影片文件','像素宽度','像素高度','帧率','时长（秒）','帧数','综合响度（LUFS）','真峰值（dBTP）','配音字幕','文件大小（MB）'])
  for q in index:
   title=q['chinese'].removesuffix('-正式版.mp4').split('-',1)[1]
   line=['captions/'+Path(q['file']).stem+'.en.srt' if q.get('spokenLines') else '']
   w.writerow([q['id'],title,q['file'],q['width'],q['height'],q['fps'],q['seconds'],q['frames'],q['lufs'],q['truePeak'],line[0],round(q['bytes']/1e6,2)])
 return rows
def pack():
 check(True);verify(True);rows=report()
 manifest=release/'SHA256SUMS.txt'
 bundle=ROOT/'Kings-Table-After-Hours.zip'
 scratch=ROOT/'edit'/'work'/'Kings-Table-After-Hours.zip'
 included=[]
 selected={x['file'] for x in rows.values()}
 for p in sorted(release.rglob('*')):
  if p.is_dir() or p==manifest or 'Personalized' in p.stem:continue
  assert p.resolve().is_relative_to(release.resolve()) and not p.is_symlink()
  path=p.relative_to(release).as_posix()
  if p.suffix.lower()=='.mp4':assert path in selected
  assert p.suffix.lower() in ['.mp4','.jpg','.csv','.html','.woff2','.srt','.md','.txt','.json'],p
  included.append(p)
 specs={p.relative_to(release).as_posix():sha(p) for p in included}
 manifest.write_text(''.join(key+'  '+filename+'\n'for filename,key in sorted(specs.items())),encoding='utf8')
 included.append(manifest);specs[manifest.name]=sha(manifest)
 with zipfile.ZipFile(scratch,'w',allowZip64=True)as z:
  for p in included:
   how=zipfile.ZIP_STORED if p.suffix in ['.mp4','.jpg','.woff2']else zipfile.ZIP_DEFLATED
   z.write(p,p.relative_to(release).as_posix(),compress_type=how)
 with zipfile.ZipFile(scratch)as z:
  assert set(z.namelist())==set(specs)
  for name,key in specs.items():
   with z.open(name)as f:
    h=hashlib.sha256()
    for chunk in iter(lambda:f.read(2**20),b''):h.update(chunk)
    assert key==h.hexdigest()
  assert 'index.html' in z.namelist()
 if bundle.exists() and not (proof/'portable-review.json').exists():raise FileExistsError(bundle)
 if bundle.exists() and sha(bundle)!=read(proof/'portable-review.json')['sha256']:raise ValueError('Keep modified archive')
 scratch.replace(bundle)
 q=dict(file=bundle.name,entries=len(included),videos=len(selected),verifiedByReadingEveryMember=True,bytes=bundle.stat().st_size,sha256=sha(bundle))
 dump(proof/'portable-review.json',q)
 print(q,flush=True)
if __name__=='__main__':pack()
