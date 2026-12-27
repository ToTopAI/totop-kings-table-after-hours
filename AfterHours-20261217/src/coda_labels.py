"""Keep duration labels, receipt files, source offsets, and QC totals consistent with the approved ending."""
from pathlib import Path
from slate import ROOT
from shutil import copy2
history=ROOT/'edit/history/walk-original'
def put(file,pairs):
 p=ROOT/file
 b=history/'labels'/file
 b.parent.mkdir(parents=True,exist_ok=True)
 if not b.exists():copy2(p,b)
 s=p.read_text(encoding='utf8')
 for old,new in pairs:
  if new in s:continue
  assert old in s,(file,old)
  s=s.replace(old,new)
 p.write_text(s,encoding='utf8')
def revise():
 put('src/finish.py',[("('hinge',84),('reserved',80)","('hinge',84),('reserved',80),('invitation',210)")])
 put('src/room.py',[('横版 17 秒','横版 24 秒')])
 put('src/collection.py',[('横屏17秒','横屏24秒')])
 put('src/archivecheck.py',[("['frames']==1728","['frames']==2940"),("==8339","==8549")])
 put('src/colors.py',[('510,540,522,420,1728','510,540,522,420,1728,720,2940')])
 put('src/room/player.js',[("if(cut.key==='instrumental')note.push", """if(movie.id===19&&['main','wide'].includes(cut.key))note.push('24 秒剪辑版，结尾保留一整段爵士乐句。选 4K 版可听完酒馆原曲。');
 if(cut.key==='instrumental')note.push""")])
 put('src/room/inspect.cjs',[('横版 17','横版 24')])
 put('src/room/editorial.json',[("第一视角穿过雨夜街口。让红车驶出画面，顺着积水的倒影抬头。最后亲自推门。","第一视角穿过雨夜街口，推门入座。积水里那圈玫瑰牌在桌上再次升起，收成一张黑金邀请函。"),("What did you notice first, the reflection or the cards?","Did you spot the same rose in the puddle and on the table?")])
 put('src/room/player.js',[('28.8 秒连续镜头。若浏览器播放不流畅，可下载后用本地播放器打开。','49 秒连续镜头，完整保留入座后的爵士曲。若浏览器播放不流畅，可用本地播放器打开。')])
 put('src/plans.py',[("rawSource='play/capture/ivory-edit/f.rgb',native=", "rawSource='play/capture/ivory-edit/f.rgb',closingSource='play/capture/ivory-radio/f.rgb',staging='src/closing.py',native="),("    shot_data.update(source=deliver[-1]['rawSource'],firstFrame=1+cursor,lastFrame=cursor+n,","    pickup=cursor>=510\n    local=cursor-510 if pickup else cursor\n    shot_data.update(source=deliver[-1]['closingSource' if pickup else 'rawSource'],firstFrame=1+local,lastFrame=local+n,")])
 put('src/shutter.py',[("resolution='3840 × 2160 or 2160 × 3840',exposures=seq)","resolution='3840 × 2160 or 2160 × 3840',exposures=seq+json.loads((stage/'closing.json').read_bytes()))"),(" sync()\n tracks()", " sync()\n import stagehand\n stagehand.sync()\n stagehand.orders()\n tracks()")])
 put('README.md',[("短版重新安排了速度、转场和运动模糊。两个 4K 60p 版本各保留连续 28.8 秒镜头，录制规格与实际电脑可运行的实时帧率是两件事。","两条 24 秒版分别为竖屏和横屏剪辑，进门后保留一段 8 秒爵士乐句和约 3 秒余韵。两个 4K 60p 版本各保留连续 49 秒镜头，包含游戏里完整的约 24 秒爵士曲。拍摄工程在 [play/camera](play/camera/)，桌上玫瑰牌的演出脚本为 [arrival.gd](play/camera/arrival.gd)。可交互版保留 28.8 秒的引导路线，走完即可自由移动。录制帧率不等于实时运行帧率。")])
 put('release/README.md',[("19 的 17 秒横版，以及横、竖各一条 28.8 秒无切镜 4K 60p 版。","19 的 24 秒横版，以及横、竖各一条 49 秒无切镜 4K 60p 版。24 秒版选用完整乐句，49 秒版从进门起放完酒馆爵士曲，两者都有独立设计的终止和弦。")])
if __name__=='__main__':revise()