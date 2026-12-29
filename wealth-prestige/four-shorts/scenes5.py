"""Shorts 7-11. Built on scenes.py to scenes4.py. Prefix i_ = 7, k_ = 8, p_ = 9, s_ = 10, c_ = 11."""
import math, __main__ as Z; from __main__ import *
from scenes2 import phone, pocket, calc, home, WHO3
from scenes3 import cardmat, report
from scenes4 import grin, pop, ez
def lead(name, sat=1): globals()['LEAD'] = name; return name
def studio(floor=(.010, .009, .009), n=60):
    world('night', .10, .8, bg=(.012, .008, .006)); obj('f', [(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], [(0, 1, 2, 3)], mat('fl', floor, .14, coat=.5, coatr=.07)); bokeh(n, ((-5, 5), (6, 9), (.3, 1.25)), 12, (.04, .10), 2.2, ((1, .50, .16), (1, .64, .28), (1, .78, .48)))
def texter(who, clip, scr, count, room=lobby, y=4.6, rz=0, pitch=-5):
    """Someone standing with a phone in the hand; the set's own extras are hidden."""
    room(); [setattr(o, 'hide_render', True) for o in D.objects if o.type == 'ARMATURE' or (o.type == 'MESH' and o.find_armature())]; arm, b, r = base_person(who, clip, (0, y, 0), rz, 60); e, a = phone(scr); nod(arm, 'Head', (1, 0, 0), rad(pitch)); bpy.context.view_layer.update(); pocket(arm, e, count); return arm, e
def onscreen(e, kv, lens=42, fs=3.2, ex=.35):
    """Camera keyed in the phone's own frame: kv = [(frame, distance, across, along, target along)]."""
    sc().frame_set(0); bpy.context.view_layer.update(); M = e.matrix_world.to_3x3(); c = e.matrix_world.translation.copy(); x, up, n = ((M @ Vector(v)).normalized() for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))); recam([(f, c+n*q+x*a+up*b, c+up*t, c) for f, q, a, b, t in kv], lens, fs, exposure=ex); sc().camera.data.clip_start = .12; area(tuple(c+n*.5+x*.4), tuple(c), .3, 3, (1, .84, .66)); return c, x, up, n
# ---------- 7: Your Income Isn't Your Wealth
M7 = 'Business_Male_02'
def i_phone():
    """The phone in the hand: salary received. Fast push in."""
    arm, e = texter(M7, 'm_cell_phone_textmessage', 'salary', 40); onscreen(e, [(0, .37, -.05, -.05, .036), (12, .245, -.02, -.02, .036), (36, .225, -.01, -.01, .036)])
def i_face():
    """He lights up."""
    arm, e = texter(M7, 'm_cell_phone_textmessage', 'salary', 40); grin(arm, 1, 11, 1.5); area((-1.4, 2.9, 2.3), (0, 4.5, 1.55), .8, 55, (1, .86, .68)); area((1.6, 3.4, 1.9), (0, 4.5, 1.5), .6, 24, (.90, .94, 1)); area((0, 4.0, 1.15), (0, 4.4, 1.6), .15, 1.2, (.6, 1, .75)).visible_glossy = False; recam([(0, (-.42, 3.30, 1.56), (.0, 4.5, 1.60), (0, 4.45, 1.6)), (30, (-.24, 3.50, 1.57), (.0, 4.5, 1.61), (0, 4.45, 1.6))], 38, 2.2, exposure=.12)
def coins(n, loc, m, r=.115, h=.022, seed=1): q = random.Random(seed); return [lathe([(0, 0), (r-.004, 0), (r, .004), (r, h-.004), (r-.004, h), (r*.86, h), (r*.84, h-.003), (0, h-.003)], m, 64, (loc[0]+q.uniform(-.006, .006), loc[1]+q.uniform(-.006, .006), loc[2]+i*(h+.0012))) for i in range(n)]
def i_desk():
    """Planning desk at night: plan, coins, calculator."""
    world('lobby', .16, .8, bg=(.03, .02, .014)); box(2.4, 1.6, .05, dkw(), (0, 0, .72), bev=.006); notebook((-.02, .0, .746), rad(7)); pg = [o for o in D.objects if o.name.startswith('page')]; pg[1].data.materials[0] = imgmat('wp', TX+'wplan.png', .8); pg[0].data.materials[0] = imgmat('wk', TX+'plan.png', .8); g = gold(.22); [coins(n, (x, y, .745), g, .021, .0036, i) for i, (n, x, y) in enumerate(((4, .165, .150), (8, .205, .100), (13, .235, .150)))]; p = pen(); p.location = (.10, -.135, .7502); p.rotation_euler = (rad(90), 0, rad(-62)); calc((-.235, .06, .745), rad(12)); bokeh(26, ((-1.6, 1.6), (1.6, 3.4), (.9, 1.7)), 3, (.02, .05), 9)
    area((-1.0, .5, 1.9), (0, 0, .75), .6, 34, (1, .78, .52)); area((.9, -.7, 1.7), (0, 0, .75), .8, 12, (1, .88, .74)).visible_glossy = False; camera([(0, (.22, -.42, 1.20), (.070, .045, .79), (.08, .02, .755)), (46, (.12, -.40, 1.15), (.080, .05, .79), (.08, .02, .755))], 38, 3.2); quality(exposure=.5)
def house(loc, g, w):
    """Small gold house with lit windows."""
    x, y, z = loc; O = [box(.34, .26, .20, g, (0, 0, .10), bev=.006), prism([(-.215, 0), (.215, 0), (0, .165)], .32, g, (0, .16, .20), (pi/2, 0, 0), .006), box(.045, .045, .12, g, (.10, .02, .32), bev=.004), box(.062, .006, .112, mat('dr', (.03, .02, .014), .4), (0, -.131, .058), bev=.002)]+[box(.058, .004, .058, w, (sx*.105, -.1305, .115), bev=.002) for sx in (-1, 1)]; e = empty(loc); return under(e, O)
