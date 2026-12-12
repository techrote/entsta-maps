import bpy,json,hashlib
s=bpy.context.scene
rows=[]
for o in sorted(s.objects,key=lambda o:o.name):
 if o.type=='CAMERA':continue
 row=[o.name,o.type,[list(q) for q in o.matrix_world],o.hide_render]
 if o.type=='MESH':row.append([list(v.co) for v in o.data.vertices])
 rows.append(row)
print('CONTENT_WITNESS',len(rows),hashlib.sha256(json.dumps(rows).encode()).hexdigest())
