"""19 • The Last Turn. The street mix is computed from the camera's recorded position.
Both landscape and portrait versions have their own spatial mix, including a doppler and tyre pass.
"""
from score import *
from orchestra import Seat
import hashlib
DIR=ROOT/'play'/'source'/'sound'
DIR.mkdir(exist_ok=True)
MOTION=ROOT/'play'/'capture'
def loop(x,s=.297):
 n=round(s*SR)
 g=smooth(np.arange(n),0,n)
 if x.ndim>1:g=g[:,None]
 return np.concatenate([x[-n:]*(1-g)+x[:n]*g,x[n:-n]],axis=0)
def emit(key,x,level=-3):
 x=norm(x)*db(level)
 sf.write(DIR/(key+'.wav'),x,SR,subtype='PCM_16')
def heel(tread,i=0):
 # heel and toe contact excite two linked resonances. Water is thrown outwards
 # with an uneven, higher slap; the parquet has a longer low wooden decay.
 rand=np.random.default_rng(801+17*i)
 t=sec(.497)
 damp=tread==0
 wood=tread==2
 m=rand.uniform(.91,1.105)
 f=(144.1 if not wood else 101.42)*m
 def sound(start,splash,k):
  v=t-start
  x=np.maximum(0.,v)
  wave=rand.standard_normal(t.size)
  grain=band(wave,226,2116 if not wood else 1642,2)
  echo=band(wave,67,363,2)
  press=(.76*np.sin(TAU*(x*f*k+.41*(1.-np.exp(-81*x))))+.31*np.sin(TAU*x*(f*1.871+9.1)))
  press*=np.exp(-x*(42 if wood else 66))
  leather=grain*np.exp(-x*53)*1.86
  tap=norm(band(wave,1591,7872,2))*np.exp(-x*93)*.63
  openair=norm(echo)*np.exp(-x*27)
  base=(press+leather+.7*openair+tap)*smooth(v,.0,.002)
  if splash>0:
   hiss=band(rand.standard_normal(len(x)),2712,15931)
   base+=hiss*(.6*smooth(x,.0,.03)*np.exp(-x*29)+np.exp(-x*61))*.301*splash*smooth(v,0,.004)
   for j in range(14):
    u=np.maximum(0,v-rand.uniform(.018,.115))
    base+=.26*splash*np.sin(TAU*u*rand.uniform(2173,6701)*(1.+u*2.811))*np.exp(-u*237)*rand.uniform(.16,.726)
  return base
 x=sound(.009,.63 if damp else .0,.87)
 x+=sound(.083+rand.uniform(-.012,.011),1.16 if damp else .068,1.341)*.436
 if wood:x+=.126*np.sin(TAU*t*228*m)*np.exp(-t*17.93)*smooth(t,.06,.074)
 x+=.046*band(rand.standard_normal(t.shape),612,5123)*smooth(t,.013,.064)*(1-smooth(t,.068,.245))
 return norm(band(x,57,14511 if damp else 6316))
def motor(k,dur=6.93):
 # A V8 in a constant gear; smooth tread roar, textured water and induction noise.
 t=sec(dur+.37)
 rand=np.random.default_rng(k*17+39)
 f=4.*rand.uniform(23.4,30.7)
 phase=TAU*f*(t+.0014*np.sin(t*5.16)+.0017*np.sin(t*2.318+1.364*k))
 cylinders=sum(a*np.sin(phase*n+.419*k*n)for n,a in [(.5,.19),(1,.414),(1.5,.171),(2,.451),(3,.094),(4,.129),(5,.049),(7,.016),(9,.011)])
 gravel=norm(band(rand.standard_normal(len(t)),71,561))*.831
 gravel+=norm(band(rand.standard_normal(len(t)),311,1797))*.68
 rough=norm(band(rand.standard_normal(len(t)),1394,10017))
 puddles=(1.+.16*np.sin(TAU*t*.77)+.26*np.sin(TAU*t*1.44))
 air=.47*rough*puddles+.271*gravel
 power=cylinders*.293+gravel*.394
 return loop(np.stack([power,air],1),.37)
