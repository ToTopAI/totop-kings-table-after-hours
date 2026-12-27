shader_type spatial;
render_mode unshaded,cull_disabled,blend_add,depth_draw_never;
uniform float moment=0.;
uniform sampler2D steps: filter_linear,repeat_disable;
varying float glow;
varying float gain;
varying vec2 st;
void vertex(){
 int row=int(COLOR.r*255.+.5);
 float t=moment-UV.x*(.473+.189*sin(float(row)*7.383));
 float y=(float(row)+.5)/28.;
 vec2 w=vec2((t*60.+.5)/1080.,y);
 vec4 pt=textureLod(steps,w,0.);
 vec3 before=textureLod(steps,w-vec2(.00069,.0),.0).xyz;
 vec3 after=textureLod(steps,w+vec2(.00069,.0),.0).xyz;
 vec3 v=after-before;
 float speed=length(v);
 vec3 dir=normalize(cross(v,pt.xyz-CAMERA_POSITION_WORLD)+vec3(.00001));
 float width=(.064+.042*sin(float(row)))*min(2.5,.334+pt.a*.57)*pow(max(.0,1.-UV.x),.53);
 width+=.036*smoothstep(.09,.414,speed);
 float stretch=smoothstep(2.87,4.621,moment)*(1.-smoothstep(6.37,7.311,moment))+smoothstep(9.983,11.931,moment)*(1.-smoothstep(15.163,16.27,moment));
 VERTEX=pt.xyz+dir*(UV.y*2.-1.)*width;
 gain=smoothstep(.003,.111,pt.a)*smoothstep(.009,.147,speed)*stretch;
 glow=.73+.217*sin(t*28.+float(row)*1.923);
 st=UV;
}
void fragment(){
 float v=abs(st.y-.5)*2.;
 float f=(exp(-v*9.)*1.54+.48*exp(-v*3.681))*(1.-smoothstep(.33,1.,v));
 vec3 gold=mix(vec3(1.,.559,.149),vec3(.97,.12,.037),st.x);
 ALBEDO=gold*glow*1.761;
 ALPHA=min(1.,f*pow(max(.0,1.-st.x),1.24)*gain*.731);
}