def i_three():
    """Three pillars rise: savings, ownership, goals."""
    studio(n=30); g = gold(.2); wt = emit('wt', (.96, .92, .84), 1.05); st = mat('st', (.022, .021, .021), .28, .5, coat=.5, coatr=.1); lit = emit('hl', (1, .72, .36), 3.2); F = FT+'interb.ttf'
    def pil(x, h, f, name, top):
        e = empty((x, 0, 0)); under(e, [box(.46, .46, h, st, (0, 0, h/2), bev=.012, seg=4), box(.475, .475, .014, g, (0, 0, h-.004), bev=.004), box(.40, .006, .002, g, (0, -.2325, h-.225), bev=0)]+[text(s, .115, wt, (0, -.236, h-.15), (pi/2, 0, 0), F, .0015) for i, s in enumerate(name)]); key(e, 'location', [(f, (x, 0, -h-.05)), (f+10, (x, 0, .02)), (f+13, (x, 0, 0))]); T = empty((x, 0, h)); under(T, top); pop(T, f+9); return T
    pil(-.56, .42, -6, ('SAVE',), coins(5, (-.09, .03, 0), g, .075, .016, 1)+coins(9, (.08, .02, 0), g, .075, .016, 2)); pil(0, .56, 8, ('OWN',), [house((0, 0, 0), g, lit)]); arr = [box(.075, .075, h, g, (-.135+.09*i, 0, h/2), bev=.006) for i, h in enumerate((.07, .13, .21, .32))]; pil(.56, .70, 34, ('GROW',), arr)
    area((-2.4, -2.6, 2.8), (0, 0, .6), 1.2, 100, (1, .82, .56)); area((2.6, -1.4, 2.4), (0, 0, .8), .6, 60, (1, .72, .42), 2.4); area((0, -5.2, 1.5), (0, 0, .6), 4.0, 70, (1, .90, .76), 1.8); area((0, 2.4, 2.4), (0, 0, .8), 2, 70, (1, .66, .34), .4).visible_glossy = False; camera([(0, (-1.0, -4.5, 1.25), (0, 0, .50), (0, -.2, .7)), (106, (.70, -4.2, 1.15), (0, 0, .52), (0, -.2, .7))], 47, 3.2); quality(exposure=.5)
def i_look():
    """Sunrise at the window, close, from the side."""
    recast(name=M7, rz=pi+rad(28), kw=dict(sat=1)); window(); clouds(.6, (1.0, .60, .40)); area((-1.4, 1.9, 1.9), (.1, 1.75, 1.6), .5, 16, (1, .70, .44)); recam([(0, (-1.10, .62, 1.62), (.10, 1.95, 1.60), (.12, 1.72, 1.6)), (92, (-.74, .42, 1.60), (.06, 2.0, 1.60), (.12, 1.72, 1.6))], 36, 2.4, 'linear', exposure=.2)
def i_pull():
    """Slow pull back: the whole skyline opens up."""
    recast(name=M7, rz=pi+.05, loc=(0, 1.75, 0), kw=dict(sat=1)); window(); clouds(.6, (1.0, .60, .40)); recam([(0, (.10, -.30, 1.52), (.0, 3, 1.62), (0, 1.75, 1.4)), (94, (.0, -3.5, 1.42), (.0, 3, 1.50), (0, 1.75, 1.4))], 30, 3.2, 'linear', exposure=.15)
def face(arm, f0, f1, T):
    """Move facial bones: T = [(bone, up, towards own side)] in metres."""
    sc().frame_set(0); bpy.context.view_layer.update(); W = lambda b: (arm.matrix_world @ arm.pose.bones['Bip01 '+b].matrix).copy(); side = (W('LMouthCorner').translation-W('RMouthCorner').translation).normalized()
    for b, up, o in T:
        if arm.pose.bones.get('Bip01 '+b) is None: print('no bone', b); continue
        n = f'pose.bones["Bip01 {b}"]'; [K.channels(arm).remove(c) for c in list(K.channels(arm)) if n in c.data_path]; pb = arm.pose.bones['Bip01 '+b]; base = pb.matrix_basis.copy(); M = W(b); M.translation += Vector((0, 0, 1))*up+side*(1 if b[0] == 'L' else -1 if b[0] == 'R' else 0)*o; pb.matrix = arm.matrix_world.inverted() @ M; bpy.context.view_layer.update(); L1 = pb.location.copy(); pb.matrix_basis = base
        for f, l in ((f0, base.translation), (f1, L1)): pb.location = l; pb.keyframe_insert('location', frame=f)
BROWS = [(b, .0075, 0) for b in ('RInnerEyebrow', 'LInnerEyebrow', 'MMiddleEyebrow')]+[(b, .0060, 0) for b in ('ROuterEyebrow', 'LOuterEyebrow')]+[('REyeBlinkTop', .0022, 0), ('LEyeBlinkTop', .0022, 0), ('MBottomLip', -.0050, 0), ('RMouthBottom', -.0030, 0), ('LMouthBottom', -.0030, 0)]
# ---------- 8: The Silent Money Leak
F8 = 'Business_Female_04'
def k_lux():
    """Boutique: eyes on one expensive bag under a spotlight."""
    boutique(.6); world('lobby', .25, .8, bg=(.01, .008, .006)); obj('f', [(-6, -5, 0), (6, -5, 0), (6, 6, 0), (-6, 6, 0)], [(0, 1, 2, 3)], mat('bfl', (.030, .024, .020), .14, coat=.5)); box(.62, .62, .98, marble(), (.42, 1.2, .49), bev=.008); g = gold(.2); box(.64, .64, .014, g, (.42, 1.2, .985), bev=.004); handbag(bump(mat('hb', (.26, .020, .022), .34, coat=.3, coatr=.2), 170, .22), (.42, 1.2, .992), -.30, 1.25); e = empty((.42, .84, 1.035), (rad(-14), 0, 0)); under(e, [box(.20, .008, .085, mat('tg', (.010, .010, .011), .35), (0, 0, 0), bev=.003), text('$4,200', .052, g, (0, -.006, 0), (pi/2, 0, 0), FT+'interb.ttf', .001)])
    arm, b, r = base_person(F8, 'f_idle_breathe_01', (-.52, 1.12, 0), rad(82), 5); nod(arm, 'Head', (1, 0, 0), rad(14)); area((.42, .7, 2.9), (.42, 1.2, 1.1), .35, 46, (1, .86, .66)); area((-.1, -.8, 2.2), (-.4, 1.1, 1.5), .8, 60, (1, .84, .66)); camera([(0, (-.70, -2.75, 1.36), (.02, 1.2, 1.30), (-.1, 1.1, 1.3)), (30, (-.34, -2.05, 1.34), (.03, 1.2, 1.30), (-.1, 1.1, 1.3))], 32, 2.0); quality(exposure=.5)