def rainbed():
 wave=[]
 for i in range(2):
  t=sec(7.61)
  x=band(noise(t),527,8277)*.173
  x+=band(noise(t),111,2366)*.487
  x+=band(noise(t),79,238)*.38
  for k in range(162):
   j=int(rng.uniform(0.,7.331)*SR)
   u=sec(.169)
   base=rng.uniform(719,2793)
   droplet=(np.sin(TAU*base*u*(1+.34*np.sin(17*u)))*np.exp(-u*rng.uniform(117.,300.))+.84*band(noise(u),1651,10473)*np.exp(-u*111))*smooth(u,.0,.0031)
   x[j:j+len(u)]+=droplet*rng.uniform(.023,.136)
  wave.append(x)
 return loop(np.stack(wave,axis=1),.343)
def orchestra(d):
 s=Seat(d,1657)
 rise=[(0,.14),(.26,.297),(.682,.78),(.902,1.),(1.,.57)]
 swell=[(.0,.6),(.21,.924),(.387,1.),(.76,.862),(1.,.34)]
 glow=[(.0,.98),(.28,.851),(.77,.461),(1.,.01)]
 # A two-note call in the glass, then the seven pairs tip away from the facade.
 s('hp',-.021,48,2.56,-19.16,-.171,.63)
 s('hp',.131,63,2.14,-19.8,.19,.539)
 s('gl',.294,79,3.181,-28.,.241,.756)
 s('vc',.696,43,2.901,-26.,.329,.624,shape=rise)
 s('cb',.267,36,3.637,-26.7,-.281,.617,shape=rise)
 s('vnT',1.441,67,2.391,-27.51,-.486,.786,atk=.476,shape=rise)
 s('va',1.807,62,2.127,-26.84,.247,.491,shape=rise)
 s('roll',1.364,0,1.847,-23.12,.09,.574,offset=0.,shape=rise)
 s('vcP',2.866,48,1.64,-17.71,.281,.563)
 s('bd',2.862,0,2.,-20.56,.01,.397)
 for i,(m,n) in enumerate([(48,55),(60,63),(62,67),(70,72),(74,75),(79,82),(84,86)]):
  for j,nt in enumerate([m,n]):
   t=2.851+i*.314+j*.234
   s('hp',t,nt,1.289,-21.+.438*i,pan=(-1 if j==0 else 1)*(.121+.076*i),rv=.749)
   if i>2:s('gl',t+.046,nt+12,1.437,-36.+1.1*i,pan=(-1 if j==0 else 1)*.381,rv=.629)
 for i,(at,duration,ch,pk,slope,horn) in enumerate([
 (2.64,2.435,[36,43,51,62,67],-21.86,rise,False),
 (4.837,1.453,[32,44,55,63,70],-21.33,swell,False),
 (6.051,1.317,[34,46,53,62,69],-19.51,rise,True),
 (7.14,2.725,[39,46,58,67,74],-17.24,swell,True),
 (9.63,1.443,[34,41,53,62,72],-20.13,swell,False),
 (10.844,1.461,[32,44,55,63,70],-20.63,swell,False),
 (12.046,1.583,[29,41,51,60,67],-21.61,swell,False),
 (13.453,1.727,[31,43,53,62,68],-22.04,swell,True),
 (14.803,2.938,[36,43,51,58,67],-22.21,glow,False)]):
  s.pad(at,duration,ch,pk,slope,horn=horn)
 for t,m,n,q in [(4.836,63,1.034,-22),(5.757,62,.653,-22.6),(6.233,65,1.016,-21.5),(7.121,70,1.445,-16.48),(8.413,67,.981,-18.1),(9.203,74,1.263,-18.81),(10.369,72,1.13,-19.51),(11.428,70,.881,-20.71),(12.09,67,1.267,-21.13),(13.372,62,1.161,-22.76)]:
  s('vn',t,m,n,q,-.264,.747,atk=.131)
  s('cl',t+.047,m-12,n*.919,q-2.831,.179,.626,atk=.084)
 s('hn',6.994,51,2.267,-18.87,-.264,.738,atk=.229)
 for bt in [5.034,5.564,6.023,6.478,6.731,6.975]:
  s('vcSp',bt,46 if bt>5.98 else 44,.436,-21.321,.314,.378)
 s('troll',5.021,0,2.381,-18.34,.133,.533,shape=rise)
 s('bd',7.101,0,2.331,-12.31,-.07,.482,rate=.921)
 s('cym',7.148,0,3.313,-21.086,.406,.639)
 s('tym',9.631,0,1.674,-21.8,.047,.418)
 s.arp(7.136,.231,[51,55,62,67,70,72,74,0,77,74,70,67],-25.21,1.45,'hp',.163,.436)
 for j in range(4):
  ns=[[84,79,75,72,67,63],[82,77,74,70,65,62],[80,75,72,68,63,60],[79,74,70,67,62,59]][j]
  s.arp(10.284+j*.903,.148,ns,-22.161,1.06,'hp',-.271,.544)
  s('fl',10.279+j*.903,ns[2],.914,-23.418,.194,.73,atk=.11)
 s('hp',13.755,62,2.509,-18.114,-.113,.744)
 s('hp',14.114,67,2.217,-20.28,.243,.797)
 s('gl',14.874,84,2.861,-24.916,.192,.719)
 s('hp',14.963,72,2.437,-17.241,.34,.727)
 s('vc',15.136,51,2.178,-23.47,-.081,.776,shape=glow)
 s('hp',16.301,55,2.593,-24.464,.164,.897)
 s('hp',16.416,63,3.121,-21.479,-.291,.634)
 s('hp',16.793,67,2.379,-24.184,.179,.771)
 # A bass G resolves onto the Cmaj9 at the front of the actual title music.
 s('cb',17.623,31,3.667,-26.384,.053,.653,atk=.675)
 s('vnT',18.574,62,2.889,-29.3,-.221,.613,atk=.664,shape=rise)
 s('gl',19.364,79,2.104,-33.,-.37,.724)
 s('hp',19.389,55,1.72,-28.29,.147,.513)
 s.cinema()

