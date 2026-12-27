"""Editorial map for the 18 original briefs and the added walk-through, generated from the frame counts used by the actual edit."""
from pathlib import Path
from slate import TITLES,NAMES,ROOT
from finish import shots,frames,DURATIONS
import json
def read(p):return json.loads((ROOT/p).read_text(encoding='utf8'))
def plan():
 briefs=read('edit/briefs.json')
 shots_used=[];ranges=[];markers=[];tracks=[];refs=[];deliver=[];sync=[]
 for i,(tag,n,title) in enumerate(TITLES,1):
  clip=NAMES[tag];cues=ROOT/f'edit/audio/{tag}-cues.json'
  present=tag in DURATIONS
  deliver.append(dict(id=clip,brief=briefs[f'{i:02d}'],name=title,frameCount=frames(tag) if present else None,seconds=round(frames(tag)/30,6) if present else None,file='release/'+clip+'.mp4',master='masters/'+clip+'.mov',source='src/'+('walkcut' if tag=='walk' else tag)+'.py'))
  if tag=='walk':
   deliver[-1].update(engine='play/source/project.godot',alternateLookDev='project/walk_cinema.blend',conform='edit/19-timing.json',camera='play/camera/project.godot',samples='edit/19-shutter.json',rawSource='play/capture/ivory-edit/f.rgb',closingSource='play/capture/ivory-radio/f.rgb',staging='src/closing.py',native=['masters/19-The-Last-Turn-'+s+'-60p.mov' for s in ('Portrait','Wide')])
   pos=read('edit/19-timing.json')['output']
   import negatives
   for slot in ('rawSource','closingSource'):
    if slot in deliver[-1]:deliver[-1][slot]=negatives.spooled(ROOT/deliver[-1][slot]).relative_to(ROOT).as_posix()
  if not present:continue
  cursor=0
  for shot,n in shots(tag):
   shots_used.append(dict(id=clip,scene=shot,timelineIn=cursor,timelineOut=cursor+n,secondsIn=round(cursor/30,5),secondsOut=round((cursor+n)/30,5),source='project/'+shot+'.blend',firstFrame=1,lastFrame=n))
   if shot=='ice_hall':
    shots_used[-1].update(transition=dict(source='project/ice_resolve.blend',firstFrame=1,lastFrame=12,blendIn=cursor+152,blendOut=cursor+164))
   if tag=='walk':
    import math
    shot_data=shots_used[-1]
    pickup=cursor>=510
    local=cursor-510 if pickup else cursor
    shot_data.update(source=deliver[-1]['closingSource' if pickup else 'rawSource'],firstFrame=1+local,lastFrame=local+n,resampling='Native render per exposure using edit/19-shutter.json on the same path as the 60 Hz take')
   markers.append(dict(id=clip,frame=cursor,label=('Beat' if tag=='walk' and cursor not in [0,54,292,430] else 'Cut')+' • '+shot))
   ranges.append(dict(id=clip,scene=shot,first=cursor,last=cursor+n-1,checks=['framing','continuity','first and last visible frame','phone legibility','sound alignment']))
   cursor+=n
  if not cues.exists():continue
  events=read(cues)
  for track in sorted(set(e['track'] for e in events)|{'room'}|({'hall'} if (ROOT/f'edit/audio/{tag}-hall.wav').is_file() else set())):
   tracks.append(dict(id=clip,name=track,origin=0,source=f'edit/audio/{tag}-{track}.wav'))
  sync.append(dict(id=clip,frameRate=30,samplesPerFrame=1600,offsetSamples=0,mix=f'edit/audio/{tag}-mix.wav',cueSheet=f'edit/audio/{tag}-cues.json',cues=len(events)))
  for e in events:
   if e.get('source') and e['name'] not in refs:refs.append(e['name'])
 files=[str(f.relative_to(ROOT)).replace(chr(92),'/') for f in (ROOT/'assets').rglob('*') if f.is_file() and (f.suffix!='.mp3' or f.stem in refs) and not f.stem.startswith('af_bella')]
 data=dict(version=2,brief=dict(audience='English-speaking adult viewers who like bluffing games, short mysteries and tactile CGI',purpose='Let each film stand on a distinct joke, fantasy, decision or referral benefit.',destination='Instagram Reels, YouTube Shorts and other vertical feeds',tone='Warm after-hours Art Deco tavern. Deadpan surprises, selective sound and precise copy.',mustKeep=['18 original concepts and the added first-person walk','An original character-free visual world','A clear separation of the free skin, a full-game purchase and a reviewed commission','E-drive workspaces and deliverables'],mustAvoid=['People or body parts in frame','English speech from Doubao','Invented codes, payouts and guaranteed outcomes','Misrepresenting promotional scenes as captured gameplay']),delivery=dict(width=1080,height=1920,fps='30/1',audioHz=48000,colour='Rec.709',audioLUFS=-15,master='1440 × 2560 ProRes 422 HQ 10-bit + PCM24',frameRange='Zero-based edit positions with exclusive out points. Source frames start at one.',clips=deliver),sources=sorted(files),synchronization=sync,selects=sorted(set([b['source'] for b in shots_used]+['project/ice_resolve.blend'])),outputBeats=shots_used,tracks=tracks,reviewMarkers=markers,reviewRanges=ranges)
 (ROOT/'edit/editorial-plan.json').write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding='utf8')
 print(len(deliver),'briefs,',len(shots_used),'shots,',len(tracks),'audio stems')
if __name__=='__main__':plan()
