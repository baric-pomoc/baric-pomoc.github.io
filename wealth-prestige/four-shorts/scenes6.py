"""Short 12 (22 s): Where Does All Your Money Go? Prefix q_. Built on scenes.py to scenes5.py."""
import math, __main__ as Z; from __main__ import *
from scenes2 import phone, home, nightroom, lamp
from scenes4 import grin, ez
from scenes5 import face, texter, onscreen, night_scene, BROWS
F12, M12 = 'Business_Female_02', 'Business_Male_05'
def plain(b):
    """No glasses: their lenses render opaque."""
    import bmesh; k = {i for i, m in enumerate(b.data.materials) if m and 'glass' in m.name.lower()}; q = bmesh.new(); q.from_mesh(b.data); bmesh.ops.delete(q, geom=[f for f in q.faces if f.material_index in k], context='FACES'); q.to_mesh(b.data); q.free()
base_person = lambda n, *a, _p=base_person, **k: (lambda r: (n == F12 and plain(r[1]), r)[1])(_p(n, *a, **({'sat': .25, **k} if n == M12 else k)))
import scenes5 as _5; _5.base_person = base_person
night = lambda: nightroom(.45)
def mood(arm, *S):
    """Facial states in turn: S = (frame, {bone: (up, towards own side)}) in metres."""
    sc().frame_set(0); bpy.context.view_layer.update(); W = lambda b: (arm.matrix_world @ arm.pose.bones['Bip01 '+b].matrix).copy(); side = (W('LMouthCorner').translation-W('RMouthCorner').translation).normalized()
    for b in sorted({b for _, d in S for b in d}):
        n = f'pose.bones["Bip01 {b}"]'; [K.channels(arm).remove(c) for c in list(K.channels(arm)) if n in c.data_path]; pb = arm.pose.bones['Bip01 '+b]; base = pb.matrix_basis.copy(); M0 = W(b); L = []
        for f, d in S: u, o = d.get(b, (0, 0)); M = M0.copy(); M.translation += Vector((0, 0, 1))*u+side*(1 if b[0] == 'L' else -1 if b[0] == 'R' else 0)*o; pb.matrix = arm.matrix_world.inverted() @ M; bpy.context.view_layer.update(); L.append((f, pb.location.copy())); pb.matrix_basis = base
        for f, l in L: pb.location = l; pb.keyframe_insert('location', frame=f)
both = lambda **k: {s+b: v for b, v in k.items() for s in 'LR'}
CALM = {**both(MouthCorner=(.0120, .0072), Cheek=(.0062, .0015), EyeBlinkBottom=(.0014, 0), InnerEyebrow=(.0068, .0012), OuterEyebrow=(.0030, 0), EyeBlinkTop=(.0010, 0)), 'MMiddleEyebrow': (.0055, 0)}
PUZZLED = {'RInnerEyebrow': (-.0012, -.0020), 'LInnerEyebrow': (.0070, -.0008), 'MMiddleEyebrow': (.0025, 0), 'LOuterEyebrow': (.0085, 0), 'ROuterEyebrow': (.0006, 0), 'MBottomLip': (-.0028, 0), **both(MouthBottom=(-.0016, 0), MouthCorner=(-.0022, -.0010), EyeBlinkTop=(.0012, 0))}
def q_phone():
    """The account on her phone: straight in on the balance."""
    arm, e = texter(F12, 'f_cell_phone_textmessage', 'bank12', 46, night, 0, 0, 5); area((.2, -1.6, 1.3), (0, -.6, 0), .8, 60, (1, .66, .36)); [box(1.6, .02, .01, emit('fs', (1, .62, .30), 3), (x, y, .004), (0, 0, .5)) for x, y in ((-.5, -.9), (.6, -1.5))]; onscreen(e, [(0, .30, -.04, -.04, .030), (14, .235, -.02, -.02, .030), (44, .215, -.01, -.01, .030)])