def traffic(d,motion,motors):
 # Time-of-flight audio, using the actual move of each of the twelve vehicles.
 # Compute 1 ear at a time, with distance- and angle-dependent tyre filtering.
 t=sec(d.d)
 raw=motion[:,[0,1,3,5]]
 clock=motion[:,0]
 x,y,a=[np.interp(t,clock,col)for col in raw.T[1:]]
 data=np.zeros((len(t),2))
 active=np.nonzero(t<23.46)[0]
 heard=[]
 for side,start,speed in [(1,[-28.73,11.87,36.99,74.381,107.669,-63.374],9.738),(-1,[-3.991,24.784,62.167,99.46,137.166,-48.586],10.678)]:
  for i,u in enumerate(start):
   k=i+(6 if side<0 else 0)
   dx=(2.423 if side>0 else -2.147)+.051*np.sin(speed*t*.139+k*.4)-x
   dy=68.-np.remainder(u+speed*t*side+68.,221)-y
   dr=np.hypot(dx,dy)
   index=np.flatnonzero((dr<33.142)&(t<23.313))
   if len(index)<130:continue
   motor0=motors[i%3]
   rec=t[index]
   off=dx[index]*np.cos(a[index])-dy[index]*np.sin(a[index])
   live=(1.-smooth(rec,20.83,23.313))*(1-smooth(dr[index],18.,33.127))
   ray=np.hypot(dr[index],1.171)
   near=off/ray
   volume=np.clip(1.891/(ray+.171),.0,1.)
   low=.197*live*volume**1.07
   high=.21*live*volume**1.297
   for ch in range(2):
    sign=(2*ch-1)
    delay=(ray-sign*.089*near)/343.
    pos=np.remainder(SR*(rec-delay+k*.149),len(motor0))
    l=pos.astype(int)
    r=(l+1)%len(motor0)
    pitchbend=motor0[l]+(pos-l)[:,None]*(motor0[r]-motor0[l])
    prominence=np.sqrt(1+sign*.713*near)
    data[index,ch]+=(pitchbend[:,0]*low+pitchbend[:,1]*high*np.clip(1+sign*.63*near,.0,1.)) *prominence
   p=np.argmin(ray)
   if ray[p]<10:heard.append(dict(car=k,enter=round(rec[0],3),near=round(rec[p],3),distance=round(ray[p],2),leave=round(rec[-1],3)))
 print('Vehicles',heard)
 d.put('avenue','Tyre roar and doppler',0,band(data,41,16818),-10.421,.0,.173,.043,.42,meta={'passes':heard})
 d.put('avenue','Rear wheel spray',.367,sweep(.622,531,12174,.371,167,.0),-17.364,-.521,.17)
 d.put('avenue','Puddle curbside',.674,sweep(.568,1943,15144,.491,123,.0),-21.781,-.283,.164)
 d.duck('avenue',5.34,14.865,-3.6,.731)
