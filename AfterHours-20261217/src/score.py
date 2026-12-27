"""Original short-form cue sheets, sound design, and stereo mix at 48 kHz."""
import numpy as np, soundfile as sf, os, subprocess, math, json, sys
from pathlib import Path
from scipy import signal
from functools import lru_cache
ROOT=Path(__file__).resolve().parent.parent
SR=48000
AUDIO=ROOT/'edit'/'audio'
AUDIO.mkdir(exist_ok=True)
TAU=2*np.pi
rng=np.random.default_rng(2305)
def sec(n):return np.arange(max(1,round(n*SR)))/SR
def noise(t):return rng.standard_normal(t.size)
def db(d):return 10**(d/20)
def band(a,lo=30,hi=18700,order=2):
 sos=signal.butter(order,[lo,hi],fs=SR,btype='bandpass',output='sos')
 return signal.sosfilt(sos,a,axis=0)
def smooth(t,a,b):
 q=np.clip((t-a)/(b-a),0,1)
 return q*q*(3-2*q)
def norm(x):
 return x/(np.max(np.abs(x))+.000001)
def pitch(m):return 440*2**((m-69)/12)
@lru_cache(maxsize=100)
def read(s):
 x,r=sf.read(ROOT/('assets/music' if 'bgm' in s else 'assets/sfx')/(s+'.mp3'),always_2d=True)
 if r!=SR:x=signal.resample_poly(x,SR,r,axis=0)
 return x
def sweep(d,lo=170,hi=8200,peak=.75,c=560,tonal=.12):
 t=sec(d);u=t/d
 a=band(noise(t),lo,hi)
 b=band(noise(t),lo,lo+(hi-lo)*.39)
 env=smooth(u,0,peak)**1.35*(1-smooth(u,peak,1))
 x=(.44*a+b*.64)*env
 x+=tonal*np.sin(TAU*(t*c*.32+t*t/d*c*.32))*env
 return x
def thud(d=.48,low=46,high=158):
 t=sec(d);sig=np.exp(-t*5/d)
 return np.sin(TAU*(low*t+(high-low)*(1-np.exp(-29*t))/29))*sig+band(noise(t),120,1500)*.39*np.exp(-67*t)
def click(tone=1400):
 t=sec(.094)
 return (.86*band(noise(t),1650,9600,2)+.55*np.sin(TAU*t*tone))*np.exp(-t*164)
def cym(d=.3,open=1):
 t=sec(d);x=band(noise(t),6300,16000,4);x+=.25*band(noise(t),3400,9300)
 return x*(np.exp(-t*(4/d))+open*.22*np.exp(-t*(2/d)))
def snare(d=.24):
 t=sec(d);x=band(noise(t),1510,9900)
 q=np.sin(TAU*t*187)*np.exp(-t*32)+.75*band(noise(t),420,3010)*np.exp(-t*52)
 return .61*q+.7*x*np.exp(-t*5/d)
def chime(m,d=1.15):
 t=sec(d);f=pitch(m)
 x=sum(w*np.sin(TAU*t*(f*r+df))*np.exp(-t*(2.76+r*.4)/d) for r,w,df in [(1,1,0),(1,.4,2.9),(2.013,.23,0),(2.71,.27,0),(4.025,.18,0),(5.58,.08,0)])
 return x*smooth(t,0,.004)
@lru_cache(maxsize=100)
def piano(m,d=.96,kind='felt'):
 t=sec(d);f=pitch(m);p=t*TAU*f
 if kind=='bass':
  a=np.exp(-3.95*t/d);x=sum((np.sin(h*p*(1+.00012*h*h)+.4*h)*w)*np.exp(-1.94*t*(h-1)) for h,w in [(1,.97),(2,.64),(3,.43),(4,.14),(5,.09),(7,.075),(8,.06),(9,.04)])
  x+=.32*band(noise(t),95,1070)*np.exp(-t*52)
  y=np.tanh(x*1.1)*a*(1-np.exp(-320*t))
 elif kind=='pluck':
  a=np.exp(-t*(5/d));x=0
  for h,amp in enumerate([1,.55,.26,.29,.2,.12,.04],1):
   x+=amp*np.sin(h*p*(1+.000075*h*h)) * np.exp(-t*h*2.5)
  y=np.tanh(x)*a*(1-np.exp(-t*970))
 elif kind=='key':
  y=np.sin(p+(.45+1.15*np.exp(-6*t))*np.sin(2*p+.052*np.sin(t*TAU*4)))*np.exp(-3.55*t/d)*smooth(t,0,.005)
 else:
  x=sum(w*(np.sin(p*r)+.46*np.sin(p*r*1.002)) * np.exp(-t*(2.77+.77*r)/d) for w,r in [(1.,1),(.39,2.001),(.19,3.005),(.12,4.012),(.05,5.04),(.025,6.011)])
  y=(x+.1*band(noise(t),115,2440)*np.exp(-48*t))*smooth(t,0,.003)
 return y
class Desk:
 def __init__(self,name,duration):
  self.name=name;self.d=duration;self.n=int(round(duration*SR));self.layers={};self.cues=[]
  self.send=np.zeros((self.n,2))
 def put(self,track,name,at,x,peak=-15,pan=0,rv=.1,attack=.002,release=.02,bypass=False,meta=None):
  if x.ndim==1:x=x[:,None]
  u=np.arange(len(x))/SR
  if not bypass:x=norm(x)
  x=x*db(peak)*(smooth(u,0,attack)*(1-smooth(u,u[-1]-release,u[-1])))[:,None]
  x=x*np.array([[np.sqrt(1-pan),np.sqrt(1+pan)]])
  i=round(at*SR)
  if i<0:x=x[-i:];i=0
  if i>=self.n or not len(x):return
  x=x[:self.n-i]
  if track not in self.layers:self.layers[track]=np.zeros_like(self.send)
  self.layers[track][i:i+len(x)]+=x;self.send[i:i+len(x)]+=x*rv
  self.cues.append(dict(track=track,name=name,start=round(at,5),duration=round(len(x)/SR,5),gain=round(peak,2),pan=round(pan,3),send=rv,source=meta))
 def clip(self,s,at,peak=-12,pan=0,speed=1,rv=.2,start=0,end=None,attack=.001,release=.016,lo=37,hi=17500,rev=False,track='foley'):
  data=read(s);end=end if end else len(data)/SR
  x=data[round(start*SR):round(end*SR)]
  if rev:x=x[::-1]
  if speed!=1:x=signal.resample_poly(x,1000,round(1000*speed),axis=0)
  x=band(x,lo,hi)
  self.put(track,s,at,x,peak,pan,rv,attack,release,meta={'in':start,'out':end,'rate':speed,'reverse':rev})
 def whoosh(self,t,d,pk,**kw):
  pan=kw.pop('pan',0);frac=kw.get('peak',.75)
  x=sweep(d,**kw)
  x=np.column_stack([x,np.roll(x,7)])
  self.put('design','air',t-frac*d,x,pk,pan,.23)
 def hit(self,t,pk=-9,low=54,d=.51):
  self.put('design','impact',t,thud(d,low),pk,rv=.12)
 def bell(self,t,m,pk,pan=0,d=1.25):
  self.put('design','crystal %s'%m,t,chime(m,d),pk,pan,.48)
 def note(self,t,m,d,pk,pan=0,kind='felt',rv=.14):
  self.put('score',kind+' '+str(m),t,piano(m,d,kind),pk,pan,rv)
 def chord(self,t,notes,d,pk,st=.008,pan=.17,kind='felt',rv=.21):
  for j,n in enumerate(notes):
   self.note(t+st*j,n,d,pk-j*.74,pan*((j%2)*2-1),kind,rv)
 def duck(self,track,at,end,gain,fade=.08):
  if track not in self.layers:return
  t=sec(self.d);e=smooth(t,at-fade,at)*(1-smooth(t,end,end+fade))
  self.layers[track]*=(1+(db(gain)-1)*e[:,None])
 def finish(self,tail=.25,loop=0.):
  tm=sec(1.48);ir=[]
  for ch in (0,1):
   h=band(noise(tm),175,7600,1)*np.exp(-5.9*tm)*smooth(tm,.021,.06);h*=.54/np.sqrt(np.sum(h*h))
   for d,v in [(0.025,.27),(.041,.17),(.066,.14),(.098,.14),(.15,.062),(.25,.06)]:
    h[round((d+.008*ch)*SR)]+=v
   ir.append(signal.oaconvolve(self.send[:,ch],h)[:self.n])
  self.layers['room']=np.array(ir).T
  t=sec(self.d);trim=(smooth(t,0,.005)*(1-smooth(t,self.d-tail,self.d)))[:,None]
  if loop>0:
   N=round(loop*SR)
   for key,x in self.layers.items():
    y=(x*trim)[:N].copy()
    y[:len(x)-N]+=(x*trim)[N:]
    self.layers[key]=y
   self.d=loop;self.n=N;trim=1.
  for name,x in self.layers.items():
   sf.write(AUDIO/(self.name+'-'+name+'.wav'),x*trim,SR,subtype='FLOAT')
  y=sum(list(self.layers.values()))*trim
  y=band(np.vstack((y[-SR:],y)),27,19750)[SR:] if loop else band(y,27,19750)
  y=np.tanh(y*1.28)*.82
  sf.write(AUDIO/(self.name+'-mix.wav'),y,SR,subtype='PCM_24')
  (AUDIO/(self.name+'-cues.json')).write_text(json.dumps(sorted(self.cues,key=lambda i:i['start']),indent=2,ensure_ascii=False,default=float),encoding='utf-8')
  print('Mixed',self.name,round(self.d,2),'s',len(self.cues),'events',round(20*np.log10(np.std(y)),2),'dB RMS')
def cocktail(d,base=0,bpm=133.3333,bars=9,mode=0):
 # Brushed swing, bass ostinato, felt keys and plucked strings. One bar per camera beat.
 prog=[(38,[53,57,60,64],45),(43,[53,59,64,69],47),(36,[52,55,59,62],43),(33,[49,55,58,64],37),(38,[53,57,60,64],45),(43,[53,59,62,69],47),(36,[52,55,59,62],43),(33,[49,55,58,64],37),(38,[53,57,60,64,69],45)]
 step=60/bpm
 for bar in range(bars):
  root,ch,f=prog[bar%len(prog)];at=base+bar*4*step
  if at>d.d:break
  d.note(at,root,.75,-12.1,kind='bass',rv=.057)
  if bar!=bars-1:
   d.note(at+step*1.65,root+12,.33,-21.5,.08,'bass')
   d.note(at+step*2,f,.62,-14.,-.06,'bass')
   d.note(at+step*3.69,prog[(bar+1)%len(prog)][0]+1,.31,-19.,.09,'bass')
  d.chord(at+.009,ch,1.53 if bar==bars-1 else .82,-21.3,.006,.19,'felt')
  if bar==bars-1:continue
  d.chord(at+step*2.65,ch,.42,-23.2,.007,.15,'key')
  for i in range(4):
   bt=at+i*step;drift=rng.uniform(.001,.012)
   d.put('kit','brush',bt+drift,cym(.34),-30.6 if i%2 else -33.8,.23,.18)
   if i%2:
    d.put('kit','cross stick',bt+drift,click(870),-19.8,-.14,.28)
    d.put('kit','brush roll',bt+.002,snare(),-27.3,-.07,.3)
    d.put('kit','ride',bt+.65*step,cym(.146),-33.4,.22,.16)
   else:d.put('kit','bass drum',bt,thud(.32,63,141),-18.7,0,.03)
  scale=[[76,72,69,65,64],[74,71,69,65,64],[71,67,64,62,60],[70,67,64,61,57]][bar%4]
  for j,n in enumerate(scale[:(5 if bar%2 else 3)]):
   k=[.68,1.,1.69,2.,3.0][j];m=n if bar<4 else n+12
   d.note(at+k*step+drift,m,(.72 if j==2 else .53),-20.1-j*.5,-.16+j*.07,'pluck' if bar%2==0 else 'felt',.25)
