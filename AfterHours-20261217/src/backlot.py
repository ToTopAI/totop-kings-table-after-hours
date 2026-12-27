"""Offline photography set for No. 19. Native Blender assemblies, camera and stage blocking transferred from Godot."""
from atelier import *
import atelier as A,walk as W,transfer as E,district as D
import numpy as np
import json
TRACK=ROOT/'play'/'proof'
ASSETS=ROOT/'play'/'source'
stairs=Matrix(E.M).inverted()
def matrix(a,camera=False):
 m=Matrix(np.array(a[:12]).reshape((4,3)).T).to_4x4()
 return stairs@m if camera else stairs@m@Matrix(E.M)
def silent_edges(source):
 m=source.copy()
 m.cycles.emission_sampling='NONE'
 return m
def gather():
 roots={}
 copies=[]
 stages=['door','inn','setting','lane','nocturne','arcade','horizon']
 for place in stages:
  with P.libraries.load(str(ROOT/'project'/('walk_'+place+'.blend')),link=False) as (a,b):b.objects=list(a.objects)
  group=P.collections.new('Set · '+place.upper())
  scene.collection.children.link(group)
  for ob in b.objects:
   if not ob or ob.type=='CAMERA' or ob.name.startswith('Focus pull'):continue
   group.objects.link(ob)
   if 'kt_part'in ob:roots[ob['kt_part']]=ob
   if 'kt_inst'in ob:copies.append(ob)
 C.view_layer.update()
 cache={}
 def instance(obj,ID):
  if ID not in cache:
   group=P.collections.new('Copies of '+ID)
   orig=roots[ID]
   inv=orig.matrix_world.inverted()
   for child in list(orig.children_recursive):
    if child.hide_render:continue
    linked=child.copy()
    linked.parent=None
    linked.matrix_world=inv@child.matrix_world
    group.objects.link(linked)
   cache[ID]=group
  obj.instance_type='COLLECTION'
  obj.instance_collection=cache[ID]
 for ob in copies:
  ID=ob['kt_inst']
  if ID=='Jules'and abs(ob.location.y+5.48)<.016:
   ID='RainGarden';ob.rotation_euler=(.0,)*3;ob.scale=(1.169,1.023,1.174)
  instance(ob,ID)
 # The same car silhouettes are instanced in a collection, using one animation channel per axle.
 orig=roots['Car']
 for i in range(4):roots['Wheel'+str(i)].parent=orig
 C.view_layer.update()
 cars=[orig]
 for j in range(15):
  ob=empty('Nocturne · street %02d'%j)
  instance(ob,'Car');cars.append(ob)
 for m in P.materials:
  if m.name.startswith(('High rise light','Sign in the sky','Blue octaves')):
   n=m.node_tree.nodes.get('Principled BSDF')
   if n:n.inputs['Emission Strength'].default_value*=.31
  if m.name.startswith('Cut crystal • honey'):
   n=m.node_tree.nodes['Principled BSDF']
   n.inputs['Base Color'].default_value=color('f5f2ef')
   n.inputs['Transmission Weight'].default_value=.983
   n.inputs['Roughness'].default_value=.054
   n.inputs['Emission Strength'].default_value=.0
   n.inputs['Metallic'].default_value=.011
  if m.name.startswith('Honey') or m.name.startswith('Melting ice'):
   n=m.node_tree.nodes['Principled BSDF']
   n.inputs['Base Color'].default_value=color('fac29b' if m.name.startswith('Honey') else 'e3eeff')
   n.inputs['Transmission Weight'].default_value=.88
   n.inputs['IOR'].default_value=1.328
   n.inputs['Metallic'].default_value=.018
   n.inputs['Emission Strength'].default_value=.054
  if m.name.startswith('The classic pack'):
   g=m.node_tree;b=g.nodes.get('Principled BSDF')
   tex=g.nodes.new('ShaderNodeTexImage');tex.image=P.images.load(str(ASSETS/'film/classic.png'),check_existing=True)
   g.links.new(tex.outputs['Color'],b.inputs['Base Color']);b.inputs['Metallic'].default_value=.071
  if m.name.startswith('Brass-lit lettering') or m.name.startswith('Inner burners'):m.cycles.emission_sampling='NONE'
 return roots,cars
