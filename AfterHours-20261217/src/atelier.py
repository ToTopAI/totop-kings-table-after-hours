# King's Table | AFTER HOURS | Blender 5.2 production kit
import os,sys,math,random,json,time,argparse
from math import pi, sin, cos, tau, sqrt, radians as rad, atan2, exp
from pathlib import Path
import bpy, bmesh
from mathutils import Vector, Euler, Quaternion, Matrix
ROOT=Path(os.environ.get("KTROOT",Path(__file__).resolve().parent.parent))
ART=ROOT/'assets/art'; FONT=ROOT/'assets/font'
P=bpy.data; C=bpy.context; scene=C.scene
FPS=30
X,Y,Z=Vector((1,0,0)),Vector((0,1,0)),Vector((0,0,1))
def clamp(a,lo=0.,hi=1.):return min(hi,max(lo,a))
def sm(a,b,t):
 x=clamp((t-a)/(b-a));return x*x*(3-2*x)
def smoother(a,b,t):
 x=clamp((t-a)/(b-a));return x*x*x*(x*(x*6-15)+10)
def ramp(a,b,t):return clamp((t-a)/(b-a))
def mix(a,b,t):return a*(1-t)+b*t
def path(a,b,t):return Vector(a).lerp(Vector(b),t)
def color(c):
 if isinstance(c,str):
  v=bytes.fromhex(c.lstrip('#'));return tuple((((x/255+.055)/1.055)**2.4 if x>10 else x/3294.6) for x in v[:3])+(1.,)
 return tuple(c)+(1.,)*(4-len(c))