def q_face():
    """Relaxed, then confused."""
    arm, e = texter(F12, 'f_cell_phone_textmessage', 'bank12', 56, night, 0, 0, 4); mood(arm, (9, CALM), (20, PUZZLED)); area((-1.3, -1.6, 2.1), (0, -.1, 1.5), .8, 34, (1, .82, .62)); area((1.4, -.9, 1.9), (0, -.1, 1.5), .6, 20, (.60, .72, 1)); area((.05, -.62, 1.10), (0, -.1, 1.5), .15, 2.0, (.86, .92, 1)).visible_glossy = False; recam([(0, (-.40, -1.30, 1.52), (.0, -.1, 1.50), (0, -.1, 1.52)), (54, (-.22, -.98, 1.53), (.0, -.1, 1.525), (0, -.1, 1.52))], 38, 2.0, exposure=.55)
def q_desk(): night_scene('lock12', 42, [(0, (.17, -.37, .31), (.0, .015, .0), (0, .02, .009)), (66, (.03, -.30, .29), (.0, .015, .0), (0, .02, .009))])
def q_tv():
    """The forgotten subscription: a television playing to an empty room."""
    pent(); [setattr(o, 'hide_render', True) for o in D.objects if o.type == 'MESH' and abs(o.location.y-.3) < 1e-3 and o.location.z > 1.9]; c = (.12, 2.0, 1.42); box(1.98, .05, 1.14, mat('bz', (.008, .008, .009), .2), c, bev=.008); plane(1.92, 1.08, imgmat('tv', TX+'tv12.png', .2, 1.9), (c[0], c[1]-.0265, c[2]), (pi/2, 0, 0)); box(2.3, .42, .42, wood('tvs', (.05, .03, .02), .35), (c[0], 2.05, .30), bev=.01); box(2.32, .43, .012, gold(.25), (c[0], 2.05, .515), bev=.003); [box(.05, .05, .4, D.materials['bz'], (c[0]+x, 2.05, .70)) for x in (-.5, .5)]; area((c[0], 1.8, 1.4), (0, 0, .5), 1.6, 26, (1, .70, .62)).visible_glossy = False
    for o in D.objects: o.type == 'LIGHT' and o.data.type == 'SUN' and setattr(o.data, 'energy', 1.2)
    recam([(0, (-.62, -3.7, 1.30), (.12, 1.6, 1.20), (.1, 2, 1.4)), (62, (-.18, -2.7, 1.30), (.12, 1.6, 1.26), (.1, 2, 1.4))], 30, 3.2, 'linear', exposure=.15)
def q_food():
    """Dinner by app: the fee is right there."""
    arm, e = texter(M12, 'm_cell_phone_textmessage', 'food12', 42, home, -.2, 0, 4); onscreen(e, [(0, .32, .05, -.05, .026), (12, .235, .02, -.02, .026), (40, .215, .01, -.01, .026)])