def flat():
 for j,name in enumerate(['asphalt_02','concrete_tiles_02','wood_floor_deck']):
  from math import floor
  g=Shader('Night pass • '+name,'213040',.051 if j==2 else .18,.26,.431)
  uv=g.coord('Object')
  st=g.vec('MULTIPLY',uv,((.244,.244,1.)if j==0 else (.387,.387,1.)))
  size='2k'if j!=2 else '1k'
  color=g.image(ASSETS/'tile'/(name+'_diff_'+size+'.jpg'),st,'REPEAT').outputs[0]
  normal=g.image(ASSETS/'tile'/(name+'_nor_gl_'+size+'.jpg'),st,'REPEAT')
  normal.image.colorspace_settings.name='Non-Color'
  layer=g.noise(uv,1.143,4,.276)
  wet=g.remap(layer,.361,.548,.06,.32,True)
  base=g.mix(1.,color,['7d8fa9','787084','b47041'][j],'MULTIPLY')
  if j==2:base=g.mix(.59,base,'62210e','MULTIPLY')
  g.p('Base Color',base);g.p('Roughness',wet if j<2 else .196)
  g.p('Coat Roughness',g.mul(wet,.591))
  if j==0:g.p('Metallic',.559)
  if j==1:g.p('Metallic',.637)
  link=g.node('NormalMap');link.space='WORLD';g.set(link,'Color',normal.outputs[0]);g.set(link,'Strength',[.294,.211,.108][j])
  n=g.bump(g.noise(uv,42.683,4),.19,.00031,link.outputs['Normal'])
  g.p('Coat Normal',n)
  if j==0:block('Street',(.0,41.,-.12),(10.883,240.,.24),g.m)
  elif j==1:
   for s in [-1.,1.]:block('Sidewalk',(s*7.986,41.,.021),(5.094,240.,.184),g.m,.006)
  else:block('Parquet',(18.525,.0,.041),(16.018,13.478,.198),g.m,.001)
 m=surface('Road chalk','918d7f',.131,.313,.26)
 for j in range(28):block('Broken stripe',(.0,j*5.693-45.,.001),(.111,1.814,.002),m,.001)
 for s in (-1,1):block('Lane stripe',(5.077*s,41.,.001),(.091,180.,.002),m)
