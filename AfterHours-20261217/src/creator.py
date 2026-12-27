"""Add the creator’s real invitation code to the creator cut.
The program checks the same ASCII format as the game. It does not contact the server.
"""
import re,sys,os
from pathlib import Path
import finish as F
from inspectcuts import inspect
from slate import ROOT
def build(code='',preview=False):
 if code and not re.fullmatch('[A-Z0-9]{6,12}',code):
  raise ValueError('Expected 6–12 uppercase letters or digits. Confirm the active personal code in King’s Table.')
 os.environ['KT_CREATOR_CUT']='1'
 if code:os.environ['KT_CREATOR_PRINT']=code
 else:os.environ.pop('KT_CREATOR_PRINT',None)
 slug='15-Two-Tables-Creator'+('-Personalized' if code else '')
 F.NAMES['invite']=slug
 F.encode('invite',prev=preview)
 if preview:
  inspect('invite',True,ROOT/'previews'/(slug+'.mp4'))
  return
 F.publish('invite','release/alternates')
 inspect('invite',False,ROOT/'release'/'alternates'/(slug+'.mp4'))
if __name__=='__main__':
 code=''
 if '--personalize' in sys.argv:
  print('Use the active referral code of the creator appearing in the post. It will be visible in the video.\nThe export runs locally. No online check or upload is performed.')
  code=input('Referral code (6–12 letters or digits) > ').strip()
  if code and not code.isascii():raise ValueError('Only ASCII letters and digits are valid.')
  code=code.upper()
  if not code:
   print('No code supplied. No changes made.')
   sys.exit(0)
 build(code,'--preview' in sys.argv)
