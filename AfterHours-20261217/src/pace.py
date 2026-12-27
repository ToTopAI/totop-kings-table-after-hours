"""Pace only the Blender child producing this take, with idle gaps between dispatches.
The optional local pace file can adjust the pulse widths while on location.
"""
import contextlib,csv,os,subprocess,time
from headroom import limits,sensor,ROOT
import psutil
HOLD=ROOT/'edit/hold-gpu.flag'
def rate():
 try:
  unit,idle,warm,active,hot=map(float,(ROOT/'edit/pace.txt').read_text(encoding='utf8').strip().split())
  if .05<=unit<=.55 and 0<hot<=active<=warm<=idle<=1:return unit,idle,warm,active,hot
 except Exception:pass
 return .21,.68,.32,.16,.06
def watch(r,shot):
 read=sensor()
 proc=psutil.Process(r.pid)
 held=False;count=0;start,cool,clip,extreme=limits()
 path=ROOT/'logs'/'thermal-live.csv'
 last=time.monotonic()-3;data=time.monotonic()-3;latest=-1
 waiting=False
 with path.open('a',encoding='utf8',newline='',buffering=1)as out:
  write=csv.writer(out).writerow
  if out.tell()==0:write(['local','shot','pid','celsius','watts','use','event'])
  def note(what):write([round(time.time(),3),shot,r.pid,t,p,u,what])
  def nap(s):
   if s<.001:return
   try:r.wait(timeout=s)
   except subprocess.TimeoutExpired:pass
  def hold():
   nonlocal held
   if not held:
    proc.suspend();held=True
  def unhold():
   nonlocal held
   if held:
    proc.resume();held=False
  try:
   while r.poll()is None:
    now=time.monotonic()
    if now-data>1.6:
     start,cool,clip,extreme=limits();unit,idle,warm,active,hot=rate();data=now
    try:t,p,u=read()
    except Exception:t,p,u=120,0,0
    if t>=clip or HOLD.exists():
     hold()
     if not waiting or now-last>=2 or t>latest:note('pause' if not waiting else 'held');last=now
     latest=t;waiting=True;nap(.38);continue
    if waiting:
     if t>cool:
      if now-last>=2:note('held');last=now
      nap(.42);continue
     note('resume');waiting=False;last=now
    duty=hot if t>=84 else active if t>=81 or p>33 or u>=66 else warm if t>=80 or p>20 or u>=54 else idle
    if now-last>=.87 or (t!=latest and (t>=83 or now-last>.43)):
     note('duty%d'%round(duty*100));last=now
    latest=t
    unhold()
    nap(unit*duty)
    if r.poll()is not None:break
    if duty<.993:
     hold()
     nap(unit*(1-duty))
    count+=1
  except psutil.NoSuchProcess:pass
  except psutil.AccessDenied:
   # Exiting Windows processes can lose their query handle before the exit event is observed.
   if held and r.poll() is None:
    with contextlib.suppress(psutil.NoSuchProcess,psutil.AccessDenied):unhold()
   nap(12.)
   if r.poll() is None:raise
  finally:
   if r.poll() is None:
    with contextlib.suppress(psutil.NoSuchProcess,psutil.AccessDenied):unhold()
  return r.wait()