def night_scene(im='lock8', lens=44, cam=None):
    import scenes3 as T; T.night_desk(); e = T.deskphone(im, (0, .0, .005), rad(-10)); T.lit(T.screen_of(e).data.materials[0], [(0, .7), (100, .7)]); T.cup((-.16, .13, 0)); T.report((.24, .06, .0006), rad(16)); camera(cam, lens, 2.4); quality(exposure=.5)
def k_desk(): night_scene(cam=[(0, (-.16, -.40, .30), (.005, .02, .0), (0, .02, .009)), (100, (.06, -.36, .33), (.0, .02, .0), (0, .02, .009))])
def k_shock():
    """The total sinks in."""
    import scenes2 as T; T.nightroom(.35); desk(m=dkw()); chair((0, .05, 0)); arm, b, r = base_person(F8, 'f_sit_table_breathe_01', (0, 0, 0), 0, 5); nod(arm, 'Head', (1, 0, 0), rad(10)); face(arm, 5, 13, BROWS); T.lamp((-.60, -.36, .745), 26, 1); e, P = laptop((.02, -.52, .745), 0, 'dash', 1.1); P.rotation_euler[0] = rad(106); area((0, -.60, .98), (0, -.05, 1.25), .25, 3.2, (1, .84, .66)); area((-1.4, -1.6, 1.9), (0, 0, 1.25), .6, 16, (1, .80, .58)); area((1.8, .9, 2.4), (0, 0, 1.3), .8, 30, (.55, .66, 1)); camera([(0, (-.46, -1.46, 1.24), (-.0, -.12, 1.10), (0, -.12, 1.25)), (44, (-.24, -1.16, 1.25), (-.0, -.12, 1.15), (0, -.12, 1.25))], 36, 2.2); quality(exposure=.55)
def k_review():
    """Morning, minimal office: going through every payment."""
    morning(); desk(m=dkw()); chair((0, .05, 0)); arm, b, r = base_person(F8, 'f_sit_table_breathe_01', (0, 0, 0), 0, 40); nod(arm, 'Head', (1, 0, 0), rad(10)); e, P = laptop((.02, -.52, .745), 0, 'dash', 1.2); P.rotation_euler[0] = rad(106); typing(arm, 76); cup((-.34, -.55, .745)); report((.42, -.55, .7462), rad(8)); gltf('DiffuseTransmissionPlant', (1.35, 1.9, 0), .4, 1.1); area((-1.6, -1.8, 2.2), (0, -.1, 1.1), 1.2, 60, (1, .88, .72)); camera([(0, (-1.02, -1.62, 1.26), (-.02, -.14, 1.06), (0, -.12, 1.2)), (74, (-.55, -1.72, 1.28), (.0, -.14, 1.07), (0, -.12, 1.2))], 36, 2.4); quality(exposure=.3)
def k_end():
    """Calm and in control; the room opens up."""
    morning(); desk(m=dkw()); chair((0, .05, 0)); arm, b, r = base_person(F8, 'f_sit_table_breathe_01', (0, 0, 0), 0, 5); grin(arm, -1, 0, 1.0); e, P = laptop((.16, -.56, .745), rad(-12), 'dash', 1.0); P.rotation_euler[0] = rad(6); notebook((-.22, -.52, .746), pi+rad(-6)); cup((.42, -.50, .745)); gltf('DiffuseTransmissionPlant', (1.35, 1.9, 0), .4, 1.1); area((-1.6, -1.8, 2.2), (0, -.1, 1.1), 1.2, 60, (1, .88, .72)); camera([(0, (.30, -1.75, 1.26), (.0, -.05, 1.06), (0, -.1, 1.2)), (46, (.10, -2.35, 1.30), (.0, -.05, 1.10), (0, -.1, 1.2))], 34, 2.8); quality(exposure=.3)
# ---------- 9: Your Brain Wants You to Spend
M9 = 'Business_Male_01'
def p_scroll():
    """Evening at home, thumb on the shop."""
    arm, e = texter(M9, 'm_cell_phone_textmessage', 'shop9', 40, home, -.2, 0, 4); area((-1.2, -1.6, 2.0), (0, -.2, 1.4), .8, 40, (1, .82, .62)); area((.05, -.62, 1.10), (0, -.25, 1.55), .12, 1.4, (.8, .88, 1)); recam([(0, (-.62, -1.62, 1.46), (.0, -.3, 1.49), (0, -.25, 1.5)), (16, (-.44, -1.36, 1.48), (.0, -.3, 1.545), (0, -.25, 1.5)), (40, (-.38, -1.28, 1.48), (.0, -.3, 1.55), (0, -.25, 1.5))], 36, 2.0, exposure=.45)
