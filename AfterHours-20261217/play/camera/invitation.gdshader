shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
uniform sampler2D silk: source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D midnight: source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform float moment;
instance uniform float royal=0.;
instance uniform float scroll=.0;
instance uniform float echo=.0;
instance uniform float flex=.0;
instance uniform float flare=.0;
instance uniform float spending=1.;
varying vec3 local;
varying vec3 ws;
void vertex(){
 local=VERTEX;
 if(COLOR.r>.984 && COLOR.g>.984){
  float arc=VERTEX.y*VERTEX.y-.134;
  VERTEX.z+=flex*(arc+.178*VERTEX.x*VERTEX.x+.321*VERTEX.x*VERTEX.y);
  NORMAL.xy-=flex*NORMAL.z*vec2(.356*VERTEX.x+.321*VERTEX.y,2.*VERTEX.y+.321*VERTEX.x);
  NORMAL=normalize(NORMAL);
 }
 ws=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
}
void fragment(){
 vec3 base=COLOR.rgb;
 float phase=scroll+moment*2.147;
 float u=length(local.xy);
 float fold=abs(dot(VIEW,NORMAL));
 vec3 sun=vec3(1.,.435,.068);
 vec3 whitegold=vec3(1.,.713,.245);
 vec3 edge=vec3(1.,.589,.171);
 vec3 h=vec3(.0);
 vec3 finish=vec3(.0);
 float gloss=.21;
 float metal=.637;
 if(base.r>.984 && base.g>.984){
  vec3 p=texture(silk,UV).rgb;
  bool obverse=royal>.5 && local.z<-0.00001;
  if(obverse) p=texture(midnight,vec2(1.-UV.x,UV.y)).rgb;
  float ink=smoothstep(.134,.417,p.g);
  float sh=smoothstep(-.02,.12,sin(phase+UV.y*2.21-UV.x*1.74));
  float glint=pow(max(.0,cos(phase+.912+UV.y*3.421-UV.x*1.976)),23.);
  float foil=.262+.114*sh+.937*glint;
  finish=p*(.391+.28*ink);
  metal=.121+.827*ink;
  gloss=.413-.242*ink;
  h=p*(.571+.271*sh)+ink*sun*(foil+1.213*flare);
  vec2 bx=abs(local.xy)-vec2(.44,.664);
  float rim=.058-length(max(bx,vec2(.0)))-min(max(bx.x,bx.y),.0);
  h+=whitegold*(1.-smoothstep(.001,.012,rim))*(.837+.962*flare);
  float flash=pow(max(.0,cos(phase+UV.y*3.317+UV.x*1.27)),67.);
  h+=vec3(1.,.857,.461)*(flash*.326+flare*.075);
  if(obverse){
   float bronze=smoothstep(.043,.34,p.r)*smoothstep(.017,.185,p.g);
   float silk_light=.51+.31*pow(.5+.5*sin(2.17*moment-3.33*UV.y+UV.x),9.);
   float shine=pow(max(.0,cos(moment*2.141+3.54*UV.x-2.79*UV.y)),38.);
   h=p*(.39+silk_light*.31+bronze*.53)+sun*bronze*(shine*.726+flare*.497)+whitegold*(1.-smoothstep(.001,.008,rim))*.566;
   metal=.026+.117*bronze;
   gloss=.967-.136*bronze;
   finish=p*.217;
  }
 }else if(base.b>.781){
  // Crimson glass petals. Edge and ribs are cast with gold grain.
  float v=UV.x;
  float m=UV.y;
  float ridge=cos(v*49.+sin(m*2.48)*4.786)*.5+.5;
  vec3 ruby=mix(vec3(.139,.0031,.022),vec3(.77,.017,.053),m*.87+ridge*.06);
  float skin=smoothstep(.967,1.,m)+pow(max(.0,1.-fold),2.)*.144;
  float burn=pow(max(.0,cos(phase+local.x*.749-local.y*1.136)),4.17);
  h=ruby*(.153+.156*burn+.33*m)+sun*skin*(.274+.208*burn+flare*.388);
  finish=ruby*.421;
  gloss=.261;metal=.18;
 }else{
  float k=(local.x+local.y*1.4)*1.776+phase;
  float shine=pow(.5+.5*sin(k),22.)+.587*pow(max(.0,sin(phase*1.33+local.y*.67)),9.7);
  vec3 wire=mix(sun,whitegold,shine*.352+base.g*.217);
  float spec=.297+shine*1.426+flare*1.151+(.3+.27*sin(k*.39))*(1.-fold);
  h=wire*base.r*spec*1.417;
  finish=vec3(.69,.287,.066);
  metal=.793;gloss=.147;
 }
 if(echo>.0){
   finish=vec3(.0);
   h*=vec3(.83,.294,.127);
   gloss=.894;
   metal=.974;
 }
 ALBEDO=finish*spending;
 EMISSION=h*spending;
 METALLIC=metal;
 ROUGHNESS=gloss;
 bool engraving=royal>.5 && local.z<-0.00001;
 SPECULAR=(engraving?.011:.5);
 CLEARCOAT=engraving?.0:.257;
 CLEARCOAT_ROUGHNESS=.227;
}