def init(a):
 global opt,cam,view,focus
 opt=a
 for o in list(P.objects):P.objects.remove(o,do_unlink=True)
 P.orphans_purge(do_recursive=True)
 C.preferences.filepaths.temporary_directory=str(ROOT/'cache/tmp')
 C.preferences.filepaths.save_version=0
 scene.render.engine='CYCLES'
 pref=C.preferences.addons['cycles'].preferences
 pref.compute_device_type='OPTIX'
 pref.refresh_devices()
 for d in pref.devices:d.use=(d.type=='OPTIX')
 scene.cycles.device='GPU' if any(d.use for d in pref.devices) else 'CPU'
 print('ENGINE',scene.cycles.device,'CACHE',bpy.utils.user_resource('CONFIG'),bpy.app.tempdir,flush=True)
 s=scene.cycles;r=scene.render
 s.samples=a.samples;s.use_adaptive_sampling=True;s.adaptive_threshold=.036 if a.samples<=18 else .017
 s.adaptive_min_samples=min(a.samples,max(4,a.samples//5))
 s.use_denoising=True;s.denoiser='OPENIMAGEDENOISE'
 if hasattr(s,'denoising_use_gpu'):s.denoising_use_gpu=True
 s.denoising_input_passes='RGB_ALBEDO_NORMAL'
 s.max_bounces=6;s.diffuse_bounces=2;s.glossy_bounces=4;s.transmission_bounces=6;s.transparent_max_bounces=8
 s.volume_bounces=0
 s.caustics_reflective=False;s.caustics_refractive=False
 s.sample_clamp_indirect=5;s.blur_glossy=.6;s.seed=172
 s.use_animated_seed=False
 r.use_persistent_data=True;r.fps=FPS;r.fps_base=1.
 r.resolution_percentage=100;r.resolution_x=a.w;r.resolution_y=round(a.w*16/9)
 r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB';r.image_settings.color_depth='16' if a.deep else '8'
 r.image_settings.compression=48 if a.deep else 15
 r.use_motion_blur=a.blur>0;r.motion_blur_shutter=a.blur
 r.film_transparent=False
 scene.view_settings.view_transform='AgX'
 try:scene.view_settings.look='AgX - Medium High Contrast'
 except:pass
 scene.view_settings.exposure=0
 scene.world=P.worlds.new('Midnight');scene.world.use_nodes=True
 world('19203d',.25)
 cam=P.cameras.new('Cinema · portrait');view=link(P.objects.new('Camera master',cam));scene.camera=view
 cam.sensor_fit='VERTICAL';cam.sensor_height=36.;cam.clip_start=.01;cam.clip_end=400
 cam.dof.use_dof=True;cam.dof.aperture_blades=8;cam.dof.aperture_ratio=1.
 focus=empty('Focus pull');cam.dof.focus_object=focus
def world(c,k=.5,hdr=None):
 n=scene.world.node_tree
 b=n.nodes.get('Background')
 b.inputs['Color'].default_value=color(c);b.inputs[1].default_value=k
 if hdr:
  t=n.nodes.new('ShaderNodeTexEnvironment');t.image=P.images.load(str(ROOT/'assets/maps'/hdr),check_existing=True)
  n.links.new(t.outputs[0],b.inputs[0])
def lens(loc,tar,mm=52,stop=.16,point=None,roll=0,shift=0):
 view.location=loc
 q=(Vector(tar)-Vector(loc)).to_track_quat('-Z','Y')
 if roll:q=q@Quaternion(Z,rad(roll))
 view.rotation_mode='QUATERNION';view.rotation_quaternion=q
 cam.lens=mm;cam.dof.aperture_fstop=stop;cam.shift_y=shift
 focus.location=point if point is not None else tar
def k(o,*fields):
 for p in fields:o.keyframe_insert(data_path=p,frame=frame)
def keycam():
 k(view,'location','rotation_quaternion');k(cam,'lens','shift_y');k(cam.dof,'aperture_fstop');k(focus,'location')
def animate(duration,fn,step=1):
 global frame
 scene.frame_start=1;scene.frame_end=round(duration*FPS)
 for i in range(-1,scene.frame_end+2,step):
  frame=i+1;t=i/FPS
  fn(t);keycam()
 scene.frame_set(1)
def link(o,loc=None,rot=None,parent=None):
 scene.collection.objects.link(o)
 if parent is not None:o.parent=parent
 if loc is not None:o.location=loc
 if rot is not None:o.rotation_euler=rot
 return o
def empty(name='Pivot',loc=(0,0,0),parent=None,rot=(0,0,0)):
 o=link(P.objects.new(name,None),loc,rot,parent);o.empty_display_size=.08;return o
def matto(o,mat):
 if mat:o.data.materials.append(mat)
 return o
def bevel(o,b,segments=3,shade=True):
 if b:
  mod=o.modifiers.new('Eased edges','BEVEL');mod.width=b;mod.segments=segments;mod.limit_method='ANGLE';mod.angle_limit=.45;mod.harden_normals=True
  if shade:
   for p in o.data.polygons:p.use_smooth=True
   o.modifiers.new('Face weighting','WEIGHTED_NORMAL').keep_sharp=True
 return o
def mesh(name,vs,fs,mat=None,loc=None,rot=None,parent=None,smooth=False,uv=None):
 m=P.meshes.new(name);m.from_pydata(vs,[],fs);m.update()
 if uv:
  layer=m.uv_layers.new(name='Texture')
  for l in m.loops:layer.data[l.index].uv=uv[l.vertex_index]
 if smooth:
  for f in m.polygons:f.use_smooth=True
 return matto(link(P.objects.new(name,m),loc,rot,parent),mat)
def block(name,loc,dims,m=None,b=0,rot=None,par=None,segments=3):
 x,y,z=[v*.5 for v in dims];v=[(i*x,j*y,k*z) for k in (-1,1) for j in (-1,1) for i in (-1,1)]
 f=[(0,2,3,1),(4,5,7,6),(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6)]
 return bevel(mesh(name,v,f,m,loc,rot,par),b,segments)
def lathe(name,loc,profile,m=None,res=64,rot=None,par=None,faceted=False,cap=True,flutes=0,depth=0):
 vs=[];fs=[];uv=[];N=res+1
 for j,(r,z) in enumerate(profile):
  for i in range(N):
   t=tau*i/res;radius=r*(1+depth*cos(flutes*t))
   vs.append((radius*cos(t),radius*sin(t),z));uv.append((i/res,j/(len(profile)-1)))
   if i<res and j:
    a=(j-1)*N+i;fs.append((a,a+1,a+N+1,a+N))
 if cap:
  fs.insert(0,tuple(reversed(range(res))))
  fs.append(tuple((len(profile)-1)*N+i for i in range(res)))
 o=mesh(name,vs,fs,m,loc,rot,par,not faceted,uv)
 if cap:
  o.data.polygons[0].use_smooth=False;o.data.polygons[-1].use_smooth=False
 return o
def cyl(name,loc,r,h,m=None,b=0,rot=None,par=None,res=48):
 q=h/2
 if b>0:
  b=min(h*.46,b,r*.48)
  pr=[(r-b,-q),(r-.29*b,-q+b*.29),(r,-q+b),(r,q-b),(r-.29*b,q-b*.29),(r-b,q)]
 else:pr=[(r,-q),(r,q)]
 return lathe(name,loc,pr,m,res,rot,par)
def oval(name,loc,s,m=None,par=None,res=24,faceted=False):
 if isinstance(s,(int,float)):s=(s,)*3
 n=int(res*.5)
 o=lathe(name,loc,[(max(.0001,sin(pi*i/n)),-cos(pi*i/n)) for i in range(n+1)],m,res,None,par,faceted,False)
 o.scale=s;return o
def tube(name,pts,r,m=None,par=None,cyclic=False,res=3,bez=False):
 cu=P.curves.new(name,'CURVE');cu.dimensions='3D';cu.resolution_u=12;cu.bevel_depth=r;cu.bevel_resolution=res;cu.use_fill_caps=True
 sp=cu.splines.new('BEZIER' if bez else 'POLY');sp.use_cyclic_u=cyclic
 if bez:
  sp.bezier_points.add(len(pts)-1)
  for p,v in zip(sp.bezier_points,pts):
   p.co=v[:3];p.handle_left_type=p.handle_right_type='AUTO'
   if len(v)>3:p.radius=v[3]
 else:
  sp.points.add(len(pts)-1)
  for p,v in zip(sp.points,pts):
   p.co=tuple(v[:3])+(1.,)
   if len(v)>3:p.radius=v[3]
 return matto(link(P.objects.new(name,cu),parent=par),m)
def ring(name,loc,r,b,m,par=None,rot=None,res=80):
 o=tube(name,[(r*cos(tau*i/res),r*sin(tau*i/res),0) for i in range(res)],b,m,par,True)
 o.location=loc
 if rot:o.rotation_euler=rot
 return o
def dup(o,loc,rot=None,par=None):
 c=o.copy();c.animation_data_clear()
 return link(c,loc,rot,par)
def corners(w,h,r,N=9):
 return [(sx*(w/2-r)+r*cos(a),sy*(h/2-r)+r*sin(a)) for j,(sx,sy) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]) for a in [(j+i/N)*pi/2 for i in range(N+1)]]