def q_coffee():
    """One more latte: the card taps the terminal."""
    world('lobby', .20, .8, bg=(.022, .014, .009)); w = wood('cw', (.075, .042, .025), .4, (14, 14, 1)); box(8, .1, 4, w, (0, 2.6, 1.5)); box(3.0, .75, .05, marble(), (0, .16, .925), bev=.006); g = gold(.25); led = emit('cl', (1, .66, .34), 8); [box(2.8, .24, .03, w, (0, 2.42, z)) for z in (1.25, 1.62)]; [box(2.8, .02, .012, led, (0, 2.31, z-.02)) for z in (1.25, 1.62)]; q = random.Random(3)
    for z in (1.265, 1.635):
        for i in range(17): h = q.uniform(.12, .24); lathe([(0, 0), (.045, 0), (.045, h*.7), (.02, h*.85), (.02, h), (0, h)], (g, mat('j1', (.05, .03, .02), .3), mat('j2', (.45, .38, .28), .5))[q.randrange(3)], 24, (-1.25+i*.155, 2.42, z))
    for x in (-.75, -.1, .55): lathe([(.10*sin(pi*i/16), .10-.10*cos(pi*i/16)) for i in range(17)], emit('cg', (1, .66, .36), 6), 32, (x, 1.7, 1.52)); lathe([(.004, .1), (.004, 1.4)], g, 12, (x, 1.7, 1.6))
    c = (-.105, .06, .95); lathe([(0, 0), (.085, .003), (.088, .012), (.05, .006), (0, .006)], mat('sau', (.75, .73, .70), .2, coat=.6), 64, c); lathe([(0, .008), (.032, .008), (.050, .040), (.054, .078), (.050, .078), (.046, .042), (.028, .016), (0, .016)], D.materials['sau'], 64, c); lathe([(0, .069), (.0495, .069)], mat('lat', (.36, .17, .07), .35, coat=.4), 64, c); lathe([(0, .0697), (.024, .0697)], mat('foam', (.80, .68, .52), .6), 48, c)
    T = empty((.055, .115, .955), (rad(28), 0, rad(-8))); under(T, [box(.098, .155, .032, mat('tm', (.018, .018, .020), .3, coat=.4), (0, 0, .016), bev=.008, seg=4), plane(.084, .067, imgmat('ts', TX+'term12.png', .2, 1.7), (0, .032, .0325))]+[box(.019, .011, .005, mat('tk', (.10, .10, .105), .5), (-.026+.026*i, -.018-.017*j, .033), bev=.002) for i in range(3) for j in range(3)])
    arm, b, r = base_person(M12, 'm_idle_breathe_01', (.04, -.47, 0), pi, 5); free(arm, 'R'); cd = empty(); under(cd, [box(.054, .086, .0012, mat('cc', (.80, .55, .24), .28, .8, coat=.5), (0, 0, 0), bev=.0005), box(.009, .012, .0016, g, (0, .024, 0), bev=.0003), box(.040, .003, .0015, g, (0, -.026, 0), bev=0)])
    for f in range(-2, 48, 2):
        u = ez((f-2)/12); w0 = Vector((.26, -.24, 1.20)).lerp(Vector((.105, -.085, 1.095)), u)+Vector((0, 0, .004*sin(f*.3))); B = reach(arm, 'R', w0, (-.40, .86, -.30), (-.30, -.25, -.92), (.8, -.3, -.5), ((.62, .55, .3), (.70, .65, .35), (.85, .75, .4), (.95, .85, .4)), (.35, .3, .2), frame=f); t = B('Finger12')*.5+B('Finger02')*.5; os.environ.get('DBG') and print('DBG', f, tuple(round(q, 2) for q in w0), tuple(round(q, 2) for q in t), tuple(round(q, 2) for q in B('UpperArm'))); d = Vector((-.40, .80, -.42)).normalized(); x = d.cross(Vector((0, 0, 1))).normalized(); n = x.cross(d); cd.rotation_mode = 'QUATERNION'; cd.matrix_world = Matrix.Translation(t+d*.034) @ Matrix((x, d, n)).transposed().to_4x4(); cd.keyframe_insert('location', frame=f); cd.keyframe_insert('rotation_quaternion', frame=f)
    area((-.8, -.3, 1.9), (0, .1, 1), .6, 26, (1, .82, .60)).visible_glossy = False; area((.8, .7, 1.7), (0, .1, 1), .4, 20, (1, .74, .48), 1).visible_glossy = False; camera([(0, (-.40, -.50, 1.30), (.025, .08, 1.055), (.03, .08, 1.0)), (40, (-.31, -.42, 1.25), (.025, .08, 1.045), (.04, .08, 1.0))], 38, 2.6); quality(exposure=.5)
def lapset(scr, cam, k=1.6, look=.4, room=home, who=F12):
    """Laptop seen past the shoulder."""
    room(); desk(m=dkw()); chair((0, .10, 0)); arm, b, r = base_person(who, 'm_sit_table_breathe_01' if who == M12 else 'f_sit_table_breathe_01', (0, .05, 0), 0, 5); e, P = laptop((0, -.54, .745), 0, scr, k); P.rotation_euler[0] = rad(108); free(arm, 'L'); free(arm, 'R'); reach(arm, 'L', (.27, -.34, .787), (-.75, -.66, -.05), (0, 0, -1), (.7, .3, -.4), (.3, .35, .25), .1, frame=0)
    for f in range(-2, 60, 4): c = .22*math.exp(-((f-14)/2.5)**2); reach(arm, 'R', (-.06+.010*sin(f*.11), -.335+.006*sin(f*.17), .792), (.18, -.97, -.12), (0, 0, -1), (-.8, .35, -.5), ((.35+c, .35, .2), (.40, .4, .25), (.45, .45, .3), (.5, .5, .3)), .12, frame=f)
    cup((-.33, -.60, .745)); camera(cam, 40, 2.6); sc().camera.data.clip_start = .15; quality(exposure=look); return arm
