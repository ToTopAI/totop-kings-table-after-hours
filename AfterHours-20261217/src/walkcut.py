"""Narrative edition of The Last Turn. Every frame is from the immersive game take.
The selected camera samples are at 60 Hz. The social edit is performed on a 30 Hz timeline.
"""
from theatre import *
from score import Desk,read,band,db,pitch,noise,thud,sweep,chime,click,norm,sec,TAU,smooth,SR
from orchestra import Seat
from scipy.interpolate import PchipInterpolator
from scipy import signal
from functools import lru_cache
from PIL import Image
import soundfile as sf
from finish import clamp,ease,fade,dec
# Time domains are native game seconds and output frames, exclusive range at the cut.
WARP=[
 [(0,.017),(21,.82),(42,1.467),(54,2.259)],
 [(54,3.351),(75,4.801),(113,6.367),(135,7.337),(165,8.684),(191,10.031),(216,11.967),(239,13.038),(261,13.874),(280,14.674),(292,15.517)],
 [(292,16.133),(316,17.858),(345,19.767),(365,20.864),(382,21.508),(408,22.521),(430,23.841)],
 [(430,24.997),(452,26.567),(469,27.671),(489,28.367),(510,28.8)]]
def times():
 z=np.empty(510)
 for keys in WARP:
  a,b=np.array(keys).T
  z[int(a[0]):int(a[-1])]=PchipInterpolator(a,b)(np.arange(int(a[0]),int(a[-1])))
 return np.clip(z,0.,1727/60.)
def at(t):
 # Bridge precisely timed game sounds across the three picture edits.
 keys=np.vstack(WARP)
 return float(np.interp(t,keys[:,1],keys[:,0])/30.)