def p_prod():
    """The product, lit like a jewel."""
    import scenes2 as T; world('studio', .10, 1.2, bg=(.010, .008, .007)); box(3, 3, .05, mat('pf', (.010, .009, .010), .12, coat=.6, coatr=.05), (0, 0, -.025)); lathe([(0, 0), (.15, 0), (.152, .003), (.152, .012), (.149, .015), (0, .015)], gold(.2), 128, (0, .01, 0)); lathe([(0, 0), (.145, 0), (.145, .004), (0, .004)], mat('pp', (.014, .013, .014), .25, .3, coat=.5), 128, (0, .01, .0145)); T.cushion((0, 0, .018), 0, 42); bokeh(40, ((-1.6, 1.6), (1.4, 3), (-.1, .32)), 9, (.02, .06), 5); area((-.45, -.15, .75), (0, 0, .1), .35, 9, (1, .84, .62)); area((.5, .25, .45), (0, 0, .1), .22, 7, (1, .72, .42), .5); area((.1, -.7, .3), (0, 0, .1), .25, 1.6, (.8, .88, 1)); camera([(0, (-.26, -.62, .34), (.0, 0, .075), (0, -.02, .09)), (10, (-.15, -.41, .245), (.0, 0, .070), (0, -.02, .09)), (60, (.06, -.39, .23), (.0, 0, .068), (0, -.02, .09))], 44, 4.0); quality(exposure=.55)
def brain(c, axes, kv):
    """Two folded hemispheres and a cerebellum; the folds glow, the ridges stay dark gold. kv keys the glow."""
    import bmesh; x, y, z = axes; R = Matrix((x, y, z)).transposed().to_4x4(); m = D.materials.new('brain'); m.use_nodes = True; t, N, L = nodes(m); N.clear(); a = N.new('ShaderNodeAttribute'); a.attribute_name = 'fold'; r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (.10, .018, .004, 1); r.color_ramp.elements[1].color = (1, .60, .20, 1); q = r.color_ramp.elements.new(.45); q.color = (.62, .17, .03, 1); q = r.color_ramp.elements.new(.80); q.color = (1, .36, .07, 1); L(a.outputs['Fac'], r.inputs[0]); e = N.new('ShaderNodeEmission'); L(r.outputs[0], e.inputs[0]); g = N.new('ShaderNodeBsdfGlossy'); g.inputs['Color'].default_value = (.9, .62, .35, 1); g.inputs['Roughness'].default_value = .3; w = N.new('ShaderNodeMixShader'); w.inputs[0].default_value = .22; o = N.new('ShaderNodeOutputMaterial'); L(e.outputs[0], w.inputs[1]); L(g.outputs[0], w.inputs[2]); L(w.outputs[0], o.inputs[0])
    for f, v in kv: e.inputs[1].default_value = v; e.inputs[1].keyframe_insert('default_value', frame=f)
    for name, off, sc3, fr in (('L', (.029, 0, 0), (.031, .076, .054), 1), ('R', (-.029, 0, 0), (.031, .076, .054), 1), ('C', (0, -.050, -.044), (.040, .026, .020), 2.6)):
        b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=7, radius=1); lay = b.verts.layers.float.new('fold')
        for v in b.verts:
            p = v.co.copy(); s1 = p*2.6*fr+Vector((7.3 if name == 'L' else -3.1, 0, 0)); wv = Vector((noise.noise(s1*.8), noise.noise(s1*.8+Vector((5, 1, 3))), noise.noise(s1*.8+Vector((2, 8, 4)))))*1.1; d = abs(noise.noise(s1+wv))*2.2; k = min(1, d*1.6); h = 1-.17*(1-k)**2; v[lay] = 1-k
            if name != 'C' and p.x*(1 if name == 'L' else -1) < -.55: p.x = -.55*(1 if name == 'L' else -1)
            v.co = Vector((p.x*sc3[0]*h, p.y*sc3[1]*h, p.z*sc3[2]*h*(1 if p.z > 0 else .72)))+Vector(off)
        me = D.meshes.new('br'); b.to_mesh(me); b.free(); ob = D.objects.new('br'+name, me); sc().collection.objects.link(ob); me.materials.append(m); me.shade_smooth(); ob.matrix_world = Matrix.Translation(c) @ R
def ghost(objs, col=(1, .56, .20), k=1.5):
    """X-ray body: only the outline glows."""
    m = D.materials.new('gh'); m.use_nodes = True; t, N, L = nodes(m); N.clear(); w = N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .35; p = N.new('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = 2.6; L(w.outputs['Facing'], p.inputs[0]); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); u = N.new('ShaderNodeMath'); u.operation = 'MULTIPLY'; u.inputs[1].default_value = k; L(p.outputs[0], u.inputs[0]); L(u.outputs[0], e.inputs[1]); tr = N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (.80, .78, .78, 1); a = N.new('ShaderNodeAddShader'); L(tr.outputs[0], a.inputs[0]); L(e.outputs[0], a.inputs[1]); o = N.new('ShaderNodeOutputMaterial'); L(a.outputs[0], o.inputs[0])
    for b in objs:
        for i in range(len(b.data.materials)): b.data.materials[i] = m
def mind(cam, kv, rz=rad(62), rings=()):
    world('night', .04, .8, bg=(.007, .006, .008)); arm, b, r = base_person(M9, 'm_idle_breathe_01', (0, 0, 0), rz, 5); ghost([b]); bpy.context.view_layer.update(); H = (arm.matrix_world @ arm.pose.bones['Bip01 Head'].matrix).translation; fw = Vector((math.sin(rz), -math.cos(rz), 0)); rt = Vector((math.cos(rz), math.sin(rz), 0)); c = H+Vector((0, 0, .108))+fw*.018; brain(c, (rt, fw, Vector((0, 0, 1))), kv); os.environ.get('DBG') and print('DBG head', H)
    rm = emit('rg', (1, .50, .14), 3)
    for f in rings:
        o = lathe([(.998, -.0035), (1, -.0035), (1, .0035), (.998, .0035)], rm, 128, tuple(c), (rad(78), 0, rad(8))); key(o, 'scale', [(f-1, (.001,)*3), (f, (.09,)*3), (f+16, (.34,)*3), (f+24, (.52,)*3), (f+25, (.001,)*3)])
    q = random.Random(4); dm = [emit(f'dm{i}', x, 7) for i, x in enumerate(((1, .52, .16), (1, .72, .38), (.30, .75, 1)))]
    for i in range(70):
        d = Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))).normalized(); f = q.choice(rings)+q.uniform(0, 8) if rings else 0; s = lathe([(.0022*sin(pi*j/8), -.0022*cos(pi*j/8)) for j in range(9)], q.choice(dm), 10); r1 = q.uniform(.15, .40); key(s, 'location', [(f, tuple(c+d*.05)), (f+26, tuple(c+d*r1)), (f+60, tuple(c+d*(r1+.05)))]); key(s, 'scale', [(f-1, (.01,)*3), (f+3, (1,)*3), (f+30, (.8,)*3), (f+60, (.05,)*3)])
    bokeh(50, ((-3, 3), (2.4, 4), (.6, 1.72)), 6, (.02, .06), 1.4); camera([(f, a, t, tuple(c)) for f, a, t in cam], 50, 3.2); quality(exposure=.4); sc().cycles.transparent_max_bounces = 24
