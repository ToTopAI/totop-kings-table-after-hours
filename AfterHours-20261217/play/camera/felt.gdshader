shader_type spatial;
render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;
uniform float fadein;
uniform float width;
void fragment(){
 vec2 c=abs((UV-0.5)*vec2(.267,.339))-vec2(.073,.109);
 float dist=length(max(c,vec2(.0)))+min(max(c.x,c.y),.0)-.0096;
 ALBEDO=vec3(.008,.0019,.003);
 ALPHA=(.44*(1.-smoothstep(-.009-width,.009+width,dist))+.33*(1.-smoothstep(-.024-width,.024+width,dist)))*fadein;
}