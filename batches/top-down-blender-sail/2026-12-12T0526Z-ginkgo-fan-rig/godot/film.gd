extends Node3D

# Low-resolution render-only film. The rigid deployment schedule moves anchor lines.
# No SceneTree physics collisions, no gravity, no player-force feedback.
const NX: int = 15
const NY: int = 9
const DT: float = 1.0/60.0
const ITER: int = 9
var p := PackedVector3Array()
var old := PackedVector3Array()
var rest := PackedVector3Array()
var idx := PackedInt32Array()
var members: Array[Vector3i] = []
var film: MeshInstance3D
var skin := ShaderMaterial.new()
var witness: Node3D
var tick: int = 0
var deploy: float = 0.4
var trim: float = 0.0
var wanted: float = 1.0
var target_trim: float = 0.0
var max_pin_error: float = 0.0
var max_strain: float = 0.0
var test: bool = false

func _ready() -> void:
	test = "--qa" in OS.get_cmdline_user_args()
	make_panel()
	if not test:
		make_view()
	else:
		var start_us := Time.get_ticks_usec()
		for i in range(480):
			wanted = 1.0 if i < 180 or i >= 360 else 0.47
			target_trim = 0.37 if i >= 110 and i < 290 else -0.22
			step()
		var whole_us := Time.get_ticks_usec()-start_us
		update_mesh()
		print(JSON.stringify({"solver_with_checks_us":whole_us,"frames":tick,"vertices":p.size(),"links":members.size(),"triangles":idx.size()/3,"max_pin_error":max_pin_error,"max_link_strain":max_strain,"surface_vertices":film.mesh.surface_get_array_len(0)}))
		get_tree().quit(0 if max_pin_error < 0.000001 and max_strain < 0.18 and film.mesh.surface_get_array_len(0)==p.size() else 1)

func pt(x: int,y: int) -> int:
	return y * NX + x

func is_pin(i: int) -> bool:
	var x: int = i % NX
	return x == 0 or x == NX - 1

func make_panel() -> void:
	for y in range(NY):
		for x in range(NX):
			rest.append(Vector3(float(x)/(NX-1)*2.8 - 1.4,float(y)/(NY-1)*1.7-.84,0.0))
	for y in range(NY):
		for x in range(NX):
			for offset in [Vector2i(1,0),Vector2i(0,1),Vector2i(1,1),Vector2i(-1,1),Vector2i(2,0),Vector2i(0,2)]:
				var q := Vector2i(x,y) + offset as Vector2i
				if q.x >= 0 and q.x < NX and q.y < NY:
					members.append(Vector3i(pt(x,y),pt(q.x,q.y),2 if abs(offset.x)+abs(offset.y) > 1 else 1))
			if x < NX-1 and y < NY-1:
				idx.append_array(PackedInt32Array([pt(x,y),pt(x+1,y+1),pt(x+1,y),pt(x,y),pt(x,y+1),pt(x+1,y+1)]))
	for i in range(rest.size()):
		var q := rest[i];q.x *= deploy
		p.append(q)
	old = p.duplicate()
	film = MeshInstance3D.new()
	film.name = "Visual film (never gameplay collision)"
	add_child(film)
	skin.shader = preload("res://film.gdshader")
	film.material_override = skin
	update_mesh()

func pin(i: int) -> Vector3:
	var v := rest[i]
	v.x *= deploy
	return Basis(Vector3.RIGHT,trim)*v

