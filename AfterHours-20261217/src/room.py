"""Build the offline screening room and social copy from frames of the actual movie encodes."""
from pathlib import Path
import os,sys,shutil,json,hashlib,subprocess as sp
from slate import ROOT,TITLES,NAMES
from finish import frames
from functools import lru_cache
S=ROOT/'src'/'room'
RELEASE=ROOT/'release'
ROOM=RELEASE/'cinema'
COVER=RELEASE/'covers'
FILES=ROOT/'proof'
for dest in (ROOM,COVER,RELEASE/'credits',ROOT/'previews'/'covers'):dest.mkdir(exist_ok=True,parents=True)
def text(p):return p.read_text(encoding='utf8')
def write(p,s):
 tmp=p.with_suffix(p.suffix+'.temp')
 tmp.write_text(s,encoding='utf8')
 tmp.replace(p)
def read(p):return json.loads(text(p))
def rel(p,local):
 return p.relative_to(ROOT if local else RELEASE).as_posix()
def quality(p,formal):
 if not p.exists():return False
 cont=FILES/(p.stem+('' if formal else '-preview')+'-continuity.json')
 if not cont.exists():return False
 if formal:
  chk=FILES/(p.stem+'-validation.json')
  if not chk.is_file():return False
  data=read(chk)
  if not data['passed'] or not data['checks']['full_decode']:return False
  if read(cont)['sha256']!=data['sha256']:return False
 return True
def variants(s,local):
 for label,folder,suffix,wide,kind in [
  ('纯配乐音效','alternates','-Music-SFX',0,'instrumental'),
  ('创作者版','alternates','-Creator',0,'creator'),
  ('横版 24 秒','extended','-Wide',1,'wide'),
  ('竖版 4K · 49 秒','extended','-Portrait-60p',0,'vertical4k'),
  ('横版 4K · 49 秒','extended','-Wide-60p',1,'wide4k')]:
  path=RELEASE/folder/(s+suffix+'.mp4')
  if path.exists():
   report=FILES/(path.stem+'-validation.json')
   if report.exists() and read(report)['passed']:
    covers={'creator':(145,30),'wide':(148,30),'vertical4k':(72,60),'wide4k':(1494,60)}
    option=dict(title=label,file=rel(path,local),wide=wide,key=kind,mb=round(path.stat().st_size/1e6,1))
    if kind in covers:
     frame,fps=covers[kind]
     art=COVER/(path.stem+'.jpg')
     grab(path,frame,art,fps)
     option['poster']=rel(art,local)
    yield option
def titlecopy(i,title,focus,body,yt,tags):
 by='King’s Table'
 style={5:'A fictional one-star review for King’s Table, a story-driven bluffing game.',12:'A cinematic reconstruction of a possible opening deal in King’s Table.',13:'King’s Table • Midnight Invitation is a cosmetic deck.',14:'King’s Table • See Referral Program in the game for full terms.',15:'King’s Table • See Referral Program in the game for full terms.',16:'A short film using idle dialogue from three chapters of King’s Table.',17:'A cinematic take on a story branch in King’s Table.',18:'One possible story route in King’s Table, told through place cards.',19:'A 3D promotional short inspired by King’s Table, a story-driven bluffing game.'}.get(i,'A short film for King’s Table, a story-driven bluffing game.')
 foot=style+' For adults 18+.'
 return dict(instagram=body+'\n\n'+foot+'\n\n#KingsTable '+tags,ytTitle=yt+(' | King’s Table' if 'King’s Table' not in yt else ''),ytBody=body+'\n\n'+foot+'\n\n#Shorts #KingsTable '+tags)
