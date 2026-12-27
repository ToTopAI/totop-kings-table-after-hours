"""Native editorial projects. Run via Blender --factory-startup --app-template Video_Editing -b -noaudio -P src/nle.py -- <film id>."""
import bpy,os,sys,json,warnings
from pathlib import Path
ROOT=Path(os.environ['KTROOT']).resolve()
assert ROOT.drive.upper()=='E:'
sys.path.insert(0,str(ROOT/'src'))
from slate import NAMES,TITLES
warnings.simplefilter('ignore',DeprecationWarning)
def read(p):return json.loads(p.read_bytes())
plan=read(ROOT/'edit'/'editorial-plan.json')
work=ROOT/'project'/'edits'
work.mkdir(parents=True,exist_ok=True)
exports=ROOT/'edit'/'exports'
exports.mkdir(exist_ok=True)
stems=ROOT/'edit'/'audio'
proof=ROOT/'proof'
def set_rel(path):return '//'+os.path.relpath(path,work).replace('\\','/')
def movie(seq,name,path,ch,total,left,right,color=4):
 assert path.is_file(),path
 s=seq.strips.new_movie(name,str(path),channel=ch,frame_start=1)
 assert s.content_duration==total and s.fps==30,(path,s.content_duration,total,s.fps)
 assert s.elements[0].orig_width==1440 and s.elements[0].orig_height==2560
 s.left_handle_offset=left
 s.right_handle_offset=total-right
 s.blend_type='REPLACE'
 s.color_tag=f'COLOR_{color:02d}'
 s.select=False
 assert s.left_handle==left+1 and s.right_handle==right+1
 return s
def sound(seq,path,ch,length,name,color=6,mute=True):
 assert path.is_file(),path
 a=seq.strips.new_sound(name,str(path),channel=ch,frame_start=1)
 a.show_waveform=True;a.color_tag=f'COLOR_{color:02d}';a.select=False
 assert a.content_duration==length and a.sound.channels=='STEREO',(path,a.content_duration,length)
 seq.channels[ch].name=name
 seq.channels[ch].mute=mute
 return a
def extra(tag):
 name={'trailer':'00-After-Hours','queens':'12-The-Fifth-King-Rematch'}[tag]
 NAMES[tag]=name
 record=read(proof/(name+'-Clean-mezzanine.json'))
 routes=record['shots']
 plan['delivery']['clips'].append(dict(id=name,name='午夜之后' if tag=='trailer' else '再战一局',frameCount=sum(n for _,n in routes),master=f'masters/{name}.mov'))
 pos=0
 for shot,n in routes:
  plan['outputBeats'].append(dict(id=name,scene=shot,timelineIn=pos,timelineOut=pos+n))
  plan['reviewMarkers'].append(dict(id=name,frame=pos,label=shot))
  pos+=n
 for p in sorted(stems.glob(tag+'-*.wav')):
  title=p.stem[len(tag)+1:]
  if title not in ['mix','master']:
   plan['tracks'].append(dict(id=name,name=title,source=p.relative_to(ROOT).as_posix()))