def score(take='ivory',coda=None):
 d=Desk('walk-radio' if coda else 'walk',17.)
 s=Seat(d,553)
 rng=np.random.default_rng(3741)
 def crop(name,t0,t1):return read(name)[round(SR*t0):round(SR*t1)]
 def stem(title):
  p=ROOT/'edit'/'audio'/('walk-'+take+'-'+title+'.wav')
  return sf.read(p if p.exists() else ROOT/'edit'/'audio'/('stroll-'+title+'.wav'))[0]
 def match(title,vol):
  x=stem(title)
  for y,z,t,end,gan in [(0.,2.647,.0,1.83,.0),(3.793,5.951,1.803,3.84,-3.),(7.531,10.39,3.737,6.48,-1.55),(10.722,14.181,6.261,9.561,-1.14),(15.971,18.824,9.453,12.12,-1.),(20.112,22.612,11.771,13.142,-.96)]:
   q=x[round(y*SR):round((y+end-t)*SR)]
   d.put('city',title,t,q,vol+gan,rv=.038,attack=.021 if t==0 else .122,release=.173,bypass=True)
 match('avenue',.06)
 match('atmos',-.773)
 for i,t in enumerate([.235,.68,1.13,1.57,1.947,2.41,2.841,3.236,3.641,4.091,4.523,5.021,5.426,5.849,6.259,6.741,7.164,7.601,8.081,8.56,9.018,9.476,9.841,10.242,10.721,11.117,11.54,11.967,12.431,13.124,13.681,14.192,14.612,15.093,15.535,16.146]):
  side=.129*(-1 if i%2 else 1)
  material=0 if t<10.19 else 1 if t<13.441 else 2
  pk=-22.371 if t<1.84 else -26.713 if t<9.41 else -20.733 if t<11.84 else -24.33
  d.put('steps',['Curb','Stone','Walnut'][material],t,stroll.heel(material,i%6),pk+rng.uniform(-1.,1.),side,.137 if not material else .243)
 # Revised performance of the motif for the quicker reveal. No rate shifting the original song.
 rise=[(.0,.244),(.21,.373),(.716,.874),(.87,1.),(1.,.693)]
 sway=[(.0,.659),(.223,1.),(.6,.836),(1.,.371)]
 fall=[(.0,1.),(.41,.991),(.63,.674),(1.,.234)]
 s('hp',.018,48,1.83,-17.63,.094,.683)
 s('gl',.129,79,1.84,-25.48,-.34,.717)
 s('cb',.147,36,1.987,-22.391,-.199,.43,shape=rise)
 s('vc',.306,43,1.73,-24.194,.321,.41,shape=rise)
 s('vnT',1.027,67,1.134,-24.718,-.266,.69,shape=rise)
 s('bd',1.779,0,1.314,-20.7,-.066,.46)
 s('troll',2.163,0,2.13,-18.971,.172,.53,shape=rise)
 for t,n,ch,pk,b,h in [
  (1.674,1.163,[36,43,51,63,67],-21.33,rise,False),
  (2.538,1.073,[32,44,55,63,70],-20.67,sway,False),
  (3.409,1.171,[34,46,53,62,69],-18.92,rise,True),
  (4.273,2.14,[39,46,58,67,74],-17.59,sway,True),
  (6.197,1.396,[34,41,53,62,72],-20.33,sway,False),
  (7.337,1.248,[32,44,55,63,70],-21.41,sway,False),
  (8.462,1.036,[29,41,51,60,67],-21.46,sway,False),
  (9.412,1.562,[31,43,53,62,68],-20.88,fall,True)]:
  s.pad(t,n,ch,pk,b,h)
 for i,(t,n,m) in enumerate([(2.741,.661,63),(3.321,.477,62),(3.728,.733,65),(4.257,1.11,70),(5.143,.712,67),(5.799,.818,74),(6.49,1.046,72),(7.381,.948,70),(8.311,.857,67),(9.03,.914,62),(9.789,.863,60)]):
  s('vn',t,m,n,-17.992 if i in [3,5] else -21.046,-.307,.764,atk=.093)
  s('cl',t+.014,m-12,n*.947,-21.773,.193,.611,atk=.078)
 s.arp(1.835,.161,[48,55,63,62,67,70,72,74,75,79,82,84,86,89],-21.791,1.136,'hp',.147,.416)
 s.arp(4.312,.171,[51,55,62,67,70,72,74,0,77,74,70,67],-23.697,1.431,'hp',.151,.467)
 for k,ch in enumerate([[84,79,75,72,67],[82,77,74,70,65],[80,75,72,68,63],[79,74,70,67,62]]):
  s.arp(6.29+.772*k,.139,ch,-22.372,1.086,'hp',-.283,.441)
 s('cym',4.317,0,2.414,-21.69,.392,.632)
 s('bd',4.282,0,2.311,-13.92,-.072,.441,rate=.928)
 s('hn',4.277,51,1.973,-18.483,-.364,.61,atk=.241)
 s('gl',6.21,86,2.184,-27.624,.37,.763)
 s('gl',9.251,84,2.727,-26.157,-.24,.63)
 s('hp',10.094,55,2.11,-20.371,.247,.783)
 s('hp',10.247,63,1.916,-21.318,-.266,.683)
 s('hp',10.513,67,1.869,-22.613,.151,.592)
 s('cb',10.161,31,2.284,-24.761,.063,.514,shape=fall)
 s('vnT',10.749,62,2.089,-27.375,-.261,.693,shape=rise)
 s.cinema()
 for j in range(14):
  sign=2*(j%2)-1
  d.clip('card-play',1.727+j*.09,-27.81+j*.254,.49*sign,1.171+.031*j,.381,.079,.311,track='cards')
  d.clip('card-play',9.134+j*.076,-26.917+ .092*j,.287*sign,1.169,.391,.031,.284,track='cards')
  if j%2==0:d.clip('chain-clink-b',2.718+j*.109,-30.373+.218*j,.603*math.sin(.9*j),.886+.031*j,.34,.127,.454,track='cards')
 for t,span,pk,pan in [(1.814,.732,-21.131,-.369),(3.172,.583,-18.971,-.392),(4.298,1.186,-16.713,.156),(6.688,1.094,-17.407,.123),(7.283,.751,-20.841,-.174),(8.567,.517,-14.171,.232),(9.431,.429,-19.163,.22)]:
  d.whoosh(t,span,pk,pan=pan,lo=121,hi=6271 if span<1. else 2011,peak=.686,c=227,tonal=.066)
 d.hit(4.293,-16.227,48,.739)
 d.clip('card-shuffle',6.854,-20.616,-.128,.937,.336,.0,1.478,track='cards')
 d.clip('card-flip',8.273,-15.14,.313,1.097,.339,.021,.553,track='cards')
 d.clip('chain-clink-b',9.878,-19.785,.251,.87,.317,.071,.574,track='latch')
 d.bell(10.091,72,-23.71,.21,2.41)
 door=at(21.487)
 print('Door at',door)
 d.clip('metal-on-wood-a',door-.277,-22.663,-.091,1.,.174,.0,.317,track='latch')
 d.clip('door-wood-open',door-.094,-13.447,-.072,.924,.23,.011,.638,track='latch')
 d.hit(door+.213,-17.375,63,.427)
 d.clip('cafe-door-enter',door+.273,-18.539,.171,.931,.229,.156,.657,track='latch')
 d.clip('cafe-door-enter',door+.332,-20.166,-.263,1.174,.417,.657,1.797,track='latch')
 if not coda:d.clip('title-bgm',door+.38,-10.373,.013,1.,.127,.001,4.416,attack=.163,release=.247,track='saloon')
 d.put('saloon','Behind wood',10.697,band(crop('title-bgm',11.125,13.567),143,577),-31.261,.214,.212,attack=1.263,release=.31)
 d.clip('glass-set-down',13.863,-23.546,.441,.846,.477,.039,.561,track='saloon')
 d.clip('cloth-rub',14.252,-30.74,-.38,.881,.284,.026,.31,lo=113,hi=4398,track='saloon')
 d.clip('glass-set-down',14.978,-20.391,.311,1.077,.323,.0,.654,track='saloon')
 d.clip('card-deal',14.866,-21.882,-.354,1.079,.379,.025,.787,track='cards')
 d.bell(15.708,79,-22.639,.067,1.416)
 d.clip('card-play',15.645,-20.063,.137,.993,.284,.03,.377,track='cards')
 if coda:coda(d,door+.38,False)
 else:d.finish(.273)
 F.master_audio(d.name)

