"""Transport evaluated Blender geometry to the live engine without flattening moving parts.
World axes +X, +Y, +Z in Blender become +X, -Z, +Y in Godot. File is little-endian on both ends.
"""
from atelier import *
import numpy as np
from collections import defaultdict
import struct,hashlib,re
DATA=ROOT/'play/source/models'
A=np.array([[1,0,0],[0,0,1],[0,-1,0]],dtype='float64')
M=np.eye(4);M[:3,:3]=A
def world(x):
 mat=M@np.asarray(x)@M.T
 return np.around(mat[:3,:].T.ravel(),7).tolist()
def mark(o,name):
 o['kt_part']=name
 return o
def kit(name,loc=(0,0,0),rot=(0,0,0),parent=None):
 return mark(empty(name,loc,parent,rot),name)
def element(m,*,rgb=None,e=None,power=None,metal=None,rough=None,group=None,ao=None):
 if rgb!=None:m['kt_rgb']=color(rgb)[:3]
 if e!=None:m['kt_emit']=color(e)[:3]
 if power!=None:m['kt_energy']=power
 if metal!=None:m['kt_metal']=metal
 if rough!=None:m['kt_rough']=rough
 if group!=None:m['kt_kind']=group
 if ao!=None:m['kt_ao']=ao
 m.update_tag()
 return m
def read(m):
 if not m:return [0.,0.,0.,1.,0.,0.,0.,0.,0.,0.,1.,0.]
 nm=m.name.lower()
 b=m.node_tree.nodes.get('Principled BSDF') if m.node_tree else None
 col=list(m.get('kt_rgb',m.diffuse_color[:3]))
 r=m.roughness;met=m.metallic;c=0.;strength=0;em=(0.,0.,0.);kind=0
 if b:
  value=lambda k:b.inputs[k].default_value
  r=value('Roughness');met=value('Metallic');c=value('Coat Weight')
  strength=value('Emission Strength')
  em=value('Emission Color')[:3]
  if b.inputs['Emission Color'].is_linked:em=col
  if value('Sheen Weight')>.01:
   kind=5;col=(np.array(value('Sheen Tint')[:3])*.413+np.array(col)*.587).tolist()
  if value('Transmission Weight')>.68:kind=11
 if m.node_tree:
  for n in m.node_tree.nodes:
   if n.type=='EMISSION' and n.outputs[0].is_linked:
    em=n.inputs[0].default_value[:3];strength=n.inputs[1].default_value
 if any(k in nm for k in ['rosewood','rose wood','cherry','walnut','brandy','mahog']):
  kind=1;col=color('7e321a' if 'walnut' not in nm else '65220d')[:3]
 if any(k in nm for k in ['limestone','stone','slate','bath ','concrete','alabaster','portland','basalt']):kind=2
 if any(k in nm for k in ['marble','marquina','verde alpi','noir saint','onyx','conne']):kind=4
 if 'lacquer' in nm:met=max(.137,met)
 if 'silk and gaslight' in nm:kind=7
 if 'mica' in nm or 'torch' in nm:kind=6
 if 'stained' in nm or 'weathered glass' in nm:kind=7;em=color('ffaf34')[:3];strength=2.2
 if any(k in nm for k in ['cut crystal','lens','prism']):kind=11
 col=m.get('kt_rgb',col);r=m.get('kt_rough',r);met=m.get('kt_metal',met);em=m.get('kt_emit',em);strength=m.get('kt_energy',strength)
 ao=m.get('kt_ao',1.)
 em=[p*strength for p in em]
 return [*col,r,*em,met,float(m.get('kt_kind',kind)),c,ao,0.]
