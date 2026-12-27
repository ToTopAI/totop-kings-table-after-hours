"""Local read-only progress, time, and thermal review for the night shift."""
from pathlib import Path
from collections import Counter,deque
import math,time,json,statistics,os,sys,datetime,csv,shutil,ast
from headroom import ROOT,sensor
os.chdir(ROOT)
def plan():
 d=next(ast.literal_eval(node.value)for node in ast.parse(Path('src/finish.py').read_bytes()).body if isinstance(node,ast.Assign)and node.targets[0].id=='DURATIONS')
 out={'queens_show':150}
 for t in 'theft nope ice crystal witness escape quick invite idle demand encore'.split():
  for s,n in d[t]:
   out[t+'_'+s]=n
   if t+'_'+s=='ice_hall':out['ice_resolve']=12
 return out
def review(horizon=600,verbose=False):
 entries=plan()
 files=[];left=0;next_shot='fin';t0=time.time()
 for s,n in entries.items():
  folder=Path('renders')/s
  if folder.exists():
   ff=[f.stat()for f in folder.glob('f*.png') if int(f.stem[1:])<=n]
  else:ff=[]
  if len(ff)<n and next_shot=='fin':next_shot=s+' '+str(len(ff))+'/'+str(n)
  left+=n-len(ff)
  files.extend((f.st_mtime,f.st_size)for f in ff)
  if verbose and ff:print(s,len(ff),n)
 files.sort(reverse=True)
 curr=[f for f in files if f[0]>1797508900]
 print(time.strftime('%T'),'new',4297-left,'remain',left,'next',next_shot,'E',round(shutil.disk_usage('.').free/2**30,1),'GiB')
 if len(curr)>=3:
  marks=[min(sz,len(curr)) for sz in [12,80,300,len(curr)]]
  print('avg sec/frame',[(n,round((curr[0][0]-curr[n-1][0])/(n-1),2))for n in sorted(set(marks))],'age',int(t0-curr[0][0]),'s','avg MB',round(statistics.mean(z[1]for z in curr)/2**20,2))
 try:print('now',sensor()())
 except Exception:pass
 rows=[]
 with open('logs/thermal-live.csv','r',encoding='utf-8')as f:
  for r in csv.reader(f):
   if r and r[0]!='local' and len(r)==7 and t0-float(r[0])<=horizon and int(r[3])<120:rows.append(r)
 if rows:
  vs=sorted(int(r[3])for r in rows)
  print('last',horizon,'s','min med p95 max',vs[0],int(statistics.median(vs)),vs[int(len(vs)*.95)],vs[-1],dict(Counter(r[6]for r in rows)),'last',rows[-1][1],rows[-1][6])
 for log in sorted(Path('logs').glob('paired-*.log'),key=lambda m:-m.stat().st_mtime)[:2]:
  data=log.read_bytes();txt=data.decode('utf-16'if data[:2]==b'\xff\xfe' else'utf8','replace').splitlines()
  if txt:print(log.stem,'+',int(t0-log.stat().st_mtime),'s',txt[-1][:113])
if __name__=='__main__':review(int(sys.argv[1])if len(sys.argv)>1 else 600,'-v'in sys.argv)
