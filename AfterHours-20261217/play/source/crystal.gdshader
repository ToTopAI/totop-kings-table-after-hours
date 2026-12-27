shader_type spatial;
render_mode cull_back,specular_schlick_ggx,depth_draw_never;
uniform sampler2D plate:hint_screen_texture,filter_linear_mipmap,repeat_disable;
varying vec3 local;
void vertex(){
 local=VERTEX;
}
void fragment(){
 float facing=clamp(dot(NORMAL,VIEW),.0,.99997);
 float fr=.053+.947*pow(1.-facing,4.36);
 vec3 w=normalize((INV_VIEW_MATRIX*vec4(reflect(-VIEW,NORMAL),.0)).xyz);
 float dist=length(VERTEX);
 vec2 delta=NORMAL.xy*vec2(-1.,1.)*.036/(dist+.06);
 vec3 back=vec3(textureLod(plate,SCREEN_UV+delta*1.036,.0).r,
 textureLod(plate,SCREEN_UV+delta,.0).g,textureLod(plate,SCREEN_UV+delta*.954,.0).b);
 float light=pow(max(.0,sin(w.x*8.-.75)),74.);
 float lamina=pow(.5+.5*cos(18.*w.z-1.627),18.);
 float shine=max(.0,1.-abs(w.y+.16))*(light+lamina*.317);
 float edge=smoothstep(.139,.144,local.y)+1.-smoothstep(.018,.029,local.y);
 float height=.927+.073*cos(local.y*94.);
 vec3 glow=vec3(1.,.787,.494)*(shine*.691+fr*.163+edge*(.153+fr*.731));
 vec3 clear=mix(vec3(1.,.857,.763),vec3(.91,.956,1.),smoothstep(.069,.133,local.y));
 EMISSION=back*clear*height*(.963-.593*fr)+glow;
 ALBEDO=vec3(.071,.033,.015);
 ROUGHNESS=.053;
 SPECULAR=.484;
 METALLIC=.131;
 CLEARCOAT=.741;
 CLEARCOAT_ROUGHNESS=.094;
 ALPHA=.88;
}