def export(name,verbose=True):
 C.view_layer.update();g=C.evaluated_depsgraph_get()
 DATA.mkdir(exist_ok=True,parents=True)
 groups=defaultdict(list);pivs={};instances=[]
 mats=[];names=[];indices={}
 for obj in scene.objects:
  if obj.hide_render:continue
  if 'kt_part' in obj:
   pid=obj['kt_part']
   if pid in pivs:raise ValueError('Duplicate pivot '+pid)
   pivs[pid]=obj.matrix_world.copy()
  if 'kt_inst' in obj:instances.append([obj['kt_inst'],world(obj.matrix_world)])
  if obj.type not in ('MESH','CURVE','FONT','SURFACE'):continue
  par=obj
  while par and 'kt_part' not in par:par=par.parent
  if par and par.hide_render:continue
  groups[par['kt_part'] if par else 'world'].append(obj)
 def pigment(m):
  if m not in indices:
   indices[m]=len(mats)
   mats.append([round(float(x),7) for x in read(m)])
   names.append(m.name if m else '')
  return indices[m]
 packets=[]
 path=DATA/(name+'.ktm')
 with path.open('wb') as out:
  for key,objects in groups.items():
   root=pivs.get(key,Matrix.Identity(4))
   inv=root.inverted_safe()
   to_group=M@np.array(inv)
   count=0;verts=[];normals=[];texture=[];info=[];triangle=[]
   for o in objects:
    evald=o.evaluated_get(g);mesh0=evald.to_mesh()
    if not mesh0:continue
    n0=len(mesh0.vertices);n=len(mesh0.loops);f=len(mesh0.polygons)
    if not n0 or not n or not f:
     evald.to_mesh_clear();continue
    mesh0.calc_loop_triangles();nt=len(mesh0.loop_triangles)
    w=to_group@np.asarray(evald.matrix_world)
    b=w[:3,:3];v=w[:3,3]
    co=np.empty((n0,3),np.float32);mesh0.vertices.foreach_get('co',co.ravel())
    pid=np.empty(n,np.int32);mesh0.loops.foreach_get('vertex_index',pid)
    norms=np.empty((n,3),np.float32)
    if len(mesh0.corner_normals)==n:mesh0.corner_normals.foreach_get('vector',norms.ravel())
    else:
     nx=np.empty((n0,3),np.float32);mesh0.vertices.foreach_get('normal',nx.ravel());norms[:]=nx[pid]
    normals0=norms@np.linalg.pinv(b)
    normals0/=np.maximum(.000001,np.linalg.norm(normals0,axis=1))[:,None]
    colors=np.asarray([pigment(m) for m in mesh0.materials] or [pigment(None)],dtype=np.float32)
    mat=np.empty(f,np.int32);mesh0.polygons.foreach_get('material_index',mat)
    first=np.empty(f,np.int32);mesh0.polygons.foreach_get('loop_start',first)
    ids=np.repeat(colors[np.clip(mat,0,len(colors)-1)],np.diff(first,append=n))
    if mesh0.uv_layers and mesh0.uv_layers.active:
     uv=np.empty((n,2),np.float32);mesh0.uv_layers.active.data.foreach_get('uv',uv.ravel());uv[:,1]=1.-uv[:,1]
    else:uv=np.zeros((n,2),np.float32)
    tri=np.empty((nt,3),np.int32);mesh0.loop_triangles.foreach_get('loops',tri.ravel())
    props=np.empty((n,2),np.float32);props[:,0]=ids;props[:,1]=o.get('kt_occlusion',1.)
    verts.append((co@b.T+v)[pid].astype('float32'));normals.append(normals0.astype('float32'));texture.append(uv);info.append(props)
    triangle.append(tri[:,::-1]+count if np.linalg.det(b)>0 else tri+count)
    count+=n
    evald.to_mesh_clear()
   if count==0:continue
   size=sum(x.size for x in triangle)
   offset=out.tell()
   for data in [verts,normals,texture,info,triangle]:
    arr=np.ascontiguousarray(np.concatenate(data,axis=0))
    if not np.isfinite(arr).all():raise ValueError('Nonfinite '+key)
    out.write(memoryview(arr))
   packets.append(dict(id=key,at=offset,vertices=count,indices=size,transform=world(root)))
   if verbose:print('STREAM',key,count,'loops',size//3,'triangles',flush=True)
 db=dict(source=name,parts=packets,instances=instances,materials=mats,labels=names)
 (DATA/(name+'.json')).write_text(json.dumps(db,indent=1,ensure_ascii=False),encoding='utf8')
 print('ARCHIVE',name,len(packets),'meshes',len(mats),'materials',len(instances),'instances',round(path.stat().st_size/1024**2,2),'MiB',flush=True)
def prototype(template,loc,rot=(0,0,0),scale=1.,name='Linked asset'):
 obj=empty(name,loc,rot=rot);obj['kt_inst']=template['kt_part']
 obj.scale=(scale,)*3 if type(scale) in [int,float] else scale
 return obj
