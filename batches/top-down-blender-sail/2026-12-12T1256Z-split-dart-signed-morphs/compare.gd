extends SceneTree
func _initialize():
	var gltf = GLTFDocument.new()
	var data = GLTFState.new()
	assert(gltf.append_from_file("res://split-dart-flex-review.glb",data) == OK)
	var scene = gltf.generate_scene(data)
	var out = {}
	for o in scene.find_children("*","MeshInstance3D",true,false):
		var n = str(o.name).replace("_"," ")
		assert(o is MeshInstance3D)
		var mesh = o.mesh as ArrayMesh
		var shapes = mesh.surface_get_blend_shape_arrays(0)
		var base = mesh.surface_get_arrays(0)[Mesh.ARRAY_VERTEX]
		var names = []
		var vals = []
		var frame = 29.0
		var w = [0.5,cos(frame*0.172),sin(frame*0.172)]
		for j in range(mesh.get_blend_shape_count()):
			names.append(mesh.get_blend_shape_name(j))
			o.set_blend_shape_value(j,w[j])
			vals.append(o.get_blend_shape_value(j))
		assert(shapes.size()==3 and abs(vals[1]-w[1])<0.0001 and abs(vals[2]-w[2])<0.0001 and vals[2]<0)
		var rows = []
		for i in range(base.size()):
			var L = [base[i],shapes[0][Mesh.ARRAY_VERTEX][i],shapes[1][Mesh.ARRAY_VERTEX][i],shapes[2][Mesh.ARRAY_VERTEX][i]]
			rows.append(L.map(func(v): return [v.x,v.y,v.z]))
		out[n] = {"names":names,"weights":vals,"rows":rows,"mode":mesh.blend_shape_mode,"indices":Array(mesh.surface_get_arrays(0)[Mesh.ARRAY_INDEX])}
	var f = FileAccess.open("res://godot-arrays.json",FileAccess.WRITE)
	f.store_string(JSON.stringify(out))
	scene.free()
	quit()