def p_brain(): mind([(0, (-.30, -2.35, 1.62), (.0, 0, 1.52)), (78, (.12, -1.95, 1.66), (.0, 0, 1.56))], [(0, .35), (18, .40), (24, 2.6), (36, 1.0), (60, 1.2), (80, 1.2)], rings=(22, 34))
def p_pulse(): mind([(0, (.42, -1.02, 1.76), (.0, 0, 1.665)), (88, (.16, -.86, 1.74), (.0, 0, 1.675))], [(0, .7), (8, .7), (13, 3.0), (30, 1.1), (42, 1.2), (47, 3.2), (66, 1.3), (90, 1.1)], rings=(11, 45))
def parcel(loc, rz=0):
    e = empty(loc, (0, 0, rz)); g = gold(.25); m = mat('pc', (.013, .013, .014), .34, coat=.3); O = [box(.34, .25, .20, m, (0, 0, 0), bev=.005), box(.026, .254, .204, g, (-.10, 0, 0), bev=.001), box(.12, .004, .07, mat('lb', (.80, .77, .70), .7), (.065, -.1265, .01), bev=0), text('ATELIER', .024, mat('lk', (.02, .02, .02), .5), (.065, -.130, .003), (pi/2, 0, 0), FT+'cinzel.ttf', .0003)]; return under(e, O)
def p_box():
    """The parcel is here: pure joy."""
    home(); arm, b, r = base_person(M9, 'm_idle_breathe_01', (0, -.2, 0), 0, 5); grin(arm, -4, 8, 1.6); face(arm, -4, 8, [(q, u*.55, o) for q, u, o in BROWS if 'Eyebrow' in q]); e = parcel((0, -.62, 1.20))
    for s in 'LR': free(arm, s)
    for f in range(-2, 62, 4):
        z = 1.16+.045*ez((f+2)/14)+.006*sin(f*.3); c = Vector((0, -.62, z)); e.location = c; e.keyframe_insert('location', frame=f)
        for s, x in (('L', 1), ('R', -1)): reach(arm, s, c+Vector((x*.215, .10, -.075)), (-x*.30, -.93, .06), (-x*.82, .1, .52), (x*.7, .3, -.6), (.25, .35, .25), (.2, .1, .1), frame=f)
    area((-1.2, -1.8, 2.1), (0, -.2, 1.4), .8, 48, (1, .84, .66)); area((1.3, -1.4, 1.7), (0, -.2, 1.4), .6, 14, (.9, .94, 1)); camera([(0, (-.55, -2.25, 1.44), (.0, -.35, 1.38), (0, -.3, 1.5)), (56, (-.26, -1.85, 1.46), (.0, -.35, 1.42), (0, -.3, 1.5))], 36, 2.4); quality(exposure=.45)
def p_unused():
    """Weeks later: untouched on the desk. Then the bill lands."""
    import scenes2 as T; world('lobby', .10, .8, bg=(.020, .022, .027)); box(2.6, 1.8, .05, wood('dkg', (.050, .036, .028), .38), (0, 0, -.025), bev=.006); T.cushion((-.055, .055, 0), .35, 40); parcel((.17, .30, .10), -.35); cup((-.22, .22, 0)); p = plane(.150, .100, imgmat('b9', TX+'bill9.png', .6), (0, 0, 0)); key(p, 'location', [(9, (.12, .22, .16)), (17, (.05, -.065, .010)), (20, (.045, -.075, .0012))]); key(p, 'rotation_euler', [(9, (rad(-30), rad(20), rad(30))), (17, (rad(-3), 0, rad(-4))), (20, (0, 0, rad(-8)))])
    area((-.6, .5, .9), (0, 0, 0), .5, 8, (.86, .92, 1)); area((.5, -.4, .7), (0, 0, 0), .35, 3.2, (1, .90, .80)); camera([(0, (-.13, -.40, .38), (.0, .025, .03), (0, 0, .04)), (62, (.04, -.41, .37), (.022, .0, .02), (.02, -.04, .02))], 38, 3.4); quality(exposure=.55)
def p_down():
    """Phone goes down on the desk, daylight."""
    morning(); desk(m=dkw()); chair((0, .05, 0)); arm, b, r = base_person(M9, 'm_sit_table_breathe_01', (0, 0, 0), 0, 5); nod(arm, 'Head', (1, 0, 0), rad(12)); e, a = phone('shop9'); free(arm, 'L'); free(arm, 'R'); reach(arm, 'R', (-.20, -.34, .80), (.4, -.9, -.05), (0, 0, -1), (-.7, .3, -.4), (.3, .35, .25), .1, frame=0)
    for f in range(-2, 54, 2):
        q = ez((f-2)/26); o = ez((f-30)/14); c = Vector((.03, -.42, .93)).lerp(Vector((.0, -.55, .7495)), q); e.location = c; e.rotation_euler = (rad(38)*(1-q), 0, pi+.12); e.keyframe_insert('location', frame=f); e.keyframe_insert('rotation_euler', frame=f); reach(arm, 'L', c+Vector((.086, .056, .034))+Vector((.10, .07, .02))*o, (-.80, -.55, -.22), (-.2, .1, -1), (.8, .3, -.5), (.35, .45, .35), (.35, .25, .15), frame=f)
    cup((-.24, -.66, .745)); area((-1.4, -1.9, 2.2), (0, -.2, 1), 1, 50, (1, .90, .76)); camera([(0, (-.52, -1.62, 1.38), (.02, -.24, 1.17), (.0, -.3, 1.1)), (78, (-.40, -1.50, 1.32), (.02, -.28, 1.13), (.0, -.35, 1.0))], 36, 2.4); quality(exposure=.2)