def rectwire(name,loc,w,h,r,b,m,par=None,rot=None):
 o=tube(name,[(x,y,0) for x,y in corners(w,h,r)],b,m,par,True)
 o.location=loc
 if rot:o.rotation_euler=rot
 return o
def rounded(name,loc,w,h,r,thick,mat,b=0,par=None,rot=None,N=10):
 pts=corners(w,h,r,N);n=len(pts)
 v=[(x,y,z) for z in (-thick/2,thick/2) for x,y in pts]
 f=[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n)for i in range(n)]
 uv=[(x/w+.5,y/h+.5) for x,y,z in v]
 return bevel(mesh(name,v,f,mat,loc,rot,par,False,uv),b)
def area(name,loc,tar,power,c,width,height=0,shape='RECTANGLE',par=None):
 d=P.lights.new(name,'AREA');o=link(P.objects.new(name,d),loc,parent=par)
 d.energy=power;d.shape=shape if height else 'DISK';d.size=width;d.color=color(c)[:3]
 if height:d.size_y=height
 o.rotation_euler=(Vector(tar)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
 return o
def point(name,loc,power,c,size=.06,par=None):
 d=P.lights.new(name,'POINT');d.energy=power;d.color=color(c)[:3];d.shadow_soft_size=size
 return link(P.objects.new(name,d),loc,parent=par)
def text3(s,loc,size,mat,font='cinzel',par=None,rot=(pi/2,0,0),deep=.008,b=.0018,spacing=1.06,align='CENTER',width=None):
 cu=P.curves.new('Type '+s,'FONT');cu.body=s;cu.size=size;cu.space_character=spacing
 cu.extrude=deep;cu.bevel_depth=b;cu.bevel_resolution=3;cu.resolution_u=18
 cu.align_x=align;cu.align_y='CENTER'
 key={'cinzel':'Cinzel-SemiBold.ttf','italic':'Cormorant-Italic.ttf','serif':'Cormorant-Bold.ttf','sans':'Jost-Medium.ttf','bold':'Jost-Bold.ttf'}.get(font,font)
 if (FONT/key).exists():cu.font=P.fonts.load(str(FONT/key),check_existing=True)
 o=matto(link(P.objects.new('Lettering · '+s,cu),loc,rot,par),mat)
 if width:
  C.view_layer.update();w=max(v[0] for v in o.bound_box)-min(v[0] for v in o.bound_box)
  if w>0:o.scale=(width/w,width/w,1)
 return o

class Shader:
 def __init__(self,name,base='fefefe',metal=0,rough=.4,coat=0,emit=None,power=1,trans=0,ior=1.5):
  self.m=P.materials.new(name);self.m.use_nodes=True;self.m.diffuse_color=color(base)
  self.t=self.m.node_tree;self.ns=self.t.nodes;self.bs=self.ns.get('Principled BSDF');self.out=self.ns.get('Material Output')
  self.bs.location=(500,0);self.out.location=(850,0);self.i=0
  self.p('Base Color',color(base));self.p('Metallic',metal);self.p('Roughness',rough);self.p('IOR',ior)
  self.p('Coat Weight',coat);self.p('Coat Roughness',.17);self.p('Transmission Weight',trans)
  if emit is not None:self.p('Emission Color',color(emit));self.p('Emission Strength',power)
 def node(self,name):
  o=self.ns.new('ShaderNode'+name);o.location=(-1300+(self.i%6)*280,-(self.i//6)*385);self.i+=1;return o
 def set(self,n,inp,v):
  if v is None:return
  p=n.inputs[inp]
  if hasattr(v,'is_output'):self.t.links.new(v,p)
  else:p.default_value=color(v) if type(v)==str else v
 def p(self,inp,v):self.set(self.bs,inp,v)
 def coord(self,which='Object',obj=None):
  n=self.node('TexCoord');n.object=obj;return n.outputs[which]
 def split(self,v):
  n=self.node('SeparateXYZ');self.set(n,0,v);return n.outputs
 def combine(self,x,y,z):
  n=self.node('CombineXYZ')
  for i,v in enumerate((x,y,z)):self.set(n,i,v)
  return n.outputs[0]
 def calc(self,kind,x,y=None,z=None):
  n=self.node('Math');n.operation=kind
  for i,v in enumerate((x,y,z)):self.set(n,i,v)
  return n.outputs[0]
 def vec(self,kind,x,y):
  n=self.node('VectorMath');n.operation=kind;self.set(n,0,x);self.set(n,1,y)
  return n.outputs[0]
 def add(self,x,y):return self.calc('ADD',x,y)
 def mul(self,x,y):return self.calc('MULTIPLY',x,y)
 def sub(self,x,y):return self.calc('SUBTRACT',x,y)
 def remap(self,v,a,b,x=0,y=1,smooth=False):
  n=self.node('MapRange');n.clamp=True
  if smooth:n.interpolation_type='SMOOTHSTEP'
  for i,q in enumerate((v,a,b,x,y)):self.set(n,i,q)
  return n.outputs[0]
 def mix(self,fac,a,b,op='MIX'):
  n=self.node('MixRGB');n.blend_type=op
  for i,q in enumerate((fac,a,b)):self.set(n,i,q)
  return n.outputs[0]
 def noise(self,v,scale=3,detail=3,distort=0,rough=.55):
  n=self.node('TexNoise');self.set(n,'Vector',v);self.set(n,'Scale',scale);self.set(n,'Detail',detail);self.set(n,'Roughness',rough);self.set(n,'Distortion',distort)
  return n.outputs[0]
 def bump(self,v,strength=.21,distance=.001,normal=None):
  n=self.node('Bump');self.set(n,'Height',v);self.set(n,'Strength',strength);self.set(n,'Distance',distance);self.set(n,'Normal',normal)
  self.p('Normal',n.outputs[0]);return n.outputs[0]
 def image(self,file,vec=None,ext='EXTEND'):
  n=self.node('TexImage');n.image=P.images.load(str(ART/file),check_existing=True);n.extension=ext;self.set(n,'Vector',vec)
  return n
 def val(self,v=0,name='Value'):
  n=self.node('Value');n.outputs[0].default_value=v;n.label=name;return n.outputs[0]
def surface(name,*a,**kw):return Shader(name,*a,**kw).m
def emission(name,c,s=1):
 g=Shader(name,'000000');e=g.node('Emission');g.set(e,'Color',c);g.set(e,'Strength',s);g.set(g.out,'Surface',e.outputs[0])
 try:g.m.cycles.emission_sampling='NONE'
 except:pass
 return g.m
def alloy(name,base,rough=.23,metal=1,grain=.05):
 g=Shader(name,base,metal,rough,.18)
 if grain:
  v=g.coord();v1=g.noise(v,5,4);v2=g.noise(v,260,2)
  g.p('Roughness',g.add(g.remap(v1,.2,.8,rough-grain,rough+grain),g.mul(g.sub(v2,.5),.15)))
  g.bump(v2,.14,.00036)
 return g.m
def velvet(name,a,b):
 g=Shader(name,a,0,.72);v=g.coord();g.p('Base Color',g.mix(g.noise(v,4,4,.13),a,b))
 g.p('Sheen Weight',.38);g.p('Sheen Roughness',.45);g.p('Sheen Tint',color(b));g.p('Specular IOR Level',.13)
 g.bump(g.noise(v,320,2),.2,.002)
 return g.m
def lacquer(name,a,b,stretch=(7.,3.,.43),rough=.31):
 g=Shader(name,a,.07,rough,.33);v=g.vec('MULTIPLY',g.coord(),stretch)
 grain=g.noise(v,4,6,.55);g.p('Base Color',g.mix(g.remap(grain,.22,.76),a,b));g.bump(grain,.1,.0009)
 return g.m
def marble(name='Polished onyx',a='0a090d',b='5d422c'):
 g=Shader(name,a,.14,.24,.5);v=g.coord();s=g.noise(g.vec('MULTIPLY',v,(1.65,.55,1.6)),1.,6,1.3)
 v1=g.calc('ABSOLUTE',g.sub(s,.5));v2=g.remap(v1,.0,.02,1.,0)
 g.p('Base Color',g.mix(g.mul(v2,g.noise(v,5)),a,b));g.bump(v2,.05,.0004);return g.m
def preset():
 global gold,pale,bronze,enamel,wall,mahog,sherry,onyx,lightbulb,warm,cold,jet,silk,deep,glass
 gold=alloy('Gilded 18-karat brass','edb34f',.24,.91)
 pale=alloy('Champagne highlights','ffe09b',.185,.94)
 bronze=alloy('Aged copper','99532a',.31,.88)
 enamel=surface('Mirror black enamel','090712',.28,.21,.42)
 jet=surface('Velvet shadows','060409',0,.62)
 wall=lacquer('Walnut paneling','100609','412017',rough=.38)
 mahog=lacquer('Rio rosewood','220810','822c1d')
 sherry=velvet('Opera velvet','490311','9d0628')
 deep=velvet('Burgundy lining','1a010c','54051d')
 silk=velvet('Garnet silk','820015','ec0721')
 onyx=marble()
 lightbulb=emission('Tungsten cores','ffcb78',23);warm=emission('Amber strips','ffb444',4.8)
 cold=emission('Moonlight facets','91cfff',5)
 glass=surface('Cut crystal','fffdf7',0,.043,.1,trans=1,ior=1.46)
def stage_world(intensity=.28):
 world('23213b',intensity,'studio.exr')
def bokeh(x0=5,y=5,n=85,z0=.5,z1=7,par=None,seed=29):
 rng=random.Random(seed)
 for i in range(n):
  x=rng.uniform(-x0,x0);z=rng.uniform(z0,z1);r=rng.uniform(.013,.044)
  m=rng.choice([warm,warm,lightbulb,lightbulb,cold])
  oval('Filament',(x,y+rng.uniform(-.4,.4),z),r,m,par,10)
def curtains(loc,w,h,mat=None,par=None,folds=18,d=.135,bulge=.28,seed=6):
 rng=random.Random(seed);vs=[];fs=[];N=folds*14;M=25;phase=seed*.381
 for j in range(M+1):
  v=j/M
  for i in range(N+1):
   u=i/N;x=w*(u-.5);z=h*v
   th=tau*(u*folds+.08*sin(23*u+3*v+phase)+.04*sin(39*u-2*v+phase)+.04*sin(48*u+v))
   y=d*(sin(th)+.35*sin(2*th+1+1.2*v)+.12*sin(3*th+1.3)+.6*sin(u*23+phase+v*2))
   x+=bulge*(1-v)*sin(pi*v)*sin(3.7*u+phase)
   vs.append((x,y,z))
   if j and i:
    a=j*(N+1)+i;fs.append((a-N-2,a-N-1,a,a-1))
 return mesh('Pleated velvet',vs,fs,mat or sherry,loc,None,par,True)
def lamp(loc,scale=1,par=None,m=None):
 o=empty('Fluted sconce',loc,par);o.scale=(scale,)*3
 cyl('Lamp core',(0,0,0),.078,1.16,m or warm,.012,par=o)
 for z in [-1,1]:
  cyl('Socket',(0,0,z*.566),.113,.09,bronze,.015,par=o)
  cyl('Finial',(0,0,z*.632),.071,.06,gold,.01,par=o)
  oval('Finial bead',(0,0,z*.696),(.051,.051,.08),pale,o)
  ring('Polish',(0,0,z*.531),.114,.011,pale,o)
 for i in range(9):
  q=tau*i/9;cyl('Reed',(.093*cos(q),.093*sin(q),0),.007,1.13,gold,par=o,res=10)
 return o
def artfan(loc,r,par=None,mat=None,glow=None,ang=pi,steps=12,inner=.07):
 root=empty('Sunburst filigree',loc,par)
 for i in range(steps+1):
  q=-ang/2+ang*i/steps
  pt=lambda R,t:(sin(t)*R,0.,cos(t)*R)
  m=mat or pale
  tube('Ray',[(*pt(inner*r,q),.7),(*pt(r,q),.3)],r*.011,m,root)
  if i<steps:
   a=q+ang/steps*.5;v=[pt(r*inner,a),pt(.72*r,q+ang/steps*.26),pt(r*.96,a),pt(.72*r,q+ang/steps*.74)]
   mesh('Petal',v,[(0,1,2,3)],glow or gold,parent=root)
 for k,b in [(1.,.011),(.94,.004),(.17,.012)]:
  tube('Arc',[pt(r*k,(i/90-.5)*ang) for i in range(91)],r*b,mat or pale,root)
 return root

def deformation(o,func,dur,step=2,label='Bend'):
 # Sample local mesh positions using absolute shape keys; all rigs remain editable in Blender.
 import numpy as np
 count=math.ceil(dur*FPS)
 basis=o.shape_key_add(name='Basis',from_mix=False)
 sk=o.data.shape_keys;sk.use_relative=False
 for j,i in enumerate(range(0,count+step*2,step)):
  key=basis if j==0 else o.shape_key_add(name=f'{label} {i:03}',from_mix=False)
  key.interpolation='KEY_LINEAR'
  vs=np.asarray(func(i/FPS),dtype=np.float32).reshape(-1)
  key.data.foreach_set('co',vs)
  sk.eval_time=key.frame;sk.keyframe_insert('eval_time',frame=i+1)
 sk.eval_time=0
 return o
def ornament_rim(root,center,r,material,dot=.004,count=48):
 for i in range(count):
  a=i*tau/count;x=r*cos(a);y=r*sin(a)
  oval('Beading',(center[0]+x,center[1]+y,center[2]),dot,material,root,10)
