shader_type spatial;
render_mode unshaded,cull_disabled,blend_add,depth_draw_never;
uniform float moment=.0;
uniform int family=0;
uniform sampler2D steps:filter_linear,repeat_disable;
uniform mat4 assembly;
uniform vec3 heart;
uniform vec4 cars[16];
varying vec3 radiance;
varying float weight;
varying float glare;
varying float luminous;
float h(float k){
 vec3 s=fract(vec3(k)*vec3(.1187,.1031,.0917));
 s+=dot(s,s.zxy+12.61);
 return fract((s.x+s.y)*s.z);
}
void vertex(){
 vec4 seed=INSTANCE_CUSTOM;
 float t=moment;
 float flicker=.413+.587*pow(.5+.5*sin(seed.y*472.+moment*(2.35+seed.w*7.697)),2.4);
 float sz=.044;
 float alpha=1.;
 float axis=1.;
 float tilt=.0;
 float spool=seed.x*287.1+seed.z*243.8;
 float pos0=seed.x*6.28318;
 vec3 drift=vec3(h(spool),h(spool+81.4),h(spool+313.9))-.5;
 vec3 pt=vec3(.0);
 vec3 color=vec3(1.,.462,.103);
 float star=seed.w>.963?1.:.0;
 float flare=.0;
 if(family==0){
  float age=fract(seed.z+moment*(.83+seed.x*.476));
  float id=floor(seed.y*28.);
  float dt=(t-age*(.644+.42*seed.w));
  vec2 cur=vec2((dt*60.+.5)/1080.,(id+.5)/28.);
  vec4 tip=textureLod(steps,cur,.0);
  pt=tip.xyz+drift*min(2.78,tip.a+.03)*(.102+1.387*age);
  pt.y-=age*age*1.719;
  float p=sin(age*3.1416);
  float fast=smoothstep(2.617,4.117,moment)*(1.-smoothstep(7.161,8.363,moment))+smoothstep(9.49,11.733,moment)*(1.-smoothstep(15.111,16.311,moment));
  alpha=(.146+.854*fast)*p*p*smoothstep(.012,.189,tip.a);
  sz=(.027+.183*seed.x*seed.x)*(.39+.61*fast)*max(.36,tip.a*.471);
  sz*=1.+star*2.57;
  color=mix(vec3(1.,.182,.057),vec3(1.,.711,.182),seed.x);
 }else if(family==1){
  float r=3.341+pow(seed.y,.34)*11.931;
  float span=moment-8.416;
  float z=drift.z*(2.+4.13*seed.y)+sin(pos0*8.+span);
  float a=pos0+span*(.103+seed.z*.138);
  float onset=5.614+seed.x*1.613;
  float spread=smoothstep(9.61,12.691+seed.y,moment);
  vec3 p=vec3(r*cos(a),r*sin(a),z);
  p*=smoothstep(onset-2.38,onset+.742,moment)+.427*spread;
  p.z+=seed.z*3.671*spread;
  pt=heart+(assembly*vec4(p,.0)).xyz;
  pt.y-=spread*spread*8.102;
  alpha=smoothstep(onset-1.1,onset+.3,moment)*(1.-smoothstep(9.731+seed.z,12.637+seed.x,moment));
  sz=.053+.18*seed.x*seed.z;
  color=mix(vec3(.92,.176,.067),vec3(1.,.868,.376),seed.y);
  sz+=star*.511;
 }else if(family==2){
  // Contact spray. In every raindrop's lifespan its tyre keeps moving away.
  int id=int(seed.x*12.);
  vec4 car=cars[id];
  float f=floor(seed.y*4.);
  float side=f>1.?1.:-1.;
  float back=mod(f,2.)>.5?1.:-1.;
  float age=fract(t*(1.896+.878*drift.x)+seed.z);
  float fling=(.073+seed.w*.328)*age;
  pt=vec3(car.x+side*(.804+fling+.171*drift.z),.041+(.251+drift.y*.271)*4.*age*(1.-age),car.y+car.z*(1.541*back+car.w*age*.431+drift.x*.384));
  vec3 tail=back>.0?vec3(.841,.104,.079):vec3(.497,.637,.917);
  color=mix(vec3(.478,.583,.721),tail,.879);
  alpha=.094*(1.-age)*smoothstep(.0,.059,age)*(1.-smoothstep(11.,36.,distance(CAMERA_POSITION_WORLD,pt)));
  sz=(.126+.433*age)*(.296+seed.w);
  star=.0;flare=1.;
 }else if(family==3){
  float y=mod(seed.y*16.-moment*(7.114+seed.w*1.61),16.);
  pt=vec3(seed.x*20.18-10.09+.365*y,y,seed.z*71.-38.21+.113*y);
  float join=pt.x+abs(pt.z)*.214;
  float lamp=(1.-smoothstep(.0,4.,abs(abs(pt.x)-5.926)))*(1.-smoothstep(.0,4.,abs(mod(pt.z+9.141,12.07)-6.035)));
  color=mix(vec3(.372,.559,.731),vec3(.939,.604,.289),lamp);
  alpha=(.116+lamp*.24)*smoothstep(.14,.68,y)*(1.-smoothstep(6.8,15.1,y))*(1.-smoothstep(9.37,10.41,pt.x))*(1.-smoothstep(9.63,23.7,distance(CAMERA_POSITION_WORLD,pt)));
  sz=.0061+.0174*seed.w;
  axis=9.11;star=.0;tilt=-.342;
 }else if(family==4){
  pt=vec3(9.971+seed.x*14.231,.221+seed.y*3.637,(seed.z-.5)*11.7);
  pt+=vec3(.131*sin(t*.731+pos0),.26*sin(pos0+seed.y*16.+t*.619),.147*cos(t*.811+pos0));
  sz=.007+.046*seed.w*seed.w;
  color=vec3(.917,.548,.243);
  alpha=.587*(1.-smoothstep(7.67,17.986,distance(CAMERA_POSITION_WORLD,pt)));
  star=0.;
 }else{
  float age=fract(seed.z+moment*(.688+seed.x*.321));
  float a=seed.y*2.883+.129;
  float radius=.154+.527*seed.x;
  pt=vec3(10.114-age*age*1.41,3.171+sin(a)*radius,cos(a)*radius)+drift*age*1.337;
  pt.y-=age*age*1.813;
  alpha=smoothstep(14.151,15.791,t)*(1.-smoothstep(17.093,19.838,t))*sin(age*3.14159);
  color=vec3(1.,.588,.206);
  sz=.016+.09*seed.x;
 }
 vec3 vp=(VIEW_MATRIX*vec4(pt,1.)).xyz;
 vec2 shift=VERTEX.xy*sz*vec2(1.,axis);
 vec2 delta=vec2(shift.x*cos(tilt)-shift.y*sin(tilt),shift.x*sin(tilt)+shift.y*cos(tilt));
 vp.xy+=delta;
 VERTEX=(INV_VIEW_MATRIX*vec4(vp,1.)).xyz;
 weight=alpha*(family==2?1.:flicker)*smoothstep(.471,1.724,length(vp));
 radiance=color;
 glare=star;
 luminous=flare;
}
void fragment(){
 vec2 q=(UV-.5)*2.;
 float r=length(q);
 float light=2.76*exp(-r*r*33.)+.381*exp(-r*3.788);
 float crosslight=exp(-38.*min(abs(q.x),abs(q.y)))*exp(-r*2.83);
 float a=mix(light+1.174*glare*crosslight,.431*exp(-r*r*2.11),luminous);
 ALBEDO=radiance*(1.+glare*.413);
 ALPHA=clamp(weight*a*(1.-smoothstep(.71,1.,r)),.0,1.);
}
