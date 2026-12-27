"""Lossless, standalone 16-bit RGB JPEG XL camera originals and exact PNG rebuild recipes.
Used only for completed camera takes with approved masters. No editing of release video.
"""
import os,re,sys,base64,struct,zlib,json,time,hashlib,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
FRAMES=ROOT/'renders'
def ha(b):return hashlib.sha256(b).hexdigest()
def target(original):
 return original.with_suffix('.jxl')
def archived(original):
 q=target(original)
 return q.is_file() and manifest(q).is_file()
def manifest(jxl):return jxl.with_suffix('.pngmap')
def setup():
 global ic,np,cv
 import numpy as np,cv2 as cv
 folder=str(ROOT/'tools/imageio')
 if folder not in sys.path:sys.path.insert(0,folder)
 import imagecodecs as ic
def open_jxl(path):
 setup()
 info=json.loads(manifest(path).read_bytes())
 b=path.read_bytes()
 assert ha(b)==info['file_sha256']
 rgb=ic.jpegxl_decode(b,numthreads=1)
 assert rgb.dtype==np.uint16 and rgb.shape==(2560,1440,3)
 assert ha(memoryview(rgb))==info['rgb48_sha256']
 return rgb,info
def camera_read(path):
 import cv2 as cv
 if path.exists():return cv.imread(str(path),cv.IMREAD_UNCHANGED)
 rgb,_=open_jxl(target(path))
 return cv.cvtColor(rgb,cv.COLOR_RGB2BGR)
def enc(b):return base64.b64encode(b).decode('ascii')
def dec(t):return base64.b64decode(t)
def recipe(blob):
 assert blob[:8]==bytes.fromhex('89504e470d0a1a0a') and blob[24:29]==bytes([16,2,0,0,0])
 i=8;seq=[];beg=0;end=0
 while i<len(blob):
  n=int.from_bytes(blob[i:i+4],'big')
  key=blob[i+4:i+8]
  if key==b'IDAT':
   if not beg:beg=i
   elif i!=end:raise ValueError('non-contiguous IDAT')
   end=i+n+12;seq.append(blob[i+8:end-4])
  i+=n+12
 assert i==len(blob) and len(seq)>0 and all(len(x)==len(seq[0])for x in seq[:-1]) and len(seq[-1])<=len(seq[0])
 data=b''.join(seq)
 rows=zlib.decompress(data)
 assert len(rows)==2560*8641
 level={b'\x78\x01':1,b'\x78\x5e':4}.get(data[:2])
 assert level is not None
 return dict(header=enc(blob[:beg]),tail=enc(blob[end:]),filters=enc(zlib.compress(rows[::8641])),step=len(seq[0]),level=level,deflate=zlib.ZLIB_RUNTIME_VERSION,encoder='zlib, window 15, memlevel 8, default strategy, RGB16')
def filter_rows(rgb,filters):
 raw=rgb.astype('>u2').view('uint8').reshape((2560,8640))
 out=np.empty((2560,8641),np.uint8)
 out[:,0]=np.frombuffer(filters,np.uint8)
 assert max(filters)<=4
 for i in range(0,2560,32):
  kind=np.frombuffer(filters[i:i+32],np.uint8)
  here=raw[i:i+32]
  prev=raw[i-1:i+31] if i else np.concatenate((np.zeros((1,8640),np.uint8),raw[:31]))
  work=out[i:i+32,1:]
  for k in set(kind.tolist()):
   select=kind==k
   cur=here[select]
   if k==0:res=cur
   elif k==2:res=cur-prev[select]
   else:
    a=np.empty_like(cur);a[:,:6]=0;a[:,6:]=cur[:,:-6]
    if k==1:res=cur-a
    elif k==3:res=cur-((a.astype(np.uint16)+prev[select])>>1).astype(np.uint8)
    else:
     b=prev[select];c=np.empty_like(b);c[:,:6]=0;c[:,6:]=b[:,:-6]
     mid=c.astype('int16');pa=b-mid;pb=a-mid;pc=np.abs(pa+pb);pa=np.abs(pa);pb=np.abs(pb)
     prediction=np.where((pa<=pb)&(pa<=pc),a,np.where(pb<=pc,b,c))
     res=cur-prediction
   work[select]=res
 return out
def original_bytes(path):
 rgb,info=open_jxl(path)
 rows=filter_rows(rgb,zlib.decompress(dec(info['filters'])))
 data=zlib.compress(memoryview(rows),info['level'])
 parts=[dec(info['header'])]
 for i in range(0,len(data),info['step']):
  chunk=b'IDAT'+data[i:i+info['step']]
  parts.extend([struct.pack('>I',len(chunk)-4),chunk,struct.pack('>I',zlib.crc32(chunk))])
 parts.append(dec(info['tail']))
 blob=b''.join(parts)
 assert len(blob)==info['bytes'] and ha(blob)==info['png_sha256'],path
 return blob,info
def guard(path):
 assert __debug__ and ROOT.drive.upper()=='E:' and path.resolve()==path
 assert path.parent.parent==FRAMES and re.fullmatch(r'[a-z]+_[a-z0-9]+',path.parent.name)
 assert re.fullmatch(r'f[0-9]{4}\.png',path.name)