def fonts():
 from fontTools.ttLib import TTFont
 f=ROOT/'assets/font'
 for src,target in [('Jost-Medium','Jost'),('Cormorant-Italic','Script'),('Cormorant-Bold','Book'),('Cinzel-SemiBold','Roman')]:
  out=ROOM/(target+'.woff2')
  if not out.exists():
   font=TTFont(f/(src+'.ttf'));font.flavor='woff2';font.save(out)
 for s in ['cormorantgaramond','cinzel','jost']:
  shutil.copy2(f/(s+'-OFL.txt'),RELEASE/'credits'/(s+'-OFL.txt'))
def grab(clip,frame,output,fps=30):
 sig=ROOT/'proof'/('cover-'+('-draft-' if 'previews' in clip.parts else '')+output.stem+'.json')
 stamp=dict(source=rel(clip,True),frame=frame,cadence=fps,bytes=clip.stat().st_size,modified=clip.stat().st_mtime_ns)
 if output.exists() and sig.exists() and read(sig)==stamp:return
 tmp=output.with_suffix('.next.jpg')
 sp.run(['ffmpeg','-loglevel','error','-y','-nostdin','-ss',f'{frame/fps:.8f}','-threads','3','-i',str(clip),'-map','0:v:0','-an','-frames:v','1','-q:v','1','-update','1',str(tmp)],check=True)
 assert tmp.stat().st_size>6000
 tmp.replace(output)
 write(sig,json.dumps(stamp,indent=1))
def promo(local):
 s='00-After-Hours'
 pub=RELEASE/'extended'/(s+'.mp4')
 official=quality(pub,True)
 if official:film=pub
 elif local:
  film=ROOT/'previews'/(s+'.mp4')
  if not quality(film,False):return None
 else:return None
 cover=(COVER if official else ROOT/'previews'/'covers')/(s+'.jpg')
 grab(film,172,cover)
 opts=[dict(title='30 秒总预告' if official else '总预告样片',file=rel(film,local),key='main',wide=0,mb=round(film.stat().st_size/1e6,1))]
 hook='街灯亮起，整座城被洗进一副牌。你手里有四张 K，对面偏偏出了两张。'
 body='At midnight, the city deals. I have all four kings. The other side just played two.\n\nWould you call the bluff?'
 title='After Hours'
 copy=titlecopy(0,title,hook,body,'Even the house bluffs | After Hours','#Bluffing #ShortFilm #CardGames')
 return dict(id=0,title=title,cn='午夜之后',cat='奇观',poster=rel(cover,local),hook=hook,dur=30,official=official,pin='Call or pass? No spoilers until the bell rings.',options=opts,srt='',**copy)
def rematch(s,local):
 pub=RELEASE/'alternates'/(s+'-Rematch.mp4')
 if quality(pub,True):film=pub
 elif local:
  film=ROOT/'previews'/pub.name
  if not quality(film,False):return {}
 else:return {}
 cover=(COVER if film==pub else ROOT/'previews'/'covers')/(film.stem+'.jpg')
 grab(film,152,cover)
 hook='再发一次，一模一样的手牌和叫牌。这次还能相信上局的经验吗？'
 body='Last time I called, I lost. Same hand. Same claim. Would you call again?'
 copy=titlecopy(12,'Rematch',hook,body,'Same hand. Same bluff?','#Bluffing #CardGames #Rematch')
 return dict(title='再战一局' if film==pub else '再战一局样片',file=rel(film,local),key='again',wide=0,mb=round(film.stat().st_size/1e6,1),poster=rel(cover,local),official=film==pub,hook=hook,pin='What made you change your mind?',**copy)
