"""Clean ProRes masters for the trailer and the second opening hand. Import this file only for the two extra cuts."""
from contextlib import contextmanager,ExitStack
import sys,os
import plates as P
import midnight as T
import rematch as R
from finish import ROOT,slug
import finish as F
original=P.pictures
originalShots=P.shots
P.props=F.props
P.shots=lambda tag: T.cuts if tag=='trailer' else [(k,n)for k,first,n in R.parts] if tag=='queens' else originalShots(tag)
@contextmanager
def plates(tag,small=False,wide=False):
 if tag=='trailer':
  seq=T.schedule()
  with ExitStack() as stack:
   media={t:stack.enter_context(original(t,False)) for t,_,_ in T.MAP}
   def image_at(i):
    t,k=seq[i]
    return media[t](k)
   yield image_at
 else:
  with original(tag,small,wide) as images:yield images
P.pictures=plates
if __name__=='__main__':
 if os.name=='nt':
  import ctypes
  ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
 P.cv.setNumThreads(3)
 for tag in sys.argv[1:]:
  assert tag in ['trailer','queens']
  P.make(tag)
