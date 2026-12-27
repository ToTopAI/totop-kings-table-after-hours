"""Compact only the pre-extension working backups. A recipe plus the verified
current master reconstructs the old .mov byte for byte, including PCM and moov.
Keep the production masters, gallery, preview and publication MP4s intact.
"""
from pathlib import Path
from slate import ROOT
import sys,os,json,zipfile,hashlib,struct,contextlib,time
from tailbin import NAMES,fileSet
OLD=ROOT/'edit/history/walk-original'
def get(name):
 body,_,_=fileSet(name)
 old=OLD/body.relative_to(ROOT)
 assert name in NAMES and old.parent.is_relative_to(OLD/'masters') and old.resolve()==old
 assert ROOT.drive=='E:' and body.resolve()==body
 info=json.loads((ROOT/'proof'/(name+'-archive.json')).read_bytes())
 assert info['full_decode']and body.stat().st_size==info['bytes']
 if body.stat().st_mtime_ns!=info['mtime']:
  with body.open('rb')as f:assert hashlib.file_digest(f,'sha256').hexdigest()==info['sha256']
 return body,old,old.with_suffix('.mov.history.zip'),info
def u(buf,n):return struct.unpack_from('>I',buf,n)[0]
def atoms(d):
 i=0
 while i<len(d):
  n,key=struct.unpack_from('>I4s',d,i)
  assert n>=8 and i+n<=len(d)
  yield key,d[i+8:i+n]
  i+=n
def boxes(d):return dict(atoms(d))
def positions(path):
 with path.open('rb')as stream:
  while data:=stream.read(8):
   n,key=struct.unpack('>I4s',data)
   start=8
   if n==1:
    n=int.from_bytes(stream.read(8),'big');start=16
   assert n>=start
   if key==b'moov':
    assert n<2**24
    moov=stream.read(n-start)
    break
   stream.seek(n-start,1)
  else:raise ValueError('moov box missing')
 for k,atom in atoms(moov):
  if k!=b'trak':continue
  mdia=boxes(boxes(atom)[b'mdia'])
  if mdia[b'hdlr'][8:12]!=b'vide':continue
  tables=boxes(boxes(mdia[b'minf'])[b'stbl'])
  sz=tables[b'stsz']
  assert u(sz,4)==0
  sizes=struct.unpack_from('>%dI'%u(sz,8),sz,12)
  if b'stco'in tables:kind,co='I',tables[b'stco']
  else:kind,co='Q',tables[b'co64']
  offsets=struct.unpack_from('>%d%s'%(u(co,4),kind),co,8)
  st=tables[b'stsc']
  ranges=[struct.unpack_from('>III',st,8+12*j)for j in range(u(st,4))]
  pos=[];s=0
  for chunk,start in enumerate(offsets,1):
   while s+1<len(ranges)and chunk>=ranges[s+1][0]:s+=1
   for j in range(ranges[s][1]):
    n=sizes[len(pos)];pos.append((start,n));start+=n
  assert len(pos)==len(sizes) and pos==sorted(pos)
  return pos
 raise ValueError('Could not find video packets')
def read(fp,n):
 data=fp.read(n)
 assert len(data)==n
 return data
def pack(name,commit=False):
 body,old,bundle,info=get(name)
 if not old.is_file():
  assert bundle.is_file()
  print('In archive',name,flush=True)
  return
 stat=old.stat()
 assert stat.st_nlink==1 and old.is_file() and not old.is_symlink() and stat.st_size<body.stat().st_size
 a,b=positions(old),positions(body)
 count=1728 if name.endswith('-60p')else 480
 assert len(a)==(1728 if count==1728 else 510) and len(b)==(2940 if count==1728 else 720)
 assert all(x[1]==y[1] for x,y in zip(a[:count],b[:count]))
 # Save original gaps separately. Only the coincident frame payloads use references.
 temp=bundle.with_suffix('.building')
 sig=hashlib.sha256();edits=[]
 with zipfile.ZipFile(temp,'w',compression=zipfile.ZIP_STORED)as z:
  with old.open('rb')as source,z.open('exclusive.bin','w')as unique:
   for i,((off,n),(pos,k))in enumerate(zip(a[:count],b[:count])):
    v=read(source,off-source.tell());unique.write(v);sig.update(v)
    common=read(source,n);sig.update(common)
    edits.append([len(v),pos,k])
    if i%12==0:time.sleep(.418)
   while data:=source.read(2**20):sig.update(data);unique.write(data)
  manifest=dict(original=old.relative_to(ROOT).as_posix(),size=stat.st_size,mtime=stat.st_mtime_ns,reference=body.relative_to(ROOT).as_posix(),reference_sha256=info['sha256'],sha256=sig.hexdigest(),frames=count,edits=edits)
  z.writestr('restore.json',json.dumps(manifest,indent=1))
 assert temp.stat().st_size<stat.st_size*.28
 if bundle.is_file():
  with zipfile.ZipFile(bundle)as existing:assert json.loads(existing.read('restore.json'))['sha256']==sig.hexdigest()
 temp.replace(bundle)
 assert expand(name,False)==sig.hexdigest()
 print('Reconstruction verified',name,round((stat.st_size-bundle.stat().st_size)/2**30,3),'GiB',sig.hexdigest()[:15],flush=True)
 if commit:
  assert old.stat().st_size==stat.st_size and old.stat().st_mtime_ns==stat.st_mtime_ns and old.stat().st_ino==stat.st_ino
  assert old.resolve()==old and old.is_relative_to(OLD/'masters') and old.stat().st_nlink==1
  assert bundle.is_file() and body.is_file() and body.stat().st_mtime_ns==info['mtime']
  old.unlink()
def expand(name,write=True):
 body,old,bundle,info=get(name)
 temp=old.with_suffix('.working')
 if write and old.exists():raise FileExistsError(old)
 sig=hashlib.sha256()
 with zipfile.ZipFile(bundle,'r')as z,body.open('rb')as current,z.open('exclusive.bin')as residual,(temp.open('wb') if write else contextlib.nullcontext())as out:
  desc=json.loads(z.read('restore.json'))
  assert desc['reference_sha256']==info['sha256']and desc['reference']==body.relative_to(ROOT).as_posix()
  total=0
  def process(data):
   nonlocal total
   sig.update(data);total+=len(data)
   if write:out.write(data)
  for i,(unique,off,n)in enumerate(desc['edits']):
   process(read(residual,unique))
   current.seek(off)
   process(read(current,n))
   if i%12==0:time.sleep(.418)
  while gap:=residual.read(2**20):process(gap)
  assert total==desc['size'] and sig.hexdigest()==desc['sha256']
 if write:
  assert not old.exists()
  temp.rename(old)
 return sig.hexdigest()
if __name__=='__main__':
 if os.name=='nt':
  import ctypes
  ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
 for key in [v for v in sys.argv[1:]if v in NAMES] or NAMES:
  if '--restore' in sys.argv:
   if not get(key)[1].is_file():expand(key,True)
  elif '--test' in sys.argv:print(key,expand(key,False),flush=True)
  elif '--dry' in sys.argv:
   body,old,_,info=get(key)
   a=positions(old);b=positions(body)
   print(key,len(a),len(b),sum(q[1]==w[1]for q,w in zip(a,b)),flush=True)
  else:pack(key,'--release'in sys.argv)