func step() -> void:
	tick += 1
	deploy = move_toward(deploy,wanted, DT*0.38)
	trim = move_toward(trim,target_trim,DT*0.55)
	for i in range(p.size()):
		if is_pin(i):
			p[i] = pin(i)
			old[i] = p[i]
		else:
			var now := p[i]
			var force := Basis(Vector3.RIGHT,trim)*Vector3(0.0,0.0,0.75 + sin(tick * 0.081 + rest[i].y * 2.0) * 0.55)
			p[i] += (p[i]-old[i])*0.945 + force*DT*DT
			old[i] = now
	for _pass in range(ITER):
		for e in members:
			var i := e.x
			var j := e.y
			var wi: float = 0.0 if is_pin(i) else 1.0
			var wj: float = 0.0 if is_pin(j) else 1.0
			if wi+wj == 0.0:
				continue
			var rv := rest[j]-rest[i]
			# Payout follows hardware: scaled planar target length, not constant cloth inventory.
			rv.x *= deploy
			var dv := p[j]-p[i]
			var d := dv.length()
			if d < 0.00001: continue
			var gain: float = 0.72 if e.z == 1 else 0.28
			var corr := dv * ((d-rv.length())/d * gain/(wi+wj))
			p[i] += corr*wi
			p[j] -= corr*wj
	if test:
		for i in range(p.size()):
			if is_pin(i): max_pin_error = maxf(max_pin_error,p[i].distance_to(pin(i)))
		for e in members:
			if e.z != 1: continue
			var rv := rest[e.y]-rest[e.x];rv.x*=deploy
			var strain := absf(p[e.y].distance_to(p[e.x])/rv.length()-1)
			max_strain = maxf(max_strain,strain)

func update_mesh() -> void:
	var norms := PackedVector3Array()
	norms.resize(p.size())
	for i in range(0,idx.size(),3):
		var a := idx[i]
		var b := idx[i+1]
		var c := idx[i+2]
		var face_normal := (p[c]-p[a]).cross(p[b]-p[a])
		norms[a]+=face_normal
		norms[b]+=face_normal
		norms[c]+=face_normal
	for i in range(norms.size()):
		norms[i]=norms[i].normalized()
	var arrays := []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX]=p
	arrays[Mesh.ARRAY_NORMAL]=norms
	var tex := PackedVector2Array()
	for uv in rest:
		tex.append(Vector2(uv.x/2.8+0.5, uv.y/1.7+0.5))
	arrays[Mesh.ARRAY_TEX_UV]=tex
	arrays[Mesh.ARRAY_INDEX]=idx
	var chunk := ArrayMesh.new()
	chunk.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,arrays)
	film.mesh = chunk

func _physics_process(_dt: float) -> void:
	if test: return
	step()
	update_mesh()
	if witness:
		witness.rotation.x=trim
		witness.get_child(0).position.x = -1.4*deploy
		witness.get_child(1).position.x =  1.4*deploy

func _unhandled_key_input(event: InputEvent) -> void:
	if event is InputEventKey and event.pressed and not event.echo:
		match event.keycode:
			KEY_SPACE: wanted = 0.47 if wanted > 0.8 else 1.0
			KEY_T: target_trim = 0.37 if target_trim < 0.15 else -0.22

func make_view() -> void:
	var camera := Camera3D.new();add_child(camera)
	camera.position=Vector3(3.2,1.6,4.8)
	camera.look_at(Vector3.ZERO)
	var sun := DirectionalLight3D.new();add_child(sun)
	sun.rotation_degrees=Vector3(-30,37,12)
	sun.light_energy=1.65
	var world := WorldEnvironment.new();add_child(world)
	world.environment=Environment.new()
	world.environment.background_mode=Environment.BG_COLOR
	world.environment.background_color=Color(0.035,0.049,0.075)
	world.environment.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR
	world.environment.ambient_light_color=Color(0.55,0.64,0.82)
	world.environment.ambient_light_energy=0.56
	witness=Node3D.new();add_child(witness)
	for x in [-1.4,1.4]:
		var rib := MeshInstance3D.new();witness.add_child(rib)
		var box := BoxMesh.new();box.size=Vector3(.048,1.83,.060)
		rib.mesh=box;rib.position.x=x
		var metal := StandardMaterial3D.new();metal.albedo_color=Color(.66,.47,.24);rib.material_override=metal
	var ui := CanvasLayer.new();add_child(ui)
	var label := Label.new();ui.add_child(label)
	label.text="SPACE: Reef / deploy    T: Tilt trim axis\nVisual sail demo • no collision or thrust"
	label.position=Vector2(15,16)
