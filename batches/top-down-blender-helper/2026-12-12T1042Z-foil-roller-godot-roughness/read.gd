extends SceneTree
func _initialize():
 call_deferred("verify")
func verify():
 var p = (load("res://rollers.glb") as PackedScene).instantiate()
 root.add_child(p)
 var meshes=p.find_children("*","MeshInstance3D",true,false)
 assert(meshes.size()==2)
 var stats=[]
 for x in meshes:
  var m=x.mesh.surface_get_material(0) as StandardMaterial3D
  assert(m != null and m.roughness_texture != null)
  assert(m.roughness_texture_channel == BaseMaterial3D.TEXTURE_CHANNEL_GREEN)
  assert(x.mesh.surface_get_arrays(0)[Mesh.ARRAY_TEX_UV].size() > 0)
  var i=m.roughness_texture.get_image()
  stats.append({"size":[i.get_width(),i.get_height()],"surface_material_name":m.resource_name,"roughness_channel":m.roughness_texture_channel,"uv_vertices":x.mesh.surface_get_arrays(0)[Mesh.ARRAY_TEX_UV].size()})
 print(JSON.stringify(stats))
 quit()
