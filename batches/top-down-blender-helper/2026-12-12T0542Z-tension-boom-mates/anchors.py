"""Run as: blender -b tension-boom.blend -t 2 --python-exit-code 4 -P anchors.py -- tension-boom.glb"""
import bpy,sys,json,math,struct
from pathlib import Path
from mathutils import Vector
glb=Path(sys.argv[sys.argv.index('--')+1]).read_bytes()
magic,v,size=struct.unpack_from('<4sII',glb);n,fmt=struct.unpack_from('<I4s',glb,12)
assert magic==b'glTF' and v==2 and size==len(glb) and fmt==b'JSON'
g=json.loads(glb[20:20+n])
named={o.name:o.matrix_world.translation.copy() for o in bpy.data.objects if o.name.startswith('MATE • ')}
raw={o['name']:o for o in g['nodes'] if o.get('name','').startswith('MATE • ')}
assert len(named)==3 and set(named)==set(raw)
# These empties are written as top-level glTF nodes, not as descendant offsets.
assert not any(i in [j for b in g['nodes'] for j in b.get('children',[])] for i,o in enumerate(g['nodes']) if o in raw.values())
as_glb=lambda x:Vector((x.x,x.z,-x.y))
poses={}
for n,w in sorted(named.items()):
    exported=Vector(raw[n]['translation']);want=as_glb(w)
    error=(want-exported).length
    assert error<1e-5,(n,error)
    poses[n]={'blender_z_up':list(w),'gltf_y_up':list(exported),'error_m':error}
wrong=max((Vector((w.x,w.z,w.y))-Vector(raw[n]['translation'])).length for n,w in named.items())
assert wrong>1
order=['root','distal','outboard']
idx={k:next(n for n in named if k in n) for k in order}
ref={k:named[n] for k,n in idx.items()}
l={k:Vector(raw[n]['translation']) for k,n in idx.items()}
distances={}
for a,b in [('root','distal'),('root','outboard'),('distal','outboard')]:
    d0=(ref[b]-ref[a]).length;d1=(l[b]-l[a]).length
    assert abs(d0-d1)<1e-5
    distances[a+'—'+b]=d1
hand0=(as_glb(ref['distal']-ref['root'])).cross(as_glb(ref['outboard']-ref['root']))
hand1=(l['distal']-l['root']).cross(l['outboard']-l['root'])
assert hand1.dot(hand0)>0
out={'units':'Blender model metres; scene convention only, not canon','anchors':poses,'pair_distances_m':distances,'gltf_right_hand_normal':list(hand1.normalized()),'negative_y_mirror_max_error_m':wrong}
Path('anchors.json').write_text(json.dumps(out,indent=2)+'\n')
print('ANCHOR_CHECK',json.dumps(out))
