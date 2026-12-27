"""Resolve the lounge cue after the listener has taken a seat. The long performance includes the complete game track."""
import sys,os,math,json
from pathlib import Path
from score import *
import walkcut as W
import stroll
import finish as F
from scipy import signal
from slate import ROOT
def cadence(d,end):
 # Reprise the opening chord, completed with a C6/9 and a softly struck upper tonic.
 # The original bass pickup for the next bar would reopen the melody, so the new sustain has its own released keys.
 z=band(read('title-bgm')[:round(.875*SR)],32,15300)
 d.put('saloon','Last turn • C major ninth',end,z,-12.488,.01,.298,.008,.484,meta={'source':'title-bgm','in':0.,'out':.875})
 rv=.338
 for j,(note,lag,g)in enumerate([(36,.011,-19.914),(43,.039,-27.97),(52,.061,-26.471),(59,.082,-29.321),(62,.086,-26.284),(67,.101,-29.91),(76,.14,-29.441)]):
  d.note(end+lag,note,2.533-j*.03,g,.09*(-1)**j,'bass' if j==0 else 'felt',rv)
 d.note(end+.123,72,2.452,-23.316,.072,'key',.386)
 d.note(end+.155,79,2.301,-31.346,-.199,'felt',.395)
 d.bell(end+.069,84,-32.877,.311,2.418)
 # Nearfield brushes stay with the final cymbal and release into the room.
 t=sec(1.851)
 shimmer=band(noise(t),3901,13491)*np.exp(-3.651*t)*(1.-np.exp(-t*31))
 d.put('saloon','Sizzle',end-.014,shimmer,-37.113,.368,.626,.024,.364)
def action(d,at,long):
 opening=at+(24 if long else 8)
 if long:
  t=sec(20.14)
  room=band(noise(t),220,1397)*(.81+.19*np.sin(t*1.026))
  d.put('saloon','Heard from the curb',28.655,room,-59.17,-.18,.206,.47,2.56)
  d.clip('cloth-rub',28.924,-27.762,-.153,.721,.116,.034,.696,track='steps')
  d.clip('chair-sit',29.146,-26.783,-.217,.904,.14,.143,1.33,hi=2406,track='steps')
  d.clip('glass-set-down',30.324,-30.271,.316,1.314,.29,.029,.409,lo=1010,track='saloon')
  d.clip('chain-clink-b',31.774,-34.172,.447,.79,.256,.16,.774,lo=677,track='saloon')
  d.whoosh(34.071,.516,-31.821,c=813,lo=436,hi=7224,peak=.487,pan=-.43,tonal=.008)
  d.clip('cloth-rub',35.117,-35.01,-.123,1.248,.15,.012,.44,lo=187,hi=4512,track='steps')
  d.clip('metal-on-wood-a',36.021,-28.788,-.23,1.147,.397,.035,.26,track='latch')
  d.bell(36.131,76,-28.312,-.21,1.817)
  d.whoosh(37.839,1.682,-25.436,c=181,lo=70,hi=3211,peak=.386,tonal=.018)
 else:
  d.clip('chair-sit',16.912,-29.71,-.17,.918,.167,.026,.746,hi=2652,track='steps')
  d.clip('metal-on-wood-a',17.492,-29.478,.13,1.138,.312,.005,.36,track='latch')
 start=38.073 if long else 17.738
 spread=2.56 if long else 1.075
 bloom=40.876 if long else 18.944
 close=43.116 if long else 19.928
 d.whoosh(start+.131,.643,-27.784,c=543,lo=383,hi=6216,peak=.657,pan=.081,tonal=.007)
 for i in range(14):
  u=i/13
  t=start+spread*u
  d.clip('card-play',t-.098,-31.114+1.*math.sin(7.113*u),.471*math.cos(TAU*u),1.217+.18*u,.357,.094,.262,lo=143,track='cards')
  d.put('latch','Leaf',t,click(1540+104*i),-36.745+.967*u,.417*math.sin(TAU*u),.472)
 d.bell(bloom,79 if not long else 76,-30.267,.097,1.761)
 if long:
  d.clip('chain-clink-b',41.362,-32.754,.44,.917,.552,.221,.89,track='latch')
  d.whoosh(42.381,1.616,-30.842,c=450,lo=271,hi=5026,peak=.46,pan=-.141,tonal=.005)
 d.whoosh(close+.321,.914 if long else .627,-23.831,c=349,lo=187,hi=4491,peak=.313,tonal=.018)
 d.clip('card-shuffle',close-.049,-25.12,-.136,1.129 if long else 1.621,.343,.018,1.021,track='cards')
 d.clip('card-flip',opening-(1.456 if long else .517),-23.376,.157,.981 if long else 1.211,.227,.021,.55,track='cards')
 d.whoosh(opening-.16,.477,-28.174,c=501,lo=211,hi=3334,peak=.67,tonal=.01)
 d.clip('card-play',opening-.093,-22.52,.0,.927,.227,.039,.434,track='cards')
 cadence(d,opening)
def extend(d,at,long):
 duration=49. if long else 24.
 n=int(duration*SR)
 def pad(x):return np.pad(x,((0,n-len(x)),(0,0)))
 d.layers={k:pad(x)for k,x in d.layers.items()}
 d.send=pad(d.send);d.n=n;d.d=duration
 span=len(read('title-bgm'))/SR if long else 7.999
 d.clip('title-bgm',at,-10.727 if long else -10.482,.014,1.,.161,.0,span,attack=.141,release=.028 if long else .113,track='saloon')
 action(d,at,long)
 d.finish(1.044)
 (ROOT/'proof'/(d.name+'-closing.json')).write_text(json.dumps(dict(total=duration,title_in=at,source_title_seconds=len(read('title-bgm'))/SR,source_section=[0,span],last_chord=at+(24. if long else 8.),ring_out=duration-at-(24. if long else 8.),full_theme=long),indent=2))
def mix(take):
 if take=='radio':W.score('ivory',extend)
 else:
  key='walk-'+take+'-suite'
  stroll.atlas(take,False,key,extend)
  F.master_audio(key)
if __name__=='__main__':mix(sys.argv[1])