def light(roots):
 D.vault((-.761,131,83),2.181)
 for obj in P.objects:
  if obj.name.startswith('Midnight sky'):obj.scale=(349.,)*3
 D.horizon_haze(29.,.137);D.horizon_haze(56.13,.173);D.horizon_haze(106.,.146)
 sun=P.lights.new('Moonlight','SUN');sun.energy=1.281;sun.color=color('699dff')[:3];sun.angle=.154
 link(P.objects.new('Winter moon',sun),(12.,3.,42.),(.526,.532,.6))
 for x,y in json.loads((ASSETS/'models/lamps.json').read_bytes()):
  if not -36.<y<68.:continue
  p=point('Street lantern',(x,y,3.39),142.1,'ffad55',.218)
  if abs(y)<21.:area('Curb strip',(x,y,3.124),(x*.863,y+.31,.0),56.,'ffb574',1.714)
 for s in [-1.,1.]:
  for j in [-2,-1,0,1,2,3]:
   center=13.342*j
   if s>0 and j==0:continue
   for k in [-4.447,.0,4.447]:
    area('Shop · frontage',(s*9.994,center+k,2.334),(s*6.,center+k,.873),46.84,'ffb363',2.163,2.738)
    point('Display case',(s*11.412,center+k,2.1),57.21,'ffba67',.432)
   for k in [-5.,.0,5.]:
    area('Belt course',(s*9.667,center+k,5.74),(s*10.547,center+k,8.381),63.5,'fdc389',2.117)
   if (j==1 or j==-1)and s<0 or j in [-2,1]and s>0:
    point('Sodium',(s*9.2,center+2.413,5.447),412.7,'f71964'if j<0 else '19a6ff',1.39)
   if (j==-1 and s>0) or (j==1 and s<0):
    area('Cold neon',(s*9.892,center+4.11,7.538),(s*7.113,center+3.18,1.14),274.,'ff1956'if s>0 else '28c3ff',.84,3.81)
  point('Door · bar',(9.974,s*1.45,2.116),107.,'ffa84a',.316)
  for k in [2.64,6.271]:
   area('Door · reveal',(9.106,s*k,2.953),(10.526,s*k,1.086),128.,'ffbe6f',1.631)
  area('Amber pool',(9.827,s*2.778,2.53),(6.2,s*2.995,.0),94.,'ffab53',2.316)
 area('A letter behind the glass',(10.101,.0,3.085),(8.,.0,.13),171.6,'ffb659',2.013)
 for p,w in [((.0,3.671,2.618),221.),((.0,8.041,2.752),182.),((.0,12.6,2.681),171.),((-4.174,4.522,2.637),138.),((-4.223,9.352,2.769),116.),((4.316,1.837,2.623),116.),((-4.316,1.83,2.641),99.)]:
  x,y,z=p
  point('Lustre',(10.526+y,-x,z+.14),w,'ffbc6e',.461)
  point('Cove',(10.526+y,-x,3.939),57.,'ffae52',.611)
 for j in range(5):
  x=18.143+(j-2)*1.946
  area('Bar pendants',(x,-4.411,2.625),(x,-4.611,1.031),61.1,'ffb460',1.464)
  area('Stock',(x,-4.814,1.961),(x,-6.431,1.976),63.,'ffc375',1.114,.537)
 for s in [-1.,1.]:
  point('Back room',(24.32,3.528*s,1.773),73.,'ff9553',.174)
  area('Glazed ash',(23.181,1.841*s,2.436),(25.01,1.783*s,1.331),67.,'ffcf81',1.931)
  point('Drapes',(11.376,4.713*s,1.617),65.16,'ffaf47',.314)
  area('Sconce',(15.614,6.271*s,1.921),(15.611,3.624*s,1.411),74.13,'ff943e',2.841,.374)
 area('Inlay',(14.167,3.382,2.213),(15.,3.693,.88),24.91,'ffe3ae',1.137)
 area('Painted edge',(15.032,3.354,1.442),(14.93,3.62,1.1),3.79,'ffe8af',.734,.211)
 return point('The rose',(1.,5.,13.),380.,'ffae4a',2.361)
