import bpy as b, os
from mathutils import Vector
s=b.context.scene
rig=b.data.collections.new("09 Approach cameras")
s.collection.children.link(rig)
def newcamera(name,location,target):
    d=b.data.cameras.new(name)
    d.lens=39
    o=b.data.objects.new(name,d)
    rig.objects.link(o)
    o.location=location
    o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
    return o
newcamera("04 Service passage approach",(-11.3,-12.9,5.9),(0.5,0.25,0))
newcamera("05 Approach reverse witness",(10,13,7),(0,0,0))
s.camera=b.data.objects["04 Service passage approach"]
s.render.resolution_x=768
s.render.resolution_y=432
s.render.resolution_percentage=100
s.cycles.samples=16
s.cycles.seed=43
s.render.film_transparent=True
s.render.image_settings.color_mode='RGBA'
b.ops.wm.save_as_mainfile(filepath=os.path.abspath("crosswind-approach.blend"),compress=True)
for i,n in enumerate(("04 Service passage approach","05 Approach reverse witness")):
    s.camera=b.data.objects[n]
    s.render.filepath=os.path.abspath(("approach","reverse")[i]+".png")
    b.ops.render.render(write_still=True)
s.use_nodes=False
foil={o.name for o in b.data.collections['01 Foil skins'].all_objects if o is not None}
for ob in s.objects:
    if ob.type in {'MESH','CURVE','SURFACE','META','FONT','VOLUME','POINTCLOUD','GREASEPENCIL','GPENCIL'} and ob.name not in foil:
        ob.hide_render=True
s.camera=b.data.objects["04 Service passage approach"]
s.render.filepath=os.path.abspath("approach-foil.png")
b.ops.render.render(write_still=True)
