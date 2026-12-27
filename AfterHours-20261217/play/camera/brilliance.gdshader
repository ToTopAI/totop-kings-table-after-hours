shader_type spatial;
render_mode unshaded, cull_disabled, blend_add, depth_draw_never, shadows_disabled;
varying vec4 flame;
void vertex(){
 flame=COLOR;
 vec2 ratio=vec2(length(MODEL_MATRIX[0].xyz),length(MODEL_MATRIX[1].xyz));
 MODELVIEW_MATRIX=VIEW_MATRIX*mat4(INV_VIEW_MATRIX[0]*ratio.x,INV_VIEW_MATRIX[1]*ratio.y,INV_VIEW_MATRIX[2],MODEL_MATRIX[3]);
}
void fragment(){
 vec2 u=UV*2.-1.;
 float r=length(u);
 float sparks=pow(max(0.,1.-r),2.9)*.7+exp(-r*r*172.)*.533;
 float star=(pow(abs(u.x),.29)+pow(abs(u.y),.29));
 sparks+=max(.0,1.163-star)*.616;
 ALBEDO=flame.rgb*1.628;
 ALPHA=clamp(flame.a*sparks*1.37,.0,1.);
}