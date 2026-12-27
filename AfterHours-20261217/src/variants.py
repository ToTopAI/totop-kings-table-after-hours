"""Secondary deliverables. Uses the verified release video bitstream without recompression."""
from finish import *
import textwrap
def srt_clock(t):
 n=round(t*1000)
 return f'{n//3600000:02}:{n//60000%60:02}:{n//1000%60:02},{n%1000:03}'
def caps(tag="house"):
 items=json.loads((ROOT/'edit/audio'/(tag+'-words.json')).read_text(encoding='utf8'))
 dest=ROOT/'release'/'captions'
 dest.mkdir(exist_ok=True)
 s=[]
 for j,line in enumerate(items):
  start,end,txt=line['start'],line['end'],line['line']
  if txt.startswith('When a friend'):txt=txt.replace('it for','it\nfor')
  elif txt.startswith('and a platform'):txt=txt.replace('percent of','percent\nof')
  elif 'any one request' in txt:txt=txt.replace('any one request','any one\nrequest')
  else:txt=textwrap.fill(txt,37)
  s.append(f'{j+1}\n{srt_clock(start)} --> {srt_clock(end)}\n{txt}\n')
 p=dest/(slug(tag)+'.en.srt')
 p.write_text('\n'.join(s),encoding='utf8');print(p)
def instrumental(tag='house'):
 name=slug(tag)+'-Music-SFX.mp4'
 dest=ROOT/'release'/'alternates'/name
 candidate=ROOT/'edit'/name
 ref=ROOT/'release'/(slug(tag)+'.mp4')
 track=master_audio(tag+'_fx')
 cmd=['ffmpeg','-loglevel','error','-hide_banner','-y','-i',str(ref),'-i',str(track),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-ar','48000','-ac','2','-b:a','256k','-movflags','+faststart','-metadata','title=King’s Table | '+slug(tag).replace('-',' ')+' – Music & SFX',str(candidate)]
 sp.run(cmd,check=True)
 verify_release(tag,candidate,dest)
if __name__=='__main__':
 for tag in [s for s in sys.argv[1:] if not s.startswith('-')] or ['house']:
  caps(tag)
  if '--captions-only' not in sys.argv:instrumental(tag)