def highstreet(d,motion,out=True):
 motors=[motor(k)for k in range(3)]
 if out:
  for i,b in enumerate(motors):emit('motor%d'%i,b.mean(1))
 traffic(d,motion,motors)
 bed=loop(read('city-night-bed')[round(.936*SR):],.61)
 wet=rainbed()
 if out:
  emit('air',bed,-4.7);emit('water',wet,-3.6)
 span=sec(d.d)
 k=(((1.-smooth(span,17.427,23.343))*(.963-.44*smooth(span,5.071,8.318)))+.069)
 for name,layer,db0 in [('Puddles',wet,-22.114),('Crosstown',bed,-23.9)]:
  fill=np.tile(layer,(math.ceil(len(span)/len(layer)),1))[:len(span)]
  d.put('atmos',name,.0,fill*k[:,None],db0,rv=.13,attack=.036)
 d.clip('city-night-bed',1.838,-27.663,.312,.82,.241,.001,.857,hi=2971,track='atmos',release=.17)
 for i in range(89):
  at=rng.uniform(.09,22.461)
  gain=-rng.uniform(32.,51.)+2.*(at<2.1)+2.1*(at>16.383)
  d.put('atmos','Droplet',at,drip(rng.uniform(.071,.182),rng.uniform(267,1126)),gain,rng.uniform(-.91,.91),.29)
 steps=np.array([np.linalg.norm(x)for x in np.diff(motion[:,[1,3]],axis=0)])
 total=np.cumsum(steps)
 near=np.arange(.457,total[-1],.743)
 points=np.interp(near,total,motion[1:,0])
 foot={k:[heel(k,i) for i in range(6)]for k in range(3)}
 if out:
  for k,bank in foot.items():
   for j,x in enumerate(bank):emit('step%d-%d'%(k,j),x)
 for j,when in enumerate(points):
  if when<17.193:path=0
  elif when<22.691:path=1
  else:path=2
  name=['Rain','Granite','Parquet'][path]
  rate=(.3 if path==2 else .171)
  q=-22.113 if when<3.712 else -26.239 if when<14.022 else -20.683 if when<17.3 else -21.967 if when<19.74 else -24.281 if when<23.517 else -23.21
  pan=1 if j%2 else -1
  if 20.489<when<22.07:q-=2.397
  if when>26.81:q-=4.129
  d.put('steps',name,when,foot[path][(j+2)%6],q+rng.uniform(-1.014,.691),pan*.138,rate)
  if 19.45<when<21.51:d.put('steps','Rug',when-.074,sweep(.183,252,3781,.61,121,0),-32.3,pan*.19,.136)
 print('Footsteps',np.round(points,3))
def invitations(d):
 d.whoosh(2.791,.61,-23.62,lo=226,hi=2701,tonal=0.)
 for j in range(14):
  ik=j//2
  sign=2*(j%2)-1
  launch=2.857+ik*.314+(j%2)*.234
  pan=sign*(.171+ik*.083)
  d.clip('card-play',launch-.187,-26.711+ik*.677,pan,1.161+.042*ik,.497,.061,.312,track='cards')
  d.put('cards','Airfoil',launch-.139,sweep(.67,511,4676,.631,916,.057),-31.31+ik*.616,pan,.47)
  d.clip('chain-clink-b',launch+2.11-.04*ik,-29.13+ik*.524,-pan,.813+.086*ik,.41,.144,.493,track='cards')
  letgo=10.074+ik*.159+.061*(j%2)
  d.put('cards','Spin',letgo+.481,sweep(1.082,251,7421,.731,621,.0),-29.811,pan,.286)
  if j%2==0:d.clip('card-deal',letgo+.573,-26.437,pan,1.467+.041*ik,.314,.124,.514,track='cards')
  seal=14.167+ik*.214+.071*(j%2)
  d.clip('card-play',seal-.149,-26.796+.196*ik,.341*pan+.044,1.337,.364,.027,.296,track='cards')
 d.whoosh(5.295,1.14,-18.733,lo=167,hi=6647,peak=.83,c=170,tonal=.11,pan=-.464)
 d.whoosh(6.637,.927,-21.621,lo=317,hi=6117,c=460,tonal=.0,pan=.423)
 d.whoosh(7.161,1.961,-16.413,lo=42,hi=2837,peak=.781,c=173,tonal=.047,pan=.04)
 d.hit(7.153,-15.393,47,.917)
 d.whoosh(10.362,1.677,-19.473,lo=49,hi=4771,peak=.87,c=161,tonal=.114,pan=.124)
 for j in range(12):
  t=7.287+j*.269
  d.put('clock','Enamel tooth',t,click(1191+316*(j%2)),-32.467,.39*math.sin(j*math.pi/6),.716)
 d.clip('card-shuffle',11.514,-21.136,-.141,.693,.217,hi=9674,track='cards')
 d.whoosh(12.218,.951,-18.311,lo=122,hi=4787,peak=.563,c=291,tonal=.123,pan=-.227)
 d.whoosh(13.717,.819,-14.746,lo=252,hi=8308,peak=.521,c=274,tonal=.18,pan=.376)
 d.clip('card-flip',13.424,-14.71,.243,.947,.312,.02,.556,track='cards')
 d.whoosh(14.871,.528,-19.64,lo=312,hi=5699,c=761,peak=.736,tonal=.011,pan=.33)
 d.clip('chain-clink-b',15.797,-19.544,.23,.733,.421,.092,.581,track='clock')
 d.hit(16.904,-21.82,57,.38)
 d.bell(16.94,72,-24.943,.238,2.638)
