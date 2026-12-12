import bpy as b,math,json
from mathutils import Vector
from pathlib import Path
s=b.context.scene;s.frame_set(1);b.context.view_layer.update()
skin=b.data.objects['Independent port']
keep=[skin]
ports=[o for o in s.objects if o.name.startswith('Diaphragm clevis Independent port')]
ports=sorted(ports,key=lambda o:o.name)
assert len(ports)==2
marks=[]
for i,o in enumerate(ports):
 m=b.data.objects.new('PortFilmPin'+str(i+1),None);s.collection.objects.link(m);marks.append(m);keep.append(m)
for f in range(1,109):
 s.frame_set(f); dg=b.context.evaluated_depsgraph_get()
 for mark,src in zip(marks,ports):
  mark.location=src.evaluated_get(dg).matrix_world.translation;mark.keyframe_insert('location',frame=f)
# Export a principled fallback intentionally, not a fake claim that the Cycles node group round-trips.
old=skin.data.materials[0];name=old.name
ma=b.data.materials.new('FilmTintFallback');ma.use_nodes=True
ma.surface_render_method='BLENDED'
p=ma.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(.46,.52,.61,1);p.inputs['Metallic'].default_value=.60;p.inputs['Roughness'].default_value=.32;p.inputs['Alpha'].default_value=.58
skin.data.materials[0]=ma
for q in s.objects:q.hide_render=q not in keep and q.type not in ('CAMERA','LIGHT')
def render(label,cam,f):
 s.frame_set(f);s.camera=b.data.objects[cam];s.render.filepath=str(Path(label+'.png').resolve());b.ops.render.render(write_still=True)
s.cycles.samples=28;s.cycles.use_denoising=False
render('fallback-plan','Nadir',1);render('fallback-rake','Low solar aspect',54)
s.frame_set(1);b.ops.object.select_all(action='DESELECT')
for o in keep:o.select_set(True)
b.ops.export_scene.gltf(filepath=str(Path('test/port-film.glb').resolve()),use_selection=True,export_animation_mode='SCENE',export_force_sampling=True,export_extras=True)
skin.data.materials[0]=old
render('original-plan','Nadir',1);render('original-rake','Low solar aspect',54)
s.frame_set(1);pos0=[list(m.location) for m in marks]
s.frame_set(54);pos1=[list(m.location) for m in marks]
Path('panel.json').write_text(json.dumps(dict(original_material=name,local_panel_vertices=len(skin.data.vertices),local_panel_polygons=len(skin.data.polygons),pin_metres_blender_at_1=pos0,pin_metres_blender_at_54=pos1,minimum_pin_travel_m=min((Vector(a)-Vector(c)).length for a,c in zip(pos0,pos1)),authored_shape_keys=list(skin.data.shape_keys.key_blocks.keys())),indent=2)+'\n')
