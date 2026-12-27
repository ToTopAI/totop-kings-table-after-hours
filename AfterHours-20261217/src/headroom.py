"""Per-process cooling gate for unattended local animation output. No driver state changes."""
import ctypes as c, csv, time, os, sys, contextlib, subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
class Card:
 def __init__(self):
  self.n=c.WinDLL("nvml.dll")
  self.d=c.c_void_p()
  if self.n.nvmlInit_v2() or self.n.nvmlDeviceGetHandleByIndex_v2(0,c.byref(self.d)):raise RuntimeError('NVML failed')
 def read(self):
  t=c.c_uint();p=c.c_uint();u=(c.c_uint*2)()
  if self.n.nvmlDeviceGetTemperature(self.d,0,c.byref(t)) or not 1<t.value<120:raise RuntimeError('NVML temp')
  self.n.nvmlDeviceGetPowerUsage(self.d,c.byref(p))
  self.n.nvmlDeviceGetUtilizationRates(self.d,c.byref(u))
  return (t.value,round(p.value/1000,1),u[0])
def sensor():
 try:return Card().read
 except Exception:pass
 def fallback():
  query=['nvidia-smi','--query-gpu=temperature.gpu,power.draw,utilization.gpu','--format=csv,noheader,nounits']
  t,p,u=subprocess.check_output(query,creationflags=0x08000000,timeout=4).decode().strip().splitlines()[0].split(',')
  return int(t),float(p),int(u)
 return fallback
def limits():
 cfg=ROOT/'edit'/'headroom.txt'
 try:
  start,cool,clip,extreme=map(int,cfg.read_text(encoding='utf8').strip().split())
  if 54<=cool<=start<=83 and start<clip<=88 and clip<=extreme<=90:return start,cool,clip,extreme
 except Exception:pass
 return 80,78,87,89
def gate(read,first=False,number=0):
 start,cool,_,_=limits()
 waiting=0
 if not first:time.sleep(.18)
 goal=start
 while True:
  try:t,p,u=read()
  except Exception:t,p,u=120,0,0
  if t<=goal and not (ROOT/'edit/hold-gpu.flag').exists():break
  if t>=86:goal=cool
  if waiting%48==0:print('COOL',number,t,p,u,'waiting for',goal,flush=True)
  time.sleep(1.5 if t>=85 else .6)
  waiting+=1
  if waiting%24==0:goal=limits()[0]
 if first or waiting>3 or number%40==1:print('READY',number,t,p,u,waiting,flush=True)
def watch(r,shot):
 import psutil
 read=sensor()
 proc=psutil.Process(r.pid)
 held=False;streak=0;count=0;start,cool,clip,extreme=limits()
 path=ROOT/'logs'/'thermal-live.csv'
 with path.open('a',encoding='utf8',newline='',buffering=1)as out:
  write=csv.writer(out).writerow
  if out.tell()==0:write(['local','shot','pid','celsius','watts','use','event'])
  def note(what):write([round(time.time(),3),shot,r.pid,t,p,u,what])
  try:
   while r.poll()is None:
    if count%20==0:start,cool,clip,extreme=limits()
    try:t,p,u=read()
    except Exception:t,p,u=120,0,0
    streak=streak+1 if t>=clip else 0
    if held:
     if t<=cool and not (ROOT/'edit/hold-gpu.flag').exists():
      proc.resume();held=False;streak=0;note('resume')
     elif count%6==0:note('held')
    elif t>=extreme or streak>=4 or (ROOT/'edit/hold-gpu.flag').exists():
     # Only the Blender process created by this particular call.
     proc.suspend();held=True;note('pause')
    elif count%3==0 or t>=clip:note('render')
    count+=1
    try:r.wait(timeout=.75 if held else .38)
    except subprocess.TimeoutExpired:pass
  except psutil.NoSuchProcess:pass
  finally:
   if held:
    with contextlib.suppress(psutil.NoSuchProcess):proc.resume()
  return r.wait()
def admission(shot):
 read=sensor()
 path=ROOT/'logs'/'thermal-live.csv'
 with path.open('a',encoding='utf8',newline='',buffering=1)as out:
  write=csv.writer(out).writerow
  if out.tell()==0:write(['local','shot','pid','celsius','watts','use','event'])
  count=0
  while True:
   try:t,p,u=read()
   except Exception:t,p,u=120,0,0
   if t<=limits()[0] and not (ROOT/'edit/hold-gpu.flag').exists():
    write([round(time.time(),3),shot,os.getpid(),t,p,u,'admit']);return
   if count%5==0:write([round(time.time(),3),shot,os.getpid(),t,p,u,'standby'])
   time.sleep(1.6);count+=1
