extends SceneTree
# Measurements on imported PackedScenes + the original gameplay scene in a disposable lab.
var errors := 0
var checked := 0
var surfaces := 0
var all_field := {}
var all_parts := {}
var floor_y := 0.0
var pavement := -999.0
var markings := -999.0
var runway_min := Vector3.ONE * 999.0
var runway_max := Vector3.ONE * -999.0

func _initialize():
    call_deferred("run")

func test(ok: bool, reason: String):
    if not ok:
        errors += 1
        print("FAIL ", reason)

func bounds(n: MeshInstance3D) -> AABB:
    return n.transform * n.get_aabb()

func inspect_file(path: String):
    var f := FileAccess.open(path, FileAccess.READ)
    f.seek(12)
    var length_bytes := f.get_32()
    f.get_32()
    var doc: Dictionary = JSON.parse_string(f.get_buffer(length_bytes).get_string_from_utf8())
    var inst: Node3D = load(path).instantiate()
    root.add_child(inst)
    var total = null
    var names := []
    var mats := {}
    for node in doc.nodes:
        var tag: String = node.name
        var m := inst.get_node_or_null(NodePath(tag)) as MeshInstance3D
        test(m != null, path + " direct child " + tag)
        if not m: continue
        var a := bounds(m)
        names.append(tag)
        if path.ends_with("airfield.glb"): all_field[tag] = a
        if path.begins_with("res://parts/"): all_parts[tag] = a
        if tag == "Runway":
            floor_y = a.end.y
        total = a if total == null else total.merge(a)
        var src: Array = doc.meshes[node.mesh].primitives
        test(m.mesh.get_surface_count() == src.size(), tag + " surface count")
        for i in m.mesh.get_surface_count():
            var mat := m.get_active_material(i) as StandardMaterial3D
            test(mat != null, tag + " StandardMaterial3D")
            if not mat: continue
            var orig: Dictionary = doc.materials[src[i].material]
            var tint: Array = orig.pbrMetallicRoughness.baseColorFactor
            var expected := Color(tint[0],tint[1],tint[2],1.0).linear_to_srgb()
            test(mat.resource_name == orig.name, tag + " material name " + mat.resource_name + "/" + orig.name)
            test((mat.albedo_color - expected).r ** 2 + (mat.albedo_color - expected).g ** 2 + (mat.albedo_color - expected).b ** 2 < 0.0005, tag + " sRGB " + orig.name)
            test(absf(mat.roughness-orig.pbrMetallicRoughness.roughnessFactor)<0.01, tag+" roughness")
            test(absf(mat.metallic-orig.pbrMetallicRoughness.metallicFactor)<0.01,tag+" metal")
            if orig.has("emissiveFactor"): test(mat.emission_enabled, tag+" emission")
            if tag == "Runway" and mat.resource_name in ["asphalt","paint"]:
                for vertex in m.mesh.surface_get_arrays(i)[Mesh.ARRAY_VERTEX]:
                    var pt: Vector3 = m.transform * vertex
                    if mat.resource_name == "asphalt":
                        pavement = maxf(pavement,pt.y)
                        runway_min = runway_min.min(pt)
                        runway_max = runway_max.max(pt)
                    else: markings = maxf(markings,pt.y)
            mats[mat.resource_name] = true
            surfaces += 1
    test(inst.find_children("*","AnimationPlayer").is_empty(),path+" animation")
    test(inst.find_children("*","CollisionObject3D").is_empty(),path+" collision")
    print(path, "  nodes=", names, "  materials=",mats.size(),"  local=", total)
    if path.ends_with("trainer.glb"):
        test(total.size.distance_to(Vector3(10.18,2.94,8.46)) < 0.006,"trainer dimensions")
        test(inst.get_node("Prop").position.z < -3.4 and bounds(inst.get_node("Tail")).end.z > 4.6,"nose -Z")
    if path.ends_with("y12.glb"):
        # The plinth faces east (+X). Length is X, span is Z, not the other way round.
        test(total.size.distance_to(Vector3(14.86,5.58,17.24)) < 0.006,"Y12 dimensions")
        test(absf(total.end.x-(-37+7.43))<.004,"Y12 east gallery placement")
    checked += 1
    inst.free()

func run():
    for folder in ["assets","parts"]:
        for file in DirAccess.get_files_at("res://"+folder):
            if file.ends_with(".glb"): inspect_file("res://"+folder+"/"+file)
    test(all_field.size()==all_parts.size(),"field count")
    for k in all_field:
        test(all_parts.has(k) and all_field[k].is_equal_approx(all_parts[k]),"part transform "+k)
    var game = load("res://main.tscn").instantiate()
    root.add_child(game)
    game.set_physics_process(false)
    var plane: Node3D = game.plane
    var prop: MeshInstance3D = game.prop
    test(plane.position.distance_to(Vector3(0,1.73,49))<0.001,"spawn")
    var pivot := prop.global_position
    var body:Transform3D = plane.get_node("Body").transform
    var point: Vector3 = Vector3.ZERO
    for s in prop.mesh.get_surface_count():
        for v in prop.mesh.surface_get_arrays(s)[Mesh.ARRAY_VERTEX]:
            if v.length_squared()>point.length_squared(): point=v
    var start := prop.to_global(point)
    var clearance := 10.0
    for k in 72:
        prop.rotate_object_local(Vector3.BACK,TAU/72)
        clearance=minf(clearance,prop.to_global(point).y-floor_y)
        test(prop.global_position.distance_to(pivot)<0.0001,"fixed pivot")
        test(plane.get_node("Body").transform==body,"fixed fuselage")
        if k==17:
            test(start.distance_to(prop.to_global(point))>1.4,"moving tip")
            test(absf(start.z-prop.to_global(point).z)<.0001,"local Z axis")
    test(clearance>.32 and prop.to_global(point).distance_to(start)<.001,"full spin")
    var wheel_y:float = plane.position.y+bounds(plane.get_node("Gear")).position.y
    test(absf(wheel_y-pavement)<.002 and absf(pavement-.13)<.002,"wheel/pavement")
    test(absf(runway_min.z+119)<.01 and absf(runway_max.z-73)<.01 and absf(runway_max.x-15)<.005,"runway")
    print("spawn=",plane.position," tire min Y=",wheel_y," pavement=",pavement," paint=",markings," reflector top=",floor_y," Prop=",prop.position," sweep=72x5deg min tip clearance=",clearance)
    print("pavement bounds ",runway_min," / ",runway_max)
    for key in ["Y12","J7","J8","Q5"]:
        if all_field.has(key):
            test(all_field[key].end.x < -17, "clear of runway "+key)
            test(absf(all_field[key].position.y-.255)<.006,"static stand height "+key)
    if all_field.has("Gallery"):
        test(all_field.has_all(["Y12","J7","J8","Q5","ControlTower","Hangar","Trees","EdgeLights","Apron"]),"full field nodes")
    game._reset(true)
    game._fly(1.0/60.0,true,false)
    test(absf(prop.rotation.z)>.05 and plane.position.z<49,"prototype drives Prop and rolls toward -Z")
    game._reset(true)
    test(prop.rotation.is_zero_approx(),"reset")
    game.free()
    print("files=",checked," surfaces=",surfaces," errors=",errors, " RESULT=", "PASS" if errors==0 else "FAIL")
    quit(0 if errors==0 else 1)

