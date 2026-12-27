"""Local audition tapes. All reader voices are stock English voices."""
from voice import *
takes={
 'vanessa':[("Need a little hint?",1.),("Even I'm getting impatient!",.986),("Rematch tomorrow?",1.013)],
 'scarlett':[("Just don't expect a hint.",.976)],
 'victoria':[("Take your time.",.911)],
 'branch':[("I'll agree to any one request you make.",.971)]}
def record(role,configs):
 dest=Path('tests')/'cast'
 dest.mkdir(exist_ok=True)
 for name,speed in configs:
  for i,(phrase,rate) in enumerate(takes[role]):
   p=dest/(role+'-'+name+'-'+str(i)+'.wav')
   if not p.exists():saveclip(phrase,p,name,speed*rate)
if __name__=='__main__':
 record('vanessa',[('af_heart',1.),('af_bella',1.03),('af_nova',1.0),('af_jessica',1.)])
 record('scarlett',[('af_sarah',.983),('af_bella',1.),('bf_emma',1.),('af_aoede',.988)])
 record('victoria',[('bf_isabella',.97),('bf_emma',.975),('af_nicole',1.026)])
 record('branch',[('af_bella',.991),('af_heart',1.021),('bf_emma',1.011)])
