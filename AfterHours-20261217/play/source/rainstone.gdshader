shader_type spatial;
render_mode cull_back,diffuse_burley,specular_schlick_ggx;
uniform sampler2D address:source_color,repeat_disable,filter_linear;
uniform sampler2D surface_map:source_color,filter_linear_mipmap_anisotropic;
uniform sampler2D heights:hint_normal,filter_linear_mipmap_anisotropic;
uniform sampler2D rough:filter_linear_mipmap_anisotropic;
uniform sampler2D dirt:filter_linear_mipmap;
uniform int lane=0;
uniform vec4 cars[16];
uniform sampler3D volume:filter_linear,repeat_disable;
uniform sampler2D contact:filter_linear_mipmap,repeat_disable;
vec3 bounce(vec3 xyz,vec3 norm){
 vec3 t=(xyz+norm*.119-vec3(7.82,.013,-6.86))/vec3(18.451,4.357,13.72);
 float gate=smoothstep(.0,.021,t.x)*(1.-smoothstep(.979,1.,t.x))*(1.-smoothstep(.474,.501,abs(t.z-.5)))*(1.-smoothstep(.973,1.0,t.y));
 vec3 w=clamp(t.xzy,vec3(.0,.0,.023),vec3(1.,1.,.975));
 w.z/=3.;
 vec4 k=vec4(1.,norm*.961);
 vec3 result=vec3(dot(k,texture(volume,w)),dot(k,texture(volume,w+vec3(.0,.0,.333333))),dot(k,texture(volume,w+vec3(.0,.0,.666667))));
 return gate*clamp(result,vec3(.0),vec3(.79,.71,.52));
}
float footprint(vec3 xyz){
 vec2 st=(xyz.xz-vec2(5.,-7.))/vec2(22.,14.);
 vec3 b=texture(contact,st).rgb;
 float w=1.-clamp(dot(b,vec3(.677,.526,.328)),.0,.977);
 return mix(1.,w,(1.-smoothstep(.248,.733,xyz.y))*smoothstep(.0,.014,st.x)*(1.-smoothstep(.477,.501,abs(st.y-.5))));
}
uniform float moment=0.;
uniform float reflection_gain=1.;
varying vec3 pos;
float hsh(vec2 p){
 vec3 q=fract(p.xyx*vec3(.137,.1128,.1715));
 q+=dot(q,q.zyx+21.31);
 return fract((q.x+q.y)*q.z);
}
float softnoise(vec2 p){
 vec2 a=floor(p), f=fract(p);
 f=f*f*(3.-2.*f);
 return mix(mix(hsh(a),hsh(a+vec2(1,0)),f.x),mix(hsh(a+vec2(0,1)),hsh(a+vec2(1.)),f.x),f.y);
}
vec2 circles(vec2 p,float speed){
 vec2 co=floor(p);
 float seed=hsh(co);
 float phase=fract(seed*9.324+moment*speed);
 vec2 o=vec2(hsh(co-13.),hsh(co+48.))*.468+.266;
 vec2 v=fract(p)-o;
 float r=length(v);
 float dist=r-phase*.343;
 float ring=cos(dist*115.)*exp(-abs(dist)*32.)*(1.-phase)*(1.-smoothstep(.24,.296,r));
 return ring*v/(r+.037)*smoothstep(.2,.681,seed);
}
void vertex(){
 pos=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
}
void fragment(){
 vec2 p=pos.xz;
 bool road=lane==0;
 bool room=lane==2;
 vec2 q=p*(road?.218:room?.292:.278);
 vec3 paint=texture(surface_map,q).rgb;
 vec2 bumps=texture(heights,q).xy*2.-1.;
 vec2 s=texture(dirt,p*.164).rg;
 float mix1=softnoise(p*.497)+.49*softnoise(p*2.22)+.19*softnoise(p*7.13);
 float wet=1.-smoothstep(.456,1.027,mix1+.266*(s.x-.42));
 float marks=texture(rough,q).r;
 vec2 offset=vec2(0.);
 float seam=1.;
 vec3 base;
 float muddy=clamp(1.21*marks,.0,1.);
 float k=.0;
 float distance_to_eye=length(VERTEX);
 if(road){
  float dist=abs(p.x);
  float track=min(abs(dist-1.67),abs(dist-3.33));
  wet=mix(wet,.883,.417*(1.-smoothstep(.019,.469,track)));
  float sw=clamp(fwidth(p.x),.002,.153);
  float dash=(1.-smoothstep(.048,.056+sw,dist)) * (1.-smoothstep(1.82,1.88+sw,mod(p.y+.768,5.693)));
  float edge=1.-smoothstep(.041,.057+sw,abs(dist-5.077));
  float zebra=(1.-smoothstep(1.53,1.59+sw,abs(p.y+25.688)))*(1.-smoothstep(.369,.399+sw,mod(p.x+8.137,.712)));
  float stop=(1.-smoothstep(.117,.14+sw,abs(p.y+22.921)))*smoothstep(.14,.19,p.x);
  float white=max(dash,max(edge,max(zebra,stop)))*smoothstep(.181,.438,s.x+.516*paint.r+.083);
  base=mix(paint*vec3(.26,.296,.387),vec3(.658,.612,.551)*muddy,white);
  vec2 damage=texture(heights,q*.399+.18).xy*2.-1.;
  offset=(bumps+damage*.622)*mix(.143,.038,wet);
 }else if(room){
  base=paint*vec3(.496,1.197,2.51)*.684;
  offset=bumps*.012;
  wet=.18;
 }else{
  vec2 slabs=(p+vec2(.121,.479))*vec2(1.031,.974);
  vec2 f=(.5-abs(fract(slabs)-.5));
  float sw=min(.137,max(.0002,length(fwidth(slabs))*.43));
  float m=min(f.x,f.y);
  seam=smoothstep(.002-sw,.006+sw,m);
  float tint=hsh(floor(slabs));
  base=(.186+.147*tint)*paint*vec3(.944,.846,.991)*mix(.263,1.,seam);
  vec2 grooves=normalize(vec2(1.e-6)+step(f,f.yx)*(fract(slabs)-.5));
  float low=1.-smoothstep(.004,.011+sw,m);

  offset=bumps*mix(.074,.0174,wet)+grooves*low*.026;
  wet*=.831+.169*tint;
  float edge=1.-smoothstep(.009,.114,abs(abs(p.x)-5.44));
  wet=max(wet,edge*.673);
 }
 if(!room){
  vec2 ripple=circles(p*1.721,.597)+circles(p*2.71+6.41,.435)*.781;
  vec2 wind=vec2(sin(p.x*19.+moment*.87),cos(p.x*11.6-p.y*5.671+moment*.932));
  offset+=.027*ripple*(.163+.837*wet)*smoothstep(.0,.211,wet)*(1.-smoothstep(11.,21.,distance_to_eye));
  offset+=wind*.0021*wet;
  vec2 delta=(p-vec2(3.389,22.389))*vec2(.98,.54);
  float well=(1.-smoothstep(.91,1.461,length(delta)))*(1.-smoothstep(1.528,3.175,moment));
  wet=mix(wet,.971,well);
  offset*=1.-well*.769;
  float wave=length(delta)-max(.0,moment-.586)*2.353;
  offset+=normalize(delta+vec2(.0001))*.055*exp(-abs(wave)*6.)*cos(wave*56.)*well*smoothstep(.591,.831,moment);
 }
 vec3 n=normalize(vec3(offset.x,1.,offset.y));
 NORMAL=normalize((VIEW_MATRIX*vec4(n,0.)).xyz);
 float angle=clamp(dot(NORMAL,VIEW),.001,1.);
 float fr=(.028+.972*pow(1.-angle,4.51));
 vec2 uv=vec2(SCREEN_UV.x,1.-SCREEN_UV.y);
 vec3 d=(VIEW_MATRIX*vec4(offset.x,0.,offset.y,0.)).xyz;
 uv+=vec2(d.x*.116,(d.z*.393+d.y*.311))*(road?1.86:1.21);
 vec2 smear=vec2(.026,1.)*mix(.023,.0034,wet)*(.298+.702*muddy)*(road?1.:room?.262:.46);
 vec3 refl=texture(address,uv).rgb*.441;
 refl+=.214*(texture(address,uv+smear).rgb+texture(address,uv-smear).rgb);
 refl+=.0655*(texture(address,uv+2.671*smear).rgb+texture(address,uv-2.671*smear).rgb);
 float mirror=(road?.218:room?.061:.148)+.491*fr;
 mirror*=.29+.71*wet;
 mirror*=smoothstep(.0,.01,uv.y)*(1.-smoothstep(.984,1.,uv.y));
 mirror*=smoothstep(.0,.01,uv.x)*(1.-smoothstep(.99,1.,uv.x));
 mirror*=seam*.84+.16;
 float occlusion=1.;
 vec3 bounce_light=vec3(0.);
 if(pos.x>5.01 && pos.x<27. && abs(pos.z)<7.){
  occlusion=footprint(pos);
  bounce_light=bounce(pos,n)*2.61;
 }
 ALBEDO=base*(1.-mirror*.74)*occlusion;
 vec3 sheen=vec3(0.);
 if(!room){
  float dbase=distance_to_eye;
  vec2 loc=CAMERA_POSITION_WORLD.xz;
  vec2 fwd=normalize(p-loc);
  vec2 crossed=vec2(-fwd.y,fwd.x);
  float gloss=clamp(wet+.361,0.,1.);
  for(int side=0;side<2;side++){
   float x=(float(side)*2.-1.)*6.071;
   float startz=(side==1?-2.97:-4.941);
   float guess=loc.y+(p.y-loc.y)*2.96;
   float j=clamp(round((guess-startz)/12.086),-5.,3.);
   for(int i=-2;i<=2;i++){
    vec2 near_lamp=vec2(x,startz+(j+float(i))*12.086);
    vec2 v=near_lamp-loc;
    float r=length(v);
    float dist=dot(v,fwd);
    float transverse=abs(dot(v,crossed))*.383+offset.x*.97;
    float kw=dist/(1.07*dbase+.093);
    float bed=exp(-abs(kw-2.691)*1.16)*step(.18,kw)*(1.-smoothstep(36.,79.,r));
    float image=exp(-abs(transverse)*8.473)+.47*exp(-abs(transverse)*2.011);
    sheen+=vec3(.51,.192,.037)*image*bed;
   }
  }
  vec3 halo=texture(address,uv+smear*4.8).rgb+texture(address,uv-smear*4.8).rgb;
  refl=mix(refl,.5*halo,road?.169:.069);
  sheen*=.714*gloss*(.261+1.473*paint.g+1.025*marks)*seam;
  if(road){
   for(int j=0;j<16;j++){
    vec4 car=cars[j];
    vec2 delta=p-car.xy;
    vec2 qcar=abs(delta)-vec2(.924,2.107);
    float shade=smoothstep(.0,.421,length(max(qcar,vec2(0.))));
    float under=.212+.788*shade;
    occlusion*=under;
    if(abs(delta.y)>20.||car.w<.1)continue;
    float facing=(car.y-loc.y)*car.z;
    float sense=sign(facing);
    float y0=car.y-2.446*car.z*sense;
    float dist=length(vec2(car.x,y0)-loc);
    vec3 bulb= sense>0.?vec3(.681,.89,1.492):vec3(1.184,.018,.026);
    for(int l=-1;l<=1;l+=2){
     vec2 v=vec2(car.x+.593*float(l),y0)-loc;
     float d=dot(fwd,v);
     float line=abs(dot(v,crossed))+.014;
     float len=1.-smoothstep(21.,43.,abs(d));
     float stretch=exp(-abs(d-1.416*length(p-loc))/(.041*dist+.511));
     float tight=exp(-abs(line)*8.84)+.421*exp(-abs(line)*3.36);
     float pen=step(.0,d)*min(.963,.311+gloss*.49);
     sheen+=bulb*(len*stretch*tight*pen)*(.634+.841*marks);
    }
   }
  }
 }
 EMISSION=(sheen+refl*(.967+refl.g*.813)*mirror*reflection_gain)*(.057+.943*occlusion)+bounce_light*base*occlusion;
 AO=occlusion;
 AO_LIGHT_AFFECT=.674;
 ROUGHNESS=clamp(.453-.237*wet+.148*marks,.174,.612);
 METALLIC=road?.234:.176;
 SPECULAR=room?.33:.148;
 CLEARCOAT=.18;
 CLEARCOAT_ROUGHNESS=.29;
}