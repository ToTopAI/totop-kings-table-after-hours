shader_type sky;
float rnd(vec2 p){
 vec3 p3=fract(vec3(p.xyx)*vec3(.11369,.10339,.13787));
 p3+=dot(p3,p3.yzx+19.249);
 return fract((p3.x+p3.y)*p3.z);
}
float n2(vec2 p){
 vec2 a=floor(p);
 vec2 f=fract(p);
 f=f*f*(3.-2.*f);
 return mix(mix(rnd(a),rnd(a+vec2(1,0)),f.x),mix(rnd(a+vec2(0,1)),rnd(a+vec2(1.)),f.x),f.y);
}
float cloud(vec2 z){
 float acc=0.;
 float w=.498;
 for(int j=0;j<7;j++){
  acc+=w*n2(z);
  z=mat2(vec2(1.6,-1.2),vec2(1.2,1.6))*z+vec2(2.716,5.31);
  w*=.519;
 }
 return acc;
}
void sky(){
 vec3 d=normalize(EYEDIR);
 vec2 pos=d.xz/max(.041,d.y+.075);
 float f=cloud(1.298*pos+8.);
 float g=cloud(3.176*pos+.51+f);
 float high=clamp(.041+max(.0,d.y)*1.08,.0,1.);
 vec3 low=vec3(.046,.121,.286);
 vec3 dark=vec3(.002,.003,.012);
 vec3 col=mix(low,dark,pow(high,.62));
 float silver=smoothstep(.37,.58,f*.631+g*.457);
 vec3 moon=normalize(vec3(-.233,.697,-.96));
 float a=max(.0,dot(d,moon));
 float rim=pow(a,5.)*.42+pow(a,28.)*.473;
 float disk=1.-smoothstep(.018,.020,length(moon-d));
 float soft_light=pow(a,18.)*.231+pow(a,400.)*.26;
 float shade=.31*g+.31*f+.38;
 col+=vec3(.091,.261,.716)*soft_light+disk*vec3(1.69,2.51,3.43)*shade;
 col=mix(col,col*.159+vec3(.001,.003,.014),silver*smoothstep(.013,.344,high));
 col+=vec3(.059,.183,.425)*(rim+.14)*(1.-abs(silver*2.-1.))*smoothstep(.0,.48,high);
 float stars=step(.9984,rnd(floor(pos*78.))) * (1.-smoothstep(.019,.173,length(fract(pos*78.)-.5)));
 col+=stars*mix(vec3(.154,.275,.482),vec3(.745,.537,.351),rnd(floor(pos*78.)+133.))*(1.-silver)*smoothstep(.3,.74,high);
 COLOR=col;
}