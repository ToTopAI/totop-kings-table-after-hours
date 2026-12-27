"""Check the paired OIDN path in 16-bit RGB and report the display-space error."""
import cv2 as cv,numpy as np, json
from pathlib import Path
from slate import ROOT
cv.setNumThreads(2)
items=[]
for n in range(48,51):
 name=Path('queens_show')/('f%04d.png'%n)
 a,b=[cv.imread(str(ROOT/x/name),cv.IMREAD_UNCHANGED)for x in ['renders','tests/heat']]
 assert a.shape==b.shape==(2560,1440,3)and a.dtype==b.dtype==np.uint16
 err=cv.absdiff(a,b).astype('float32')/257.
 rec=dict(frame=n,MAE=float(err.mean()),RMSE=float((err**2).mean()**.5),p99=float(np.percentile(err,99)),max=float(err.max()),over4=float(np.mean(err>4)))
 print('Frame',n,*(k+'='+str(round(v,5)) for k,v in rec.items()if k!='frame'))
 items.append(rec)
data=dict(source='Cycles OptiX 24, OIDN with RGB/Albedo/Normal guides',scale='absolute error on 0 to 255',items=items)
(ROOT/'proof/oidn-crosscheck.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
