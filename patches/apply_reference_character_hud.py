from pathlib import Path

p = Path("project/scripts/main.gd")
s = p.read_text(encoding="utf-8")

# Replace the previous armor overlay with the reference character's actual outfit.
a = s.find("\t# Deluxe royal adventurer armor: chest plate, shoulder guards, belt and tabard.")
if a >= 0:
    b = s.find("\n\treturn r", a)
    if b < 0:
        raise SystemExit("Character builder end not found")
    outfit = """\t# Reference outfit: natural skin, white wrap skirt, gold waist and turquoise/gold collar.
\tvar waist := _torus_hi(body, 0.145, 0.228, Vector3(0, 1.025, 0), gold_m)
\twaist.scale = Vector3(1.0, 0.30, 1.0)
\tvar collar_inlay := _lathe(body, [Vector2(0.145, 1.315), Vector2(0.22, 1.285), Vector2(0.285, 1.245)], Vector3.ZERO, mats["teal_glow"], 0.0, TAU, 48)
\tcollar_inlay.name = "TurquoiseUsekhInlay"
\tfor sx in [-1.0, 1.0]:
\t\tvar arm_band := _torus_hi(r["arm_l"] if sx < 0.0 else r["arm_r"], 0.045, 0.086, Vector3(0, -0.49, 0), gold_m)
\t\tarm_band.scale = Vector3(1.0, 0.78, 0.9)
"""
    s = s[:a] + outfit + s[b:]

# Match the reference's brown skin, blue/gold nemes, and white short skirt.
s = s.replace('"skin": Color(0.55, 0.36, 0.24), "hair": "nemes", "top": "bare",\n\t\t"top_color": Color(0.10, 0.62, 0.62), "bottom": "shendyt",\n\t\t"bottom_color": Color(0.97, 0.95, 0.90), "collar": "wide",',
              '"skin": Color(0.55, 0.34, 0.22), "hair": "nemes", "top": "bare",\n\t\t"top_color": Color(0.10, 0.62, 0.62), "bottom": "skirt",\n\t\t"bottom_color": Color(0.98, 0.97, 0.93), "collar": "wide",', 1)

# Add a live stage progress bar and richer progress text.
if "var stage_progress_bar: ProgressBar" not in s:
    s = s.replace("var progress_label: Label\n", "var progress_label: Label\nvar stage_progress_bar: ProgressBar\n", 1)

needle = "\tlayer.add_child(progress_label)\n\tstatus_label = _big_label(\"\", 17, Color(0.55, 0.96, 0.88))"
replacement = """\tlayer.add_child(progress_label)
\tstage_progress_bar = ProgressBar.new()
\tstage_progress_bar.set_anchors_preset(Control.PRESET_CENTER_TOP)
\tstage_progress_bar.offset_left = -190
\tstage_progress_bar.offset_right = 190
\tstage_progress_bar.offset_top = 111
\tstage_progress_bar.offset_bottom = 126
\tstage_progress_bar.min_value = 0.0
\tstage_progress_bar.max_value = 100.0
\tstage_progress_bar.show_percentage = false
\tvar pb_bg := StyleBoxFlat.new()
\tpb_bg.bg_color = Color(0.08, 0.12, 0.18, 0.88)
\tpb_bg.set_corner_radius_all(8)
\tstage_progress_bar.add_theme_stylebox_override("background", pb_bg)
\tvar pb_fill := StyleBoxFlat.new()
\tpb_fill.bg_color = Color(1.0, 0.72, 0.12, 1.0)
\tpb_fill.set_corner_radius_all(8)
\tstage_progress_bar.add_theme_stylebox_override("fill", pb_fill)
\tstage_progress_bar.theme = theme
\tlayer.add_child(stage_progress_bar)
\tstatus_label = _big_label("", 17, Color(0.55, 0.96, 0.88))"""
if "stage_progress_bar = ProgressBar.new()" not in s:
    if needle not in s:
        raise SystemExit("HUD progress insertion point missing")
    s = s.replace(needle, replacement, 1)

s = s.replace("status_label.offset_top = 112\n\tstatus_label.offset_bottom = 146",
              "status_label.offset_top = 132\n\tstatus_label.offset_bottom = 164", 1)

old = '''\tif mode == "stage":
\t\tvar st: Dictionary = STAGES[cur_stage]
\t\tprogress_label.text = "المرحلة %d: %s • المتبقي: %d م • الأنخ: %d/%d" % [cur_stage + 1, String(st["name"]), maxi(0, int(player.position.z - gate_z)), coins, int(st["ankh"])]
\telse:
\t\tprogress_label.text = ""'''
new = '''\tif mode == "stage":
\t\tvar st: Dictionary = STAGES[cur_stage]
\t\tvar remaining := maxi(0, int(player.position.z - gate_z))
\t\tvar total_dist := float(st["dist"])
\t\tvar travelled := clampf(total_dist - float(remaining), 0.0, total_dist)
\t\tprogress_label.text = "المرحلة %d / %d  •  %s  •  المتبقي %d متر  •  ☥ %d / %d" % [cur_stage + 1, STAGES.size(), String(st["name"]), remaining, coins, int(st["ankh"])]
\t\tstage_progress_bar.visible = true
\t\tstage_progress_bar.max_value = total_dist
\t\tstage_progress_bar.value = travelled
\telse:
\t\tprogress_label.text = "المستوى %d  •  المسافة %d متر" % [level, int(distance)]
\t\tstage_progress_bar.visible = false'''
if old in s:
    s = s.replace(old, new, 1)
elif "المرحلة %d / %d" not in s:
    raise SystemExit("Old stage progress block missing")

p.write_text(s, encoding="utf-8")
print("Reference character + live stage HUD applied")
