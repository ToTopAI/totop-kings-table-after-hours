"""Release IDs and editorial names. The numbered briefs in edit/briefs.json are the creative source of truth."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent.parent
TITLES=[
 ('palace','Paper-Palace','纸做的宫殿'),('city','Midnight-Shuffle','午夜洗牌'),('rain','Even-the-Door-Bluffs','倒影先开了门'),
 ('witness','The-Second-Guest','监控里的第二位客人'),('escape','One-Star','这家店，给一星'),('quick','One-Quick-Game','只玩一局'),
 ('suite','Just-Shuffling','请勿打扰'),('theft','The-Missing-K','谁偷走了 K'),('nope','Open-to-Nope','OPEN 变 NOPE'),
 ('ice','Ice-Bar','冰块里的酒馆'),('crystal','The-Glass-Deal','玻璃发牌机'),('kings','The-Fifth-King','第五张 K'),
 ('jewels','Midnight-Invitation','今晚的着装要求'),('house','The-House-Pour','这杯怎么算'),('invite','Two-Tables','同一封请柬，两张牌桌'),
 ('idle','Fifteen-Seconds','如果你什么都不做'),('demand','One-Request','赢了以后，别急着走'),('encore','The-Reservation','订座簿上多了一个名字'),
 ('walk','The-Last-Turn','最后一个街口')]
NAMES={t:f'{i:02d}-{n}' for i,(t,n,u) in enumerate(TITLES,1)}
def status():
 import finish
 for i,(tag,n,title) in enumerate(TITLES,1):
  n=NAMES[tag]
  def available(p):return (ROOT/p).is_file() and (ROOT/p).stat().st_size>0
  shots=finish.shots(tag) if tag in finish.DURATIONS else []
  def length(shot):
   f=ROOT/'renders'/shot
   return len({p.stem for p in f.glob('f*.png')}|{p.stem for p in f.glob('f*.jxl')if p.with_suffix('.pngmap').exists()})
  done=sum(min(length(shot),count) for shot,count in shots)
  total=sum(count for shot,count in shots)
  if tag=='walk' and available(f'masters/{n}.mov'):done=total
  print(n,tag,title,f'{done}/{total}',('preview' if available(f'previews/{n}.mp4') else ''),('master' if available(f'masters/{n}.mov') else ''),('release' if available(f'release/{n}.mp4') else ''))
if __name__=='__main__':status()