"""19 • The Last Turn. One walkable street and the opening door.
Everything used in the live capture is built in the source coordinates of the Blender set.
"""
from atelier import *
import numpy as np
import district as D,grand as G,belle as B,club as U
import transfer as E
ROAD=5.44;FRONT=10.526;H=.113;ARCH=.806
def night():
 D.palette()
 E.element(G.stain,rgb='f3b24a',e='ffa435',power=2.622,group=7,rough=.21)
 E.element(G.cream,rgb='b18563',group=2)
 E.element(G.deco,rgb='977561',group=2)
 E.element(G.greenstone,rgb='18312d',group=4,rough=.183)
 E.element(G.wrt,rgb='ffd88e',e='e7822a',power=.216)
 E.element(G.bois,rgb='702a11',group=1)
 E.element(G.cherry,rgb='58200e',group=1)
 E.element(deep,rgb='44020b',group=5)
 E.element(sherry,rgb='7c0b0f',group=5)
 E.element(silk,rgb='911228',group=5)
 E.element(G.lincoln,rgb='0b3729',rough=.371,group=5)
 for i,m in enumerate(D.chiffon):
  E.element(m,e=['ff933e','ffd78a','fc822b','ffaf5d','7cb6ea','524457'][i],power=[.977,1.421,.667,1.561,.572,.0714][i],group=7)
def building(name):
 root=E.kit(name,(FRONT,0,H),rot=(0.,0.,-pi/2))
 root.scale=(ARCH,)*3
 return root
def grab(begin,parent,skip=None):
 for o in set(P.objects)-begin-{parent}:
  if o==skip:continue
  if not o.parent:o.parent=parent
def preview(pos,tar,l=34.):
 scene.frame_end=1
 lens(pos,tar,l,.293)
def threshold():
 root=building('House')
 before=set(P.objects)
 G.main_wall(False)
 both=G.threshold('single')
 for sign,leaf in both:
  E.mark(leaf,'LeafL' if sign<0 else 'LeafR')
  # Raised inner panels are visible at the end of the walk.
  frame=empty('Innermost reveal',(-sign*.678,.101,.017),leaf,(0.,0.,pi))
  for z,h in [(.763,.748),(2.286,2.148)]:
   block('Inside panel',(0.,-.021,z),(1.102,.064,h),G.cherry,.018,par=frame)
   G.upright('Inner beading',0,-.068,z,1.134,h+.018,.013,gold,.023,frame)
   G.upright('Raised panel',0,-.069,z,.971,h-.127,.009,bronze,.026,frame)
  for z in [1.188,1.869]:cyl('Return',(-sign*1.201,.141,z),.047,.216,gold,.006,(pi/2,0.,0.),leaf)
  cyl('Polished grip',(-sign*1.201,.218,1.528),.041,.834,bronze,.017,par=leaf)
 for s in (-1,1):
  G.palm((s*3.033,-.639,.002),.984,seed=161+3*s)
  G.palm((s*7.824,-.771,.002),.911,seed=s*3+79)
  area('Warm spill',(s*3.011,-1.148,3.528),(s*2.7,-.118,.337),41.,'ffc378',.916,2.371)
  for j in range(2):
   G.shade((s*(4.766+1.493*j),.467,1.259),1.397)
   cyl('Stand',(s*(4.766+1.493*j),.541,1.161),.542,.169,G.jasper,.017)
   cyl('Walnut',(s*(4.766+1.493*j),.542,.451),.23,1.071,G.bois,.016)
 # An additional reveal and fine weatherstripe make the opposing leaves legible without UI.
 for i in range(3):
  block('Threshold',(0.,-.147-i*.072,.019),(2.728,.052,.031),bronze if i else G.patina,.004)
 for m in P.materials:
  if 'Burgundy canvas' in m.name:E.element(m,rgb='821020',rough=.526,group=5)
  if 'Emerald leaf' in m.name:E.element(m,group=10)
 grab(before,root)
 return root,both
def walk_door():
 night()
 root,leaves=threshold()
 preview((6.742,0.,1.576),(FRONT,0.,1.665),31.)
 E.export('door')

def walk_inn():
 import taproom as R
 night()
 root=R.saloon()
 preview((11.226,.034,1.641),(14.388,-.73,1.478),26.)
 E.export('inn')
def walk_arcade():
 import capital as K
 night()
 K.highstreet()
 preview((6.432,-19.341,1.671),(.313,16.107,6.444),26.)
 E.export('arcade')
def walk_horizon():
 import capital as A
 night()
 A.skyline()
 preview((5.834,-17.434,1.569),(.0,67.81,18.151),28.)
 E.export('horizon')
def walk_lane():
 import boulevard as F
 night()
 F.dressing()
 preview((6.814,-23.873,1.671),(.0,15.347,7.741),28.)
 E.export('lane')
def walk_nocturne():
 import touring as T
 night()
 T.build()
 stage_world(.457)
 preview((4.312,6.173,2.041),(.0,.0,.742),30.)
 E.export('nocturne')
def walk_setting():
 import setting
 night()
 setting.table()
 preview((14.62,2.05,1.731),(14.959,3.523,.981),28.)
 E.export("setting")
def walk_cinema():
 import backlot
 backlot.build()