def p_calm():
    """Brighter and quiet: he thinks it over."""
    morning(); desk(m=dkw()); chair((0, .05, 0)); arm, b, r = base_person(M9, 'm_sit_table_gestic_thoughtful', (0, 0, 0), 0, 30); e, a = phone('shop9'); e.location = (.20, -.62, .7495); e.rotation_euler = (0, pi, .3); notebook((-.10, -.60, .746), pi+rad(-6)); cup((-.36, -.55, .745)); gltf('DiffuseTransmissionPlant', (-1.35, 1.9, 0), .4, 1.1); area((-1.6, -1.8, 2.2), (0, -.1, 1.1), 1.2, 75, (1, .90, .76)); camera([(0, (.62, -1.75, 1.30), (.0, -.05, 1.10), (0, -.1, 1.2)), (106, (.12, -2.15, 1.32), (.0, -.05, 1.10), (0, -.1, 1.2))], 35, 2.6); quality(exposure=.7)
# ---------- 10: One Skill Can Change Your Earning Potential
M10 = 'Business_Male_06'
def sit(who, clip, off=5, scr='jobs10', open_=106, light=1, day=True, lap=(.02, -.52, .745), lrz=0):
    morning() if day else __import__('scenes2').nightroom(.35); desk(m=dkw()); chair((0, .05, 0)); arm, b, r = base_person(who, clip, (0, 0, 0), 0, off); e, P = laptop(lap, lrz, scr, 1.25); P.rotation_euler[0] = rad(open_); area((-1.6, -1.8, 2.2), (0, -.1, 1.1), 1.2, 62*light, (1, .88, .72)); return arm, b
def s_look():
    """Modern office, looking for more."""
    arm, b = sit(M10, 'm_sit_table_breathe_01'); nod(arm, 'Head', (1, 0, 0), rad(10)); typing(arm, 58); cup((-.36, -.55, .745)); gltf('DiffuseTransmissionPlant', (1.35, 1.9, 0), .4, 1.1); area((0, -.62, 1.0), (0, -.05, 1.25), .3, 2.2, (.9, .94, 1)); camera([(0, (-.86, -1.90, 1.32), (.0, -.12, 1.17), (0, -.12, 1.25)), (14, (-.58, -1.52, 1.32), (.0, -.12, 1.19), (0, -.12, 1.25)), (56, (-.44, -1.42, 1.32), (.0, -.12, 1.20), (0, -.12, 1.25))], 36, 2.2); quality(exposure=.4)
def s_noise():
    """Surrounded by noise."""
    arm, b = sit(M10, 'm_sit_table_idle_look_around', 30, day=False); area((0, -.60, .98), (0, -.05, 1.25), .25, 3.4, (1, .84, .66)); area((-1.4, -1.6, 1.9), (0, 0, 1.25), .6, 20, (1, .80, .58)); area((1.8, .9, 2.4), (0, 0, 1.3), .8, 30, (.55, .66, 1)); __import__('scenes2').lamp((-.62, -.36, .745), 24, 1); camera([(0, (.10, -1.98, 1.28), (.0, -.10, 1.16), (0, -.12, 1.25)), (62, (-.10, -1.66, 1.28), (.0, -.10, 1.18), (0, -.12, 1.25))], 34, 2.2); quality(exposure=.6)
def s_code():
    """Over the shoulder: building the skill, line by line."""
    dayworld(); officeshell(); desk(m=dkw()); chair((0, .10, 0)); arm, b, r = base_person(M10, 'm_sit_table_breathe_01', (0, 0, 0), 0, 5); typing(arm, 70); monitor((0.02, -.88, 1.150), pi, 'code10', 1.5); box(.44, .13, .012, mat('kb', (.06, .06, .062), .4, .5), (0, -.42, .753), bev=.004); cup((-.40, -.52, .745)); notebook((.40, -.52, .746), pi+.15); area((2.2, .2, 2.6), (0, -1, .9), 1.8, 90, (1, .90, .76)); area((-1.5, -1.5, 3.0), (-.6, -5, 1.8), 2.5, 120, (1, .93, .84)); camera([(0, (-.66, .74, 1.50), (-.02, -.86, 1.13), (.02, -.86, 1.15)), (68, (-.44, .50, 1.44), (.0, -.86, 1.13), (.02, -.86, 1.15))], 37, 2.4); quality(exposure=.15)
def s_note(): writing(M10, 'm_sit_table_breathe_01', reveal('pp', 'pracA', 'pracB', .30, .53, [(0, .60), (3, .62), (20, .84), (26, .90)]), 'week', [(0, .64, .465), (3, .66, .465), (20, .82, .455), (30, .84, .44), (48, .92, .42)], [(0, (.10, -.17, 1.03), (-.085, -.40, .765), (-.095, -.40, .765)), (46, (.03, -.19, .985), (-.092, -.40, .765), (-.095, -.40, .765))], 46, 2.6, table=dkw(), jit=.0014)
F10 = 'Business_Male_04'
def meeting():
    morning(); g = gold(.25); w, h, c = 1.90, 1.12, (-.02, 1.62, 1.50); box(w+.05, .05, h+.05, mat('bz2', (.008, .008, .009), .2), c, bev=.008); box(w+.066, .03, h+.066, g, (c[0], c[1]+.012, c[2]), bev=.006); plane(w, h, imgmat('prj', TX+'proj10.png', .25, 1.15), (c[0], c[1]-.0265, c[2]), (pi/2, 0, 0)); [box(.05, .05, .92, D.materials['bz2'], (x, 1.64, .46)) for x in (-.6, .6)]; box(1.5, .4, .03, D.materials['bz2'], (0, 1.64, .015), bev=.006); gltf('DiffuseTransmissionPlant', (-1.9, 2.3, 0), .4, 1.1)
    A, _, _ = base_person(M10, 'm_idle_breathe_01', (1.02, 1.02, 0), rad(-38), 5); grin(A, -2, -1, .8); free(A, 'R')
    for f in range(-2, 96, 4): u = ez((f+2)/16); reach(A, 'R', Vector((.56, .86, 1.08)).lerp(Vector((.50, 1.10, 1.36)), u)+Vector((.012*sin(f*.13), 0, .014*sin(f*.17))), (-.72, .58, .30), (-.2, -.45, .85), (-.4, -.3, -.8), (.15, .2, .15), .15, frame=f)
    return A
