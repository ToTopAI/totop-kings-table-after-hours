"""Verify the archived packet count before releasing the uncompressed 20.2-second temporary capture from this recording run."""
from salute import *
def release_take(take):
 assert take in ('ivory','carmine')
 name,staged,sent,records=stage_files(take,True)
 w,h=T.files(take)[:2]
 assert (DIR/(name+'.mov')).is_file()
 checkVideo(DIR/(name+'-end.mov'),1212,60,w,h)
 timing=read(DIR/(name+'-take.json'))
 assert timing['new_frames']==1212 and timing['samples']==2940
 parent=(ROOT/'play'/'capture'/(take+'-album'))
 buf=parent/'f.rgb'
 if not buf.exists():return
 assert parent.resolve()==parent and buf.resolve()==buf and not os.path.islink(buf) and buf.stat().st_nlink==1
 assert ROOT.resolve().drive=='E:'and buf.is_relative_to(ROOT/'play/capture')
 assert buf.stat().st_size==1212*3840*2160*3
 assert len(read(parent/'fmotion.json'))==1212
 info={'transient':buf.relative_to(ROOT).as_posix(),'temporary_frame_bytes':buf.stat().st_size,'camera_log':(parent/'fmotion.json').relative_to(ROOT).as_posix(),'recording':'masters/'+name+'.mov','offset':1728,'lastFrameExclusive':2940,'stage':staged.relative_to(ROOT).as_posix(),'identity':sha(staged)}
 write(parent/'recording.json',info)
 if '--release' in sys.argv:
  buf.unlink()
  print('Released raw scratch',buf,flush=True)
 else:print('Ready',info)
if __name__=='__main__':
 for t in sys.argv[1:]:
  if not t.startswith('-'):release_take(t)
