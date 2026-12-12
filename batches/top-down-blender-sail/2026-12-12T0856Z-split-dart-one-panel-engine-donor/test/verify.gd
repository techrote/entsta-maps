extends SceneTree
func _initialize():call_deferred("run")
func req(ok:bool, reason:String) -> bool:
 if not ok:
  push_error(reason)
  quit(2)
 return ok
func run():
 var st:=GLTFState.new()
 var doc:=GLTFDocument.new()
 if not req(doc.append_from_file(ProjectSettings.globalize_path("res://port-film.glb"),st)==OK,"file didn't import"):return
 var result:=doc.generate_scene(st)
 root.add_child(result)
 var meshes := result.find_children("*","MeshInstance3D",true,false)
 if not req(meshes.size()==1,"expected one actual panel"):return
 var foil:=meshes[0] as MeshInstance3D
 var a:=result.find_child("PortFilmPin1",true,false) as Node3D
 var b:=result.find_child("PortFilmPin2",true,false) as Node3D
 var ap:=result.find_child("AnimationPlayer",true,false) as AnimationPlayer
 if not req(a!=null and b!=null and ap!=null,"missing moving attachments"):return
 var mat:=foil.mesh.surface_get_material(0) as StandardMaterial3D
 if not req(mat!=null and mat.transparency!=BaseMaterial3D.TRANSPARENCY_DISABLED and absf(mat.albedo_color.a-.58)<.01,"fallback alpha lost"):return
 if not req(foil.get_blend_shape_count()==1,"editable deformation target lost"):return
 var name_:=ap.get_animation_list()[0]
 ap.play(name_)
 ap.seek(0,true)
 ap.advance(0)
 var pa:=a.global_position
 var pb:=b.global_position
 var f0:=foil.get_blend_shape_value(0)
 ap.seek(ap.get_animation(name_).length*.495,true)
 ap.advance(0)
 var f1:=foil.get_blend_shape_value(0)
 print(ap.get_animation_list(), " len ", ap.get_animation(name_).length, " p ", pa.distance_to(a.global_position), " q ",pb.distance_to(b.global_position), " f ", f0," ",f1)
 if not req(pa.distance_to(a.global_position)>.40 and pb.distance_to(b.global_position)>.40 and f1>f0+.8,"deployment or real pins not moving"):return
 print("PASS actual imported foil and two independent imported pin witnesses; travel %.4f / %.4f m, morph %.3f to %.3f, fallback alpha %.3f" % [pa.distance_to(a.global_position),pb.distance_to(b.global_position),f0,f1,mat.albedo_color.a])
 print("The active morph is a reference animation, not simulated cloth or reproduced Cycles iridescence.")
 quit()