def data(local=True):
 ed=read(S/'editorial.json')
 assert len(ed)==len(TITLES)==19
 out=[]
 for i,((tag,key,zh),(cat,frame,en,line,body,yt,pin,tags)) in enumerate(zip(TITLES,ed),1):
  s=NAMES[tag]
  pub=RELEASE/(s+'.mp4')
  official=quality(pub,True)
  if official:film=pub
  elif local:
   film=ROOT/'previews'/(s+'.mp4')
   if not quality(film,False):continue
  else:continue
  assert frame<frames(tag)
  cover=(COVER if official else ROOT/'previews'/'covers')/(s+'.jpg')
  grab(film,frame,cover)
  opts=[dict(title=('竖版 24 秒' if i==19 else '竖版') if official else '动作样片',file=rel(film,local),key='main',wide=0,mb=round(film.stat().st_size/1e6,1))]
  if official:opts.extend(variants(s,local))
  elif tag=='invite':
   cr=ROOT/'previews'/(s+'-Creator.mp4')
   if quality(cr,False):
    labelcover=ROOT/'previews'/'covers'/(cr.stem+'.jpg')
    grab(cr,145,labelcover)
    opts.append(dict(title='创作者样片',file=rel(cr,local),poster=rel(labelcover,local),key='creator',wide=0,mb=round(cr.stat().st_size/1e6,1)))
  if tag=='kings':
   again=rematch(s,local)
   if again:opts.append(again)
  sub=RELEASE/'captions'/(s+'.en.srt')
  item=dict(id=i,tag=tag,title=en,cn=zh,cat=cat,poster=rel(cover,local),hook=line,dur=round(frames(tag)/30,2),official=official,pin=pin,options=opts,srt=rel(sub,local) if sub.is_file() else '',**titlecopy(i,en,line,body,yt,tags))
  if sub.is_file():
   def moment(token):
    h,m,v=token.replace(',','.').split(':')
    return int(h)*3600+int(m)*60+float(v)
   cues=[]
   for block in sub.read_text(encoding='utf-8-sig').strip().split('\n\n'):
    idx,timing,*lines=block.splitlines()
    start,end=map(moment,timing.split(' --> '))
    assert int(idx)==len(cues)+1 and 0<=start<end<=frames(tag)/30+.008 and lines
    cues.append([start,end,'\n'.join(lines)])
   item['captions']=cues
  out.append(item)
 return out
def compile(local=True):
 out=data(local)
 if not out:return
 path=ROOT/'Screening.html' if local else RELEASE/'index.html'
 pre='release/' if local else ''
 special=promo(local)
 template=text(S/'index.html').replace('@@PROMO@@',json.dumps(special,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
 data_txt=json.dumps(out,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
 txt=template.replace('@@CSS@@',text(S/'style.css')).replace('@@SCRIPT@@',text(S/'player.js')).replace('@@DATA@@',data_txt).replace('@@LOCAL@@','true'if local else'false').replace('@@MEDIA@@',pre+'cinema/').replace('@@RELEASE@@',pre)
 if local:txt=txt.replace('href="release/social-copy.md"','href="Publishing.md"')
 write(path,txt)
 print(path.name,len(out),'films',sum(x['official'] for x in out),'delivery cuts',sum(len(x['options']) for x in out),'edits',flush=True)
 if out:
  all_copy=([special] if special else [])+out[:]
  for item in out:
   for alt in item['options']:
    if alt['key']=='again':all_copy.append(dict(id='12B',cn='再战一局',**{**alt,'title':'The Fifth King • Rematch'}))
  write((ROOT/'Publishing.md') if local else (RELEASE/'social-copy.md'),'# King’s Table · Social captions\n\n'+text(S/'notes.md')+'\n\n'+'\n\n'.join('## '+f"{str(q['id']).zfill(2)} · {q['title']} / {q['cn']}"+'\n\n'+q['hook']+'\n\n### Instagram\n\n'+q['instagram']+'\n\n### YouTube Shorts\n\n'+q['ytTitle']+'\n\n'+q['ytBody']+'\n\n### Pinned comment\n\n'+q['pin'] for q in all_copy)+'\n')
def main():
 fonts()
 grab(RELEASE/'extended'/'19-The-Last-Turn-Wide.mp4',148,ROOM/'sky.jpg')
 compile(True);compile(False)
 from flat import update
 update()
 from collection import refresh
 refresh()
if __name__=='__main__':main()
