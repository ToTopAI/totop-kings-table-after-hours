from atelier import *
def checklat_test():
 la=P.lattices.new("Temple")
 lay=link(P.objects.new("Warp",la))
 la.points_u=18;la.points_v=2;la.points_w=23
 for i in [0,1,16,17,18,35,36,827]:
  p=la.points[i];print(i,p.co,p.co_deform)
 print('lat fields',la.interpolation_type_u)
 o=block('Test',(0,0,0),(1.,.113,1.),gold,.071)
 mod=o.modifiers.new('Curve','LATTICE');mod.object=lay
 b=lay.shape_key_add(name='Basis',from_mix=False);print(b.data[0].co, b.data[-1].co)
 test=lay.shape_key_add(name='Curl',from_mix=False)
 la.shape_keys.use_relative=False
 print('test',test.frame,len(test.data))
 import numpy as np
 xyz=np.zeros(len(test.data)*3,dtype='float32');test.data.foreach_get('co',xyz);print(xyz[:18])
 test.data.foreach_set('co',xyz)
 print('success')
 lens((0,-3,0),(0,0,0))
