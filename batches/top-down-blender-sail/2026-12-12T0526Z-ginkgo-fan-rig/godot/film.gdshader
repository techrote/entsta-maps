shader_type spatial;
render_mode cull_disabled, blend_mix;
void fragment() {
	float facing = clamp(abs(dot(normalize(NORMAL),normalize(VIEW))), 0.0, 1.0);
	float grazing = pow(1.0 - facing, 1.8);
	float fold = 0.5 + 0.5*sin(UV.x*41.0 + UV.y*13.0 + facing*7.0);
	vec3 pale = vec3(0.53,0.67,0.78);
	vec3 prism = mix(vec3(0.25,0.77,0.82),vec3(0.93,0.31,0.65),fold);
	ALBEDO = mix(pale,prism,0.65*grazing);
	ROUGHNESS = 0.30 + 0.13 * fold;
	METALLIC = 0.35;
	EMISSION = prism * grazing * fold * 0.12;
	ALPHA = 0.54 + 0.26 * grazing;
}
