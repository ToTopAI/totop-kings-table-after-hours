"""Inspect the entire delivery, including alternate edits. Verification only, no publishing or scene changes."""
from pathlib import Path
from fractions import Fraction
import hashlib,json,os,re,csv,subprocess as sp,sys,time,zipfile
from slate import ROOT,TITLES,NAMES
from finish import frames
from flat import sha
from collection import listing
from PIL import Image
proof=ROOT/'proof'
release=ROOT/'release'
def read(p):return json.loads(p.read_bytes())
def ffprobe(p):
 return json.loads(sp.check_output(['ffprobe','-hide_banner','-v','error','-show_streams','-of','json',str(p)]))['streams']
def dump(p,doc):
 draft=p.with_suffix('.next')
 draft.write_text(json.dumps(doc,ensure_ascii=False,indent=2),encoding='utf8')
 draft.replace(p)
def identity(p,selector='0:v:0'):
 return sp.check_output(['ffmpeg','-nostdin','-loglevel','error','-xerror','-i',str(p),'-map',selector,'-codec','copy','-f','hash','-hash','sha256','-']).strip().decode('ascii')
def check_clock(t):
 h,m,s,ms=map(int,re.split('[:,]',t))
 return h*3600+m*60+s+ms/1000
def srt(tag):
 path=release/'captions'/(NAMES[tag]+'.en.srt')
 rows=path.read_text(encoding='utf8').strip().split('\n\n')
 cues=read(ROOT/'edit'/'audio'/(tag+'-words.json'))
 assert len(rows)==len(cues)
 cursor=0
 for j,(q,z) in enumerate(zip(rows,cues),1):
  num,code,*words=q.split('\n')
  a,b=[check_clock(x)for x in code.split(' --> ')]
  assert int(num)==j and cursor<=a<b<=frames(tag)/30 and len(words)<=2,(tag,code,words)
  assert max(map(len,words))<=42 and ' '.join(words)==' '.join(z['line'].split()),(tag,words)
  assert abs(a-z['start'])<.001 and abs(b-z['end'])<.001
  cursor=b
 return len(rows)
def packet_layout(p):
 # Read top-level MP4 boxes and verify the index precedes picture data for progressive playback.
 sz=p.stat().st_size
 headers=[]
 with p.open('rb')as fp:
  while fp.tell()+8<=sz:
   pos=fp.tell();length=int.from_bytes(fp.read(4),'big');key=fp.read(4).decode('ascii')
   if length==1:length=int.from_bytes(fp.read(8),'big')
   if not length:length=sz-pos
   assert length>=8 and pos+length<=sz,(p,key,length)
   headers.append(key);fp.seek(pos+length)
 return headers.index('moov')<headers.index('mdat')
def social(p):
 name=p.stem
 audit=read(proof/(name+'-validation.json'))
 assert audit['passed'] and all(audit['checks'].values()) and audit['checks']['full_decode'] and audit['checks']['rec709']
 digest=sha(p)
 assert digest==audit['sha256'],name
 v,a=ffprobe(p)
 assert v['codec_name']=='h264' and v['pix_fmt']=='yuv420p' and v['codec_type']=='video'
 assert all(v[k]=='bt709'for k in ['color_space','color_transfer','color_primaries']),name
 assert a['codec_name']=='aac' and a['sample_rate']=='48000' and a['channels']==2 and a['codec_type']=='audio'
 n=int(v['nb_frames']);rate=Fraction(v['avg_frame_rate']);dur=n/rate
 assert float(v['start_time'])==float(a['start_time'])==0.0
 assert abs(float(v['duration'])-float(dur))<.001 and abs(float(a['duration'])-float(dur))<.032
 assert Fraction(v['r_frame_rate'])==rate and rate in (30,60)
 assert [v['width'],v['height']]==(([3840,2160] if '-Wide-' in name else [2160,3840]) if '-60p' in name else [1920,1080] if name.endswith('-Wide') else [1080,1920])
 assert packet_layout(p),name
 if name.endswith('-Music-SFX'):
  origin=name.removesuffix('-Music-SFX')
  main=release/(origin+'.mp4')
  assert identity(p)==identity(main)
  assert identity(p,'0:a:0')!=identity(main,'0:a:0')
  cont=read(proof/(origin+'-continuity.json'))
  assert cont['sha256']==sha(main)
 else:
  cont=read(proof/(name+'-continuity.json'))
  assert cont['sha256']==digest
 assert cont['frame_count']==n==sum(k['n']for k in cont['shots'])
 i,pk=float(audit['loudness']['input_i']),float(audit['loudness']['input_tp'])
 assert -17<=i<=-13 and pk<=-1,(name,i,pk)
 return dict(file=p.relative_to(release).as_posix(),sha256=digest,bytes=p.stat().st_size,width=v['width'],height=v['height'],frames=n,seconds=round(float(dur),6),fps=int(rate),lufs=i,truePeak=pk,video=v['codec_name'],audio=a['codec_name'],sampleHz=int(a['sample_rate']),channels=2,colour='Rec.709',faststart=True,decoded=True)