def jewels():
 d=Desk('jewels',17.4)
 cocktail(d,bars=10)
 d.clip('chain-clink-b',-.12,-22,-.25,speed=.7)
 d.clip('metal-on-wood-a',.16,-21,.23,speed=1.29)
 d.bell(.09,81,-25,.12);d.bell(.84,88,-27,-.27)
 d.whoosh(1.795,.53,-13,lo=140,hi=2840);d.hit(1.81,-13)
 d.clip('card-flip',1.75,-14,.14,speed=1.09)
 d.clip('card-deal',2.48,-18,-.11,speed=1.49,start=.08,end=.53)
 d.whoosh(3.62,.45,-17,hi=2180)
 d.clip('card-clear',3.69,-11,speed=.85,pan=-.12)
 d.clip('put-on-table-a',3.91,-14,speed=1.32)
 d.clip('box-close',4.08,-17,speed=1.22)
 d.clip('cloth-rub',4.47,-25,speed=1.25)
 d.whoosh(5.34,.64,-20,lo=750,hi=5900,c=1612)
 d.bell(5.44,88,-22,-.14);d.bell(5.66,95,-26,.19)
 d.whoosh(6.81,.54,-13,hi=1900);d.hit(6.83,-14,47)
 d.clip('card-flip',6.53,-13,-.3,speed=1.26)
 # Sparkle roll follows the gold frontier and the gemstone's landing
 d.whoosh(8.31,1.68,-19,lo=1300,hi=9200,c=2800,tonal=.038)
 for n,m in enumerate([62,65,69,72,76,77,81,84,88,89,93,96]):
  d.bell(7.46+n*.078,m,-29+min(6,n*.53),-.54+.088*n,.92)
 d.hit(8.234,-16,60);d.clip('metal-on-wood-a',8.22,-13,speed=1.28)
 d.whoosh(9.69,.44,-17,hi=2600)
 d.bell(10.48,91,-23,-.13,1.6)
 d.whoosh(11.34,.61,-14,hi=4200)
 d.hit(11.46,-14,64,.51)
 for j in range(2):d.clip('card-play',11.482+.144*j,-14.9,.47*(2*j-1),1.413-.256*j)
 d.bell(12.418,88,-21,.28,1.254)
 d.whoosh(13.14,.514,-17.574,hi=3922)
 d.hit(13.53,-12,52,.83)
 d.clip('card-shuffle',13.18,-12,speed=1.68,end=1.74)
 for i in range(3):
  d.clip('card-play',13.69+i*.1,-18.8+i,speed=1.23+i*.14,pan=-.4+.4*i)
 d.bell(14.47,88,-23);d.bell(15.24,81,-25)
 d.clip('card-play',16.11,-15,pan=.12,speed=.86)
 d.duck('score',7.07,8.41,-3.2,.22);d.duck('kit',6.72,8.57,-7,.21)
 d.finish(.44)
def suite():
 d=Desk("suite",14.0)
 # Behind a very thick door. A high-passed stereo layer comes back in at the reveal.
 d.clip('title-bgm',-.1,-21.2,0.,1,.28,start=3.9,end=9.87,hi=640,lo=124,release=.194,track='music')
 d.clip('title-bgm',7.225,-11.9,0.,1,.08,start=10.608,end=17.68,attack=.068,track='music')
 beats=[(0.,.97),(.28,1.1),(.84,1.3),(1.34,1.37),(1.77,1.5),(2.18,1.85),(2.46,.8),(4.82,1.1),(5.07,1.44),(5.286,1.4),(5.464,1.56),(5.612,1.98)]
 for i,(beat,strength) in enumerate(beats):
  pan=.13*math.cos(i*4.1)
  rate=.792+.056*math.sin(i*2.22)
  d.clip('bar-tap-knock',beat-.045/rate,-14+1.5*strength,pan,rate,.33,start=.105,end=.32,hi=4800)
  d.put('design','wooden door',beat+.002,thud(.324,.65*rate*119,149),-14+strength*1.42,pan*.4,.18)
  d.clip('metal-on-wood-a',beat+.017,-23+1.8*strength,-pan*.66,1.14+pan,.27,start=.139,end=.366,hi=6610)
  if i in (1,3,5,8,11):d.clip('chain-clink-b',beat+.012,-26+strength*1.86,pan,1.22+pan,.21,end=.409)
 d.clip('chair-sit',.49,-22,-.05,.98,.2,start=.036,end=1.33,hi=1807)
 d.clip('leather-rub',1.415,-21,.03,.9,hi=1958)
 d.whoosh(2.48,.31,-18,hi=2371)
 for t,r,p in [(2.52,.88,-.09),(3.306,1.36,.23),(3.96,.76,-.166)]:
  d.clip('cloth-rub',t,-11.4,p,r,.27,start=.02,end=.558)
  d.clip('leather-rub',t+.031,-19,-p,r,.204,start=.11,end=.502)
  d.whoosh(t+.208,.463,-22,lo=421,hi=6184,tonal=.057)
 d.whoosh(4.43,.566,-14.6,lo=390,hi=7440,c=718,tonal=.073,pan=.22)
 d.clip('card-flip',4.149,-17.35,.245,1.36,.23)
 # Final knock, metal settles. Hold silence long enough for the listener to lean in.
 d.clip('chain-clink-b',5.53,-17.5,-.02,.775,.48,start=.02,end=.63)
 d.clip('metal-on-wood-a',6.416,-21,.08,.853,.38,end=.379)
 d.whoosh(7.175,.74,-11.9,hi=2754,c=315,tonal=.106)
 d.whoosh(7.234,.39,-16.5,lo=865,hi=11801,c=919,tonal=.03)
 d.hit(7.284,-12,47)
 d.clip('card-shuffle',7.482,-13.3,-.08,1.142,.167,start=.013,end=1.185)
 d.clip('card-clear',8.522,-17.4,.05,1.18,.19,start=.018,end=.801)
 d.clip('card-shuffle',9.109,-11.6,.0,1.437,.164,start=.393,end=1.883)
 for j in range(2):
  for i in range(14):
   t=(7.693+i*.0588) if not j else (9.434+i*.0425)
   sp=1.716+.065*i+rng.uniform(-.09,.074)
   pan=.375*(-1 if i%2 else 1)*(1-.58*j)
   d.clip('card-play',t-.036/sp,-19.75+.11*i,pan,sp,.18,start=.164,end=.328,hi=12400)
   d.put('foley','individual edge',t,click(560+i*66),-25.7+i*.13,-pan,.16)
 d.hit(10.096,-13.45,77,.367)
 d.clip('card-play',9.985,-10.5,-.003,.977,.165,start=.094)
 d.clip('card-clear',10.067,-18.,.22,.811,.168)
 d.whoosh(10.531,.662,-20,lo=241,hi=3788,tonal=.05)
 d.clip('card-flip',10.128,-13.2,.05,1.49,.216)
 d.clip('card-clear',10.58,-12.4,-.126,.925,.291)
 d.clip('card-play',11.086,-17.91,-.035,.815,.234)
 d.clip('bell-clash-a',11.632,-19.38,-.13,1.186,.343)
 d.duck('music',10.22,10.782,-5.17,.135)
 d.finish(.34)
def drip(d=.112,base=371):
 t=sec(d)
 u=1-np.exp(-27*t)
 ring=base*(t*2.27-1.27*u/27)
 attack=np.sin(TAU*ring)*np.exp(-38*t)*smooth(t,0,.003)
 burst=np.exp(-137*t)*band(noise(t),1310,11900)*.6
 return attack+burst
def rainfall(duration):
 t=sec(duration)
 out=[]
 for side in range(2):
  wash=band(noise(t),272,5672)
  hiss=band(noise(t),3710,14421)
  lows=band(noise(t),68.,374)
  level=1+.24*np.sin(TAU*t*.37+.43*side)+.11*np.sin(TAU*t*.573+.1*side)
  x=((norm(wash)*.37+norm(hiss)*.261)*level+norm(lows)*.29)
  for i in range(int(duration*184)):
   q=drip(.046,rng.uniform(689,3332))*np.exp(-91*sec(.046))
   a=int(rng.uniform(0,len(x)-len(q)))
   x[a:a+len(q)]+=q*rng.uniform(.008,.193)**1.16
  out.append(x)
 return np.column_stack(out)
def rain():
 d=Desk('rain',18)
 d.put('street','rain field',-.051,rainfall(8.66),-19.2,rv=.093,release=.92)
 d.clip('city-night-bed',-.09,-19.7,.03,.953,.273,start=.47,attack=.14,release=.86,track='street')
 for i,(t,m) in enumerate([(.087,443),(.473,766),(1.227,466),(1.49,639),(2.203,454),(2.746,318),(3.187,599),(4.109,348),(4.628,769),(5.411,315),(5.787,619),(6.141,516),(6.8,441),(7.063,511),(8.143,315)]):
  s=sec(.098);drop=.214*drip(.098,m*1.77)*np.exp(-56*s)+band(noise(s),1578,8380)*np.exp(-96*s)
  d.put('street','single drop',t,drop,-25.9+1.77*math.cos(i*3.174),.54*math.sin(i*8.743),.343)
 # Jazz muffled by the wall. High frequencies and width return at the gate.
 d.clip('game-bgm',-.203,-18.32,-.11,1,.32,start=24.145,end=32.513,attack=.45,release=.43,hi=1047,track='music')
 d.clip('game-bgm',7.871,-10.2,.043,1,.155,start=32.219,end=41.651,attack=.53,track='music')
 d.bell(.086,88,-23.1,.29);d.bell(.314,95,-27.1,-.09)
 d.clip('chain-clink-b',-.053,-23.4,.346,1.1,.173)
 d.whoosh(1.47,.819,-20.16,lo=132,hi=3281,c=319,tonal=.041,pan=-.46)
 d.bell(2.616,81,-24.8,-.15,1.83)
 d.hit(2.64,-16.38,44,.86)
 d.clip('door-wood-open',3.126,-13.36,-.08,.846,.404,hi=5846)
 d.clip('chair-sit',3.694,-17.7,.078,.698,.413,end=1.41,hi=2558)
 d.whoosh(4.61,2.13,-18.336,lo=96,hi=1948,c=139,tonal=.04)
 d.bell(4.93,88,-24.5,-.16,2.22)
 d.bell(5.417,93,-22.7,.26,2.11)
 d.clip('card-deal',5.191,-18.9,-.153,1.346,.312,end=.86,hi=7421)
 d.clip('card-flip',6.037,-19.7,.059,1.073,.27)
 for i in range(14):
  d.put('design','emerging',5.291+i*.023,drip(.056,231+i*54),-31+min(4.5,i*.94),-.492+i*.047,.48)
 d.bell(5.656,100,-26.3,-.36,1.78)
 # The reflection pitches up. Under the waterline for a beat.
 for s in [-1,1]:
  d.whoosh(6.848+.28*s,1.615,-16.18,lo=99,hi=2581,c=220,tonal=.071,pan=s*.583)
 d.clip('pour-whisky',6.89,-19.84,.0,1.177,.48,end=1.741,hi=4808,rev=True)
 d.whoosh(8.441,1.362,-13.84,lo=159,hi=6723,c=717,tonal=.003)
 d.hit(8.533,-11.8,50,.867)
 for j in range(7):
  d.put('design','water lens',8.197+j*.048,drip(.24,247+j*61),-23+j*.44,-.63+.156*j,.74)
 d.bell(8.532,83,-23.,0,2.33)
 d.clip('glass-set-down',9.693,-20.0,.56,1.191,.388)
 d.whoosh(11.451,1.05,-22.3,lo=122,hi=1809,tonal=.047)
 d.clip('bell-clash-a',11.219,-24.8,-.42,1.334,.44)
 d.whoosh(13.114,.561,-15.7,lo=253,hi=5934,c=230,tonal=.09)
 for i in range(3):
  t=13.396+.162*i
  d.clip('card-flip',t-.011,-18.6+i*.56,-.03,1.58-.114*i,.176)
  d.clip('card-play',t+.481,-12.5+.53*i,.469-i*.42,1.361-.127*i,.175)
  d.put('design','paper lands',t+.632,thud(.18,91,223),-17,.3-.3*i)
 d.hit(14.478,-15.9,63,.738)
 d.clip('glass-set-down',14.757,-22.9,-.448,1.216,.523,end=.484)
 d.bell(14.637,88,-22.48,.128,2.56)
 d.clip('card-play',12.631,-14.1,.09,1.091,.217)
 d.put('street','rain returning',16.883,rainfall(1.481),-19.2,rv=.109,attack=.586,release=.031)
 d.put('design','the drop',17.244,drip(.17,167),-15.51,.061,.382)
 for i in range(12):
  d.put('design','the crown',17.27+i*.011,drip(.067,538+i*48),-28.71+i*.327,-.384+i*.064,.326)
 d.bell(17.493,88,-21.2,.0,1.152)
 d.finish(.039)