def clockwork(data):
 buf=(TRACK/'arrangement.bin').read_bytes()
 wire=surface('Spun platinum','f9b644',.86,.217,.339,'ffb647',2.081)
 rose=surface('Scarlet glass','ac0816',.217,.187,.433,'d10415',.847)
 g=Shader('The royal pack','b21714',.189,.28,.23)
 pic=g.image(ASSETS/'film/classic.png',g.coord('UV'))
 g.p('Base Color',pic.outputs[0]);g.p('Emission Color',pic.outputs[0]);g.p('Emission Strength',1.176)
 k=g.remap(g.split(pic.outputs[0])[1],.16,.57,.08,.814)
 g.p('Metallic',k);g.p('Roughness',g.remap(k,0.,1.,.46,.151))
 actors=[]
 for label in ['Ruby Heart','Ratchet','Minutes','Hotels','Invitation0']:
  channels=data['geo'][label]
  def unpack(i,dtype,sz):
   _,offset,count=channels[i]
   return np.frombuffer(buf,dtype,offset=offset,count=count//4).reshape((-1,sz))
  xyz=unpack(0,np.float32,3)
  uv=unpack(1,np.float32,2).copy()
  uv[:,1]=1-uv[:,1]
  rgb=unpack(2,np.float32,4)
  faces=unpack(3,np.int32,3)[:,::-1]
  m=g.m if 'Invitation' in label else wire
  o=mesh('Heavens · '+label,xyz.tolist(),faces.tolist(),m,smooth=True,uv=uv.tolist())
  if label=='Ruby Heart':
   o.data.materials.append(rose)
   ids=(rgb[faces[:,0],2]>.65).astype('int32')
   o.data.polygons.foreach_set('material_index',ids)
  actors.append(o)
 for j in range(13):
  obj=actors[4].copy()
  obj.name='Heavens · Invitation%02d'%(j+1)
  link(obj)
  actors.append(obj)
 return actors

def build():
 print('Building Cycles set',flush=True)
 W.night()
 roots,cars=gather()
 print('Buildings on lot',len(P.objects),flush=True)
 flat()
 magic=light(roots)
 data=json.loads((TRACK/'staging.json').read_bytes())
 moving=clockwork(data)
 print('Clock ready',flush=True)
 C.view_layer.update()
 doors=[roots['LeafL'],roots['LeafR']]
 parental=[o.parent.matrix_world.inverted() if o.parent else Matrix.Identity(4) for o in doors]
 for o in [A.view]+doors+moving+cars:o.rotation_mode='QUATERNION'
 children=[roots['Wheel%d'%i]for i in range(4)]
 lamp=[]
 for s in [-1.,1.]:
  lamp.append(point('Stop lamp',(s*.578,-2.584,.681),31.,'ff1017',.149,cars[0]))
 scene.render.resolution_percentage=100
 scene.render.resolution_y=round(opt.w*9/16)
 scene.frame_end=864
 scene.cycles.use_light_tree=True
 scene.view_settings.exposure=-.312
 A.cam.clip_end=671.
 def place(o,m,j,scale=False):
  if m is None:m=Matrix.Diagonal((.000022,.000022,.000022,1.));m.translation=(.0,.0,-33.)
  p,q,s=m.decompose()
  if q.dot(o.rotation_quaternion)<0:q.negate()
  o.location=p;o.rotation_quaternion=q
  for fc in ['location','rotation_quaternion']:o.keyframe_insert(data_path=fc,frame=j)
  if scale:o.scale=s;o.keyframe_insert(data_path='scale',frame=j)
 for j,(t,rig,gates,auto,celestial)in enumerate(data['tracks'],1):
  if opt.v==1 and (j%2==0 and j<864):continue
  m=matrix(rig,True)
  lens0=18./math.tan(rad(rig[12]*.5))
  df=np.interp(t,[0.,.52,1.314,2.642,4.261,7.,11.541,13.821,14.837,16.,18.45,20.141,21.38,21.79,22.26,23.195,24.611,25.533,26.784,28.8],[4.6,2.524,5.09,16.,29.,23.,17.,2.067,6.,6.31,3.473,1.344,.764,.748,1.724,5.732,4.63,4.378,2.048,1.72])
  place(A.view,m,j)
  A.cam.lens=lens0;A.cam.dof.aperture_fstop=float(np.interp(t,[0,2,20,21.1,22.3,25,28.8],[2.13,3.01,3.03,3.614,3.033,2.342,3.211]))
  A.focus.location=m@Vector((0,0,-df))
  A.cam.keyframe_insert(data_path='lens',frame=j)
  A.focus.keyframe_insert(data_path='location',frame=j)
  A.cam.dof.keyframe_insert(data_path='aperture_fstop',frame=j)
  if j==1 or 21.30<t<23.431 or j==864:
   for o,a,pa in zip(doors,gates,parental):place(o,pa@matrix(a),j,True)
  if t<=23.581:
   for o,a in zip(cars,auto):place(o,matrix(a),j,False)
   for o in children:
    o.rotation_euler.x=-t*9.738/.341;o.keyframe_insert(data_path='rotation_euler',frame=j)
  if 2.31<t<17.923 or j in [1,864]:
   for o,a in zip(moving,celestial):place(o,matrix(a,True) if a is not None else None,j,True)
   magic.data.energy=564.31*sm(3.711,7.363,t)*(1.-sm(10.631,13.431,t))
   magic.data.keyframe_insert(data_path='energy',frame=j)
 scene.frame_set(1)
 print('Reconstructed 28.8 s walk •',len(scene.objects),'objects',flush=True)
