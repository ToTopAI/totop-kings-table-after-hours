"""Report NVML sample values and the state of this render only, never other jobs or PIDs."""
from pathlib import Path
import time,datetime as dt,csv,json,math,os,collections,statistics as st
from slate import ROOT
from collections import Counter
def clock(t):return time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(t))
def status(e):
 if e=='pause':return '触发暂停'
 if e=='held':return '已暂停'
 if e in ['admit','standby']:return '起算前'
 if e=='resume':return '恢复'
 return '分段运行'
def tic():
 rows=[];missing=0
 with (ROOT/'logs/thermal-live.csv').open(encoding='utf8')as f:
  for entry in csv.DictReader(f):
   try:
    t=float(entry['local']);v=int(entry['celsius']);s=entry['shot'];e=entry['event'];w=float(entry['watts']);u=int(entry['use'])
    if not 1<v<120:missing+=1;continue
   except (TypeError,KeyError,ValueError):missing+=1;continue
   rows.append((t,v,s,e,w,u))
 return rows,missing
def quant(a,p):
 return sorted(a)[max(0,math.ceil(len(a)*p)-1)]
def stats(rr):
 vals=[j[1]for j in rr]
 peak=max(rr,key=lambda r:r[1])
 return dict(start=clock(rr[0][0]),end=clock(rr[-1][0]),count=len(vals),p50=quant(vals,.5),p95=quant(vals,.95),max=peak[1],peakAt=clock(peak[0]),peakDuring=status(peak[3]),peakShot=peak[2],cooldowns=sum(v[3]=='pause'for v in rr))
def main():
 rows,missing=tic()
 scenes=collections.defaultdict(list)
 for v in rows:scenes[v[2]].append(v)
 high=max(rows,key=lambda q:q[1]);index=rows.index(high);i=index
 if high[3]=='held':
  while i>0 and rows[i-1][3]in ('pause','held')and rows[i-1][2]==high[2]and rows[i][0]-rows[i-1][0]<12:i-=1
 data=stats(rows)
 data.update(missing=missing,continuousHoldBeforePeakSec=int(high[0]-rows[i][0]),byShot={s:stats(cam)for s,cam in scenes.items()},byState={c:stats([x for x in rows if status(x[3])==c]) for c in sorted({status(q[3])for q in rows})})
 d=ROOT/'proof';(d/'temperature.json').write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding='utf8')
 note=['# 显卡温度记录','',f"采样时段为本机时间 {data['start']} 至 {data['end']}。有效读数 {len(rows):,} 条，缺失 {missing} 条。","",f"温度中位数为 {data['p50']}°C，95% 的记录不高于 {data['p95']}°C。最高记录为 {data['max']}°C，出现在 {data['peakAt']}，本项目当时的状态为「{data['peakDuring']}」。"]
 if data['continuousHoldBeforePeakSec']>0:note+=['',f"这次最高读数前，本项目渲染进程已连续暂停至少 {data['continuousHoldBeforePeakSec']} 秒。"]
 note+=['','数据来自整张显卡的 NVML 读数。其他应用也会影响温度。暂停阈值用于调节这批视频的 Blender 渲染进程，不能限制整机温度。温度变化和保护触发期间采样较密，统计按记录条数计算。未改动系统功率、风扇或显卡频率设置。','','| 本项目状态 | 记录数 | 中位数 °C | 95 分位 °C | 最高 °C |','|---|---:|---:|---:|---:|']
 for cat,v in data['byState'].items():note.append(f"| {cat} | {v['count']:,} | {v['p50']} | {v['p95']} | {v['max']} |")
 note+=['','## 镜头记录','','| 镜头 | 开始 | 最后采样 | 中位数 °C | 95 分位 °C | 最高 °C | 降温暂停次数 |','|---|---|---|---:|---:|---:|---:|']
 for key,v in data['byShot'].items():note.append(f"| {key} | {v['start'][5:]} | {v['end'][5:]} | {v['p50']} | {v['p95']} | {v['max']} | {v['cooldowns']} |")
 note+=['','[按镜头统计](temperature.json) · [原始记录](../logs/thermal-live.csv)']
 (d/'温度记录.md').write_text('\n'.join(note)+'\n',encoding='utf8')
 print({k:v for k,v in data.items()if k not in ['byShot','byState']})
if __name__=='__main__':main()