def crossing(d,export):
 d.clip('cloth-rub',20.918,-27.718,.274,.824,.128,.02,.362,hi=4321,track='latch')
 d.clip('metal-on-wood-a',21.16,-21.813,-.061,.996,.139,.0,.313,track='latch')
 d.clip('door-wood-open',21.378,-13.044,-.073,.871,.224,.017,.653,hi=11374,track='latch')
 d.clip('door-wood-open',21.504,-17.637,.317,.737,.186,.096,.535,hi=5717,track='latch')
 d.hit(21.731,-17.871,62,.526)
 d.clip('cafe-door-enter',21.861,-20.764,.127,.787,.236,.173,.751,track='latch')
 d.clip('cafe-door-enter',21.953,-20.329,-.237,1.171,.484,.636,1.863,track='latch')
 d.whoosh(22.218,1.055,-24.477,lo=81,hi=3617,c=328,tonal=.02)
 jazz=read('title-bgm')
 if export:
  emit('after',loop(jazz,.216),-1.813)
  for k in ['door-wood-open','glass-set-down','card-deal','card-play','card-flip']:emit(k,read(k),-2)
  emit('arrival',read('cafe-door-enter')[round(.623*SR):],-2.)
 t=sec(d.d)
 if not getattr(d,'complete',False):d.clip('title-bgm',21.976,-10.616,.024,1.,.132,.001,7.141,attack=.136,release=.487,track='saloon')
 muffled=band(jazz[round(11.096*SR):round(17.457*SR)],128,493)
 d.put('saloon','Through the wood',15.873,muffled,-31.715,.349,.233,attack=3.681,release=.416)
 d.clip('glass-set-down',23.648,-23.276,.477,.738,.479,.017,.544,track='saloon')
 d.clip('cloth-rub',25.017,-30.921,-.356,.76,.327,.028,.361,hi=4126,track='saloon')
 d.clip('glass-set-down',26.54,-19.919,.292,1.046,.386,.049,.66,track='saloon')
 d.clip('card-deal',26.28,-26.371,-.344,.946,.403,.0,.814,track='cards')
 for i in range(14):
  t=26.126+i*.0973
  d.put('cards','Reflection',t,click(1014+i*79.),-37.79+.126*i,-.478+i*.073,.227)
 d.bell(27.71,79,-23.421,.077,1.271)
 d.clip('card-play',27.613,-20.173,.136,1.129,.219,.02,.384,track='cards')
def atlas(take='stroll',save=True,key='stroll',coda=None):
 motion=np.array(json.loads((MOTION/take/'fmotion.json').read_bytes()))
 d=Desk(key,28.8)
 d.complete=coda is not None
 orchestra(d)
 highstreet(d,motion,save)
 invitations(d)
 crossing(d,save)
 if coda:coda(d,21.976,True)
 else:d.finish(.497)
 if save:
  music=loop((d.layers['score']+d.layers['hall'])[:int(21.57*SR)],.361)
  emit('rose',(d.layers['score']+d.layers['hall'])[:int(21.579*SR)],-1.314)
  fx=sum(d.layers[x] for x in ['cards','clock','design'])
  emit('gold',fx[:int(19.843*SR)],-2.713)
if __name__=='__main__':
 atlas(*sys.argv[1:])