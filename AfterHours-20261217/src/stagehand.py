"""Install the extra scene in the native recording project, without altering the interactive game."""
from slate import ROOT
from pathlib import Path
import json,shutil
P=ROOT/'play'/'camera'
def sync():
 s=(ROOT/'edit'/'history'/'walk-original'/'walk.gd').read_text(encoding='utf8')
 s=s.replace('var zoomode:=false','var zoomode:=false\nvar coda')
 s=s.replace(' light_bar()\n',' light_bar()\n if "coda" in args:\n  coda=preload("res://arrival.gd").new()\n  add_child(coda)\n  coda.setup(self,str(args.coda)=="radio")\n')
 s=s.replace(' update_world()\nfunc receive():',' update_world()\n if coda:coda.perform(t)\nfunc receive():')
 s=s.replace('  if "relax" in args:OS.delay_msec(int(args.relax))',"""  if "relax" in args:
   OS.delay_msec(maxi(int(args.relax),48))
   if cine_index%27==0:
    var msg:Array=[]
    for j in range(6):
     msg.clear()
     var ret=OS.execute("nvidia-smi",["--query-gpu=temperature.gpu","--format=csv,noheader,nounits"],msg,true,false)
     if ret!=0 or msg.is_empty():break
     var temp=int(str(msg[0]).strip_edges().split("\\n")[0])
     if temp<88:break
     OS.delay_msec(2537 if temp<90 else 8900)""")
 assert 'if coda:coda.perform(t)' in s
 (P/'walk.gd').write_text(s,encoding='utf8')
 shader=(P/'celestial.gdshader').read_text(encoding='utf8')
 shader=shader.replace('uniform float moment;',"""uniform sampler2D midnight: source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform float moment;
instance uniform float royal=0.;""")
 shader=shader.replace('vec3 p=texture(silk,UV).rgb;',"""vec3 p=texture(silk,UV).rgb;
  bool obverse=royal>.5 && local.z<-0.00001;
  if(obverse) p=texture(midnight,vec2(1.-UV.x,UV.y)).rgb;""")
 shader=shader.replace(' }else if(base.b>.781){',"""  if(obverse){
   float bronze=smoothstep(.043,.34,p.r)*smoothstep(.017,.185,p.g);
   float silk_light=.51+.31*pow(.5+.5*sin(2.17*moment-3.33*UV.y+UV.x),9.);
   float shine=pow(max(.0,cos(moment*2.141+3.54*UV.x-2.79*UV.y)),38.);
   h=p*(.39+silk_light*.31+bronze*.53)+sun*bronze*(shine*.726+flare*.497)+whitegold*(1.-smoothstep(.001,.008,rim))*.566;
   metal=.026+.117*bronze;
   gloss=.967-.136*bronze;
   finish=p*.217;
  }
 }else if(base.b>.781){""")
 shader=shader.replace(' CLEARCOAT=.257;',""" bool engraving=royal>.5 && local.z<-0.00001;
 SPECULAR=(engraving?.011:.5);
 CLEARCOAT=engraving?.0:.257;""")
 (P/'invitation.gdshader').write_text(shader,encoding='utf8')
 shutil.copyfile(ROOT/'assets'/'art'/'after-dark.png',P/'film'/'after-dark.png')
def orders():
 # First few frames exactly retrace the head of the scene and are only used to check photography at the join.
 samples=[28.783333,28.8,29.12,29.43,29.61,29.75,29.95,30.22,30.61,30.86,31.36,31.61,31.87,32.11,32.35,32.59,32.73,32.8948,33.07,33.49,34.07,34.72,35.13,35.75]
 long=[28.7833333,29.91,30.37,31.32,32.02,33.24,34.31,35.5,36.21,37.46,38.2,39.34,40.23,41.25,42.04,42.66,43.3,44.32,45.08,45.61,46.12,47.041,48.33,48.97]
 for k,a in [('radio',samples),('album',long)]:
  (P/('try-'+k+'.json')).write_text(json.dumps(a))
 seq=[]
 import numpy as np
 for i in range(210):
  k=3 if i<18 or i>138 else 7 if 31<i<51 or 87<i<126 else 5
  width=.33 if k>4 else .315
  x=(np.arange(k)+.5)/k-.5
  w=.95+.39*np.cos(2*np.pi*x)
  w/=sum(w)
  seq.append(np.column_stack((28.8+np.maximum(0.,i+x*width)/30.,w)).tolist())
 (P/'closing.json').write_text(json.dumps(seq))
 (P/'join-light.json').write_text(json.dumps([[(1727/60,1.)]]))
if __name__=='__main__':sync();orders()