def save(tag):
 if tag in ('queens','trailer'):extra(tag)
 name=NAMES[tag]
 sc=bpy.context.scene
 sc.name=name
 group=next(q for q in plan['delivery']['clips'] if q['id']==name)
 n=group['frameCount']
 markers=[i for i in plan['reviewMarkers'] if i['id']==name]
 tracks=[t for t in plan['tracks'] if t['id']==name]
 cuts=[s for s in plan['outputBeats'] if s['id']==name]
 mix=stems/(tag+'-master.wav')
 me=stems/(tag+'_fx-master.wav')
 clean=ROOT/'masters'/'plates'/(name+'-Clean.mov')
 project=work/(name+'.blend')
 assert read(proof/(name+'-validation.json'))['passed'] and read(proof/(name+'-Clean-mezzanine.json'))['full_decode']
 assert cuts[0]['timelineIn']==0 and cuts[-1]['timelineOut']==n
 sc.render.resolution_x=1440;sc.render.resolution_y=2560
 sc.render.resolution_percentage=100
 sc.render.pixel_aspect_x=sc.render.pixel_aspect_y=1
 sc.render.fps=30;sc.render.fps_base=1
 sc.frame_start=1;sc.frame_end=n
 sc.render.image_settings.media_type='VIDEO';sc.render.image_settings.file_format='FFMPEG'
 sc.render.ffmpeg.format='MPEG4';sc.render.ffmpeg.codec='H264'
 sc.render.ffmpeg.constant_rate_factor='PERC_LOSSLESS'
 sc.render.ffmpeg.audio_codec='AAC';sc.render.ffmpeg.audio_bitrate=256
 sc.render.ffmpeg.audio_mixrate=48000;sc.render.ffmpeg.audio_channels='STEREO'
 sc.render.filepath=set_rel(exports/(name+'-Recut'))
 sc.render.use_sequencer=True
 sc.display_settings.display_device='sRGB';sc.view_settings.view_transform='Standard';sc.view_settings.look='None'
 sc.sequencer_colorspace_settings.name='sRGB'
 sc.sync_mode='AUDIO_SYNC'
 seq=sc.sequence_editor_create()
 seq.use_prefetch=False
 seq.proxy_dir=set_rel(ROOT/'edit'/'work'/'proxies')
 sound(seq,mix,1,n,'MIX | English',color=4,mute=False)
 dub=any(t['name']=='voice' for t in tracks)
 if dub:sound(seq,me,2,n,'M&E | No VO',color=5)
 else:seq.channels[2].name='Spare | VO'
 # Channel 3 serves as a negative on the same edit boundaries. Channel 4 is the finished treatment.
 seq.channels[3].name='Clean plates';seq.channels[4].name='English edit'
 for j,q in enumerate(cuts,1):
  s=movie(seq,('%02d   '%j)+q['scene'].split('_',1)[1].upper(),clean,3,n,q['timelineIn'],q['timelineOut'],5 if j%2 else 6)
 main=movie(seq,'King’s Table  /  '+group['name'],ROOT/group['master'],4,n,0,n,2)
 seq.active_strip=main
 for j,t in enumerate(sorted(tracks,key=lambda t:(t['name']!='voice',t['name'] not in ('score','music'),t['name'])),5):
  sound(seq,ROOT/t['source'],j,n,'RAW | '+t['name'],color=3 if t['name']=='voice' else 7 if t['name'] in ('score','music') else 8)
 for m in markers:
  label=m['label'].split(' • ')[-1].split('_',1)[-1]
  sc.timeline_markers.new(label.replace('_',' ').title(),frame=m['frame']+1)
 for area in bpy.context.screen.areas:
  if area.type=='FILE_BROWSER':
   space=area.spaces.active
   if space.params:space.params.directory=str(ROOT/'masters').encode('utf8')
  if area.type=='SEQUENCE_EDITOR':
   space=area.spaces.active
   if space.view_type=='SEQUENCER':
    space.show_region_ui=False
    if hasattr(space,'show_region_channels'):space.show_region_channels=True
 sc.frame_set(1)
 doc=bpy.data.texts.new('Read me • 剪辑指南')
 doc.write(f"""King’s Table   /   {group['name']}    •    {name}
{n} frames at 30 fps    •    1440 × 2560    •    48 kHz stereo
Mute channel 4 for text-free plates. In-world signs and printing remain.
Channel 1 is the stereo master. {('For new voices mute channel 1 and unmute 2.' if dub else 'Channel 2 is free for your own voice.') }
The muted raw tracks are pre-mix sources. Solo them at a low level. Keep the full mix muted when building a new mix.
Exports go to edit/exports. The supplied MP4 files in release have already passed separate delivery checks.
Keep masters, edit/audio and project/edits together. The project uses relative media paths.

第 4 轨是原版，关闭就能看到第 3 轨的干净画面。场景内的实物字样仍会保留。
第 1 轨为成片立体声。{('如需重配，关闭第 1 轨再开启第 2 轨。' if dub else '本片没有旁白，可以在第 2 轨加入你自己的声音。')}
第 5 轨及以上是混音前的原始声轨，初始静音。重新混音请先关掉前两轨，低音量试放。
制作副本时保留 masters、edit/audio 和 project/edits 的相对位置。推荐另存新工程。""")
 for v in seq.strips:
  if v.type=='MOVIE':v.filepath=set_rel(Path(v.filepath))
  else:v.sound.filepath=set_rel(Path(v.sound.filepath))
 prefs=bpy.context.preferences.filepaths;prefs.save_version=0
 temp=work/(name+'-check.blend')
 bpy.ops.wm.save_as_mainfile(filepath=str(temp),compress=True,relative_remap=False,check_existing=False)
 bpy.ops.wm.open_mainfile(filepath=str(temp),load_ui=True,use_scripts=False)
 sc=bpy.context.scene
 seq=sc.sequence_editor
 assert len(seq.strips)==len(cuts)+len(tracks)+2+int(dub) and len(sc.timeline_markers)==len(cuts)
 assert sc.frame_start==1 and sc.frame_end==n and sc.render.fps==30
 result=dict(name=name,project=project.relative_to(ROOT).as_posix(),clips=[],markers=[dict(name=mo.name,frame=mo.frame) for mo in sc.timeline_markers])
 for s in seq.strips:
  p=s.filepath if s.type=='MOVIE' else s.sound.filepath
  assert p.startswith('//') and Path(bpy.path.abspath(p)).resolve().is_file(),p
  assert s.content_duration==n
  assert seq.channels[s.channel].mute==(s.channel==2 or s.channel>4)
  result['clips'].append(dict(track=s.channel,name=s.name,media=p,start=s.left_handle,end=s.right_handle,silent=seq.channels[s.channel].mute))
 for i in (3,4):
  spans=sorted([(s.left_handle,s.right_handle) for s in seq.strips if s.channel==i])
  assert spans[0][0]==1 and spans[-1][1]==n+1 and all(a[1]==b[0] for a,b in zip(spans,spans[1:])),spans
 temp.replace(project)
 (proof/(name+'-edit-project.json')).write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding='utf8')
 print('OK',name,n,'frames;',len(cuts),'shots;',len(tracks),'stems',flush=True)
if __name__=='__main__':
 jobs=sys.argv[sys.argv.index('--')+1:]
 assert len(jobs)==1
 save(jobs[0])
