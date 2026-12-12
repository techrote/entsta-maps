extends SceneTree
func _initialize() -> void:
	var model := load("res://boom.glb") as PackedScene
	if model == null:
		printerr("No import")
		quit(1)
		return
	var inst := model.instantiate()
	root.add_child.call_deferred(inst)
	call_deferred("verify",inst)

func verify(inst: Node) -> void:
	var actual: Dictionary = {}
	for n in inst.find_children("MATE*", "Node3D", true, false):
		if "root" in n.name: actual["root"] = n.global_position
		if "distal" in n.name: actual["distal"] = n.global_position
		if "outboard" in n.name: actual["outboard"] = n.global_position
	var expected: Dictionary = {"root":Vector3(-2.19,0.0,1.29),"distal":Vector3(2.34,.22,-1.24),"outboard":Vector3(1.03,.02,1.05)}
	var err: float = 0.0
	if actual.size()!=3:
		printerr("No complete import anchor triangle: ",actual)
		quit(2)
		return
	for n in expected:
		err=maxf(err,actual[n].distance_to(expected[n]))
	print("ANCHORS_GODOT ",actual," max_error=",err)
	quit(0 if err<0.00002 else 3)
