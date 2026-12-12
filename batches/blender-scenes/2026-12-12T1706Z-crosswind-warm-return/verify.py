import bpy as b,json
from pathlib import Path
def snapshot():
 return {'objects':{o.name:[o.type,[list(v) for v in o.matrix_world]] for o in b.context.scene.objects if o.type!='CAMERA'},'collections':sorted(c.name for c in b.data.collections),'cameras':sorted(o.name for o in b.context.scene.objects if o.type=='CAMERA'),'receiver':sorted(o.name for o in b.data.objects['Turquoise aperture'].light_linking.receiver_collection.all_objects),'external':[x.filepath for x in b.data.images if x.source=='FILE' and not x.packed_file],'light':[(o.name, o.data.energy, tuple(o.data.color)) for o in b.context.scene.objects if o.type=='LIGHT']}
old=snapshot()
b.ops.wm.open_mainfile(filepath=str(Path('crosswind-warm-return.blend').absolute()))
new=snapshot(); changes=[(a,c) for a,c in zip(old['light'],new['light']) if a!=c]
checks={k:old[k]==new[k] for k in ('objects','collections','cameras','receiver','external')}
assert all(checks.values()) and not new['external'] and len(changes)==1 and changes[0][0][:2]==changes[0][1][:2] and changes[0][0][0]=='Turquoise aperture'
print(json.dumps({'checks':checks,'object_count':len(new['objects']),'camera_count':len(new['cameras']),'changes':changes}))
