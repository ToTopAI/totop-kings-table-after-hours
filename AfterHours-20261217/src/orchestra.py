"""Concertmaster. Short original cues built from individual, retuned VSCO 2 CE notes."""
from pathlib import Path
from functools import lru_cache
from fractions import Fraction
import numpy as np, soundfile as sf
from scipy import signal
BASE=Path(__file__).resolve().parent.parent/'assets/orchestra'
RATE=48000
def ss(x):
 x=np.clip(x,0,1)
 return x*x*(3.-2.*x)
panpos={'vn':-.39,'va':.04,'vc':.378,'cb':.251,'hn':-.191,'cl':.107,'fl':-.085,'vnT':-.373,'vcP':.161,'vnP':-.327,'vcSp':.304,'hp':.171,'gl':-.29,'roll':.316,'bd':-.051,'tym':.269,'cym':-.242,'ride':.269,'troll':.27,'bow':-.281}
@lru_cache(maxsize=68)
def source(path):
 x,rate=sf.read(str(path),always_2d=True)
 # Keep section pre-attacks intact and remove varying amounts of recording silence.
 d=np.max(abs(x),axis=1);q=np.argmax(d>.077*np.max(d))
 if '-' in path.stem:q=max(0,q-round(.014*rate))
 else:q=0
 return x[q:].astype('float32'),rate
@lru_cache(maxsize=32)
def bank(inst):
 base=12.08 if inst=='hp' else 0.
 return [(int(p.stem.split('-')[-1])-base,p) for p in BASE.glob(inst+'-*.wav')]
def entry(ins,m):
 if not m:return 0.,BASE/(ins+'.wav')
 return min(bank(ins),key=lambda p:abs(p[0]-m))
class Seat:
 def __init__(self,d,seed=362):
  self.d=d;self.rng=np.random.default_rng(seed)
 def __call__(self,i,t,m=0,dur=1.5,level=-20,pan=None,rv=.38,atk=None,rel=None,offset=0.,rate=1.,shape=None,track='score',rev=False,width=.69):
  d=self.d
  if t>d.d:return
  sustain=i in ('vn','vc','va','cb','hn','fl','cl','vnT')
  if atk is None:atk=min(dur*.23,.055) if sustain else .001
  if rel is None:rel=min(dur*.357,.29 if sustain else .218)
  p,path=entry(i,m)
  if m and abs(m-p)>6:print('Note outside range',i,m,p)
  r,sr=source(path)
  f=rate*2**((m-p)/12)
  if pan is None:pan=panpos[i]
  if rev:r=r[::-1]
  a=round(offset*sr);r=r[a:a+round(dur*sr*f)+8]
  factor=Fraction(RATE/(sr*f)).limit_denominator(380)
  v=signal.resample_poly(r,factor.numerator,factor.denominator,axis=0)[:round(dur*RATE)]
  if not len(v):raise ValueError((i,m,dur,offset))
  c=signal.butter(2,30 if i in ['bd','cb'] else 43,'highpass',fs=RATE,output='sos')
  v=signal.sosfilt(c,v,axis=0)
  mid=v.mean(axis=1)[:,None]
  v=mid+(v-mid)*width
  if shape:
   time=np.arange(len(v))/RATE
   v*=np.interp(time/len(v)*RATE,[s[0] for s in shape],[s[1] for s in shape])[:,None]
  d.put(track,i+' '+str(m),t,v,level,pan,rv,atk,rel,meta=dict(note=m,sample=path.name,rate=f,offset=offset))
 def pad(self,t,length,ch,pk=-21.,shape=None,horn=False):
  for j,(i,m,volume) in enumerate(zip(['cb','vc','va','vn','vn'],ch,[.0,-.81,-2.15,-2.748,-3.641])):
   if m==0:continue
   self(i,t+self.rng.uniform(.004,.032)-.023,m,length,pk+volume,pan=panpos.get(i,0)+(j==4)*.397,rv=.783,shape=shape,rel=min(length*.31,.382),atk=min(length*.22,.183))
  if horn:self('hn',t+.071,ch[2],length*.924,pk-2.11,-.219,.812,shape=shape,atk=.133)
 def arp(self,t,step,ns,pk=-22.,dur=1.33,i='hp',dynamic=.22,pan=.19):
  for j,m in enumerate(ns):
   if not m:continue
   self(i,t+step*j+self.rng.uniform(.0,.009),m,dur,pk+dynamic*j+self.rng.uniform(-.625,.391),pan=pan*2*(j/max(1,len(ns)-1)-.5),rv=.524)
 def cinema(self):
  # Wider, longer late reflections on the orchestra than on the props.
  if 'score' not in self.d.layers:return
  x=self.d.layers['score']
  n=len(x)
  t=np.arange(round(3.61*RATE))/RATE
  late=np.zeros((n,2))
  for ch in range(2):
   h=self.rng.standard_normal(len(t))*np.exp(-t*2.148)*ss((t-.049)/.063)
   sos=signal.butter(1,[191,4513],btype='bandpass',fs=RATE,output='sos')
   h=signal.sosfilt(sos,h);h*=.591/np.sqrt((h*h).sum())
   for delay,v in [(0.026,.23),(.054,.13),(.086,.155),(.129,.147)]:
    h[round(RATE*(delay+.011*ch))]+=v
   late[:,ch]=signal.oaconvolve(.7*x[:,ch]+.3*x[:,1-ch],h)[:n]
  self.d.layers['hall']=late
