extends RefCounted
# Half-float exposure accumulation. Use the engine's own scene for each sample.
var plate:Viewport
var camera
var emulsion:SubViewport
var positive:SubViewport
var weight:ShaderMaterial
func layer(src:Viewport,hdr:bool,code:String) -> SubViewport:
 var surface:=SubViewport.new()
 surface.size=src.size
 surface.render_target_update_mode=SubViewport.UPDATE_ALWAYS
 surface.render_target_clear_mode=SubViewport.CLEAR_MODE_ALWAYS
 surface.disable_3d=true
 surface.use_hdr_2d=hdr
 surface.transparent_bg=true
 camera.add_child(surface)
 var rect=TextureRect.new()
 rect.size=src.size
 rect.expand_mode=TextureRect.EXPAND_IGNORE_SIZE
 rect.texture=src.get_texture()
 rect.texture_filter=CanvasItem.TEXTURE_FILTER_NEAREST
 var material=ShaderMaterial.new()
 material.shader=Shader.new()
 material.shader.code=code
 rect.material=material
 surface.add_child(rect)
 if hdr:weight=material
 return surface
func setup(scene):
 camera=scene
 plate=camera.plate
 emulsion=layer(plate,true,"""
shader_type canvas_item;
render_mode unshaded, blend_add;
uniform float gain=0.0;
void fragment(){
 vec3 v=texture(TEXTURE,UV).rgb;
 COLOR=vec4(v*gain,1.0);
}
""")
 positive=layer(emulsion,false,"""
shader_type canvas_item;
render_mode unshaded, blend_disabled;
void fragment(){
 vec3 v=texture(TEXTURE,UV).rgb;
 vec3 lift=mix(1.055*pow(max(vec3(0.),v),vec3(1./2.4))-.055,12.92*v,lessThanEqual(v,vec3(.0031308)));
 COLOR=vec4(lift,1.0);
}
""")
 emulsion.render_target_clear_mode=SubViewport.CLEAR_MODE_ALWAYS
func expose(first:bool,x:float):
 emulsion.render_target_clear_mode=SubViewport.CLEAR_MODE_ONCE if first else SubViewport.CLEAR_MODE_NEVER
 weight.set_shader_parameter("gain",x)
func scan() -> Image:
 return positive.get_texture().get_image()
