"""Robotning old va yon chizmasi: qirralar -> oq chiziq, ko'k qog'oz"""
import bpy, sys, math, cv2, numpy as np
sys.path.insert(0, '.'); bpy.ops.wm.read_factory_settings(use_empty=True); import robot, pose; from mathutils import *
Rb = robot.build(); sc = bpy.context.scene; r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = 1; r.film_transparent = True; r.resolution_x, r.resolution_y = 900, 1100; bpy.context.view_layer.use_pass_normal = True; bpy.context.view_layer.use_pass_z = True
bpy.data.objects['R_beret_tuk'].hide_render = True; cm = bpy.data.cameras.new('c'); cm.type = 'ORTHO'; cm.ortho_scale = 8.6; co = bpy.data.objects.new('c', cm); sc.collection.objects.link(co); sc.camera = co; S_ = '/tmp/claude-0/s/266285049041/scratchpad/'
nm = bpy.data.materials.new('n'); t = nm.node_tree; t.nodes.clear(); g = t.nodes.new('ShaderNodeNewGeometry'); e = t.nodes.new('ShaderNodeEmission'); a = t.nodes.new('ShaderNodeVectorMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = a.inputs[2].default_value = (.5,) * 3; o = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(g.outputs['Normal'], a.inputs[0]); t.links.new(a.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], o.inputs[0]); bpy.context.view_layer.material_override = nm; sc.view_settings.view_transform = 'Standard'; sc.cycles.use_denoising = False; sc.cycles.samples = 4
pose.show(dict(arm=dict(L=(0, 22, 0), R=(0, 22, 0))), Rb); I = []
for i, p in enumerate(((0, -30, 3.95), (30, 0, 3.95))):
    co.location = p; co.rotation_euler = (Vector((0, 0, 3.95)) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); r.filepath = S_ + f'bp{i}.png'; bpy.ops.render.render(write_still=True); x = cv2.imread(r.filepath, -1).astype(np.float32) / 255; x[..., :3] *= x[..., 3:]; e_ = sum(np.hypot(cv2.Sobel(x[..., k], cv2.CV_32F, 1, 0), cv2.Sobel(x[..., k], cv2.CV_32F, 0, 1)) for k in range(4)); I.append(cv2.GaussianBlur(np.clip((e_ - .5) / 1.6, 0, 1), (0, 0), .8))
W, H = 2270, 1600; L = np.zeros((H, W), np.float32)
for k in range(0, W, 45): L[:, k:k + 1] += .10 + .10 * (k % 225 == 0)
for k in range(0, H, 45): L[k:k + 1] += .10 + .10 * (k % 225 == 0)
for i, x0 in enumerate((180, 1130)): L[250:1350, x0:x0 + 900] = np.maximum(L[250:1350, x0:x0 + 900], I[i] * .95)
Q = lambda a, b, w=3: cv2.line(L, a, b, .75, w, cv2.LINE_AA)
for a, b in (((60, 60), (W - 60, 60)), ((60, H - 60), (W - 60, H - 60)), ((60, 60), (60, H - 60)), ((W - 60, 60), (W - 60, H - 60))): Q(a, b, 5)
Q((130, 290), (130, 1330)); [Q((112, y), (148, y)) for y in (290, 810, 1330)]; Q((300, 1420), (960, 1420)); Q((300, 1402), (300, 1438)); Q((960, 1402), (960, 1438)); cv2.circle(L, (630, 480), 190, .45, 2, cv2.LINE_AA); cv2.circle(L, (630, 860), 120, .45, 2, cv2.LINE_AA)
for c, rr in (((2080, 230), 80), ((2080, 230), 52), ((2080, 230), 20)): cv2.circle(L, c, rr, .7, 3, cv2.LINE_AA)
U = np.zeros((H, W), np.uint8); cv2.putText(U, 'SAYYOH-1', (1560, 1500), cv2.FONT_HERSHEY_DUPLEX, 2.6, 215, 5, cv2.LINE_AA); L = np.clip(np.maximum(L, U.astype(np.float32) / 255), 0, 1)[..., None]; g = np.random.default_rng(0); n = cv2.resize(g.random((40, 56)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)[..., None]; base = np.array([128, 72, 26], np.float32) * (.82 + .32 * n); im = base * (1 - L) + np.array([232, 226, 208], np.float32) * L; cv2.imwrite('blueprint.jpg', np.clip(im, 0, 255).astype(np.uint8), [1, 90])
