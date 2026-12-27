"""Lossless RGB camera sources. The exposed 4K photographs can be conformed from Godot's RGB spool or from a verified FFV1 stream."""
from pathlib import Path
import cv2 as cv,os,sys,subprocess as sp,numpy as np,hashlib,time,json,contextlib
from slate import ROOT
CAP=ROOT/'play/capture'
FF=['ffmpeg','-hide_banner','-nostdin','-loglevel','error','-y','-filter_threads','2']
SIZE=2160*3840*3
def digest(p):
 with p.open('rb')as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def exists(p,n):
 if p.exists():return p.stat().st_size==n*SIZE
 x=p.with_suffix('.mkv')
 return x.is_file() and (p.parent/'lossless.json').is_file() and json.loads((p.parent/'lossless.json').read_bytes())['frames']==n
def spooled(p):
 m=p.with_suffix('.mkv')
 return m if m.exists() and (p.parent/'lossless.json').is_file() else p
class Stream:
 def __init__(self,p):
  self.cap=cv.VideoCapture(str(p),cv.CAP_FFMPEG,[cv.CAP_PROP_N_THREADS,3])
  self.pos=0
  assert self.cap.isOpened() and self.cap.get(cv.CAP_PROP_FPS)==30
 def seek(self,offset):
  assert offset%SIZE==0
  frame=offset//SIZE
  if frame!=self.pos:
   assert self.cap.set(cv.CAP_PROP_POS_FRAMES,float(frame))
   self.pos=frame
 def read(self,length):
  assert length==SIZE
  ok,r=self.cap.read()
  if not ok:return b''
  self.pos+=1
  return memoryview(cv.cvtColor(r,cv.COLOR_BGR2RGB)).cast('B')
 def close(self):
  if getattr(self,'cap',None) is not None:self.cap.release()
 def __enter__(self):return self
 def __exit__(self,*args):self.close()
 def __del__(self):self.close()
def source(p):
 x=spooled(p)
 return Stream(x) if x.suffix=='.mkv' else x.open('rb')
def compact(take,section,commit=False):
 assert take in ('ivory','carmine')and section in ('edit','radio')
 folder=CAP/(take+'-'+section)
 count=510 if section=='edit' else 210
 raw=folder/'f.rgb';out=raw.with_suffix('.mkv');mark=folder/'lossless.json'
 assert folder.resolve()==folder and ROOT.drive=='E:'
 if not raw.is_file():
  assert exists(raw,count)
  print('Already packed',folder.name,flush=True);return
 assert raw.stat().st_nlink==1 and raw.stat().st_size==count*SIZE and not raw.is_symlink()
 w,h=(2160,3840)if take=='ivory'else(3840,2160)
 if not mark.exists():
  then=time.time()
  work=folder/'f-writing.mkv'
  if not out.exists():
   cmd=FF+['-progress',ROOT/'logs'/('pack-'+folder.name+'.txt'),'-readrate','.152','-f','rawvideo','-pix_fmt','rgb24','-s:v',f'{w}x{h}','-framerate','30','-i',raw,'-map','0:v:0','-c:v','ffv1','-level','3','-g','1','-slicecrc','1','-slices','16','-coder','1','-context','1','-pix_fmt','bgr0','-threads','4','-colorspace','rgb','-color_trc','iec61966-2-1','-color_primaries','bt709','-color_range','pc','-metadata','title=King’s Table | The Last Turn | Native 4K RGB | '+folder.name,work]
   sp.run(cmd,check=True)
   work.replace(out)
  print('Encoded',folder.name,'MiB',round(out.stat().st_size/2**20),'elapsed',int(time.time()-then),flush=True)
  ff=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',out]))['streams'][0]
  assert ff['codec_name']=='ffv1' and ff['width']==w and ff['height']==h and ff['avg_frame_rate']=='30/1'
  if 'pix_fmt' in ff:assert ff['pix_fmt']=='bgr0'
  else:
   # The small standalone probe lacks an FFV1 decoder. Test the actual decoded stream instead.
   decoder=sp.run(['ffmpeg','-hide_banner','-nostdin','-threads','3','-i',out,'-frames:v','1','-f','null','-'],capture_output=True,check=True)
   assert b'Video: ffv1' in decoder.stderr and b'bgr0' in decoder.stderr
  encoded=hashlib.sha256();original=hashlib.sha256();frame_tests=[0,30,count//2,count-3,count-1]
  per_frame={}
  with raw.open('rb') as expected,Stream(out)as frames:
   for i in range(count):
    x=expected.read(SIZE)
    y=frames.read(SIZE)
    if len(y)!=SIZE or hashlib.md5(x).digest()!=hashlib.md5(y).digest():raise ValueError(('RGB mismatch',i))
    original.update(x);encoded.update(y)
    if i in frame_tests:per_frame[i]=hashlib.sha256(x).hexdigest()
    if i%60==0:print('Verified frame',i,folder.name,flush=True)
    time.sleep(.021)
   assert original.digest()==encoded.digest() and not frames.read(SIZE)
  with Stream(out)as frames:
   for i in reversed(frame_tests):
    frames.seek(i*SIZE)
    assert hashlib.sha256(frames.read(SIZE)).hexdigest()==per_frame[i],('Seek',i)
  record=dict(shot=folder.name,source=str(raw.relative_to(ROOT).as_posix()),archive=out.relative_to(ROOT).as_posix(),frames=count,width=w,height=h,rate=30,codec='FFV1 intra',rgb24_sha256=original.hexdigest(),decoded_rgb24_sha256=encoded.hexdigest(),ffv1_sha256=digest(out),raw_bytes=raw.stat().st_size,source_mtime=raw.stat().st_mtime_ns,new_bytes=out.stat().st_size,seek_frames=frame_tests)
  mark.write_text(json.dumps(record,indent=2))
 if commit:
  rec=json.loads(mark.read_bytes())
  assert rec['source_mtime']==raw.stat().st_mtime_ns and rec['frames']==count and rec['raw_bytes']==raw.stat().st_size
  assert rec['new_bytes']==out.stat().st_size and rec['ffv1_sha256']==digest(out)
  assert rec['decoded_rgb24_sha256']==rec['rgb24_sha256'] and rec['decoded_rgb24_sha256']
  assert raw.resolve()==raw and raw.parent==CAP/(take+'-'+section) and raw.name=='f.rgb'
  raw.unlink()
  print('Released verified RGB temporary',folder.name,flush=True)
if __name__=='__main__':
 if os.name=='nt':
  import ctypes
  ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
 cv.setNumThreads(2)
 for it in sys.argv[1:]:
  if '-' in it and not it.startswith('-'):
   compact(*it.split('-'),commit='--release'in sys.argv)