def s_present():
    """The finished project on the big screen, shown to the client."""
    meeting(); base_person(F10, 'm_idle_breathe_01', (-.62, .02, 0), pi-rad(20), 5); area((1.6, -1.0, 2.5), (.8, 1.0, 1.4), .9, 70, (1, .90, .76)); area((-2.4, -.6, 2.4), (-.6, .1, 1.4), .8, 40, (1, .86, .70)); camera([(0, (-.30, -2.55, 1.58), (.14, 1.2, 1.36), (.6, 1.0, 1.5)), (62, (.06, -2.05, 1.58), (.16, 1.2, 1.38), (.6, 1.0, 1.5))], 29, 2.8); quality(exposure=.35)
def s_client():
    """The client is impressed."""
    morning(); arm, b, r = base_person(F10, 'm_idle_breathe_01', (-.05, .3, 0), rad(20), 5); grin(arm, 2, 12, 1.5); face(arm, 1, 10, [(q, u*.6, o) for q, u, o in BROWS if 'Eyebrow' in q]); [nod(arm, 'Head', (1, 0, 0), rad(3))]; gltf('DiffuseTransmissionPlant', (-1.3, 2.0, 0), .4, 1.1); area((1.2, -1.6, 2.2), (0, .2, 1.5), .9, 60, (1, .90, .76)); camera([(0, (.34, -1.02, 1.60), (.04, .25, 1.545), (0, .25, 1.55)), (44, (.24, -.84, 1.60), (.03, .25, 1.55), (0, .25, 1.55))], 38, 2.0); quality(exposure=.4)
def s_city():
    """The business district glows at night."""
    aerial(True); recam([(0, (120, -300, 190), (0, 330, 100), None), (96, (40, -262, 215), (-5, 330, 104), None)], 31, None, 'linear', exposure=.6)
# ---------- 11: Stop Comparing Your Financial Life
F11 = 'Business_Female_01'
def drive(n, v=.30, seed=3):
    """The car holds its place while the whole street streams past; the wheels turn at road speed."""
    from scenes3 import street; street(); q = random.Random(seed); fam = {D.objects['BodyUnderside']}; [fam.update(o for o in D.objects if o.parent in fam) for _ in range(6)]; root = D.objects['BodyUnderside'].parent; fam.add(root)
    dk = mat('fac', (.020, .018, .018), .5); warm = [emit(f'fl{i}', c, k) for i, (c, k) in enumerate((((1, .62, .28), 5), ((1, .78, .50), 4), ((.75, .85, 1), 3), ((1, .42, .16), 5)))]; g = gold(.3); y = -90; wins = [([], []) for _ in warm]
    while y < 150:
        for s in (-1, 1):
            w = q.uniform(6, 10); x = s*q.uniform(10.5, 12); box(5, w*.96, 30, dk, (x+s*2, y, 5)); [box(.05, w*.96/5*.8, 2.2, q.choice(warm), (x-s*.55, y+(i-2)*w/5, 1.6)) for i in range(5) if q.random() < .8]; box(.1, w*.9, .12, g, (x-s*.62, y, 3.0))
            for r in range(5):
                for i in range(6):
                    if q.random() < .42: V, F = q.choice(wins); n0 = len(V); cy, cz, hx = y+(i-2.5)*w*.155, 4.6+r*1.9, x-s*.56; V += [(hx, cy-.36, cz-.55), (hx, cy+.36, cz-.55), (hx, cy+.36, cz+.55), (hx, cy-.36, cz+.55)]; F.append((n0, n0+1, n0+2, n0+3))
        y += 9
    for k, (V, F) in enumerate(wins): obj(f'win{k}', V, F, emit(f'wn{k}', ((1, .60, .26), (1, .74, .46), (.80, .86, 1), (1, .50, .20))[k], 1.6))
    for i in range(-10, 18):
        for s in (-1, 1): lathe([(0, 0), (.05, 0), (.04, 5.2)], D.materials['fac'], 12, (s*6.2, i*9, 0)); box(1.3, .16, .06, warm[1], (s*5.6, i*9, 5.2))
    [box(.14, 3.2, .004, mat('ln', (.60, .58, .54), .6) if i == -20 else D.materials['ln'], (s*2.6, i*7, .003)) for i in range(-20, 24) for s in (-1, 1)]
    E = empty(); under(E, [o for o in list(D.objects) if o not in fam and o.type not in ('LIGHT', 'CAMERA') and o is not E and o.parent is None]); key(E, 'location', [(-2, (0, -2*v, 0)), (n, (0, n*v, 0))]); [setattr(p, 'interpolation', 'LINEAR') for c in K.channels(E) for p in c.keyframe_points]
    bpy.context.view_layer.update()
    for wn in ('WheelFrontL', 'WheelFrontR', 'WheelRearL', 'WheelRearR'):
        W = D.objects[wn]; M = W.matrix_world.to_3x3(); ax = max((M.col[i].normalized() for i in range(3)), key=lambda a: abs(a.x)); ax = ax if ax.x > 0 else -ax
        for o in [o for o in W.children if 'Rim' in o.name or o.name.startswith('Mesh_')]:
            bb = [o.matrix_world @ Vector(c) for c in o.bound_box]; c = sum(bb, Vector())/8; M0 = o.matrix_world.copy(); o.rotation_mode = 'QUATERNION'
            for f in range(-2, n+2): o.matrix_world = Matrix.Translation(c) @ Matrix.Rotation(f*v/.36, 4, ax) @ Matrix.Translation(-c) @ M0; o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_quaternion', frame=f)
