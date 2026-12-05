from pathlib import Path

p = Path("project/scripts/main.gd")
s = p.read_text(encoding="utf-8")

anchor = """\t\tfor lx in [-1.1, 1.1]:
\t\t\t_box(seg, Vector3(0.14, 0.06, SEG_LEN), Vector3(lx, 0.03, 0), mats["gold_dark"], false)
"""
insert = anchor + """\t\t# Polished stone joints and small gold inlays along the running path.
\t\tfor seam_z in [-8.0, -4.0, 0.0, 4.0, 8.0]:
\t\t\t_box(seg, Vector3(9.35, 0.012, 0.035), Vector3(0, 0.008, seam_z), mats["gold_dark"], false)
\t\tfor lane_x in [-2.2, 0.0, 2.2]:
\t\t\t_box(seg, Vector3(0.045, 0.018, 0.9), Vector3(lane_x, 0.012, -7.0), mats["gold"], false)
\t\t\t_box(seg, Vector3(0.045, 0.018, 0.9), Vector3(lane_x, 0.012, 7.0), mats["gold"], false)
"""
if anchor not in s:
    raise SystemExit("Floor decoration anchor not found; refusing unsafe patch")
s = s.replace(anchor, insert, 1)

anchor = """\t_torus_hi(g, 0.40, 0.55, Vector3(0, 4.62, 0), mats["gold_dark"]).scale = Vector3(1, 0.5, 1)
\tvar cap := _lathe(g, [Vector2(0.47, 4.72), Vector2(0.52, 4.95), Vector2(0.72, 5.30), Vector2(0.92, 5.52), Vector2(0.94, 5.72)], Vector3.ZERO, mats["sandstone1"])
\tcap.name = "Capital"
"""
insert = """\t_torus_hi(g, 0.40, 0.55, Vector3(0, 4.62, 0), mats["gold_dark"]).scale = Vector3(1, 0.5, 1)
\t# Gold collars and a turquoise lotus band add richer Pharaonic detail.
\t_torus_hi(g, 0.46, 0.555, Vector3(0, 0.58, 0), mats["gold_dark"]).scale = Vector3(1, 0.42, 1)
\t_torus_hi(g, 0.455, 0.535, Vector3(0, 2.78, 0), mats["teal_glow"]).scale = Vector3(1, 0.32, 1)
\t_torus_hi(g, 0.46, 0.555, Vector3(0, 4.48, 0), mats["gold"]).scale = Vector3(1, 0.34, 1)
\tvar cap := _lathe(g, [Vector2(0.47, 4.72), Vector2(0.52, 4.95), Vector2(0.72, 5.30), Vector2(0.92, 5.52), Vector2(0.94, 5.72)], Vector3.ZERO, mats["sandstone1"])
\tcap.name = "LotusCapital"
\t_torus_hi(g, 0.58, 0.78, Vector3(0, 5.12, 0), mats["gold_dark"]).scale = Vector3(1, 0.28, 1)
"""
if anchor not in s:
    raise SystemExit("Column decoration anchor not found; refusing unsafe patch")
s = s.replace(anchor, insert, 1)

s = s.replace("env_res.ambient_light_energy = 0.55", "env_res.ambient_light_energy = 0.68", 1)
s = s.replace("env_res.fog_density = 0.0055", "env_res.fog_density = 0.0048", 1)
s = s.replace("env_res.glow_intensity = 0.35", "env_res.glow_intensity = 0.48", 1)
s = s.replace("env_res.glow_strength = 0.8", "env_res.glow_strength = 0.95", 1)
s = s.replace("_sun.light_energy = 1.15", "_sun.light_energy = 1.22", 1)

p.write_text(s, encoding="utf-8")
print("Visual upgrade patch applied")