def palace_music(d):
 s=Seat(d)
 rise=[(.0,.25),(.281,.479),(.91,1.),(1.,.83)]
 s.pad(-.241,2.082,[38,45,53,64,69],-20.6,rise,True)
 s.pad(1.421,1.964,[34,41,53,62,69],-20.69,rise,True)
 s('bd',.041,0,1.413,-15.615)
 s('roll',-.468,0,2.427,-25.443,rate=.924,atk=.681,rel=.612)
 s('gl',.054,81,2.386,-16.61,-.106,.86)
 s.arp(.01,.198,[50,57,62,65,69,77,76,69,70,65,62,69,77,81,89,88],-22.453,.974,dynamic=-.073)
 for t,m in ((.156,69),(.791,65),(1.164,64),(1.558,62)):
  s('fl',t-.071,m,.835 if t<1.1 else 1.257,-21.13,rv=.869,rel=.31)
 for i in range(8):
  at=.002+.397*i
  s('vcSp',at,[38,50,45,50,34,41,46,50][i],.486,-19.463+(1-i%2)*2.249,rv=.486)
  if i in (0,4,6):s('tym',at,0,1.009,-20.349,.13,.632,rate=[.82,1.,1.,1.,.679,1.,.823,1.][i])
 s('cym',3.102,0,1.943,-22.184,rv=.883)
 s('bd',3.119,0,1.127,-15.716,rate=.85)
 s.pad(3.063,1.493,[31,43,50,58,69],-20.193,rise,True)
 s.pad(4.222,1.717,[33,45,52,61,67],-19.431,rise,True)
 for j in range(12):
  z=3.143+.2016*j
  s('vcSp',z,[43,50,55,43,50,58,45,52,61,52,57,61][j],.39,-18.981-(j%3)*1.241,rv=.71)
  s('vn',z-.024,[58,62,65,67,69,70,73,76,79,81,85,88][j],.468,-22.473-(j%3)*.824,rv=.834,rel=.206,atk=.056)
 s.arp(3.178,.1011,[43,50,55,58,62,67,69,70,74,77,81,82,57,61,64,67,69,73,76,79,81,85,88,91],-22.188,.994,dynamic=-.097)
 s('troll',3.252,0,2.628,-19.471,rv=.59,atk=1.561,rel=.29,rate=.862,offset=.272)
 # The building curls like paper. The lower strings are the low wind.
 s('gl',5.597,88,2.76,-23.155,.168,.916)
 s('vnT',5.387,76,2.726,-29.327,rv=.422,atk=.866)
 s('vnT',5.931,77,2.265,-29.713,.351,.535,atk=.841)
 s('cb',5.483,38,4.029,-22.976,rv=.703,atk=.91)
 s('vc',6.524,50,2.864,-25.492,rv=.72,atk=.936)
 s('bow',6.683,0,2.815,-27.22,.098,.761,atk=1.715,rel=.442)
 s('hn',7.632,46,1.919,-19.363,.056,.671,atk=.683,rel=.573,shape=rise)
 s('hn',7.894,53,1.589,-21.553,.125,.756,atk=.53,rel=.213,shape=rise)
 s('vnT',7.872,64,1.664,-21.891,-.65,.822,atk=.36,shape=rise)
 s('vnT',8.156,70,1.343,-22.794,.295,.924,atk=.36,shape=rise)
 s('roll',8.097,0,1.431,-27.264,rv=.249,rate=1.04,atk=.57,rel=.087)
 s('gl',9.718,93,2.124,-20.031,.171,.843)
 # Back of the card. The full street returns in D minor.
 s('bd',10.292,0,2.385,-14.272,rv=.727,rate=.673)
 s.pad(10.268,2.019,[33,40,55,61,76],-20.63,rise,True)
 s.arp(10.318,.103,[88,82,81,79,76,73,70,69,67,64,61,58,57,55,52,49,46,45],-23.36,1.062,dynamic=.161)
 s('troll',10.647,0,1.664,-17.763,rv=.639,atk=1.127,offset=1.313)
 s('bd',12.205,0,1.661,-12.121,rv=.644,rate=.801)
 s('cym',12.171,0,2.97,-24.453,rv=.794)
 s('tym',12.213,0,1.891,-15.248,rv=.67,rate=.826)
 s.pad(12.153,1.965,[38,45,53,62,69],-19.138,horn=True)
 s.pad(13.878,1.175,[31,43,53,58,69],-22.619,horn=False)
 s.pad(14.841,2.126,[38,45,54,64,69],-21.676,[(0,1.),(.361,.91),(1.,.13)])
 s.arp(12.34,.142,[50,57,62,65,69,74,77,81,86],-22.523,1.763,dynamic=-.159)
 s.arp(13.93,.137,[55,58,62,65,69,74,77,0,54,57,62,64,69,74,78,81],-22.191,1.539,dynamic=-.167)
 # The inn has its own small clarinet at the end of the big orchestral lift.
 for t,m,l in [(13.07,69,.936),(13.862,65,.689),(14.381,64,.517),(14.82,62,1.51)]:
  s('cl',t,m,l,-17.79,-.139,.752,rel=min(.317,l*.41))
 s('gl',15.026,86,1.912,-20.448,.09,.84)
 s.cinema()