def c_drive():
    """Head-on hero tracking shot through the night city."""
    drive(60); camera([(0, (-2.9, -6.4, .70), (.05, -.6, 1.25), (-.5, -1.9, .7)), (56, (-1.2, -5.4, .56), (.05, -.6, 1.12), (-.3, -1.9, .7))], 27, 1.6); quality(exposure=.6)
def c_pass():
    """Side on: lights race along the paint."""
    drive(60, .42, 8); area((-5, 0, 3.2), (0, 0, .7), 3.0, 260, (1, .84, .62), 1.2); camera([(0, (-7.4, 2.9, .95), (.0, -.1, 1.30), (-1, 0, .7)), (56, (-7.0, -3.0, .85), (.0, -.35, 1.25), (-1, 0, .7))], 25, 1.8); quality(exposure=.6)
def c_scroll():
    """At home, scrolling through other people's lives."""
    arm, e = texter(F11, 'f_cell_phone_textmessage', 'feed11', 60, home, -.2, 0, 5); area((-1.2, -1.6, 2.0), (0, -.2, 1.4), .8, 40, (1, .82, .62)); area((.05, -.62, 1.10), (0, -.25, 1.5), .12, 1.4, (.8, .88, 1)); recam([(0, (.62, -1.62, 1.40), (.0, -.3, 1.42), (0, -.25, 1.45)), (54, (.34, -1.32, 1.42), (.0, -.3, 1.46), (0, -.25, 1.45))], 36, 2.0, exposure=.45)
def c_down():
    """The phone goes face down."""
    home(); desk(m=dkw()); chair((0, .05, 0)); arm, b, r = base_person(F11, 'f_sit_table_breathe_01', (0, 0, 0), 0, 5); nod(arm, 'Head', (1, 0, 0), rad(10)); e, a = phone('feed11'); free(arm, 'L'); free(arm, 'R'); reach(arm, 'R', (-.20, -.34, .80), (.4, -.9, -.05), (0, 0, -1), (-.7, .3, -.4), (.3, .35, .25), .1, frame=0)
    for f in range(-2, 54, 2):
        q = ez((f-2)/22); o = ez((f-26)/14); c = Vector((.03, -.42, .93)).lerp(Vector((.0, -.55, .7535)), q); e.location = c; e.rotation_euler = (rad(38)*(1-q), pi*ez((f-4)/16), pi+.12); e.keyframe_insert('location', frame=f); e.keyframe_insert('rotation_euler', frame=f); reach(arm, 'L', c+Vector((.086, .056, .034))+Vector((.10, .07, .02))*o, (-.80, -.55, -.22), (-.2, .1, -1), (.8, .3, -.5), (.35, .45, .35), (.35, .25, .15), frame=f)
    cup((-.26, -.62, .745)); area((-1.4, -1.9, 2.2), (0, -.2, 1), 1, 44, (1, .84, .64)); camera([(0, (-.52, -1.60, 1.36), (.02, -.24, 1.12), (.0, -.3, 1.1)), (70, (-.36, -1.46, 1.30), (.02, -.28, 1.08), (.0, -.35, 1.0))], 36, 2.4); quality(exposure=.4)
def c_desk():
    """The camera settles over a calm desk: my own goals."""
    home(); desk(m=dkw()); notebook((.0, -.60, .746), rad(5)); pg = [o for o in D.objects if o.name.startswith('page')]; pg[1].data.materials[0] = imgmat('g11', TX+'goals11.png', .8); pg[0].data.materials[0] = imgmat('wk', TX+'week.png', .8); p = pen(); p.location = (.20, -.72, .7515); p.rotation_euler = (rad(90), 0, rad(-14)); cup((-.24, -.40, .745)); gltf('GlassVaseFlowers', (.34, -.36, .745), .4, 1.0); area((-.9, -.2, 1.9), (0, -.6, .75), .7, 9, (1, .82, .58)); area((.8, -1.4, 1.6), (0, -.6, .75), .8, 4, (1, .90, .78)).visible_glossy = False; camera([(0, (-.46, -1.62, 1.42), (.03, -.52, .84), (.05, -.6, .76)), (66, (.075, -.86, 1.12), (.085, -.545, .775), (.09, -.58, .76))], 38, 3.0); quality(exposure=.1)
def c_home():
    """A peaceful home at sunset."""
    pent(); [setattr(o, 'hide_render', True) for o in D.objects if o.type == 'MESH' and abs(o.location.y-.3) < 1e-3 and o.location.z > 1.9]; recam([(0, (-2.6, -3.0, 1.45), (.85, .9, 1.12), (0, .4, .8)), (104, (-1.5, -2.7, 1.36), (.75, .9, 1.14), (0, .4, .8))], 25, 4, 'linear', exposure=.6)
def c_free():
    """At ease in her own place; the view opens."""
    pent(); [setattr(o, 'hide_render', True) for o in D.objects if o.type == 'MESH' and abs(o.location.y-.3) < 1e-3 and o.location.z > 1.9]; arm, b, r = base_person(F11, 'f_idle_breathe_01', (-.55, 1.9, 0), pi+rad(12), 8); area((-1.6, .4, 2.6), (-.5, 1.9, 1.3), .8, 30, (1, .74, .48)); recam([(0, (-.30, -.20, 1.46), (-.42, 3, 1.62), (-.55, 1.9, 1.4)), (96, (.35, -2.5, 1.44), (-.30, 2.6, 1.54), (-.55, 1.9, 1.4))], 29, 3.4, 'linear', exposure=.6)
SHOTS5 = {k: v for k, v in globals().items() if k[:2] in ('i_', 'k_', 'p_', 's_', 'c_')}
