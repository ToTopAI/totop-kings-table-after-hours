"""After Hours | Original orchestration & film mix. Solo bell, divided strings, clarinet, harp and two glockenspiel replies."""
import json,sys,math
from pathlib import Path
import numpy as np,soundfile as sf
from score import Desk,SR,AUDIO,band,noise,sec,click,TAU,db,thud,smooth
from orchestra import Seat
from midnight import MAP,CUES,total
def actual(d):
 parts={'walk':['steps','city','latch','cards','design'],'city':['design','foley','night'],'palace':['design','foley','night'],'kings':['clock','foley','design','mechanism'],'suite':['foley','design']}
 levels=dict(steps=-1.4,city=-.74,latch=.378,cards=-.89,design=-1.119,foley=.33,night=-3.116,clock=1.883,mechanism=-.123)
 pos=0
 for (clip,first,n),beat in zip(MAP,CUES):
  for tr in parts[clip]:
   f=AUDIO/(clip+'-'+tr+'.wav')
   a=max(0,first-3);last=first+n
   b=min(last+3,sf.info(f).frames//1600)
   if clip=='kings':
    a=first
    b=last
    if beat=='turn':a-=6
    if beat=='decide' and tr=='foley':b-=7
   if clip=='walk' and beat=='table' and tr not in ('steps','design'):continue
   if clip=='walk' and beat=='door' and tr=='city':continue
   x,rate=sf.read(f,always_2d=True,start=a*1600,stop=b*1600)
   assert rate==48000
   if np.max(np.abs(x))<.00014:continue
   gain=levels[tr] + (-2.744 if beat in ['lift','edge','street','turn'] and tr=='design' else 0.)
   if tr=='design' and clip=='walk' and beat=='rose':gain-=3.25
   if beat=='door' and tr=='latch':gain+=1.52
   if beat=='table' and tr=='steps':gain-=3.51
   name='fx-'+tr
   d.put(name,clip+'/'+tr,(pos+a-first)/30,x,gain,0,.154 if tr in ['steps','clock','latch','mechanism','foley'] else .067,.057 if first!=a else .019,.089 if b>last else .023,True,dict(beat=beat,src=f.name,inFrame=a,outFrame=b))
  pos+=n
def score():
 d=Desk('trailer',total/30.)
 s=Seat(d,seed=261217)
 actual(d)
 # The four glockenspiel notes are the four visible kings. The fifth is out of scale.
 stair=[(0.,.21),(.19,.44),(.841,.79),(.98,1.)]
 air=[(0.,.19),(.33,.66),(.67,1.),(1.,.27)]
 sigh=[(0.,1.),(.49,.82),(.841,.55),(1.,.073)]
 def ink(t,n,level,dd=.43,tilt=-.13):
  s('vcSp',t-.013,n,dd,level,tilt+.33,.282,rel=.115)
  s('vnP',t+.019,n+24,dd+.141,level-1.9,tilt-.183,.411)
 def bass(t,n,dur,pk=-18.):
  d.note(t,n,dur,pk,kind='bass',rv=.041)
  s('vcP',t+.006,n+12,dur+.093,pk-.72,.137,.267)
 def pulse(t,n,g):
  d.hit(t,g,n,.553)
  s('bd',t-.013,0,1.976,g-3.6,rv=.49,rate=.851)
 # First bar. Wet road to a perfectly straight gold seam.
 d.whoosh(.259,.715,-16.28,lo=84,hi=3818,c=190,tonal=.065,pan=-.357)
 s('hn',-.035,50,1.539,-17.94,-.16,.696,atk=.037,shape=sigh)
 s('vc',-.039,38,1.72,-18.934,.23,.577,atk=.041,shape=sigh)
 s('cb',-.021,26,1.92,-20.827,.043,.547,atk=.037,shape=sigh)
 s('gl',.012,81,1.831,-21.75,.073,.773)
 s('vnT',-.054,69,1.34,-26.38,-.52,.589,atk=.113,shape=stair)
 s('troll',.237,0,.896,-20.74,.31,.621,atk=.137,offset=1.195,rate=.811,shape=stair)
 pulse(1.106,47.21,-12.84)
 d.whoosh(1.107,.519,-17.91,lo=129,hi=9616,c=211,pan=.037,tonal=.041)
 s.pad(1.048,1.676,[34,41,53,62,69],-21.357,stair,True)
 s('bd',2.583,0,2.028,-16.706,rv=.649,rate=.724)
 d.whoosh(2.523,1.46,-17.691,lo=184,hi=6813,pan=.23,c=511,tonal=.117)
 s.pad(2.483,1.604,[31,43,53,58,67],-20.741,air)
 s('hn',2.565,55,1.432,-20.99,-.131,.788,atk=.077)
 s('fl',2.634,77,1.583,-24.336,.237,.517,atk=.179)
 s.arp(2.479,.08327,[43,50,53,58,62,65,67,70,74,77,79,82,86],-22.4,1.436,pan=.346,dynamic=-.103)
 s('bow',2.951,0,1.275,-26.37,.271,.844,atk=.333,offset=.637,rate=1.205)
 s('tym',3.933,0,1.933,-16.638,rv=.76,rate=.79)
 s.pad(3.842,1.556,[33,40,52,61,70],-21.263,stair,True)
 s.pad(5.162,.958,[33,40,55,61,76],-21.788,stair)
 for i in range(12):
  y=i/6.
  ink(3.92+y,[45,48,52,57,52,48,45,49,52,57,52,49][i],-25.74+.39*i,.255,tilt=.11*math.sin(i))
 s('roll',4.44,0,1.613,-17.966,atk=.39,rv=.447,offset=2.073,rate=.86,shape=stair)
 s('cym',5.04,0,1.233,-23.192,pan=-.244,rev=True,rv=.488,rate=.764,atk=.441)
 d.whoosh(5.985,.433,-20.118,c=893,tonal=.041)
 # An entire city is shuffling. It lands smaller than a glass.
 d.duck('fx-foley',6.002,7.856,1.51)
 s('hp',6.121,62,1.143,-25.672,-.26,.715)
 d.clip('leather-rub',6.238,-25.42,.07,.83,.313,start=.023,end=.396)
 d.clip('card-shuffle',6.411,-18.62,-.126,1.08,.216,start=.084,end=1.114,release=.113)
 s('gl',6.932,86,1.371,-28.308,.277,.685)
 s.arp(7.133,.083,[81,76,74,72,69,65,62,57,53,50],-23.92,.813,pan=-.146,dynamic=.09)
 pulse(7.596,71.116,-17.362)
 # The room has a different scale and tempo. Pizzicato, plucked bass and a question.
 bass(7.986,38,1.255,-14.3)
 s('cl',7.922,62,1.011,-23.12,.178,.428,atk=.094)
 for k,c in enumerate([57,60,65,69]):s('vnP',8.032+k*.096,c,.728,-23.891+.311*k,pan=-.311+.061*k,rv=.436)
 for t0,m,ch in [(8.782,45,[60,65,69]),(9.257,41,[57,62,67]),(9.773,43,[59,62,65]),(10.568,33,[58,61,64])]:
  bass(t0,m,.631,-16.41)
  d.chord(t0+.073,ch,.741,-23.178,.021,.143,'key',.261)
 s('vc',10.77,45,1.117,-21.517,.22,.613,shape=stair,atk=.073)
 s('cl',10.936,61,.859,-21.161,.123,.558,atk=.117)
 for j,m in enumerate((74,77,81,86)):
  at=11.777+.491*j
  pan=-.35+.233*j
  s('hp',at-.012,m-12,.938,-16.8-j*.366,pan,.391)
  s('gl',at+.019,m+12,.816,-25.481-j*.351,pan,.388)
  s('vcP',at-.007,[38,41,45,50][j],.733,-16.617,.243,.414)
  d.put('kit','chip',at,click(1641+j*157),-21.394,pan,.339)
 # Only the clock plays while the viewer chooses.
 d.duck('score',13.697,16.626,-17.33,.191)
 d.duck('fx-clock',13.520,15.826,1.229)
 s('bow',15.016,0,1.584,-26.281,pan=-.161,rv=.491,atk=.147,offset=1.17,track='swell',rate=.873,shape=stair)
 d.whoosh(16.181,.421,-21.32,lo=278,hi=5879,pan=.236,tonal=.039)
 s('gl',16.679,85,1.417,-22.855,.197,.329)
 # The last card turns into the palace. A warm, low horn takes the high motif in half-time.
 s('troll',16.939,0,.887,-18.,rv=.721,offset=1.482,rate=.931,shape=stair)
 d.whoosh(17.756,.79,-12.486,lo=112,hi=7124,pan=-.124,c=638,tonal=.052)
 pulse(17.823,45.26,-13.993)
 s.pad(17.719,1.494,[38,45,53,62,69],-20.038,air,True)
 s('hn',17.734,50,1.344,-18.721,.167,.802,atk=.084)
 s('fl',17.836,81,1.468,-24.291,.244,.686,atk=.19)
 s('cym',17.743,0,2.671,-22.774,.295,.644,rate=.833)
 s.arp(17.877,.0876,[50,53,57,62,65,69,74,77,81,86],-24.462,1.57,dynamic=.158,pan=.384)
 s.pad(19.031,1.418,[34,41,53,62,69],-20.027,horn=False)
 s('hn',18.931,53,1.348,-18.197,-.076,.827)
 s('troll',19.232,0,1.787,-16.86,.03,.743,offset=1.94,rate=.69,shape=stair)
 s('tym',19.192,0,2.009,-16.418,rv=.579,rate=.628)
 s.pad(20.26,1.514,[31,43,55,62,70],-19.853,stair,True)
 s('hn',20.262,57,1.279,-18.559,-.231,.736)
 d.duck('fx-design',20.952,21.561,-2.27,.069)
 s.arp(20.206,.094,[86,82,79,77,74,70,67,65,62,58,55,50,46],-22.721,1.29,dynamic=.13,pan=-.35)
 # The four notes open out overhead. Ratchet clicks become a halo of glass.
 pulse(21.593,41.6,-13.369)
 s.pad(21.527,1.92,[33,40,49,61,70],-19.651,stair,True)
 for j,m in enumerate([57,61,64,67,70,73,76,79,82,85]):
  s('hp',21.65+.121*j,m,1.978,-21.926+j*.117,pan=math.sin(j*.93)*.393,rv=.531)
 s('roll',21.917,0,1.864,-19.663,.316,.823,atk=.721,offset=1.146,shape=stair)
 s('cym',22.947,0,2.239,-22.183,-.174,.753,rate=.963)
 s.pad(23.075,2.458,[38,45,54,64,69],-18.781,sigh,True)
 s('hn',23.119,62,2.194,-19.262,-.189,.591,atk=.103,shape=sigh)
 s('vn',23.064,78,2.248,-22.873,-.391,.691,shape=air,atk=.18)
 s.arp(23.117,.1391,[78,81,86,90],-23.64,2.664,'gl',pan=-.143,dynamic=-.261)
 s('bd',23.334,0,2.049,-13.79,.013,.559,rate=.738)
 d.duck('score',25.379,26.783,-6.31,.21)
 d.whoosh(25.306,.583,-17.33,c=292,tonal=.097)
 d.clip('glass-set-down',26.869,-21.65,.31,.884,.34)
 # End stamp: warmth of the room and a reply on the fifth note.
 s('hp',26.36,45,1.556,-19.449,.22,.583)
 d.hit(26.863,-16.006,52.075,.622)
 d.clip('card-play',27.271,-17.45,-.157,.737,.356,end=.417)
 s('vcP',27.362,38,1.639,-16.715,.346,.716)
 s('hn',27.305,54,2.097,-23.593,-.29,.738,shape=sigh,atk=.177)
 s.pad(27.314,2.674,[38,45,54,64,69],-21.336,sigh)
 d.chord(27.333,[38,57,62,66],2.598,-18.712,.047,.112,'felt',.627)
 s.arp(27.418,.0981,[57,62,66,69,74,81,86],-20.711,2.168,pan=.298,dynamic=-.093)
 s('gl',28.131,86,2.08,-22.972,.142,.773)
 d.clip('bar-tap-knock',29.619,-19.197,-.281,.926,.177,end=.271)
 s.cinema()
 d.finish(.258)
if __name__=='__main__':score()