def q_buy():
    """Late, tired, one click."""
    lapset('cart12', [(0, (-.62, .10, 1.36), (.0, -.62, .92), (0, -.68, .90)), (40, (-.50, -.02, 1.29), (.0, -.64, .92), (0, -.68, .90))], 1.5, .1, home, M12); lamp((.62, -.74, .745), 14, -1)
def q_shock():
    """The total lands."""
    nightroom(.35); desk(m=dkw()); chair((0, .05, 0)); arm, b, r = base_person(F12, 'f_sit_table_breathe_01', (0, 0, 0), 0, 5); nod(arm, 'Head', (1, 0, 0), rad(9)); face(arm, 4, 12, [(b, u*1.25, o) for b, u, o in BROWS]); lamp((.60, -.36, .745), 24, -1); e, P = laptop((-.02, -.52, .745), 0, 'spend12', 1.1); P.rotation_euler[0] = rad(106); area((0, -.60, .98), (0, -.05, 1.25), .25, 3.4, (1, .84, .66)); area((1.4, -1.6, 1.9), (0, 0, 1.25), .6, 18, (1, .80, .58)); area((-1.8, .9, 2.4), (0, 0, 1.3), .8, 30, (.55, .66, 1)); camera([(0, (.36, -1.34, 1.27), (.0, -.12, 1.16), (0, -.12, 1.25)), (44, (.22, -1.02, 1.28), (.0, -.12, 1.20), (0, -.12, 1.25))], 36, 2.2); quality(exposure=.55)
def q_review(): lapset('spend12', [(0, (.46, .34, 1.30), (.0, -.66, .92), (0, -.68, .90)), (54, (.26, .12, 1.22), (.0, -.66, .91), (0, -.68, .90))], 1.5, .4)
def q_mark():
    """Highlighter over what has to go."""
    hl = mat('hlt', (.95, .66, .12), .5); writing(F12, 'f_sit_table_breathe_01', reveal('cp', 'cutA', 'cutB', .50, .62, [(0, .12), (3, .14), (22, .92), (34, .95)]), 'week', [(0, .16, .555), (3, .16, .555), (22, .90, .555), (38, .96, .53)], [(0, (.10, -.17, 1.03), (-.085, -.385, .765), (-.095, -.39, .765)), (38, (.03, -.19, .985), (-.092, -.385, .765), (-.095, -.39, .765))], 46, 2.6, table=dkw(), jit=0, tipmat=hl)
def q_office():
    """In control: a warm office at dusk opens up around her."""
    home(); desk(m=dkw()); chair((0, .05, 0)); arm, b, r = base_person(F12, 'f_sit_table_breathe_01', (0, 0, 0), 0, 5); mood(arm, (0, CALM)); e, P = laptop((.18, -.56, .745), rad(-12), 'spend12', 1.0); P.rotation_euler[0] = rad(4); notebook((-.20, -.52, .746), pi+rad(-6)); cup((.44, -.50, .745)); gltf('DiffuseTransmissionPlant', (1.35, .9, 0), .4, 1.1); lamp((-.66, -.40, .745), 14, 1); area((-1.6, -1.8, 2.2), (0, -.1, 1.1), 1.2, 46, (1, .82, .60)); camera([(0, (-.30, -1.62, 1.28), (.0, -.05, 1.10), (0, -.1, 1.2)), (44, (-.10, -2.25, 1.32), (.0, -.05, 1.13), (0, -.1, 1.2))], 34, 2.8); quality(exposure=.45)
SHOTS6 = {k: v for k, v in globals().items() if k[:2] == 'q_'}