def shotglass(d,at,dur,gain=-16,pan=0.0):
 t=sec(dur+.216)
 # Turbulence and bubbles added to the game's short bottle recording give it a continuous tail.
 n=band(noise(t),551,5198,2)
 y=.036*n
 m=sec(.057)
 for j in range(int(dur*142)):
  onset=rng.uniform(.008,dur)
  frac=onset/dur
  hz=(438.+328*frac)*rng.uniform(.41,2.81)
  b=np.sin(TAU*hz*(m+2.64*m*m))*np.exp(-m*rng.uniform(81,261))
  idx=int(onset*SR)
  y[idx:idx+len(b)]+=rng.uniform(.012,.194)*b
 y*=smooth(t,0,.127)*(1-smooth(t,dur-.113,dur+.148))
 d.put('liquid','liquid bed',at,y,gain,pan,rv=.217)
 d.clip('pour-whisky',at+.018,gain-3,pan,.947,.206,end=min(dur,1.5),attack=.079,release=.149,track='liquid')
 d.put('liquid','last drop',at+dur+.039,drip(.057,753),gain-7,pan,.294)
def house():
 for speaker in ['am_michael','none']:
  global rng
  rng=np.random.default_rng(818)
  dub=speaker!='none'
  name='house' if dub else 'house_fx'
  d=Desk(name,728/30)
  d.clip('bgm-cafe',-.153,-12.48,.015,.969,.063,start=.16,end=23.879,attack=.129,track='music')
  d.clip('metal-on-wood-a',-.122,-16,.184,1.01)
  for k0 in range(15):
   d.put('mechanism','scale',.071+.031*k0,click(877+39*k0),-22.6+.121*k0,-.391+.021*k0,.227)
  d.clip('chain-clink-b',.425,-15.31,-.19,1.159)
  d.hit(.59,-18.5,71,.348);d.bell(.645,86,-24,.07)
  d.clip('glass-set-down',1.628,-19.4,.186,.921)
  d.whoosh(3.771,.442,-16.21,hi=3412,tonal=.014)
  for j in range(2):
   for i in range(10):
    d.put('mechanism','carriage',3.846+i*.062+.915*j,click(642+rng.integers(0,801)),-21.162+rng.uniform(-1.1,1.76),-.236+.041*i,.167)
   d.clip('card-deal',4+.929*j,-14.16,-.099+.198*j,1.366,.19,start=.046,end=.798)
   d.clip('box-close',4.08+.953*j,-14.611,.09,1.31)
  d.clip('card-clear',6.689,-14,.253,.947,.163)
  d.whoosh(7.338,.532,-15.5,pan=.277,hi=4683,tonal=.025)
  d.clip('bar-tap-knock',7.461,-18,.099,1.217,end=.349)
  shotglass(d,7.898,2.26,-14.7,.08)
  d.clip('glass-set-down',10.448,-17.424,.377,1.422)
  for j in [0,1]:
   tt=10.973+2.212*j;pan=-.431+j*.862
   d.clip('metal-on-wood-a',tt-.075,-15.18,pan,1.043+j*.074)
   d.clip('chain-clink-b',tt+.044,-22.7,pan,1.424-.071*j)
   shotglass(d,tt+.23,1.026,-20.5,pan)
   d.bell(tt+.381,74+j*7,-23.674,pan)
  d.whoosh(17.013,.644,-14.84,hi=4118,tonal=.07)
  d.clip('glass-set-down',16.847,-12.94,.11,.947)
  shotglass(d,18.091,2.011,-14.15,-.06)
  d.bell(18.363,81,-19.8,.067,1.96)
  d.whoosh(20.956,.571,-14.826,hi=2167,tonal=.04)
  d.clip('card-flip',20.803,-14.679,.21,.942)
  d.clip('put-on-table-a',21.403,-12.693,.0,1.058)
  d.hit(21.607,-15.11,83,.32)
  d.clip('metal-on-wood-a',21.463,-15.28,.022,1.161)
  d.bell(21.938,88,-25.355,.14,1.742)
  if dub:
   starts=[.117,1.682,3.912,5.438,7.648,10.814,12.612,17.035,18.224,21.812]
   lines=Path('src/lines.txt').read_text(encoding='utf8').splitlines()
   marks=[]
   for j,at in enumerate(starts):
    x,r=sf.read(ROOT/'assets/voice'/(speaker+'-'+str(j)+'.wav'))
    x=signal.resample_poly(x,SR,r)
    x=band(x,75,17401)
    x=np.tanh(x/(np.std(x)+1e-8)*.29)
    end=at+len(x)/SR
    d.put('voice','EN '+str(j+1),at,x,-8.11,0,.033,.002,.013)
    marks.append({'line':lines[j],'start':round(at,4),'end':round(end,4)})
   (AUDIO/'house-words.json').write_text(json.dumps(marks,indent=2))
   for track,gain in [('music',-10.47),('liquid',-7.2),('mechanism',-5.74),('design',-7.1),('foley',-6.693)]:
    d.duck(track,.0,16.606,gain,.284);d.duck(track,17.028,19.991,gain,.196);d.duck(track,21.74,23.915,gain,.121)
  d.finish(.409)
def kings():
 d=Desk('kings',450/30)
 d.clip('game-bgm',0,-13.9,.0,1.001,.064,end=6.616,release=.32,track='music')
 d.clip('card-shuffle',-.396,-15.126,.0,1.269,.136,end=1.342)
 for i in range(5):
  d.clip('card-play',.049+i*.092,-19.779+i*.413,-.51+.267*i,1.51-i*.084,.169,end=.311)
 for i in range(2):
  t=1.513+i*.397
  d.whoosh(t-.149,.568,-21+i,lo=241,hi=6152,c=324,tonal=.059,pan=-.28+.56*i)
  d.clip('card-flip',t-.428,-16+i,.371*(-1+2*i),1.202,.191)
  d.clip('card-play',t-.174,-13+i,-.39+.78*i,1.136,.259)
  d.hit(t,-16.93,76,.273)
 d.whoosh(2.303,.439,-15.31,hi=3201,tonal=.026)
 for j in range(6):
  d.put('mechanism','ratchet',2.476+j*.087,click(781+64*j),-22.65+j*.804,-.252+.092*j,.196)
 d.clip('box-close',2.692,-14.61,.04,1.103)
 d.hit(2.958,-11.41,52,.446)
 d.clip('metal-on-wood-a',2.86,-13.29,.029,.972,.22)
 d.whoosh(3.849,.517,-16.78,hi=5586,c=466,tonal=.014)
 for j,t in enumerate((4.136,4.654,5.214,5.812)):
  pan=-.53+.354*j
  d.note(t,43+j*2,.617,-12.89,pan,'bass')
  d.note(t, [70,72,75,79][j],.827,-19.3,pan,'key',.262)
  d.clip('bar-tap-knock',t-.084,-16.626,pan,.939+j*.095,.35,end=.299)
 d.whoosh(6.166,.391,-17.61,hi=5560,c=380,tonal=.037)
 d.clip('bell-clash-b',6.653,-14.48,.034,.822,.561)
 d.bell(6.673,85,-14.29,0,2.1)
 d.hit(6.676,-16.415,77,.282)
 for j in range(5):
  t=7.432+j*.499
  d.put('clock','escapement',t,click(1501 if j%2 else 1192),-18.82,-.094 if j%2 else .09,.375)
  d.put('clock','tock',t+.004,thud(.166,74,214),-17.693,0,.221)
  if j%2==0:d.hit(t+.157,-20.32,41,.343)
 d.clip('card-challenge',9.813,-13.41,.026,.979,.388)
 for i in range(2):
  t=10.027+i*.24
  d.clip('card-flip',t+.031,-13.576+i,-.438+.876*i,.839,.265)
  d.whoosh(t+.427,.841,-15.721,c=633,tonal=.018,pan=-.517+1.034*i)
  d.hit(t+.878,-12.243,61-i*11,.487)
  d.clip('card-play',t+.716,-11.75,-.417+.831*i,1.238,.236)
 d.clip('chain-clink-b',11.241,-17.392,.16,1.276,.324)
 d.bell(11.369,92,-24.46,-.31);d.bell(11.557,95,-23.872,.31)
 # Let the suspended F in the game cue turn into E, then bring the low C back with a soft lock.
 d.clip('game-bgm',11.61,-13.4,.027,1.041,.088,start=2.833,end=5.837,attack=.077,release=.464,track='music')
 d.clip('bell-clash-b',13.617,-23.35,.047,1.183,.147,.027,.69,attack=.151,release=.037,rev=True)
 d.whoosh(14.103,.553,-20.217,peak=.749,c=371,hi=2789,tonal=.038)
 d.clip('card-play',14.047,-17.284,.11,1.154,.174,.0,.427,hi=7054)
 d.note(14.119,36,.744,-17.84,-.043,'bass',.163)
 d.chord(14.131,[52,55,62,69,76],.818,-23.27,.016,.341,'felt',.44)
 d.note(14.232,72,.726,-26.832,.331,'key',.327)
 d.finish(.373)