def mezz(path,replace=False):
 report=proof/(path.stem+'-archive.json')
 cached=read(report)if report.exists() else {}
 if not replace and cached.get('bytes')==path.stat().st_size and cached.get('mtime')==path.stat().st_mtime_ns and cached.get('full_decode'):return cached
 v,a=ffprobe(path)
 rate=Fraction(v['avg_frame_rate']);count=int(v['nb_frames'])
 assert v['codec_tag_string']=='apch' and v['pix_fmt']=='yuv422p10le' and v['codec_name']=='prores'
 assert all(v[k]=='bt709'for k in ['color_space','color_transfer','color_primaries'])
 assert a['codec_name']=='pcm_s24le' and a['sample_rate']=='48000' and a['channels']==2
 assert abs(float(a['duration'])-float(count/rate))<.0001
 assert rate in [30,60] and Fraction(v['r_frame_rate'])==rate
 wide='-Wide'in path.stem
 assert [v['width'],v['height']]==(([3840,2160]if wide else [2160,3840]) if rate==60 else [2560,1440]if wide else [1440,2560]),path
 sha256=sha(path)
 old=proof/(path.name+'-rec709.json')
 normalized=proof/(path.stem+'-mezzanine.json')
 if old.exists():
  test=read(old)
  assert test['after']==sha256 and test['decode_sha256_before']==test['decode_sha256_after']
  via='unchanged decoded stream hashes'
 elif normalized.exists():
  test=read(normalized)
  assert test['full_decode'] and test['sha256']==sha256
  via='clean pass'
 else:
  sp.run(['ffmpeg','-v','error','-xerror','-nostdin','-threads','4','-i',str(path),'-map','0:v:0','-map','0:a:0','-f','null','-'],check=True)
  via='ffmpeg decode'
 item=dict(file=path.relative_to(ROOT).as_posix(),width=v['width'],height=v['height'],sha256=sha256,frames=count,fps=int(rate),bytes=path.stat().st_size,mtime=path.stat().st_mtime_ns,full_decode=True,via=via)
 dump(report,item)
 print('Master',path.stem,count,via,flush=True)
 return item
def master(paths,final=False):
 masters={}
 for p in paths:
  if p.stem.endswith('-working'):continue
  masters[p.stem]=mezz(p)
 if final:
  assert set(NAMES.values())<=masters.keys()
  for n in NAMES.values():
   assert masters[n]['frames']==masters[n+'-Clean']['frames']
  for n in ('00-After-Hours','12-The-Fifth-King-Rematch','19-The-Last-Turn-Wide'):
   assert masters[n]['frames']==masters[n+'-Clean']['frames']
  for n in ('19-The-Last-Turn-Portrait-60p','19-The-Last-Turn-Wide-60p'):
   assert masters[n]['frames']==2940
  dump(proof/'all-master-checks.json',masters)
 print(len(masters),'masters verified',flush=True)
def check(final=False):
 rows=[];assets=[]
 for uid,fn,file,formal in listing():
  if not formal:
   assert not final,uid
   continue
  data=social(file)
  data['id']=uid;data['chinese']=fn
  if uid.isnumeric() and int(uid)>0:
   tag=TITLES[int(uid)-1][0]
   assert NAMES[tag]==file.stem and frames(tag)==data['frames']
   cover=release/'covers'/(file.stem+'.jpg')
   with Image.open(cover)as art:
    assert art.size==(1080,1920)
    art.verify()
   if tag in ['demand','idle','house','encore']:data['spokenLines']=srt(tag)
  rows.append(data)
  assets.append(file)
  print('OK',uid,data['frames'],data['lufs'],data['truePeak'],flush=True)
 if final:
  assert len(rows)==29 and len(set(q['sha256']for q in rows))==len(rows)
  assert sorted(assets)==sorted(p for p in release.rglob('*.mp4') if 'Personalized' not in p.stem)
  assert sum(q['frames']for q in rows if len(q['id'])==2 and q['id']!='00')==8549
  assert sum(q.get('spokenLines',0) for q in rows)==20
 dump(proof/'all-release-checks.json',rows)
 print(len(rows),'social cuts',sum(q['frames']for q in rows),'frames',round(sum(q['seconds'] for q in rows),3),'seconds',flush=True)
if __name__=='__main__':
 if os.name=='nt':
  import ctypes
  ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
 args=sys.argv[1:]
 if '--masters' in args:
  names=[a for a in args if not a.startswith('-')]
  paths=[ROOT/'masters'/(s+'.mov')for s in names] if names else sorted((ROOT/'masters').rglob('*.mov'))
  master(paths,'--final'in args)
 else:check('--final'in args)