def city_music(d):
 from score import thud,snare,cym,click
 s=Seat(d,3627)
 # The street is a percussion section. Each course of windows has its own point in the figure.
 s('cb',-.16,31,2.84,-16.07,.03,.494,atk=.212,rel=.556)
 s('bow',-.29,0,2.846,-24.917,.09,.633,rate=1.236,rel=.757)
 s('gl',.057,91,1.323,-21.617,rv=.715)
 s('bd',.013,0,1.623,-11.911,rv=.583,rate=.814)
 for i in range(7):
  t=.129+.137*i
  s('vcP',t,[43,50,53,55,58,60,62][i],.478,-20.688+.387*i,pan=(-1)**i*.41,rv=.447)
 s('vnT',.252,67,2.023,-25.824,rv=.631,atk=1.139)
 s('vnT',.36,77,1.93,-24.221,.374,.614,atk=1.174)
 s('hn',1.081,43,1.171,-19.319,rv=.423,atk=.441)
 s('roll',.823,0,1.953,-22.212,rv=.531,rate=1.148)
 t0=2.205
 for m in range(5):
  t=t0+.589*m
  bass=[31,34,36,38,31][m]
  s('bd',t,0,.771,-15.742,rv=.176,rate=.78+.047*(m%2),rel=.309)
  d.note(t+.011,bass,.834,-14.897,-.091,'bass',.121)
  if m==4:break
  s('vcSp',t+.012,bass+12,.524,-15.434,.263,.479)
  s('vcSp',t+.391,bass+19,.357,-20.233,.059,.478)
  s('hn',t-.016,bass+12,.621,-17.23,.036,.639,atk=.037)
  s('vnT',t,[62,65,67,69][m],.664,-24.938,rv=.783,atk=.187)
  d.put('kit','ticking',t+.278,click(1084),-24.72,pan=(-1)**m*.313,rv=.63)
  if m%2==1:
   d.put('kit','skin',t+.004,snare(.261),-20.187,rv=.451)
   s('ride',t+.018,0,.757,-24.1,.29,.39,rate=1.134)
 s.arp(2.29,.146,[62,67,72,74,65,70,74,77,67,72,77,79,69,74,78,81],-22.338,.72,dynamic=-.081)
 s('cym',4.59,0,2.268,-23.82,-.14,.472,rel=.489)
 s('cb',4.616,31,2.946,-18.713,.09,.424,atk=.231)
 s('hn',4.52,58,1.233,-19.463,-.037,.551,atk=.156)
 s('hn',4.587,50,1.088,-21.022,.123,.461,atk=.129)
 s('gl',4.892,86,1.24,-21.,.017,.461)
 s('vnT',5.263,77,2.137,-23.954,rv=.512,atk=.871)
 for i in range(14):
  z=5.344+.147*i+.266
  b=[43,46,50,53,55,58,60,62,65,67,70,72,74,77][i]
  s('vcSp' if i<8 else 'vnP',z,b,.387,-15.723 if i%4==0 else -18.712,(-1)**(i+1)*.28,.299,rel=.156)
  if i%2==0:d.note(z,[31,34,38,41,43,38,31][i//2],.49,-15.277,.03,'bass',.061)
  if i%4==0:d.put('kit','kick',z,thud(.352,52,146),-15.422,rv=.184)
  if i%4==2:d.put('kit','snap',z,snare(.22),-21.413,rv=.241)
 s('roll',6.242,0,2.32,-23.11,.319,.538,rate=1.081)
 s('bd',7.685,0,2.119,-12.983,.071,.623,rate=.698)
 s.pad(7.634,2.338,[36,43,51,62,72],-21.184,[(0.,.81),(.471,1.),(.63,.47),(1.,.216)],True)
 s('fl',7.832,79,1.834,-22.317,-.03,.732,atk=.237)
 s('tym',8.763,0,1.16,-20.822,.036,.337,rate=.775)
 s('troll',8.308,0,1.429,-18.194,rv=.416,atk=.832,rel=.174,rate=1.163,offset=1.413)
 # The change to triplet feel under the house numbers is carried by the alternating falling blocks.
 for i in range(14):
  z=9.777+.16*i
  n=[62,60,58,55,53,50,48,46,45,43,42,41,38,43][i]
  s('vcSp',z-.007,n,.387,-18.688+(i%4==0)*1.633,.225*(-1)**i,.349,rel=.146)
  if i%3==0:d.note(z,n-12 if n>45 else n,.528,-16.398,.09,'bass',.122)
  if i%4==1:d.put('kit','hit',z+.014,snare(.168),-22.053,rv=.298)
  if i%4==3:s('ride',z+.003,0,.462,-26.739,.329,.319,rate=1.341)
 s('bd',11.834,0,1.327,-15.679,rv=.556,rate=.763)
 s('cym',11.847,0,1.494,-25.616,.21,.523,rate=1.351)
 for i,n in enumerate([43,53,58,62,65,69]):
  s('vcP' if i<3 else 'vnP',11.84+i*.025,n,1.059,-19.879-i*.649,rv=.391)
 for j,n in enumerate([70,69,67,62]):
  s('cl',12.507+j*.162,n,.221 if j<3 else .72,-18.927-j*.314,.04,.373,atk=.021,rel=.05 if j<3 else .271)
 s('vcP',13.377,43,1.152,-15.441,.173,.463)
 s.arp(13.531,.118,[55,58,62,65,69,74,79],-21.517,1.071,dynamic=-.679)
 s.cinema()