def writefile(p,b):
 with p.open('xb')as f:
  f.write(b);f.flush();os.fsync(f.fileno())
def preserve(p,commit=False,trial=None):
 guard(p)
 j=target(p) if trial is None else trial/(p.parent.name+'-'+p.stem+'.jxl')
 assert not (commit and trial is not None)
 if j.exists() and manifest(j).exists():
  rebuilt,info=original_bytes(j)
  if p.exists():assert p.read_bytes()==rebuilt
 else:
  original=p.read_bytes()
  stamp=p.stat()
  info=recipe(original)
  raw=cv.imdecode(np.frombuffer(original,np.uint8),cv.IMREAD_UNCHANGED)
  assert raw.dtype==np.uint16 and raw.shape==(2560,1440,3)
  rgb=cv.cvtColor(raw,cv.COLOR_BGR2RGB)
  data=ic.jpegxl_encode(rgb,lossless=True,effort=2,numthreads=1)
  info.update(source=p.relative_to(ROOT).as_posix(),bytes=len(original),mtime=stamp.st_mtime_ns,png_sha256=ha(original),rgb48_sha256=ha(memoryview(rgb)),file_sha256=ha(data),codec='JPEG XL lossless 16-bit sRGB')
  assert not j.exists() and not manifest(j).exists()
  writefile(j,data)
  writefile(manifest(j),json.dumps(info,ensure_ascii=True,separators=(',',':')).encode())
  rebuilt,check=original_bytes(j)
  assert rebuilt==original and info==check
  assert np.array_equal(cv.cvtColor(open_jxl(j)[0],cv.COLOR_RGB2BGR),raw)
 if commit and p.exists():
  assert p.stat().st_mtime_ns==info['mtime'] and p.read_bytes()==rebuilt
  assert info['source']==p.relative_to(ROOT).as_posix()
  assert j.stat().st_size+manifest(j).stat().st_size<info['bytes'] and not p.is_symlink()
  # Only the duplicate, fully recoverable temporary Blender output can be released.
  p.unlink()
 return info['bytes'],j.stat().st_size+manifest(j).stat().st_size,info['png_sha256']
def restore(p):
 guard(p)
 blob,inf=original_bytes(target(p))
 if p.exists():
  assert p.read_bytes()==blob
  return
 if shutil.disk_usage(ROOT).free<16*2**30:raise RuntimeError('Keep 16 GiB free on E:')
 writefile(p,blob);os.utime(p,ns=(time.time_ns(),inf['mtime']))
 assert ha(p.read_bytes())==inf['png_sha256']
def run(take,mode):
 from slate import NAMES
 from finish import shots
 tag=take.split('_')[0]
 if take=='queens_show':n=150;name='12-The-Fifth-King-Rematch'
 elif take=='ice_resolve':n=12;name=NAMES['ice']
 else:n=dict(shots(tag))[take];name=NAMES[tag]
 if mode!='restore':
  for stem in (name,name+'-Clean'):
   report=json.loads((ROOT/'proof'/(stem+'-archive.json')).read_bytes())
   assert report['full_decode'] and (ROOT/report['file']).stat().st_size==report['bytes']
  assert json.loads((ROOT/'proof'/(name+'-validation.json')).read_bytes())['passed']
 folder=FRAMES/take
 log=ROOT/'proof'/(take+'-negative16.json')
 if log.exists()and mode=='compact':
  if all(archived(folder/('f%04d.png'%i))for i in range(1,n+1)):return
 saved=[];t=time.monotonic()
 for i in range(1,n+1):
  p=folder/('f%04d.png'%i)
  if mode=='restore':
   if archived(p):restore(p)
  else:
   if (ROOT/'edit/hold-archive.flag').is_file():raise SystemExit('Archive paused')
   if not p.exists()and not archived(p):raise FileNotFoundError(p)
   a,b,h=preserve(p,mode=='compact')
   saved.append(dict(index=i,original=a,stored=b,sha256=h))
   if i%20==0:print(take,i,n,round(time.monotonic()-t,1),flush=True)
 if mode!='restore':
  final=dict(shot=take,frames=n,originalPNGFilesRecreatedAndSHA256Verified=True,files=saved)
  draft=log.with_suffix('.building')
  draft.write_text(json.dumps(final,indent=2),encoding='utf8');draft.replace(log)
  print('Saved',take,n,round(sum(r['original']-r['stored']for r in saved)/2**20,1),'MiB',flush=True)
if __name__=='__main__':
 import ctypes
 ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
 setup();cv.setNumThreads(1)
 mode=sys.argv[1];assert mode in ('test','restore','compact','verify')
 if mode=='test':
  trial=ROOT/'tests/lossless';trial.mkdir(parents=True,exist_ok=True)
  for take in sys.argv[2:]:
   p=FRAMES/take/'f0003.png';t=time.monotonic()
   a,b,h=preserve(p,False,trial);print(take,round(b/a,3),'exact',h[:10],round(time.monotonic()-t,2),flush=True)
 else:
  from finish import shots
  for key in sys.argv[2:]:
   group=[key]if '_'in key else [s for s,z in shots(key)]
   for take in group:run(take,mode)
