from pathlib import Path
import re
p=Path("project/scripts/main.gd")
s=p.read_text(encoding="utf-8")
# Add unmistakable royal armor and Pharaonic details to the character rig.
anchor="\treturn r\n\nfunc _build_nemes"
detail="""\t# Deluxe royal adventurer armor: chest plate, shoulder guards, belt and tabard.
\tvar armor_m := _plain(Color(0.78, 0.48, 0.12), 0.28, 0.72, 0.18)
\tvar enamel_m := _plain(Color(0.025, 0.42, 0.43), 0.24, 0.35, 0.12)
\tvar chest := _sph(body, 0.19, Vector3(0, 1.125, -0.205), armor_m, Vector3(1.08, 0.72, 0.34), false)
\tchest.name = "RoyalChestPlate"
\t_sph(body, 0.075, Vector3(0, 1.13, -0.276), enamel_m, Vector3(0.72, 1.12, 0.28), false)
\t_sph(body, 0.035, Vector3(0, 1.255, -0.252), mats["gold"], Vector3(1.0, 1.35, 0.35), false)
\tfor sx in [-1.0, 1.0]:
\t\tvar pauldron := _sph(body, 0.115, Vector3(0.255 * sx, 1.245, -0.025), armor_m, Vector3(1.28, 0.72, 0.92), false)
\t\tpauldron.name = "GoldShoulderGuard"
\t\tvar bracer := _torus_hi(body, 0.058, 0.095, Vector3(0.265 * sx, 0.91, -0.005), mats["gold"])
\t\tbracer.scale = Vector3(1.0, 0.78, 0.9)
\tvar belt := _torus_hi(body, 0.145, 0.225, Vector3(0, 0.99, 0), mats["gold"])
\tbelt.scale = Vector3(1.0, 0.34, 1.0)
\t_sph(body, 0.052, Vector3(0, 0.99, -0.218), enamel_m, Vector3(1.0, 1.1, 0.34), false)
\t_sph(body, 0.022, Vector3(0, 0.99, -0.246), mats["gold"], Vector3.ONE, false)
\tvar tabard := _lathe(body, [Vector2(0.09, 0.98), Vector2(0.13, 0.90), Vector2(0.18, 0.76), Vector2(0.19, 0.72)], Vector3(0, 0, -0.012), enamel_m, PI - 0.52, PI + 0.52, 20)
\ttabard.name = "RoyalFrontTabard"
\tfor sx in [-1.0, 1.0]:
\t\tvar shin := _torus_hi(r["leg_l"] if sx < 0 else r["leg_r"], 0.055, 0.091, Vector3(0, -0.61, -0.006), mats["gold"])
\t\tshin.scale = Vector3(1.0, 0.72, 0.82)
"""
if anchor not in s: raise SystemExit("character insertion point missing")
s=s.replace(anchor, detail+anchor, 1)
# Replace the old loose labels with a compact, framed top HUD.
hud="""\t# Premium HUD: framed score and coin counters, pause control and mission ribbon.
\tvar score_card := _make_hud_card(layer, Control.PRESET_TOP_LEFT, 14, -14, 12, 148, 54)
\tscore_label = _big_label("★ 0", 25, Color(1.0, 0.86, 0.35))
\tscore_label.theme = theme
\tscore_card.add_child(score_label)
\tvar coin_card := _make_hud_card(layer, Control.PRESET_TOP_RIGHT, 0, -14, 154, 54)
\tcoins_label = _big_label("☥ 0", 25, Color(1.0, 0.86, 0.35))
\tcoins_label.theme = theme
\tcoin_card.add_child(coins_label)
\tvar pause_btn := _make_button("Ⅱ", 24)
\tpause_btn.custom_minimum_size = Vector2(58, 52)
\tpause_btn.set_anchors_preset(Control.PRESET_CENTER_TOP)
\tpause_btn.offset_left = -29
\tpause_btn.offset_right = 29
\tpause_btn.offset_top = 12
\tpause_btn.offset_bottom = 64
\tpause_btn.theme = theme
\tpause_btn.pressed.connect(func() -> void: set_pause(true))
\tlayer.add_child(pause_btn)
\tprogress_label = _big_label("", 18, Color(1.0, 0.91, 0.65))
\tprogress_label.set_anchors_preset(Control.PRESET_CENTER_TOP)
\tprogress_label.offset_left = -270
\tprogress_label.offset_right = 270
\tprogress_label.offset_top = 72
\tprogress_label.offset_bottom = 112
\tprogress_label.theme = theme
\tlayer.add_child(progress_label)
\tstatus_label = _big_label("", 17, Color(0.55, 0.96, 0.88))
\tstatus_label.set_anchors_preset(Control.PRESET_CENTER_TOP)
\tstatus_label.offset_left = -270
\tstatus_label.offset_right = 270
\tstatus_label.offset_top = 112
\tstatus_label.offset_bottom = 146
\tstatus_label.theme = theme
\tlayer.add_child(status_label)
"""
s,n=re.subn(r"\t# HUD\n.*?(?=\tbanner_label =)",hud,s,count=1,flags=re.S)
if n!=1: raise SystemExit("HUD block not found")
helper="""func _make_hud_card(layer: CanvasLayer, preset: int, left: float, right: float, width: float, height: float) -> PanelContainer:
\tvar panel := PanelContainer.new()
\tpanel.set_anchors_preset(preset)
\tif preset == Control.PRESET_TOP_LEFT:
\t\tpanel.offset_left = left
\t\tpanel.offset_right = left + width
\telse:
\t\tpanel.offset_left = right - width
\t\tpanel.offset_right = right
\tpanel.offset_top = 12
\tpanel.offset_bottom = 12 + height
\tvar style := StyleBoxFlat.new()
\tstyle.bg_color = Color(0.035, 0.055, 0.095, 0.86)
\tstyle.border_color = Color(0.82, 0.59, 0.19, 0.95)
\tstyle.set_border_width_all(2)
\tstyle.set_corner_radius_all(15)
\tstyle.content_margin_left = 8
\tstyle.content_margin_right = 8
\tstyle.content_margin_top = 2
\tstyle.content_margin_bottom = 2
\tstyle.shadow_color = Color(0, 0, 0, 0.32)
\tstyle.shadow_size = 5
\tpanel.add_theme_stylebox_override("panel", style)
\tlayer.add_child(panel)
\treturn panel

"""
if "func _make_hud_card(" not in s:
 s=s.replace("func _build_ui() -> void:\n",helper+"func _build_ui() -> void:\n",1)
s=s.replace('\tstatus_label.text = " • ".join(parts)\n','\tif parts.is_empty():\n\t\tparts.append("أفضل نتيجة %d" % best)\n\tstatus_label.text = "  ◆  ".join(parts)\n',1)
s=s.replace('\tscore_label.text = str(score)\n','\tscore_label.text = "★ %d" % score\n',1)
p.write_text(s,encoding="utf-8")
print("character + HUD visual upgrade applied")
