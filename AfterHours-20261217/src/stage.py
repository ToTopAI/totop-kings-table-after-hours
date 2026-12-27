"""Portable playset. Keep tools, temporary files and recorded media out of the distribution."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import json,hashlib,sys
from slate import ROOT
folder=ROOT/'play'
pkg=folder/'export'/'19-The-Last-Turn-Win64.zip'
base='The Last Turn'
def contents():
 p=[folder/n for n in ('Play.cmd','Lite.cmd','Cinema.cmd','README.md','engine/Godot_v4.7.1-stable_win64.exe','engine/._sc_')]
 for name in ['credits','source']:
  for f in (folder/name).rglob('*'):
   if f.is_file() and all(s!='.godot' for s in f.parts) and f.suffix in ('.gd','.txt','.json','.jpg','.png','.wav','.gdshader','.tscn','.ktl','.ktm','.godot'):p.append(f)
 return sorted(p)
def bundle():
 files=contents()
 candidate=pkg.with_suffix('.temp')
 measured=[]
 with ZipFile(candidate,'w',compression=ZIP_DEFLATED,compresslevel=4) as z:
  for m in files:
   short=m.relative_to(folder).as_posix()
   z.write(m,base+'/'+short)
   with m.open('rb') as f:
    sig=hashlib.file_digest(f,'sha256').hexdigest()
   measured.append(dict(file=short,size=m.stat().st_size,sha256=sig))
  z.writestr(base+'/manifest.json',json.dumps(measured,indent=1))
 with ZipFile(candidate) as z:
  assert z.testzip() is None
  assert len(z.namelist())==len(files)+1
 candidate.replace(pkg)
 data=dict(size=pkg.stat().st_size,sha256=hashlib.sha256(pkg.read_bytes()).hexdigest(),content=measured)
 (ROOT/'proof'/'19-Windows.json').write_text(json.dumps(data,indent=2))
 print(len(files),pkg,pkg.stat().st_size,data['sha256'])
def stage():
 with ZipFile(pkg) as z:
  z.extractall(folder/'export'/'test')
 staged=folder/'export'/'test'/base
 for item in json.loads((staged/'manifest.json').read_bytes()):
  with (staged/item['file']).open('rb') as f:
   assert hashlib.file_digest(f,'sha256').hexdigest()==item['sha256']
 print('Match',staged)
if __name__=='__main__':
 if '--no-create' not in sys.argv:bundle()
 if '--test' in sys.argv:stage()
