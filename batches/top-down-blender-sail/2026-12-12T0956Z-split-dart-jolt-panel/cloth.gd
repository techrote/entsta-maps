extends SceneTree
func _initialize() -> void: call_deferred("run")
func nearest(v:PackedVector3Array,q:Vector3) -> int:
 var j:int=-1
 var d:float=INF
 for k in range(v.size()):
  var f:float=v[k].distance_squared_to(q)
  if f<d:
   d=f;j=k
 return j
func require(test:bool,msg:String) -> bool:
 if not test:
  push_error(msg)
  quit(2)
 return test
func run() -> void:
 var state:=GLTFState.new()
 var doc:=GLTFDocument.new()
 if not require(doc.append_from_file(ProjectSettings.globalize_path("res://port-film.glb"),state)==OK,"source import"): return
 var src:=doc.generate_scene(state)
 root.add_child(src)
 var foil:=src.find_children("*","MeshInstance3D",true,false)[0] as MeshInstance3D
 var ap:=src.find_child("AnimationPlayer",true,false) as AnimationPlayer
 var a:=src.find_child("PortFilmPin1",true,false) as Node3D
 var b:=src.find_child("PortFilmPin2",true,false) as Node3D
 var name_:String=ap.get_animation_list()[0]
 ap.play(name_);ap.seek(0,true);ap.advance(0);ap.pause()
 var ar:Array=foil.mesh.surface_get_arrays(0)
 var verts:PackedVector3Array=ar[Mesh.ARRAY_VERTEX]
 for k in range(verts.size()): verts[k]=foil.to_global(verts[k])
 var idx:PackedInt32Array=ar[Mesh.ARRAY_INDEX]
 var ia:=nearest(verts,a.global_position)
 var ib:=nearest(verts,b.global_position)
 if not require(ia!=ib and idx.size()>3000,"bad mesh or degenerate pin IDs"): return
 var da:=verts[ia]-a.global_position
 var db:=verts[ib]-b.global_position
 # Single-surface topology, existing indices and holes. Omit supplied normals because this witness probes world vertices only.
 var u:=[];u.resize(Mesh.ARRAY_MAX);u[Mesh.ARRAY_VERTEX]=verts;u[Mesh.ARRAY_INDEX]=idx
 var am:=ArrayMesh.new()
 am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,u)
 var sb:=SoftBody3D.new();sb.name="PanelSolve";sb.mesh=am
 sb.collision_layer=0;sb.collision_mask=0
 sb.total_mass=0.5;sb.simulation_precision=8
 sb.linear_stiffness=0.85;sb.damping_coefficient=0.08
 root.add_child(sb)
 foil.hide()
 # Use native solver pinning, with supplied target positions updated at each physics step.
 sb.set_point_pinned(ia,true);sb.set_point_pinned(ib,true)
 var rid:=sb.get_physics_rid()
 var free:=nearest(verts,(a.global_position+b.global_position)*0.5+Vector3(-.4,0,0))
 if not require(free!=ia and free!=ib,"invalid free witness"): return
 await physics_frame
 print("physics point methods ",PhysicsServer3D.has_method("soft_body_get_point_global_position"))
 var initial:Vector3=PhysicsServer3D.soft_body_get_point_global_position(rid,free)
 var max_free:float=0;var max_error:float=0
 var static_control:=OS.get_cmdline_user_args().has("--static")
 var edge_peak:float=0.0
 var min_double_area:float=INF
 for t in range(1,121):
  # First half of the authored clip is the draw-in; no mesh morph applied to the solver.
  ap.seek(ap.get_animation(name_).length*.495*(0.0 if static_control else float(t)/120.0),true);ap.advance(0)
  var x:=a.global_position+da
  var y:=b.global_position+db
  PhysicsServer3D.soft_body_move_point(rid,ia,x)
  PhysicsServer3D.soft_body_move_point(rid,ib,y)
  await physics_frame
  var pa:Vector3=PhysicsServer3D.soft_body_get_point_global_position(rid,ia)
  var pb:Vector3=PhysicsServer3D.soft_body_get_point_global_position(rid,ib)
  var free_pos:Vector3=PhysicsServer3D.soft_body_get_point_global_position(rid,free)
  if not require(pa.is_finite() and pb.is_finite() and free_pos.is_finite(),"non-finite solver output"): return
  max_error=maxf(max_error,maxf(x.distance_to(pa),y.distance_to(pb)))
  max_free=maxf(max_free,free_pos.distance_to(initial))
  if t%20==0:
   var V:=PackedVector3Array()
   for k in range(verts.size()):
    V.push_back(PhysicsServer3D.soft_body_get_point_global_position(rid,k))
   for e in range(0,idx.size(),3):
    var i0:=idx[e];var i1:=idx[e+1];var i2:=idx[e+2]
    var u0:=verts[i0].distance_to(verts[i1])
    if u0>0.0001:
     edge_peak=maxf(edge_peak,absf(V[i0].distance_to(V[i1])/u0-1.0))
    min_double_area=minf(min_double_area,(V[i1]-V[i0]).cross(V[i2]-V[i0]).length())
 print("vertices=",verts.size()," triangle_indices=",idx.size()," pin_indices=",ia,",",ib," rest_offset_m=",da.length(),",",db.length()," free_index=",free," free_peak_m=",max_free," maximum_pin_error_m=",max_error)
 print("sparse inspection max first-edge abs strain=",edge_peak," min double triangle area m2=",min_double_area)
 if not require(max_error<.03 and (max_free<.01 if static_control else max_free>.05),"static or moving control predicate failed"): return
 print("PASS moving pins and unpinned solver vertex on actual single-panel mesh, no authored morph applied to solver.")
 quit()
