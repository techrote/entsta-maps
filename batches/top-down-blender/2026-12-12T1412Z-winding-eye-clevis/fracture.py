import bpy as b, json, math, bmesh
from pathlib import Path
from bpy_extras.object_utils import world_to_camera_view
s=b.context.scene; M=b.data.objects
top=M['Nadir native-reference']; hero=M['Three-quarter material inspection']
original={o.name:o.matrix_world.copy() for o in s.objects}
c=b.data.collections.new('Broken clevis | replaceable service web');s.collection.children.link(c)
# Irregular torn open ends as capped editable metal, no image-plane geometry.
def web(k,profile,lip):
 o=M['Triangulated anchor web '+str(k)]; m=o.data; width=max(v.co.y for v in m.vertices);length=max(v.co.x for v in m.vertices);height=max(v.co.z for v in m.vertices)
 p=[(-length,-width),(-length,width)]+[(length-d,width*y) for y,d in profile]
 n=len(p);assert n>=5
 verts=[(x,y,z) for z in (-height,height) for x,y in p]
 verts=[(x-(lip*(i%3)/2 if i%n>=2 and i>=n else 0),y,z+(lip/2*math.sin(i) if i%n>=2 else 0)) for i,(x,y,z) in enumerate(verts)]
 faces=[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
 fresh=b.data.meshes.new('Closed sheared clevis plate '+str(k));fresh.from_pydata(verts,[],faces);fresh.update(); bm=bmesh.new();bm.from_mesh(fresh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));assert all(e.is_manifold for e in bm.edges);bm.to_mesh(fresh);bm.free()
 for mat in m.materials:fresh.materials.append(mat)
 o.data=fresh
 for co in list(o.users_collection):co.objects.unlink(o)
 c.objects.link(o);o.modifiers[0].width=.028
 return o
edits=[web(3,[(1,.13),(.64,.07),(.19,.23),(-.22,.01),(-.62,.18),(-1,.04)],.09),web(4,[(1,.05),(.62,.17),(.25,.025),(-.1,.11),(-.52,.02),(-1,.19)],.065)]
b.context.view_layer.update()
assert all(o.matrix_world==original[o.name] for o in s.objects)
s.camera=top
pts={}
for nm in ['Datum main bore','Datum surviving lug']:
 p=world_to_camera_view(s,top,M[nm].location);pts[nm]=[p.x*1312,(1-p.y)*1199]
s.cycles.samples=24;s.render.threads=6
b.ops.wm.save_as_mainfile(filepath=str(Path('winding-eye-clevis.blend').absolute()),compress=True)
for name,camera in [('nadir',top),('inspection',hero)]:
 s.camera=camera;s.render.filepath=str(Path(name+'.png').absolute());b.ops.render.render(write_still=True)
Path('check.json').write_text(json.dumps(dict(projected_source_datums=pts,objects=len(s.objects),unchanged_transforms=len(original),edited=[o.name for o in edits],both_unmodified_raw_meshes_manifold=True),indent=2)+'\n')
