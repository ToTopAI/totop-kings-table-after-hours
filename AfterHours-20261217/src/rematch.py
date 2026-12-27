"""Bonus cut for brief 12. A new opening with the very same visible cards but the other chapter one result."""
from finish import ROOT,FPS,Edit,dec,fade,ease,WHITE,GOLD,BONE
import finish as F
from score import Desk,SR,TAU,click,thud,band,sec,db,noise,signal,sf
import numpy as np
import os,sys,json
from inspectcuts import inspect
name='12-The-Fifth-King-Rematch'
# timeline in frames. One-based source range and its length.
parts=[('kings_show',58,52),('kings_deal',1,65),('kings_claim',1,48),('kings_dare',1,78),('queens_show',1,150)]
seq=[(s,k+j) for s,k,n in parts for j in range(n)]
duration=len(seq)/FPS
tag='queens'
F.NAMES[tag]=name
F.DURATIONS[tag]=[(s,n) for s,k,n in parts]
source=F.props
F.props=lambda t:dict(enumerate(seq)) if t==tag else source(t)
def typography(e):
 t=e.t;f=e.f
 if f<52:
  a=fade(t,-.18,1.728,.15,.123)
  e.grad(.339,False,.89*a,.176)
  e.line('Last time, I lost.',.227-.012*dec(t,-.07,.486),88,'italic',BONE,alpha=a,stroke=.69,x=.484)
 elif f<117:
  a=fade(t,52/30,117/30,.12,.113)
  e.grad(.275,False,.836*a,.141)
  e.line('Same hand.',.209+.012*(1-dec(t,1.72,2.04)),104,'italic',BONE,alpha=a,x=.478,stroke=.71)
 elif f<165:
  a=fade(t,117/30,165/30,.087,.112)
  e.grad(.281,False,.744*a,.119)
  e.line('Same claim.',.157+.012*(1-dec(t,3.9,4.266)),99,'italic',BONE,alpha=a,x=.48,stroke=.67)
 elif f<243:
  t-=165/30
  a=fade(t,0.,2.6,.108,.123)
  e.grad(.196,False,.874*a,.107)
  e.line('Call it again?',.126+.012*(1-dec(t,.04,.419)),87,'italic',GOLD,alpha=a,x=.482,stroke=.68)
 elif f>=293:
  t-=243/30
  a=ease(1.685,1.924,t)
  b=ease(2.086,2.329,t)
  e.grad(.321,False,.918*a,.193)
  e.brand(.216+.011*(1-dec(t,1.687,2.162)),518,a)
  e.grad(.333,True,.87*b,.147)
  e.line('This time, I won.',.752+.018*(1-dec(t,2.11,2.523)),89,'italic',BONE,alpha=b,x=.477,stroke=.7)
Edit.queens=typography
def soundtrack():
 d=Desk(tag,duration)
 def splice(a,b,t,groups,level=-.38):
  for group in groups:
   samples=sf.read(ROOT/'edit/audio'/('kings-'+group+'.wav'),start=a*1600,stop=b*1600,always_2d=True)[0]
   d.put(group,'King 1 • '+group,t/30,samples,level,0.,0.,.025,.036,True,{'cue':'kings','track':group,'in':a,'out':b})
 d.clip('bell-clash-b',-.27,-18.,.19,.851,.59,rev=True)
 d.note(-.037,38,1.77,-14.3,kind='bass')
 d.chord(.023,[50,57,60,64],1.806,-18,.04,.12,'key',.274)
 d.clip('card-flip',-.136,-15.12,.13,.789,.176)
 d.whoosh(1.7,.612,-13.9,c=537,hi=5113,tonal=.062)
 splice(0,68,52,['design','foley','room'])
 splice(69,117,117,['design','foley','room','mechanism'])
 for i,o in enumerate([38,45,48,50,38,43,45,48]):
  t=52/30+i*.447
  d.note(t,o,.824,-14.3,kind='bass',rv=.134)
  if i in [0,2,5,7]:d.chord(t+.061,[[57,60,65],[55,60,64],[53,59,62],[50,57,60,65]][[0,2,5,7].index(i)],.61,-24.19,.018,.39,'key')
 d.whoosh(5.51,.341,-16.83,tonal=.012)
 d.hit(5.515,-14.1,58,.36)
 splice(222,300,165,['clock','design'])
 splice(293,348,236,['design','foley','room'])
 d.clip('bell-clash-a',8.016,-14.81,.04,1.102,.313,end=1.34)
 d.clip('chain-clink-b',9.187,-17.4,.11,1.18,.254)
 d.clip('round-win',9.403,-12.372,-.089,.981,.379)
 for j,m in enumerate([50,57,62,65,69,74]):
  d.note(9.605+j*.109,m,1.96,-16-j*.999,.076*j-.24,'felt',.42)
 d.chord(10.661,[50,57,65,69,76,81],2.419,-17.48,.028,.21,'key',.296)
 d.note(10.71,38,2.06,-13.82,kind='bass')
 d.bell(10.775,86,-20.14,.26,1.54)
 d.whoosh(duration-.897,.473,-22.486,c=344,hi=2871,tonal=.046)
 d.clip('card-play',duration-.959,-19.441,-.14,1.127,.224,.0,.383)
 d.note(duration-.858,74,.76,-22.38,.16,'felt',.311)
 d.finish(.46)
def frameproof():
 from pathlib import Path
 import cv2 as cv
 samples=[9,45,89,142,202,241,253,264,272,289,302,317,353,370,384]
 board=[];ed=Edit(360,640,tag)
 for i in samples:
  shot,n=seq[i]
  p=ROOT/('studies-30' if shot=='queens_show' else 'previews')/shot/f'f{n:04}.png'
  if not p.exists() and shot=='queens_show':
   p=min(p.parent.glob('*.png'),key=lambda f:abs(int(f.stem[1:])-n))
  raw=cv.imread(str(p),cv.IMREAD_UNCHANGED);assert raw is not None,p
  pic=(ed.set(raw,i)>>8).astype('uint8')
  board.append(cv.resize(pic,(189,336),interpolation=cv.INTER_AREA))
 cv.imwrite(str(ROOT/'proof/12-rematch-study.jpg'),np.vstack([np.hstack(board[i:i+5]) for i in range(0,len(board),5)]),[cv.IMWRITE_JPEG_QUALITY,96])
def make(small):
 F.encode(tag,prev=small)
 if not small:F.publish(tag,'release/alternates')
 inspect(tag,small,ROOT/('previews'if small else'release/alternates')/(name+'.mp4'),[(s,n)for s,k,n in parts])
if __name__=='__main__':
 assert len(seq)==393
 assert json.loads((ROOT/'proof'/'12-Chapter-One.json').read_bytes())['result'][-1]['winner']=='player'
 (ROOT/'edit'/'12-rematch-map.json').write_text(json.dumps(parts,indent=2))
 soundtrack()
 if '--test'in sys.argv:frameproof()
 else:make('--preview'in sys.argv)
