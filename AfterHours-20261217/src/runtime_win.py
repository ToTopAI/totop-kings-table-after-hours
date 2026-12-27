"""Official Godot release template. Verify the complete archive against the official v4.7.1 digest before extracting the Windows copy."""
import time,zipfile,hashlib,urllib.request as req
from pathlib import Path
base=Path('tools/player')
base.mkdir(exist_ok=True)
name='Godot_v4.7.1-stable_export_templates.tpz'
gith='https://github.com/godotengine/godot-builds/releases/download/4.7.1-stable/'+name
alt='https://downloads.godotengine.org/?version=4.7.1&flavor=stable&slug=export_templates.tpz&platform=templates'
verified='86409db6200b6f8fd3230989c2d2002851f3dd18acf11d7bdbafddf5a0dd0f72'
out=base/name
total=1280486955
for i in range(6):
 url=[gith,alt,gith.replace('godot-builds','godot')][i%3]
 have=out.stat().st_size if out.exists() else 0
 if have==total:break
 try:
  with req.urlopen(req.Request(url,headers={'Range':f'bytes={have}-'}if have else {}),timeout=46) as r:
   if have and r.status!=206:continue
   print('Start from',have,r.status,flush=True)
   with out.open('ab') as f:
    while s:=r.read(1024*1024):
     f.write(s)
     if f.tell()//(96*1024**2)!=(f.tell()-len(s))//(96*1024**2):print(f.tell(),flush=True)
 except Exception as e:print(type(e).__name__,str(e)[:51],flush=True)
with out.open('rb')as f:assert hashlib.file_digest(f,'sha256').hexdigest()==verified,'incomplete template file'
with zipfile.ZipFile(out)as z:
 print('Verified',[(q.filename,q.file_size) for q in z.infolist() if 'windows' in q.filename and 'x86_64' in q.filename])
 for ent in ('windows_release_x86_64.exe','windows_release_x86_64_console.exe','version.txt'):
  if 'templates/'+ent in z.namelist():
   (base/ent).write_bytes(z.read('templates/'+ent))