def crystal():
 d=Desk('crystal',360/30)
 # Strike a bank of tuned glass bars. No background music underneath the deal.
 def vitreous(m,dur=1.236):
  t=sec(dur);f=pitch(m)
  h=np.zeros_like(t)
  for w,q,de in [(1.,1.,.992),(.26,1.0045,1.433),(.467,2.739,1.612),(.375,4.184,2.32),(.219,5.777,3.098),(.147,7.711,5.72)]:
   h+=w*np.sin(TAU*f*t*q)*np.exp(-t*3.51*de/dur)
  return h*smooth(t,0,.0013)+.351*band(noise(t),4244,16660)*np.exp(-t*86)
 d.clip('glass-set-down',-.016,-12.28,.09,.848,.366,end=.61)
 d.note(.001,42,2.611,-17.891,0,'key',.446)
 d.note(.002,61,2.416,-26.322,-.29,'felt',.494)
 for i in range(13):
  t=.11+.054*i
  d.put('crystal','fault',t,vitreous(73+i,.101),-28.127+.28*i,-.66+.11*i,.54)
  d.put('crystal','cut',t,click(2834+i*114),-24.93+.21*i,-.66+.11*i,.428)
 d.whoosh(.876,.996,-16.76,hi=5726,c=81,tonal=.083)
 d.hit(.866,-12.742,48,.993)
 d.clip('chain-clink-b',.731,-17.271,.24,1.287,.621)
 d.clip('bell-clash-a',.814,-20.362,-.18,1.143,.567)
 d.whoosh(1.864,1.861,-22.1,lo=442,hi=8644,c=1880,tonal=.051)
 for j,m in enumerate([54,57,61,64,68,73]):
  d.put('bow','bloom',.885+.053*j,vitreous(m,2.411),-22.112-j*.84,(-1)**j*.288,.597,attack=.092,release=.448)
 slide=[0.,.299,.581,.798,1.109,1.337,1.667,1.881,2.231,2.598,2.874,3.105,3.312,4.197]
 tones=[78,81,85,88,86,85,81,76,78,69,73,76,80,85]
 for i,(tt,m) in enumerate(zip(slide,tones)):
  t=2.4+tt+.721+.022*i
  p=(-1+2*(i%2))*(.677 if i<9 or i==13 else -.224)
  d.whoosh(t-.137,.586,-26.814+.156*i,lo=739,hi=11626,peak=.543,c=3152-i*23,tonal=.149,pan=p)
  d.put('chimes','clocked glass '+str(i+1),t,vitreous(m,1.641 if i<13 else 1.942),-14.511 if i<13 else -13.121,p,.426)
  d.put('handle','touch',t+.012,click(2473-i*66),-23.128,p,.321)
  d.clip('glass-set-down',t-.036,-18.61+i*.066,p,.76+((m-69)/12)*.389,.254,start=.027,end=.337)
  d.hit(t,-20.722 if i<13 else -15.91,68,.199)
  if i in (0,4,8,12):d.note(t,[42,47,49,45][i//4],1.148,-19.23,0,'bass',.273)
 d.clip('glass-set-down',8.19,-18.978,.332,1.36,.424,end=.713)
 d.clip('bell-clash-b',8.436,-23.141,.112,1.062,.481,rev=True)
 d.put('chimes','false harmonic',9.308,vitreous(84,1.796),-13.825,-.349,.612)
 d.put('chimes','false harmonic',9.334,vitreous(66,2.041),-16.872,.349,.712)
 d.put('chimes','one sharp',9.361,vitreous(90,1.368),-23.151,.11,.652)
 d.clip('glass-set-down',10.878,-21.6,-.238,.886,.52,start=.064,end=.276)
 d.finish(.225)
def theft():
 d=Desk('theft',416/30)
 # Pizzicato cat-burglar theme. One missed beat as the electricity comes back on.
 roots=[42,41,40,39,38,43,37,40,42]
 chords=[[57,61,66],[57,61,65],[55,59,64],[55,60,63],[54,57,62],[55,59,62],[53,56,61],[59,62,64],[57,61,66]]
 for j,root in enumerate(roots):
  t=.054+j*1.619
  if 8<t<10.:continue
  d.note(t,root,.845,-15.412,0,'bass')
  d.note(t+.86,root+7,.301,-16.892,.161,'bass')
  for n in [0,1,2,3]:
   d.put('kit','sneak',t+.413*n,cym(.229),-35.13,.26,.3)
   if n%2:
    d.put('kit','rim',t+.405*n,click(516+18*n),-25,.232,.273)
  for n,f in enumerate([.167,.375,.857,1.194,1.398][:3 if j%2 else 5]):
   p=chords[j][[0,2,1,2,1][n]]
   d.note(t+f,p,.278,-21.16+n*.54,-.28+.129*n,'pluck',.397)
   d.note(t+f,p+12,.16,-27.16+n*.32,-.18+.059*n,'key',.33)
 d.put('street','rain',0,rainfall(4.2),-24.19,rv=.186,attack=.036,release=.712)
 d.clip('chain-clink-b',-.072,-18.337,-.192,1.171,.273)
 d.clip('metal-on-wood-a',.136,-15.67,-.263,.837,.427)
 def volt(t,dur):
  u=sec(dur)
  b=band(noise(u),347,5538)*(.38+.48*np.sin(u*81)+.24*np.sin(u*191))
  a=np.sin(TAU*121*u)+.46*np.sin(TAU*243*u)
  d.put('electric','open contact',t,.22*a+b,-17.82,-.21,.379,.003,.057)
 volt(.091,.148)
 d.whoosh(1.412,.394,-16.11,hi=3488,tonal=.067)
 d.clip('door-wood-open',1.593,-21.627,.29,.962,.356)
 for j in range(7):
  t=1.518+.328*j
  d.clip('card-play',t-.104,-17.9,.36*(-1)**j,1.613-j*.052,.141,end=.263)
  d.clip('chain-clink-b',t-.071,-23.128+(j%2)*2.614,.137,.86+.23*(j%3),.263,start=.082,end=.361)
  d.clip('metal-on-wood-a',t-.066,-19.722,.193,.92+.33*(j%2),.23,end=.198)
 d.clip('put-on-table-a',3.876,-13.316,.031,1.027,.326)
 d.clip('metal-on-wood-a',3.971,-15.47,.031,.817,.326)
 d.whoosh(4.726,.886,-14.161,c=501,tonal=.097,pan=.161)
 d.clip('card-flip',4.657,-16.76,-.104,1.037,.216)
 d.clip('box-close',4.887,-13.84,0,1.056)
 d.hit(5.214,-11.809,74,.386)
 d.clip('metal-on-wood-a',5.093,-12.12,0,1.316,.271)
 d.bell(5.281,88,-23.542,.081)
 for i,t in enumerate([5.734,6.008,6.481,6.794,7.131,7.386]):
  d.clip('card-play',t-.106,-18.37+i*.53,.283*(-1)**i,1.271+(i%2)*.348,.12,end=.351)
 d.clip('chain-clink-b',7.367,-21.626,.174,.93,.252)
 volt(8.431,.464);d.hit(8.568,-14.684,49,.33)
 d.clip('metal-on-wood-a',8.392,-14.163,-.361,1.063,.286)
 d.whoosh(9.718,.691,-12.661,lo=152,hi=5971,c=977,tonal=.176,pan=-.241)
 d.clip('card-flip',9.165,-15.534,.174,.771,.222)
 d.whoosh(10.256,.474,-16.448,pan=.274,c=511,tonal=.129)
 d.hit(10.459,-10.711,57,.44)
 volt(10.431,.265)
 d.clip('metal-on-wood-a',10.354,-11.277,-.317,.956,.386)
 d.bell(10.477,81,-19.17,-.126,1.666)
 d.clip('chain-clink-b',10.519,-17.496,.171,1.19,.25)
 for j,t in enumerate([11.938,12.376,12.72]):
  p=[-.19,-.641,.552][j]
  d.clip('card-flip',t-.364,-18.396+j,p,1.419-.136*j,.157)
  d.clip('card-play',t-.174,-11.39+j*.27,p,1.244-.184*j,.198)
  d.put('kit','fall',t,thud(.23,88-j*7,194-j*12),-15.742+j*.261,p,.162)
  d.note(t,[79,76,71][j],.378,-18+.443*j,p,'key',.164)
 d.chord(13.019,[42,57,61,64,68],1.287,-16.549,.019,.137,rv=.316)
 d.finish(.317)
def nope():
 d=Desk('nope',236/30)
 d.put('street','shower',-.11,rainfall(5.806),-23.4,rv=.078,release=.57)
 d.clip('city-night-bed',-.194,-26.72,.011,1.081,.183,end=5.531,release=.46)
 for j in [0,1]:
  t=.326+j*.48
  d.clip('bar-tap-knock',t-.068,-12.239,-.131+.23*j,1.311-j*.114,.227,end=.382)
  d.clip('card-play',t-.106,-16.186,-.139+.38*j,1.465+j*.152,.344,end=.351)
  d.put('door','knock',t,thud(.261,104,257),-16.622,.039,.214)
 d.bell(1.239,80,-20.433,-.103)
 d.note(1.218,41,.617,-17.621,.086,'bass')
 d.note(1.71,48,.68,-17.421,.143,'bass')
 d.clip('leather-rub',2.423,-17.164,-.42,.891,.237)
 d.whoosh(3.322,.816,-19.136,c=274,hi=3384,tonal=.042)
 d.clip('card-shuffle',2.787,-16.72,.027,.953,.366)
 for i in range(12):
  t=3.01+i*.135
  d.clip('card-play',t-.131,-23.56+i*.48,.621-.096*i,1.641-i*.059,.171,end=.3)
  d.note(t,65+int(i*.741),.163,-21.26+i*.33,.48-.084*i,'pluck',.238)
 d.clip('bell-clash-a',4.916,-14.041,.027,1.291,.137,end=.263,release=.016)
 t=sec(2.93)
 sig=band(noise(t),2867,9617)*.112+np.sin(t*TAU*117.94)*.357+.183*np.sin(t*TAU*251)
 d.put('electric','tube hum',4.95,sig*smooth(t,.32,.38),-27.719,0,.196)
 for t in [5.171,5.261,5.353]:
  d.put('electric','starter',t,click(1791),-14.24,.218,.237)
 d.whoosh(5.959,.759,-14.63,lo=168,hi=4788,c=594,tonal=.148,pan=-.32)
 for j in range(4):
  t=5.894+.117*j
  d.clip('metal-on-wood-a',t-.074,-15.615+.398*j,.51-.31*j,1.353-.106*j,.253,end=.261)
 d.hit(6.276,-11.761,54,.438)
 d.note(6.288,42,.724,-12.634,0,'bass')
 d.clip('box-close',6.283,-11.27,.011,.998,.291,end=.622)
 d.clip('chain-clink-b',6.434,-13.224,.017,.947,.207,end=.578)
 d.put('electric','deadbolt',6.553,thud(.211,132,396),-14.664,0,.244)
 d.finish(.113)
def palace():
 d=Desk('palace',510/30)
 from orchestra import palace_music
 palace_music(d)
 d.put('night','road',-.041,rainfall(17.473),-24.514,rv=.135)
 d.duck('night',4.,12.19,-7.164,.981)
 for i,(a,pan) in enumerate(((.09,.37),(.739,-.381),(1.062,.19))):
  d.put('night','drops',a,drip(.286,734+258*i),-20.361-i*.467,pan,.392)
 d.clip('city-night-bed',-.638,-26.447,.061,.797,rv=.333,start=.227,end=6.22,release=.97)
 d.whoosh(1.346,1.369,-22.339,lo=90,hi=1842,tonal=.047)
 d.whoosh(3.184,1.528,-16.628,lo=72,hi=1536,c=180,tonal=.113)
 d.hit(3.168,-14.975,53,.775)
 for j in range(5):
  d.whoosh([3.89,4.219,4.569,4.867,5.198][j],.436,-22.635+j*.713,lo=142,hi=1370+j*169,c=243+j*12,tonal=.049,pan=.181*j-.39)
 d.whoosh(5.553,1.881,-17.813,lo=89,hi=3989,c=224,tonal=.024)
 d.clip('cloth-rub',5.91,-19.896,.217,.626,.377,end=1.57,lo=214,hi=5331)
 d.clip('card-clear',6.431,-14.884,.22,.344,.523,end=.727,hi=4180)
 d.clip('card-shuffle',6.213,-18.814,.235,.541,.476,start=.142,end=.934,hi=2911)
 d.whoosh(7.677,2.117,-17.124,lo=170,hi=5315,pan=.25,tonal=.038)
 d.hit(8.062,-14.913,44,.946)
 d.whoosh(8.113,.827,-17.39,lo=94,hi=2373,c=550)
 d.whoosh(9.268,1.273,-16.727,lo=91,hi=2531,c=351,pan=-.32,tonal=.081)
 d.clip('card-flip',9.529,-15.814,.092,1.167,.536,end=.473,hi=8208)
 d.clip('card-flip',9.838,-14.64,-.094,.435,.423,end=.751)
 d.whoosh(10.279,.856,-13.132,lo=97,hi=2444,c=262)
 d.hit(10.378,-12.719,49,.917)
 d.clip('card-play',10.727,-17.224,.199,.462,.419,hi=3951)
 d.whoosh(11.29,1.873,-15.972,lo=131,hi=3424,c=241,tonal=.045)
 d.whoosh(12.18,1.772,-12.183,lo=58,hi=2126,peak=.914,c=116,tonal=.071)
 d.hit(12.246,-8.785,41,1.263)
 d.clip('card-play',11.894,-10.82,.08,.54,.661,hi=6213)
 d.clip('put-on-table-a',12.135,-13.175,.021,.511,.53,end=.682)
 d.clip('metal-on-wood-a',12.271,-17.714,.147,1.329,.417,end=.754)
 for j in range(6):
  d.bell(12.243+.091*j,[74,77,81,86,89,93][j],-27.541-j*.481,.61-j*.241,1.393)
 d.whoosh(13.742,2.047,-20.942,lo=174,hi=3186,c=414,tonal=.017)
 d.clip('chain-clink-b',14.772,-23.047,-.13,.758,.428,end=.72,hi=6416)
 d.duck('score',9.42,9.693,-9.162,.176)
 d.duck('hall',9.423,9.973,-6.148,.213)
 d.finish(.462)
def city():
 d=Desk('city',497/30)
 from orchestra import city_music
 city_music(d)
 d.clip('city-night-bed',-.671,-25.719,.041,.917,.221,start=.26,attack=.133,track='night')
 d.put('night','mist',-.271,rainfall(17.13),-32.217,rv=.243)
 d.whoosh(.556,1.313,-14.116,lo=710,hi=6743,c=1710,tonal=.059,peak=.316)
 d.whoosh(.973,1.473,-15.824,lo=80,hi=1851,c=216,tonal=.082,peak=.684)
 d.clip('chain-clink-b',.036,-17.963,.24,1.223,.371,end=.796)
 d.clip('card-shuffle',.193,-14.126,.17,.664,.332,start=.182,end=1.415,lo=142,hi=4194)
 for j in range(7):
  t=.159+.142*j
  d.put('design','electric spark',t,click(1204+213*j),-19.391-j*.899,pan=(-1)**j*.534,rv=.451)
  d.hit(t,-17.514-j*.527,52+(j*7%14),.384)
 d.clip('leather-rub',1.015,-18.517,-.219,.524,.523,hi=2915)
 d.whoosh(2.184,1.713,-12.183,lo=93,hi=2241,c=217,peak=.593,tonal=.063)
 d.hit(2.206,-12.113,46,.947)
 for j in range(4):
  z=2.323+j*.54
  d.clip('card-deal',z-.228,-16.531-j*.691,(-1)**j*.327,.626+j*.074,.427,start=.185,end=.629,hi=4930)
  d.whoosh(z+.344,1.053,-18.948+j*.118,lo=224,hi=4031,c=548,tonal=.037,pan=(-1)**(j+1)*.351)
 d.whoosh(4.615,1.345,-13.111,lo=114,hi=1674,c=132,peak=.661)
 d.hit(4.661,-14.73,52,.462)
 d.clip('cloth-rub',4.913,-18.979,.217,.861,.372,end=.855,hi=4253)
 d.clip('card-shuffle',4.992,-14.791,.015,.831,.223,hi=7211)
 for j in range(14):
  z=5.344+.147*j+.254;p=(-1)**(j+1)*.537
  rate=.787+j*.037
  d.clip('card-play',z-.116/rate,-17.165+j*.129,p,rate,.269,start=.092,end=.341,lo=138,hi=8511)
  d.put('design','palm',z+.009,thud(.224,67+(j%5)*4,178+(j%3)*18),-16.191+j*.126,p*.466,.182)
 d.whoosh(7.651,1.071,-15.551,lo=82,hi=2539,c=172)
 d.clip('card-flip',7.352,-13.173,.164,.524,.624,end=.664)
 d.hit(7.683,-10.351,43,.931)
 d.whoosh(8.361,1.397,-13.749,lo=134,hi=5046,c=427,tonal=.077)
 d.clip('card-shuffle',7.762,-14.093,-.139,.69,.464,start=.197,end=1.397,rev=True,hi=3731)
 d.whoosh(9.58,1.304,-15.222,lo=87,hi=1624,c=183,tonal=.084)
 for j in range(14):
  z=9.777+.16*j;p=(-1)**j*.488
  rate=1.122-(j%7)*.065
  d.clip('card-play',z-.145/rate,-17.31+j*.291,p,rate,.332,start=.066,end=.369,hi=5161)
  d.clip('put-on-table-a',z-.073/rate,-21.648+j*.242,p*.388,.51*rate,.218,start=.142,end=.292,hi=1923)
  d.put('design','masonry',z,thud(.417,48+(j%4)*5,154),-15.2+(2.71 if j%3==1 else .485),p*.39,.376)
 d.clip('metal-on-wood-a',11.641,-16.927,-.38,.825,.454)
 d.hit(11.863,-11.138,42,.641)
 d.whoosh(12.419,.624,-16.413,lo=169,hi=3143,c=541)
 for j in range(3):
  t=12.964+j*.213
  d.clip('metal-on-wood-a',t-.115,-17.683+j*1.078,.1*(-1)**j,1.373-j*.097,.299,start=.056,end=.378)
  d.clip('card-flip',t-.062,-19.641-.551*j,.01,1.414+.176*j,.276,start=.082,end=.348)
 d.clip('chain-clink-b',13.471,-14.251,.171,1.524,.35,end=.61)
 d.clip('box-close',13.368,-15.124,.011,1.17,.321,start=.338,end=.7)
 d.duck('night',1.17,12.93,-7.424,.661)
 d.clip('glass-set-down',15.493,-11.314,.039,1.251,.578,start=.012,end=.383)
 d.bell(15.668,95,-27.614,-.16,.694)
 d.finish(.129)
def ice():
 from orchestra import Seat
 d=Desk('ice',15.74)
 s=Seat(d,134)
 # A four-bar snow globe. The 5/4 interlude breaks into two passes of the closing figure.
 s('vnT',10.718,64,2.866,-26.27,-.22,.731,atk=.472,rel=.628)
 s('gl',11.753,93,1.473,-22.224,.051,.727)
 s('hp',11.115,69,1.89,-19.354,-.193,.643)
 s('hp',11.428,76,1.784,-23.135,.136,.818)
 s('cb',.392,33,2.616,-21.272,.06,.614,atk=.453,rel=.431)
 for i,(t,p) in enumerate([(1.073,69),(1.602,72),(1.945,76),(2.287,83),(2.63,81)]):
  s('hp',t,p,2.124,-19.31+.344*i,(-1)**i*.159,.552)
  if i in (0,2,4):s('gl',t+.027,p+12,2.228,-24.86,.061,.863)
 s('vnT',1.467,71,2.223,-26.917,.212,.648,atk=.468)
 s('va',1.427,52,2.246,-23.479,-.237,.777,atk=.521)
 s('bow',1.89,0,1.683,-23.817,-.223,.519,atk=.94,rel=.197)
 s.pad(3.274,1.988,[38,45,53,64,69],-20.678,[(0,.4),(.331,1.),(1.,.61)])
 s('bd',3.322,0,1.283,-16.24,rv=.547,rate=.936)
 s.arp(3.301,.096,[50,57,62,65,69,74,76,81,86],-21.864,1.073,dynamic=-.084)
 s('fl',3.364,77,1.291,-22.327,.137,.683,atk=.122)
 s('gl',4.129,86,2.33,-21.03,.253,.748)
 s.arp(4.604,.09,[81,76,74,72,69,65,62,57,53,50],-21.264,.832,dynamic=.08)
 s.pad(5.243,1.817,[31,43,53,62,71],-22.042)
 s('vcP',5.273,43,.731,-16.832,rv=.396)
 s('vcP',5.975,50,.617,-19.179,rv=.418)
 s('vnP',6.233,67,.472,-17.724,rv=.381)
 s('vnP',6.392,71,.517,-19.398,rv=.36)
 s.pad(6.629,1.481,[36,43,52,64,71],-22.773)
 s('cl',5.293,71,.783,-19.12,.121,.642)
 s('cl',5.931,69,.383,-20.12,.091,.619)
 s('cl',6.283,67,.511,-20.958,.079,.632)
 s('cl',6.602,64,.851,-19.797,.079,.632)
 s.arp(6.591,.143,[48,55,60,64,67,71,74,79,83],-21.571,1.363,dynamic=-.029)
 s('cb',7.834,33,2.982,-21.644,rv=.691,atk=.263,rel=.914)
 s('vn',7.779,60,2.633,-25.264,.088,.682,atk=.463,rel=.937)
 s('hp',7.817,81,2.254,-19.89,-.117,.792)
 s('gl',8.256,88,2.525,-23.674,.119,.782)
 s('hp',9.154,76,1.675,-18.93,.102,.756)
 s('hp',9.53,71,1.473,-22.4,-.213,.732)
 s('hp',10.128,72,1.726,-19.356,.173,.582)
 s.cinema()
 # Ring modes of a small ice plate over an uneven sequence of high-energy splits.
 def crisp(tone,dur,r):
  t=sec(dur)
  a=norm(band(noise(t),470,14100,1))
  y=sum(ratio*np.sin(TAU*t*tone*(n-.114*np.exp(-t*391)))*np.exp(-t*(37+n*11)/r) for n,ratio in [(1,.73),(1.669,.68),(2.441,.474),(3.734,.339),(4.117,.186)])
  return y*.58+1.51*a*(np.exp(-t*137/r)+.12*np.exp(-t*17/r))
 for j in range(35):
  z=rng.uniform(-.26,.137) if j<8 else rng.uniform(.655,1.418)
  d.put('ice','tension',12+z if j<8 else z,crisp(rng.uniform(813,2526),.183,rng.uniform(.26,.87)),rng.uniform(-34.,-23.13),rng.uniform(-.487,.47),.477,.00037)
 for z,f,g,pan in [(11.924,925,-16.642,-.129),(.62,721,-12.,.181),(.837,1564,-14.186,.046),(1.013,487,-9.68,-.081),(1.213,859,-15.221,-.196),(1.538,1094,-18.106,.278)]:
  d.put('ice','cleave',z,crisp(f,.32,1.983),g,pan,.391,.00022)
 d.clip('chain-clink-b',11.861,-19.617,.048,1.472,.483,start=.033,end=.581)
 d.clip('glass-set-down',.947,-10.682,.03,.737,.393,start=.038,end=.49)
 d.hit(1.028,-13.417,71,.449)
 d.whoosh(2.618,2.241,-19.392,lo=537,hi=4468,c=526,tonal=.013)
 d.whoosh(3.323,1.321,-13.647,lo=57,hi=1046,c=317,tonal=.043)
 d.clip('card-flip',2.879,-19.628,.162,.61,.547,end=.662)
 d.clip('chain-clink-b',4.181,-21.839,-.221,1.834,.591,end=.656)
 d.clip('chain-clink-b',4.299,-23.223,.391,1.397,.637,end=.94)
 d.whoosh(5.278,1.196,-16.364,lo=181,hi=1837,c=133,tonal=.121)
 d.clip('card-shuffle',5.548,-18.134,-.119,.826,.41,start=.283,end=1.076)
 d.whoosh(7.293,1.117,-15.184,lo=94,hi=2324,c=113,tonal=.062)
 d.clip('glass-set-down',7.804,-12.471,.143,1.113,.71,start=.057,end=.514)
 # Film close to a wet surface. Accelerando of pressure, interrupted twice by air.
 for k in range(4):
  at=[.58,.976,1.267,11.91][k]
  duration=[.203,.397,.236,.316][k]
  t=sec(duration)
  pulses=np.zeros_like(t)
  for j in range(24):
   a=rng.uniform(.024,.861)*duration
   pulses+=np.exp(-np.abs(t-a)*rng.uniform(180,1631))*rng.uniform(.17,1.14)
  attack=norm(band(noise(t),288,7493))*pulses*np.exp(-t/duration*2.2)
  d.put('ice','stress release',at,attack,[-19.244,-14.258,-20.417,-18.411][k],.137*(-1)**k,.273)
  d.put('ice','low tension',at+.04,thud(.23,111,548),-21.313 if k!=1 else -17.018,.092,.224)
 for j in range(13):
  t=rng.uniform(8.268,11.831)
  d.put('water','pearl',t,drip(rng.uniform(.029,.069),rng.uniform(1184,2874)),rng.uniform(-45.11,-30.437),rng.uniform(-.27,.27),.444)
 d.put('water','last bead',11.289,drip(.066,841),-24.717,-.113,.531)
 d.finish(.413,loop=12.)
def witness():
 d=Desk('witness',420/30)
 from orchestra import Seat
 s=Seat(d,735)
 # Damp buzz of the contacts in the box, in phase with the two camera relays.
 y=sec(10.062)
 hum=np.sin(TAU*59.991*y)+.461*np.sin(TAU*119.982*y+.43)+.28*band(noise(y),233.,648.)
 d.put('circuit','mains',-.02,hum,-34.36,.117,.04,release=.013)
 d.put('storm','water on stone',-.012,band(rainfall(5.173),102,8791),-21.484,-.143,.326,release=.719)
 d.clip('city-night-bed',-.093,-22.871,.033,.879,.199,.612,4.645,release=.189,hi=7031,track='storm')
 def squeal(at,n,base,coef,level,pan=.0):
  t=sec(n)
  f=t/n
  speed=.48+.4*np.sin(2.416*f+.51)+.17*np.sin(24.718*f)
  drift=TAU*np.cumsum(speed*base*(1+.041*np.sin(t*56.861))+4.29*noise(t))/SR
  wave=.47*np.sin(drift)+.211*np.sin(1.27*drift+.22)+.149*np.sin(2.45*drift)
  abrasion=band(noise(t),193,2711)+.5*band(noise(t),51,443)
  pressure=(.61+.429*np.sin(drift*.347))*(.461+speed*.61)
  d.put('drag','swivel foot',at,((.36*wave+coef*abrasion)*pressure),level,pan,.671,attack=.098,release=.247)
 for i,(at,tone) in enumerate([(.083,351),(.26,647),(1.334,493),(2.312,314),(2.521,528),(2.753,717),(3.687,539),(4.778,367),(5.843,671),(6.494,629),(8.967,537),(11.127,396),(13.389,417)]):
  d.put('storm','single drop',at,drip(.223,tone),-23.794-.91*(i%3)-(6.18 if at>13 else 0.),math.sin(3.517*i)*.561,.636,release=.083)
 for j,at in enumerate([.137,.817,1.471,2.324,3.051,4.551,5.609,6.151]):
  d.clip('metal-on-wood-a',at,-21.314+1.271*math.cos(j),.317*math.sin(j*3.717),.474+.071*(j%5),.414,.116,.482,attack=.054,release=.143,hi=3414,rev=(j%2==0),track='drag')
 d.clip('chair-sit',-.072,-15.582,.173,.646,.464,.111,.886,attack=.11,release=.274,hi=4173,track='drag')
 d.clip('leather-rub',1.72,-15.716,-.217,.864,.343,.012,.681,hi=6489,track='drag')
 squeal(-.078,1.692,214,1.34,-13.463,.217)
 squeal(1.599,.481,293,.581,-17.449,.166)
 squeal(2.551,1.672,168,1.134,-17.416,-.071)
 d.clip('metal-on-wood-a',1.481,-17.106,-.04,.764,.549)
 d.clip('door-wood-open',1.122,-15.408,-.126,.736,.46,hi=4729)
 d.hit(2.228,-12.731,46,.538)
 d.clip('box-close',2.199,-17.009,-.095,.653,.369,.017,.699)
 d.clip('cloth-rub',2.441,-22.361,.314,.711,.481,rev=True)
 d.put('storm','other side',4.431,band(rainfall(5.574),137,1437),-27.31,.14,.482,attack=.067)
 d.clip('door-wood-open',4.944,-17.281,.079,1.319,.417,.081,1.482,rev=True)
 d.clip('box-close',6.053,-15.479,.088,.727,.37,.02,.713)
 squeal(4.417,2.249,227,.432,-16.341,-.231)
 d.hit(6.593,-17.381,62,.317)
 d.clip('leather-rub',6.924,-16.976,-.192,.767,.357)
 squeal(7.44,1.847,314,.246,-20.861,.231)
 d.clip('chair-sit',7.582,-18.571,.127,.681,.449,.0,1.478,rev=True)
 d.clip('chair-sit',9.969,-11.246,.053,.929,.207,.017,1.29)
 d.clip('leather-rub',10.091,-17.297,-.247,.932,.096)
 d.hit(10.226,-11.571,46,.739)
 for at,n in [(.011,0),(134/30,0),(6.733,1),(10.359,2)]:
  d.put('circuit','shutter',at,click(1317),-17.127,.234,.374)
  d.put('circuit','shutter return',at+.074,click(646),-22.127,-.091,.237)
  if n:
   y=sec(.281)
   sig=np.sin(TAU*702*y)+.326*np.sin(TAU*1415*y)
   d.put('circuit','register',at+.034,sig,-19.91,.019,.374,attack=.004,release=.174)
 s('cb',-.117,29,4.746,-23.17,rv=.681,atk=.613)
 s('va',-.017,55,3.617,-27.615,rv=.731,atk=.763)
 s('vnT',1.29,65,3.03,-28.733,rv=.734,atk=.917)
 d.note(2.247,65,2.64,-24.317,-.34,'felt',.744)
 s('vc',4.186,48,2.417,-24.639,rv=.778,atk=.527)
 s('cb',4.543,28,2.339,-24.651,rv=.744,atk=.427)
 s('vnT',6.812,64,3.019,-26.678,.327,.893,atk=1.793)
 s('bow',6.847,0,2.846,-24.382,-.287,.731,rev=True)
 s('cb',7.716,32,2.034,-21.83,rv=.792,atk=1.479)
 s('va',8.013,56,1.922,-23.916,rv=.643,atk=1.817)
 d.duck('score',9.664,10.613,-18,.129)
 d.duck('storm',9.742,10.828,-19,.147)
 # Pull away to the room itself. The buzz is gone and just one drop answers.
 d.chord(10.724,[36,55,61,64],2.236,-21.719,.071,kind='felt',rv=.694)
 s('hp',11.849,72,1.396,-24.63,.287,.719)
 s('hp',12.273,68,1.098,-24.842,-.117,.672)
 s('vc',10.658,36,2.543,-23.416,.076,.589,atk=.49,rel=.639)
 d.clip('bar-tap-knock',13.071,-20.53,-.336,.821,.41,.018,.711,hi=3817)
 d.finish(.326)
def escape():
 d=Desk('escape',390/30)
 from orchestra import Seat
 s=Seat(d,877)
 def sting(t,speed,pitchbend=0):
  for i,(degree,frac) in enumerate([(35,.0),(39,.36),(42,.495),(46,.77)]):
   at=t+frac*speed
   m=degree+pitchbend
   d.note(at,m,.417*speed,-16.027-i*.685,0,'bass',.084)
   s('vcP',at+.017,m+12,.381*speed,-18.341,-.166,.34)
   d.put('kit','rim',at+.006,click(1154 if i%2==0 else 829),-23.917,.299,.184)
   if i==0:d.put('kit','kick',at,thud(.291,68,171),-20.13,0.,.013)
   else:d.put('kit','snare',at+.009,snare(.213),-29.16,.09,.16)
   d.put('kit','brush',at+.113*speed,cym(.212),-31.711,.306,.239)
  d.chord(t+.019,[51+pitchbend,58+pitchbend,61+pitchbend,66+pitchbend],.604,-22.53,.009,.22,'key')
  for j,m in enumerate([74,73,70,66]):
   a=t+speed*[.291,.449,.593,.844][j]
   s('cl',a,m+pitchbend,speed*(.241 if j!=3 else .354),-22.35-.614*j,pan=-.184,rv=.273,atk=.015,rel=.119)
   s('hp',a+.016,m+pitchbend+12,.794,-25.48,.312,.26)
 sting(.0,1.647)
 d.clip('glass-set-down',-.02,-12.087,-.216,.988,.236,track='loop')
 d.clip('bar-tap-knock',.324,-22.331,.275,1.219,.206,.0,.361)
 d.clip('collection-unlock',-.102,-26.99,.27,1.239,.351,.0,.817)
 d.whoosh(1.258,.731,-14.312,lo=183,hi=3151,c=357,tonal=.062,pan=-.373)
 def openclose(t,n,i):
  d.clip('metal-on-wood-a',t-.011,-16.316,.217*(1-2*(i%2)),.931+.129*i,.241,.0,.538)
  if i==1:
   d.clip('chain-clink-b',t+.072,-17.23,-.296,.741,.146,.0,.657)
   d.clip('box-close',t+.005,-15.11,.157,1.358,.359,.041,.688)
  elif i==2:
   d.clip('box-close',t+.029,-14.051,-.341,.951,.136,.0,.349)
   y=sec(.811)
   d.put('cold','cold air',t+.08,band(noise(y),1259,11829)*np.exp(-2.39*y),-15.398,.21,.389,attack=.087,release=.32)
   d.bell(t+.136,96,-24.731,.045,.559)
  d.clip('door-wood-open',t+n*.089,-14.591,-.123*(1-2*(i%2)),1.123+.189*i,.264,.046,min(1.426,.549*n))
  d.clip('cafe-door-enter',t+.168*n,-19.34,.227,1.24+.103*i,.417,.632,1.587)
  d.whoosh(t+.594*n,n*.53,-14.289,lo=76,hi=2462,c=281,tonal=.084,pan=.191)
  d.hit(t+n*.791,-15.578,66+3*i,.497-.062*i)
  d.clip('glass-set-down',t+n*.798,-13.76,-.261,1.033+.06*i,.196,.013,.552,track='loop')
 for i,(at,n,g) in enumerate([(55/30,81/30,1),(136/30,57/30,3),(193/30,48/30,5)]):
  openclose(at,n,i)
  sting(at+.031,.886*n,g)
 d.clip('metal-on-wood-a',8.019,-15.137,.231,.746,.295,.0,.606)
 d.clip('door-wood-open',8.135,-13.221,.138,.918,.37,.0,1.242)
 d.clip('cafe-door-enter',8.409,-16.331,-.198,.907,.414,.614,2.017)
 d.clip('city-night-bed',8.14,-19.17,.087,.941,.171,.717,5.974,attack=.624,track='avenue')
 d.put('avenue','wet city',8.363,rainfall(4.95),-27.361,-.167,.311,attack=.426,release=.42)
 d.whoosh(9.117,1.06,-20.416,lo=163,hi=5134,c=263,tonal=.014,pan=.17)
 d.clip('chair-sit',10.331,-13.394,.193,.827,.137,.009,1.421,rev=True)
 d.clip('leather-rub',10.678,-17.09,.276,.911,.37)
 d.hit(11.327,-14.631,81,.317)
 d.clip('glass-set-down',11.296,-13.98,-.26,1.175,.251)
 # The last attempt accelerates into the review. Answer the chromatic
 # F-sharp on G when the last line lands, leaving the whole decay in shot.
 sting(11.233,.871)
 d.chord(12.109,[39,55,58,63,70],.537,-21.014,.009,.23,'key',.21)
 d.put('kit','tap out',12.099,click(1259),-19.64,.17,.19)
 s('vcP',12.096,39,.681,-16.118,.02,.291)
 s('cl',12.111,67,.371,-23.53,-.112,.185,atk=.013,rel=.168)
 d.duck('avenue',12.167,14.,-8.46,.318)
 d.finish(.357)
def quick():
 d=Desk('quick',270/30)
 from orchestra import Seat
 s=Seat(d,87)
 def shunt(t):
  for i in range(7):
   a=t+.042*i
   d.put('paper','thermal feed',a,click(800+260*i),-19.037+.694*math.cos(i),-.17,.172)
   d.put('paper','roller',a+.006,thud(.062,109,287),-19.871,-.082,.214)
  u=sec(.357)
  d.put('paper','glide',t,np.sin(TAU*(u*643+u*u*486)+.337*np.sin(TAU*u*23.41))+.554*band(noise(u),418,1168),-25.53,-.11,.233,attack=.06,release=.092)
  d.clip('card-deal',t+.053,-18.288,-.164,.893,.13,.011,.371)
 shunt(.027)
 shunt(6.764)
 d.clip('glass-set-down',.718,-18.71,.361,.806,.136,.065,.496)
 d.clip('cloth-rub',1.194,-21.186,-.191,.738,.281,.019,.667)
 d.clip('chain-clink-b',1.919,-19.076,.41,.817,.383,.019,.481)
 d.clip('card-flip',2.171,-13.94,-.18,.643,.281,.071,.579)
 d.clip('card-play',6.564,-10.144,-.049,.962,.148,.013,.649)
 d.hit(6.672,-14.192,93,.293)
 # Relaxed brushed jazz. Twice through the upper line before it breaks off.
 for j,(at,root,ch) in enumerate([(-.011,38,[53,57,60,64,69]),(1.914,43,[55,59,62,65,69]),(3.94,36,[52,55,59,62,67]),(5.984,33,[55,58,61,64,69])]):
  d.chord(at,ch,1.678,-22.146,.012,.19,'key',.296)
  for k in range(4):
   h=at+.486*k
   if h>6.342:break
   d.note(h,[root,root+7,root+12,root+9][k],.448,-14.566-1.081*(k%2),.023,'bass',.136)
   d.put('kit','brush',h+.017,snare(.354),-30.61+1.34*(k%2),.113,.14)
   d.put('kit','feather',h+.315,cym(.271),-30.784,-.263,.17)
  line=[[72,69,65,64,57],[74,71,69,67,62],[76,74,71,67,62],[73,75,76,75,73]][j]
  for i,m in enumerate(line):
   h=at+[.136,.314,.744,1.174,1.644][i]
   if h>6.531:break
   d.note(h,m,.624,-22.45-i*.261,-.274+.089*i,'felt',.344)
   s('hp',h,m+12,.769,-27.991,.114,.417)
  if j<3:s('cl',at+1.077,ch[3],.761,-24.189,-.13,.411,atk=.051)
 for i,at in enumerate([2.287,3.412,4.466,5.51,6.463]):
  d.whoosh(at,.674,-22.881,hi=7191,lo=732,c=698,tonal=.111,pan=(-1)**i*.429)
  if i%2==0:
   d.bell(at+.033,87, -22.716,-.129,.637)
   d.bell(at+.186,91, -25.916,.187,.719)
  else:d.clip('city-night-bed',at-.08,-24.764,.179,.941,.29,.611,1.329,attack=.093,release=.17,track='outside')
 for i in range(11):
  t=2.449+.369*i
  d.put('outside','watch',t,click(1537 if i%2 else 981),-26.118+.591*i,.227*(-1)**i,.128)
 d.duck('score',6.679,9.,-36,.107)
 d.duck('kit',6.626,9.,-36,.077)
 # Original phone alert, with the rattle of the handset on the felt.
 for j in range(3):
  h=7.106+.681*j
  for i,m in enumerate([83,88,83]):
   u=sec(.144)
   a=pitch(m)*TAU*u
   x=np.sin(a)+.417*np.sin(a*2.003)+.211*np.sin(a*3.01)+.128*band(noise(u),713,4211)
   d.put('work','alarm',h+.136*i,x,-17.317-i*.849,.19,.067,attack=.009,release=.046)
  u=sec(.493)
  y=2*np.tanh(1.365*np.sin(TAU*147*u))+.716*band(noise(u),130,2719)
  d.put('work','vibrate',h,y*(.32+.66*np.sin(13.74*u)**2),-18.124,.087,.056,attack=.035,release=.114)
 d.finish(.064)
def invite():
 d=Desk('invite',510/30)
 from orchestra import Seat
 s=Seat(d,8817)
 # Two four-bar voices play the same figure a fifth apart as the invitation travels.
 for j,(at,root,ch) in enumerate([(0.,38,[53,57,60,64]),(2.163,43,[53,59,62,67]),(4.327,36,[52,55,59,64]),(6.485,45,[52,55,61,64]),(8.647,38,[53,57,60,65]),(10.81,41,[53,57,60,64]),(12.974,43,[53,59,62,69]),(15.137,36,[52,55,59,62])]):
  d.note(at,root,1.238,-16.112,0,'bass',.137)
  s('vcP',at+.029,root+12,.881,-20.724,.267,.347)
  d.chord(at+.021,ch,1.37,-24.02,.017,.213,'felt',.351)
  rhythm=[.023,.447,.81,1.183,1.627,1.883]
  for i,t0 in enumerate(rhythm):
   h=at+t0
   if h>16.713:break
   d.put('kit','knitting',h,cym(.143 if i%2 else .274),-34.73+(i%2)*1.7,.257,.145)
   d.put('kit','ratchet',h+.033,click(621+159*(i%3)),-24.186-2.1*(i%2),-.118,.266)
   if i in [2,4] and j<7:d.note(h,root+[0,0,12,0,7][i],.407,-19.484,.041,'bass',.113)
  for i,m in enumerate(([69,65,64,72],[67,71,69,65],[67,71,74,76],[76,73,69,67])[j%4]):
   h=at+[.193,.714,1.123,1.741][i]
   if h>16.551:break
   s('hp',h,m,.967,-21.716+i*.411,-.366 if j<3 else .296,.469)
   if j%2:
    s('cl',h+.027,m-12,.469,-23.446,.183,.474,atk=.016)
   elif i in (1,3):s('vnP',h,m-12,.713,-24.144,-.211,.314)
  if j in (0,4,7):
   s.arp(at+.186,.089,[ch[0],ch[1],ch[2],ch[3],ch[1]+12],-24.623,.914,'hp',.237,.326)
 d.clip('chain-clink-b',-.109,-18.887,.127,1.017,.373,.0,.799)
 d.clip('metal-on-wood-a',.807,-13.241,-.236,1.19,.157,.024,.518)
 d.clip('box-close',1.543,-16.97,.083,1.315,.173,.0,.688)
 d.hit(1.573,-19.81,81,.247)
 for t,n,f in [(.733,9,-1),(1.785,9,1),(2.43,9,-1),(4.797,14,1),(5.567,7,-1),(7.308,12,1),(12.17,12,-1)]:
  for j in range(n):
   d.put('press','stepping motor',t+.061*j,click(948+116*(j%3)),-28.576+2.311*math.cos(j*2.782),f*.387*(1.-j/n),.238)
 d.whoosh(2.592,.781,-17.61,lo=211,hi=3841,pan=.413,tonal=.057)
 d.clip('box-close',2.895,-13.03,-.116,.82,.327,.056,.676)
 d.hit(2.968,-12.239,57,.617)
 d.bell(3.117,85,-21.701,.136,1.617)
 d.clip('cloth-rub',3.237,-23.011,-.313,.841,.163)
 d.clip('card-deal',4.341,-16.727,-.264,.69,.239)
 d.whoosh(5.298,1.273,-15.74,lo=164,hi=3173,pan=-.153,tonal=.082)
 d.clip('card-flip',5.351,-14.739,.134,.93,.376,rev=True)
 d.clip('card-play',6.197,-13.117,.223,.97,.216)
 d.clip('bar-tap-knock',6.481,-16.733,-.132,1.13,.164,.01,.48)
 d.hit(6.494,-18.693,92,.273)
 d.bell(6.588,81,-21.992,.04)
 d.clip('card-clear',7.214,-17.844,.243,1.239,.181,track='cards')
 for i in range(7):
  d.clip('card-deal',7.341+i*.176,-24.64+.559*i,(i-3)*.167,1.014+.036*i,.237,.0,.424,track='cards')
  d.bell(7.996+.191*i,[74,76,77,81,84,88,89][i],-28.419+.309*i,.133*(i-3),1.123)
 d.clip('collection-unlock',8.098,-22.317,.13,1.036,.271,.0,1.93,track='cards')
 d.clip('card-shuffle',10.719,-16.119,.214,1.32,.271,.0,.716)
 d.whoosh(11.576,.848,-18.773,lo=448,hi=8176,pan=-.382,tonal=.078)
 d.clip('card-play',11.844,-13.569,-.331,.817,.163)
 d.clip('chain-clink-b',12.441,-20.17,.149,1.213,.384)
 d.clip('box-close',13.489,-16.891,.083,1.261,.261,.0,.426,rev=True)
 d.clip('metal-on-wood-a',13.786,-13.452,.051,.953,.273,.0,.47)
 d.hit(13.833,-15.93,79,.471)
 d.chord(16.198,[36,55,59,62,64],1.13,-23.414,.013,.193,'felt',.331)
 d.finish(.253)
def dialogue(d,cast,tail=.252,voice_trim=0,duck=-5.9):
 # Keep the exact music and foley edit for the international no-dialogue cut.
 import copy
 alt=copy.deepcopy(d)
 alt.name+='_fx'
 state=copy.deepcopy(rng.bit_generator.state)
 alt.finish(tail)
 del alt
 rng.bit_generator.state=state
 marks=[]
 for t,name,words,pan,rv,gain in cast:
  path=ROOT/'assets/voice'/(name+'.wav')
  data,rate=sf.read(str(path))
  x=signal.resample_poly(data,SR,rate,axis=0)
  x=band(x,90.,15976.,2)
  # Isolate the sibilants and soften the passes with the highest energy.
  edge=band(x,5960,10600)
  mean=signal.oaconvolve(np.abs(edge),np.ones(394)/394,'same')
  x-=edge*np.clip((mean/(np.std(edge)+1e-9)-1.03)*.24,0,.49)
  x+=.15*band(x,2173.,4373.)
  x=np.tanh(x/(np.std(x)+.00001)*.237)
  end=t+len(x)/SR
  for key in list(d.layers.keys()):
   if key not in ['voice','room']:d.duck(key,t+.027,end-.123,duck if key in ('score','music') else duck*.62,.194)
  d.put('voice',name,t,x,-7.823+voice_trim+gain,pan,rv,.002,.034,meta={'language':'en','phrase':words})
  marks.append({'line':words,'start':round(t,4),'end':round(end,4),'source':name})
 (AUDIO/(d.name+'-words.json')).write_text(json.dumps(marks,indent=2,ensure_ascii=False),encoding='utf8')
 d.finish(tail)
def idle():
 d=Desk('idle',390/30)
 from orchestra import Seat
 s=Seat(d)
 # The first ticking here becomes the hi-hat in the four exchanges.
 for k0 in range(5):
  t=.071+.206*k0
  d.put('escapement','fork',t,click(1731-67*k0),-17.179+1.084*k0,.087*(k0-2),.29)
  d.put('escapement','spring',t+.021,click(776+132*(k0%2)),-23.051,0,.341)
 d.clip('metal-on-wood-a',.777,-15.03,.171,1.423,.247,.038,.441)
 d.hit(.897,-14.139,67,.438)
 d.bell(.929,93,-19.113,.253,1.276)
 d.whoosh(1.443,.821,-15.542,lo=111,hi=3237,c=371,pan=-.279)
 d.clip('chair-sit',1.343,-19.69,.066,1.118,.173,.064,.735)
 for j,(at,bs,ch,lead) in enumerate([(1.818,38,[53,57,60,64],[69,72,74,77]),(3.918,43,[53,59,64,68],[74,68,67,65]),(6.063,36,[52,55,59,62],[72,71,67,62]),(8.121,33,[49,55,58,64],[69,67,70,73]),(10.312,38,[53,57,60,64],[77,76,72,69])]):
  s('vcP',at,bs+12,.639,-15.341,.071,.227)
  d.note(at,bs,.916,-15.71,-.037,'bass',.137)
  d.chord(at+.021,ch,1.351 if j==2 else .842,-23.261,.017,.146,kind='felt')
  if j==2:s('fl',at+.218,79,1.519,-24.073,.278,.416,atk=.16)
  for i,m in enumerate(lead):
   u=at+.513*i
   d.put('escapement','tick',u,click(711+114*(i%2)),-24.224+i*.851,-.146,.184)
   if i>0:
    s('vnP',u,m,.493,-22.492+(i%2),-.231,.336)
    if i==2:d.note(u,bs+7,.599,-20.414,.064,'bass')
   if j!=3 and i<3:s('hp',u+.351,m,.6,-23.93,.282,.36)
   d.put('kit','swing',u+.173,cym(.21),-31.643,.208,.293)
   if j==4:
    s('cl',u+.103,m-12,.573,-23.436+i*.87,.239,.354)
  if j==1:s('vcSp',at+.278,46,.763,-22.103,.367,.439)
 for j,at in enumerate([2.1333,4.2333,6.4,8.4]):
  side=.353*((j%2)*2-1)
  d.clip('card-deal',at-.034,-18.954+.341*j,side,1.061-.043*j,.161,.039,.533,track='hands')
  d.whoosh(at+.143,.363,-22.04 if j<3 else -14.437,lo=117,hi=9072,c=943,tonal=.028,pan=side)
  d.clip('card-play',at+.182,-15.846+.904*j,-side*.48,1.251-.091*j,.135,.0,.479,track='paper')
  if j>0:d.clip('cloth-rub',at-.231,-24.491,side,1.624,.236,.031,.736)
  if j==2:d.bell(at+.16,88,-25.251,.183,1.863)
 d.clip('bar-tap-knock',8.616,-9.79,.053,.947,.277,.011,.351)
 d.hit(8.696,-13.861,76,.226)
 d.put('kit','brush off',10.288,snare(.38),-24.287,.264,.245)
 d.chord(12.218,[38,53,57,64,69],.692,-18.901,.011,.171,kind='pluck',rv=.393)
 s('gl',12.266,86,.9,-24.24,-.314,.432)
 cast=[(2.546,'vanessa-af_heart-0','Need a little hint?',-.054,.086,.0),(4.647,'scarlett-af_aoede-0',"Just don’t expect a hint.",.076,.074,.34),(6.763,'victoria-af_nicole-0','Take your time.',-.071,.129,.92),(8.831,'vanessa-af_heart-1','Even I’m getting impatient!',.048,.081,.363)]
 dialogue(d,cast,.117,duck=-6.31)
def demand():
 d=Desk('demand',360/30)
 from orchestra import Seat
 s=Seat(d)
 # A departing trio, a room going quiet, and a reply from the floor.
 d.clip('card-clear',-.129,-11.47,.083,.94,.29,.0,.738,track='stock')
 for i in range(13):
  d.clip('card-deal',.237+i*.043,-22.846+.414*i,.363*math.cos(i*.639),1.691-.044*i,.327,.073,.254,track='stock')
 d.whoosh(.868,.657,-15.92,lo=338,hi=4636,c=969,tonal=.057,pan=-.263)
 d.clip('card-play',.945,-11.5,.07,1.09,.221)
 d.hit(1.078,-12.317,67,.679)
 for i in range(3):
  t=.944+i*.196
  d.put('lamps','relay',t,click(916-159*i),-13.087-i*.647,(i-1)*.41,.448)
  d.put('lamps','fixture',t+.026,click(432-57*i),-19.842,.179*(i-1),.531)
 s.arp(.036,.108,[76,72,71,67,64,60,55,52,50],-20.689,.987,'hp',.512,.377)
 s('vcSp',.015,40,1.174,-13.357,.142,.285)
 s('cb',.07,28,1.38,-18.113,.031,.27,atk=.027)
 s('vnT',1.241,71,2.725,-25.58,-.377,.61,atk=.316)
 d.clip('cloth-rub',1.75,-21.121,.123,1.397,.236,.0,.519)
 d.clip('card-deal',2.148,-14.516,-.221,.673,.447,.039,.714)
 d.put('floor','paper grain',2.256,sweep(.792,lo=667,hi=9468,peak=.334,c=1198,tonal=.029),-17.334,.236,.341)
 d.clip('put-on-table-a',2.82,-18.648,.129,1.313,.338,.031,.47,track='floor')
 s('hp',2.263,40,1.716,-14.63,.071,.391)
 s('vn',2.774,67,1.211,-20.135,.339,.576,atk=.37)
 s.arp(3.09,.097,[47,52,55,59,62,66,67,71,76],-26.343,1.529,'hp',.736,.441)
 d.whoosh(3.811,.913,-14.831,hi=6419,c=874,lo=191,tonal=.131)
 d.clip('card-flip',3.554,-14.726,-.138,.783,.491)
 d.bell(4.015,83,-22.64,.291,d=2.036)
 for i,(at,ch,lead) in enumerate([(3.917,[28,40,55,59,66],76),(5.775,[31,47,55,62,71],79),(7.416,[29,45,57,60,64],77),(8.831,[35,42,51,57,63],75),(10.164,[28,47,54,59,67],76)]):
  s.pad(at,2.107 if i<2 else 1.66 if i<4 else 1.197,ch,pk=-20.913 if i<2 else -17.441,horn=i==2)
  s('hp',at+.028,lead,1.52,-23.721 if i<2 else -18.399,-.334,.534)
  if i<2:
   d.note(at+.103,ch[0],1.561,-23.18,.02,'bass',.154)
  else:
   d.hit(at,-15.993+1.129*(i-2),51,.761)
   s.arp(at+.123,.143,[ch[1],ch[2],ch[3],ch[4],lead],-23.59,.97,'hp',.523,.416)
 d.whoosh(7.477,.991,-12.729,lo=67,hi=3471,peak=.683,c=249)
 d.clip('cloth-rub',7.265,-15.873,-.276,.746,.274,.162,.924)
 d.clip('cafe-door-enter',7.413,-15.826,.287,1.12,.431,.0,.997)
 d.bell(7.833,83,-15.517,.11,2.437)
 for i in [0,1]:
  at=8.241+.446*i;f=i*2-1
  d.whoosh(at+.367,.68,-17.117,lo=329,hi=7792,c=519,pan=f*.419)
  d.clip('metal-on-wood-a',at+.576,-10.698,f*.339,1.134-.166*i,.429,.05,.656)
  d.put('label','detent',at+.745,click(837+114*i),-16.329,f*.371,.399)
 s('gl',9.523,83,1.846,-18.173,.213,.559)
 d.note(10.807,40,.886,-19.033,-.139,'felt',.321)
 d.clip('box-close',11.273,-16.637,.013,1.317,.273,.023,.381)
 d.chord(11.316,[40,59,64,67],.546,-26.379,.011,.149,'felt',.374)
 cast=[(4.281,'vanessa-af_heart-3','I’ll agree to any one request you make.',.026,.145,.14)]
 dialogue(d,cast,.471,duck=-5.417)
def encore():
 d=Desk('encore',450/30)
 from orchestra import Seat
 s=Seat(d)
 d.clip('leather-rub',-.154,-19.774,-.164,1.111,.217,.0,.473)
 d.clip('card-flip',.443,-14.862,.157,.784,.267,.011,.637)
 d.whoosh(.841,.584,-17.081,lo=341,hi=6327,c=684,tonal=.037,pan=.116)
 d.clip('card-play',.913,-11.731,-.133,.949,.197,.0,.391)
 d.clip('bar-tap-knock',1.019,-15.564,.267,1.317,.193,.01,.295)
 d.hit(1.097,-15.059,68,.513)
 d.clip('cloth-rub',2.807,-20.731,-.398,.874,.286)
 d.whoosh(3.38,.811,-15.843,lo=179,hi=5266,c=181,pan=-.328)
 d.clip('card-flip',3.274,-16.817,-.287,.898,.297,rev=True)
 d.clip('chain-clink-b',3.546,-24.941,-.398,1.185,.286)
 d.clip('card-deal',3.521,-16.818,.417,.682,.297)
 d.clip('metal-on-wood-a',4.098,-15.552,.213,1.021,.297,.04,.49)
 d.clip('leather-rub',4.92,-22.059,.27,1.347,.22,.02,.784)
 d.whoosh(5.457,.531,-14.352,lo=311,hi=6747,pan=.137)
 d.clip('box-close',5.521,-11.983,.064,.823,.357,.0,.611)
 d.clip('card-challenge',5.595,-21.737,.137,.989,.151,.0,.406)
 d.hit(5.669,-9.31,49,.746)
 d.clip('card-clear',7.261,-19.354,-.157,.976,.217)
 for f in [-1,1]:
  d.clip('cloth-rub',7.534+.048*f,-17.836,.487*f,.667+.09*f,.413,.039,.841)
  d.clip('chain-clink-b',7.971+.13*f,-20.51,.411*f,.773+.089*f,.399,.0,.79)
 for j in range(25):
  v=j/24
  d.put('crown','gold leaf',8.079+v*1.497,click(663+836*v),-24.539-3*math.cos(j),math.sin(4.71*j)*.503,.521)
 for n in range(5):
  d.clip('card-deal',8.341+n*.233,-25.137+n*.906,(n-2)*.164,1.391-n*.077,.312,.0,.499,rev=n%2==0)
 d.whoosh(9.337,1.632,-15.64,lo=134,hi=4236,c=293,tonal=.091)
 d.hit(9.511,-12.478,43,.882)
 d.bell(9.671,81,-19.135,.367,1.875)
 for j in range(7):
  d.put('crown','pawl',10.493+.107*j,click(1619-83*j),-23.321+1.046*j,.329,.24)
 d.clip('metal-on-wood-a',11.187,-12.87,.286,.944,.316,.031,.572)
 d.hit(11.311,-14.701,73,.361)
 d.clip('box-close',14.093,-17.55,-.157,1.391,.327,.015,.471)
 # Quintet waltz in D minor, interrupted by the seal, expanding into a full section.
 for j,(base,tones) in enumerate([(38,[53,57,64,69]),(43,[53,59,62,65]),(36,[52,55,62,67]),(33,[52,55,61,70])]):
  at=.046+1.471*j
  s('vcP',at,base+12,.793,-16.614,.117,.293)
  d.note(at,base,.921,-17.533,.017,'bass',.18)
  d.chord(at+.033,tones,1.553,-23.513,.018,.179,'felt',.34)
  for k0 in [1,2]:
   pos=at+.478*k0
   s('vnP',pos,tones[2],.416,-21.215,-.353,.332)
   s('vnP',pos+.018,tones[3],.47,-23.253,.277,.471)
   s('hp',pos+.219,tones[3]+5,.93,-23.846,.381,.521)
   d.put('kit','brush',pos,cym(.206),-31.713,.368,.171)
  s('cl',at+.186,tones[1]+12,.614,-22.779,-.343,.51)
 s('roll',4.503,0,1.131,-27.661,.201,.327,shape=[(0,.063),(.92,1.),(1,.09)])
 s('cb',5.655,26,2.671,-17.23,.078,.421)
 s('vc',6.12,45,1.826,-23.35,.311,.627)
 s('vnT',6.397,65,2.61,-23.071,-.383,.713,atk=.803)
 for at,ch,v0,loud in [(7.627,[29,41,53,60,69],1.971,-17.531),(9.362,[33,40,55,61,69],1.559,-18.004),(11.306,[38,45,53,64,69],1.447,-17.419),(12.594,[29,48,53,65,72],1.037,-19.127),(13.481,[26,45,53,64,74],.873,-16.219)]:
  s.pad(at,v0,ch,pk=loud,shape=[(0,.24),(.341,1.),(.863,.764),(1,.279)],horn=at>11.)
  s.arp(at+.117,.109 if at<13.4 else .089,[ch[1],ch[2],ch[3],ch[4],ch[2]+24],-22.629,1.478 if at<13.4 else .76,'hp',.46,.337)
  if at>11.:
   s('vcSp',at,ch[1],.663,-19.406,.334,.361)
   s('bd',at+.009,0,.76,-16.566,.0,.217)
 s('cym',9.227,0,2.386,-26.277,-.084,.386)
 s('gl',11.326,86,2.783,-18.827,.321,.577)
 s('gl',13.605,93,.962,-23.318,-.274,.473)
 d.note(13.989,74,.711,-23.464,.183,'felt',.471)
 s.cinema()
 cast=[(1.536,'vanessa-af_heart-2','Rematch tomorrow?',-.113,.083,.12),(3.759,'vanessa-af_heart-4','I brought my sister.',-.047,.099,.13),(6.414,'scarlett-af_aoede-1','You know, we have a friend.',.104,.097,.383),(9.507,'victoria-af_nicole-1','Victoria.',-.037,.153,1.144),(10.899,'scarlett-af_aoede-2','She’s never lost.',.093,.073,.217)]
 dialogue(d,cast,.484,duck=-6.582)
if __name__=='__main__':
 for name in sys.argv[1:]:
  globals()[name]()