def filmstill(im,ed,f,portrait):
 ed.f=f;ed.t=f/30.
 v=im.astype('float32')*(1./255.)
 w,h=ed.w,ed.h
 v=cv.transform(v,np.array([[1.017,-.002,.0,.003],[.001,1.023,-.006,-.001],[.002,-.003,1.016,.0]],np.float32))
 bright=cv.resize(v,(w//4,h//4),interpolation=cv.INTER_AREA)
 halo=np.maximum(bright-.694,.0)
 glow=cv.GaussianBlur(halo,(0,0),min(w,h)*.00571)*.27+cv.GaussianBlur(halo,(0,0),min(w,h)*.0191)*.148
 glare=np.maximum(bright.mean(2)-.833,.0)
 streak=cv.GaussianBlur(glare,(0,0),w*.017,sigmaY=.397)
 glow+=streak[:,:,None]*np.array([.373,.244,.176],np.float32)
 v+=cv.resize(glow,(w,h),interpolation=cv.INTER_LINEAR)
 v=cv.addWeighted(v,1.046,cv.GaussianBlur(v,(3,3),1.),-.046,.0)
 v*=.32+.68*ed.vig[:,:,None]
 ed.v=v
 if portrait:ed.walk()
 else:
  a=fade(ed.t,15.397,17.74 if getattr(ed,'coda',False) else 17.137,.31,.354 if getattr(ed,'coda',False) else .28)
  if a>.0:
   ed.grad(.263,False,.511*a,at=.096)
   ed.line('We saved you a seat.',.113+(1.-a)*.012,38,'italic',F.BONE,alpha=a,maxw=642,stroke=.185)
 if getattr(ed,'coda',False) and f>=690:
  v*=1.-.129*dec(ed.t,23.284,23.996)
 v+=ed.rng.standard_normal((h,w),dtype='float32')[:,:,None]*(.0019 if min(w,h)<850 else .002717)
 return (np.clip(v,0,1)*65535+.5).astype(np.uint16)
def draw(take,preview=False,still=None):
 W,H,uncut,path,raw=files(take)
 portrait=H>W
 ww=512 if preview or still else 1440
 wh=round(ww*16/9)
 w,h=(ww,wh)if portrait else(wh,ww)
 tag='walk'
 editor=F.Edit(w,h,tag)
 editor.coda=F.frames(tag)==720
 name=F.slug(tag)+('' if portrait else '-Wide')
 dst=ROOT/('previews'if preview else'masters')/(name+('-Social.mp4'if preview else'.mov'))
 out=ROOT/'edit'/dst.name
 audio=ROOT/'edit/audio/walk-master.wav'
 # Editorial source selection. A separate, physically sampled take uses the exact
 # shutter times and the same eye path; the 60 Hz recordings remain independent.
 locked=ROOT/'play'/'capture'/(take+'-edit')
 exposed=locked/'f.rgb'
 import negatives as neg
 is_exposed=neg.exists(exposed,510)
 if is_exposed:
  raw=exposed
  data=json.loads((ROOT/'edit'/'19-shutter.json').read_bytes())['exposures']
  poses=json.loads((locked/'fmotion.json').read_bytes())
  if editor.coda:
   more=ROOT/'play'/'capture'/(take+'-radio')
   poses+=json.loads((more/'fmotion.json').read_bytes())
   assert neg.exists(more/'f.rgb',210)
  assert len(poses)==F.frames(tag) and len(data)==F.frames(tag) and max(abs(x[0]-y[-1][0]) for x,y in zip(poses,data))<.00001
  assert all(abs(sum(k[1] for k in y)-1.)<1.e-5 for y in data)
  print('Camera negative',take,len(poses),'frames',sum(map(len,data)),'scene evaluations',flush=True)
 use_small=not is_exposed and not raw.exists() and not portrait
 if use_small:
  if not preview:raise ValueError('No high-resolution source')
  buffer=None
 else:
  buffer=neg.source(raw)
  if editor.coda:tailbuffer=neg.source(more/'f.rgb')
  length=W*H*3
 @lru_cache(maxsize=6)
 def frame(i):
  if use_small:return cv.resize(cv.imread(str(ROOT/'play/capture/stroll'/('f%05d.png'%max(0,min(863,int(round(i/2))))))),(w,h),interpolation=cv.INTER_LANCZOS4)
  src=tailbuffer if editor.coda and i>=510 else buffer
  src.seek((i-510 if editor.coda and i>=510 else max(0,min(i,1727)))*length)
  chunk=src.read(length)
  if len(chunk)!=length:raise ValueError(('Incomplete frame',i))
  pic=np.frombuffer(chunk,dtype='uint8').reshape((H,W,3))
  return cv.cvtColor(cv.resize(pic,(w,h),interpolation=cv.INTER_AREA),cv.COLOR_RGB2BGR)
 codes=times()
 if editor.coda:codes=np.append(codes,28.8+np.arange(210)/30.)
 def render(k):
  if is_exposed:return filmstill(frame(k),editor,k,portrait)
  pos=codes[k]*60
  i=int(pos)
  fac=pos-i
  a=frame(i)
  pic=cv.addWeighted(a,1.-fac,frame(i+1),fac,.0)if fac>.02 else a
  return filmstill(pic,editor,k,portrait)
 if still:
  for i in still:
   cv.imwrite(str(ROOT/'proof'/('walk-'+take+'-'+str(i)+'.jpg')),(render(i)/257.).astype('uint8'),[cv.IMWRITE_JPEG_QUALITY,97])
  return
 if not editor.coda:(ROOT/'edit/19-timing.json').write_text(json.dumps({'rate':30,'sourceRate':60,'changes':WARP,'output':codes.tolist()},indent=2))
 cmd=FF+['-f','rawvideo','-s',f'{w}x{h}','-pix_fmt','bgr48le','-framerate','30','-i','-','-i',audio,'-map','0:v:0','-map','1:a:0','-vf','scale=out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,setsar=1,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709']+COLOR+(h264(False) if preview else MASTER)+[out]
 (ROOT/'logs'/('walkcut-'+take+'.json')).write_text(json.dumps([str(q)for q in cmd],indent=2))
 begin=time.time()
 with sp.Popen(cmd,stdin=sp.PIPE) as proc:
  for i in range(len(codes)):
   pic=render(i)
   proc.stdin.write(memoryview(np.ascontiguousarray(pic)))
   if i%30==0:print('Cut',take,i,round(time.time()-begin,2),flush=True)
  proc.stdin.close()
  if proc.wait():raise RuntimeError('Master render failed')
 out.replace(dst)
 print('Delivered',dst,flush=True)
 if preview:return
 if portrait:
  F.publish('walk')
  inspect('walk')
 else:
  target=ROOT/'release'/'extended'/(name+'.mp4')
  draft=ROOT/'edit'/(name+'-candidate.mp4')
  dcc(FF+['-threads','6','-i',dst,'-map','0:v:0','-map','0:a:0','-vf','scale=1920:1080:out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,setsar=1,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709']+COLOR+h264(False)+[draft],'walk-landscape')
  F.verify_release('walk',draft,target,1920,1080,len(codes)/30.,30)
  inspect('walk',False,target,F.shots('walk'))
if __name__=='__main__':
 t=sys.argv[1]
 if '--music' in sys.argv:
  if F.frames('walk')==720:
   import coda,salute
   coda.mix('radio')
   salute.audio()
  else:score(t)
 if '--audioonly' not in sys.argv:
  draw(t,'--preview'in sys.argv,still=[int(q)for q in sys.argv[2:]if q.isdigit()])
