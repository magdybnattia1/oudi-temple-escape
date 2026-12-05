from pathlib import Path
p=Path("project/scripts/main.gd")
s=p.read_text()
a=s.index("func _build_character(parent: Node, cfg: Dictionary) -> Dictionary:")
b=s.index("\nfunc _build_nemes(",a)
fn=r'''func _build_character(parent: Node, cfg: Dictionary) -> Dictionary:
	# New purpose-built young pharaoh; legacy character construction is removed.
	var skin := _plain(Color(0.43, 0.235, 0.13), 0.62)
	var blue := _plain(Color(0.025, 0.19, 0.43), 0.3, 0.22)
	var white := _plain(Color(0.97, 0.95, 0.88), 0.72)
	var dark := _plain(Color(0.055, 0.035, 0.025), 0.5)
	var gold: Material = mats["gold"]
	var teal: Material = mats["teal_glow"]
	var root := Node3D.new()
	root.name = "YoungPharaohRoot"
	root.scale = Vector3.ONE * 0.925
	parent.add_child(root)
	var body := Node3D.new()
	body.name = "PharaohBody"
	root.add_child(body)
	var r := {"root": root, "body": body, "bun_l": null, "bun_r": null}
	# Bare legs and sandals on independent animation pivots.
	for side in [-1.0, 1.0]:
		var leg := Node3D.new()
		leg.position = Vector3(side * 0.115, 0.88, 0)
		body.add_child(leg)
		_sph(leg, 0.10, Vector3(0,-0.04,0), skin)
		_cap(leg, 0.09, 0.43, Vector3(0,-0.25,0), skin)
		_sph(leg, 0.078, Vector3(0,-0.48,0), skin)
		_cap(leg, 0.067, 0.37, Vector3(0,-0.67,0), skin)
		var sandal := Node3D.new()
		sandal.position = Vector3(0,-0.86,-0.035)
		leg.add_child(sandal)
		_sph(sandal, 0.105, Vector3(0,-0.025,-0.025), gold, Vector3(1,0.32,1.55)).name = "FootL" if side < 0 else "FootR"
		for z in [-0.075,0.025]:
			var strap := _torus_hi(sandal,0.052,0.088,Vector3(0,0,z),gold)
			strap.rotation.x = PI/2
		r["leg_l" if side < 0 else "leg_r"] = leg
	# Distinct white shendyt, gold belt and sculpted bare torso.
	_lathe(body,[Vector2(0.02,0.78),Vector2(0.16,0.79),Vector2(0.205,0.87),Vector2(0.215,1.02),Vector2(0.19,1.12),Vector2(0.12,1.19),Vector2(0.02,1.20)],Vector3.ZERO,white,0,TAU,56)
	var shendyt := _lathe(body,[Vector2(0.17,0.99),Vector2(0.19,0.93),Vector2(0.25,0.82),Vector2(0.31,0.72),Vector2(0.315,0.70)],Vector3.ZERO,white,0,TAU,56)
	shendyt.name="Skirt"
	var belt := _torus_hi(body,0.13,0.225,Vector3(0,1.015,0),gold)
	belt.scale=Vector3(1,0.34,1)
	_sph(body,0.052,Vector3(0,0.91,-0.224),gold,Vector3(1,1.5,0.35))
	_lathe(body,[Vector2(0.025,1.08),Vector2(0.14,1.10),Vector2(0.205,1.18),Vector2(0.22,1.29),Vector2(0.18,1.38),Vector2(0.08,1.405),Vector2(0.02,1.40)],Vector3.ZERO,skin,0,TAU,56)
	var collar := _torus_hi(body,0.115,0.285,Vector3(0,1.355,0),gold)
	collar.name = "Collar"
	collar.scale=Vector3(1,0.48,1)
	var inlay := _torus_hi(body,0.145,0.245,Vector3(0,1.345,-0.004),teal)
	inlay.scale=Vector3(1,0.43,1)
	# Articulated arms retain the expected rig keys for existing animations.
	for side in [-1.0,1.0]:
		var arm := Node3D.new()
		arm.position=Vector3(side*0.245,1.285,0)
		body.add_child(arm)
		_sph(arm,0.105,Vector3.ZERO,skin)
		_cap(arm,0.082,0.34,Vector3(0,-0.16,0),skin)
		_sph(arm,0.071,Vector3(0,-0.33,0),skin)
		_cap(arm,0.065,0.28,Vector3(0,-0.44,0),skin)
		_sph(arm,0.073,Vector3(0,-0.59,-0.005),skin)
		var cuff := _torus_hi(arm,0.047,0.09,Vector3(0,-0.50,0),gold)
		cuff.scale=Vector3(1,0.78,1)
		r["arm_l" if side < 0 else "arm_r"]=arm
	# New child face and blue Nemes with hanging gold-striped side flaps.
	var head := Node3D.new()
	head.name="NewPharaohHead"
	head.position=Vector3(0,1.53,0)
	body.add_child(head)
	r["head"]=head
	_sph(head,0.255,Vector3.ZERO,skin,Vector3(0.93,1.08,0.88))
	_sph(head,0.058,Vector3(-0.235,-0.005,0),skin,Vector3(0.55,0.9,0.8))
	_sph(head,0.058,Vector3(0.235,-0.005,0),skin,Vector3(0.55,0.9,0.8))
	for sx in [-1.0,1.0]:
		_sph(head,0.047,Vector3(0.092*sx,0.025,-0.218),white,Vector3(1,1.25,0.55),false)
		_sph(head,0.026,Vector3(0.092*sx,0.02,-0.242),dark,Vector3(1,1.2,0.5),false)
		_sph(head,0.010,Vector3(0.082*sx,0.047,-0.252),white,Vector3.ONE,false)
		var brow := _cap(head,0.012,0.075,Vector3(0.09*sx,0.105,-0.221),dark)
		brow.rotation.z=sx*1.2
	var smile := _torus_hi(head,0.026,0.045,Vector3(0,-0.075,-0.224),dark)
	smile.scale=Vector3(1,0.65,0.38)
	_sph(head,0.265,Vector3(0,0.105,0.045),blue,Vector3(1.12,0.83,1.02))
	var crown := _lathe(head,[Vector2(0.02,0.34),Vector2(0.13,0.32),Vector2(0.22,0.25),Vector2(0.265,0.14)],Vector3(0,0.02,0.035),blue,0,TAU,56)
	crown.name="Nemes"
	for side in [-1.0,1.0]:
		var flap := _cap(head,0.052,0.43,Vector3(side*0.225,-0.13,-0.015),blue)
		flap.rotation.z=side*-0.10
		var stripe := _cap(head,0.010,0.40,Vector3(side*0.225,-0.13,-0.064),gold)
		stripe.rotation.z=side*-0.10
	var band := _torus_hi(head,0.17,0.257,Vector3(0,0.145,-0.015),gold)
	band.scale=Vector3(1,0.54,1)
	_sph(head,0.043,Vector3(0,0.20,-0.255),teal,Vector3(1,1.25,0.55),false)
	_cap(head,0.018,0.11,Vector3(0,0.245,-0.245),gold)
	_sph(head,0.025,Vector3(0,0.30,-0.245),gold,Vector3(1,0.8,0.7),false)
	return r
'''
p.write_text(s[:a]+fn+s[b:])
print("replaced",len(fn),"characters bytes")
