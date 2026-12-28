"""Video 6 (18 s): A Bigger Paycheck Doesn't Make You Rich. Built on scenes.py, scenes2.py and scenes3.py."""
import math, __main__ as Z; from __main__ import *
from scenes2 import phone, pocket
from scenes3 import cardmat
HERO = os.environ.get('HERO', 'Business_Male_05'); base_person = lambda n, *a, _p=base_person, **k: _p(n, *a, **({'sat': .25, **k} if n == HERO else k))      # one lead throughout, shirt colour toned down
ez = lambda k: (lambda q: q*q*(3-2*q))(max(0, min(1, k)))
def pop(o, f, big=1.07): key(o, 'scale', [(f-1, (.001,)*3), (f, (.6,)*3), (f+4, (big,)*3), (f+7, (1,)*3)])
def grin(arm, f0, f1, k=1):
    """The corners of the mouth go up and out, the cheeks lift, the lower lids rise a touch."""
    from mathutils import Matrix as M4
    for b, up, out in (('RMouthCorner', .0072, .0052), ('LMouthCorner', .0072, .0052), ('RCheek', .0040, .0010), ('LCheek', .0040, .0010), ('REyeBlinkBottom', .0012, 0), ('LEyeBlinkBottom', .0012, 0), ('MUpperLip', .0012, 0), ('RInnerEyebrow', .0036, 0), ('LInnerEyebrow', .0036, 0), ('MMiddleEyebrow', .0030, 0), ('ROuterEyebrow', .0022, 0), ('LOuterEyebrow', .0022, 0)):
        n = f'pose.bones["Bip01 {b}"]'; [K.channels(arm).remove(c) for c in list(K.channels(arm)) if n in c.data_path]; pb = arm.pose.bones['Bip01 '+b]; sc().frame_set(0); bpy.context.view_layer.update(); hd = arm.matrix_world @ arm.pose.bones['Bip01 Head'].matrix; M = arm.matrix_world @ pb.matrix; base = pb.matrix_basis.copy(); mid = hd.translation; side = (arm.matrix_world @ arm.pose.bones['Bip01 LMouthCorner'].matrix).translation-(arm.matrix_world @ arm.pose.bones['Bip01 RMouthCorner'].matrix).translation if b == 'RMouthCorner' else grin.side
        if b == 'RMouthCorner': grin.side = side.normalized()
        s = grin.side*(1 if b[0] == 'L' else -1 if b[0] == 'R' else 0); T = M.copy(); T.translation += (Vector((0, 0, 1))*up+s*out)*k; pb.matrix = arm.matrix_world.inverted() @ T; bpy.context.view_layer.update(); L1 = pb.location.copy(); L0 = base.translation.copy(); pb.matrix_basis = base
        for f, l in ((f0, L0), (f1, L1)): pb.location = l; pb.keyframe_insert('location', frame=f)
def b_raise():
    """Lobby, phone in hand: the salary notification springs up, the smile follows."""
    lobby(); [setattr(o, 'hide_render', True) for o in D.objects if o.type == 'ARMATURE' or (o.type == 'MESH' and o.find_armature())]; arm, b, r = base_person(HERO, 'm_cell_phone_textmessage', (0, 4.6, 0), 0, 60); e, a = phone(); nod(arm, 'Head', (1, 0, 0), rad(-5)); bpy.context.view_layer.update(); pocket(arm, e, 94); grin(arm, 9, 24, 1.35)
    c = empty((.10, 3.98, 1.235), (rad(-3), 0, rad(-7))); under(c, [box(.352, .009, .214, gold(.25), (0, .006, 0), bev=.005, seg=3), plane(.345, .207, cardmat('raise', .95), (0, -.0005, 0), (pi/2, 0, 0))]); key(c, 'scale', [(-1, (.78,)*3), (0, (.84,)*3), (5, (1.08,)*3), (9, (1,)*3)]); key(c, 'location', [(-1, (.05, 4.06, 1.22)), (5, (.105, 3.98, 1.24)), (9, (.105, 3.98, 1.232)), (90, (.105, 3.98, 1.246))])
    area((-1.4, 2.9, 2.3), (0, 4.5, 1.55), .8, 55, (1, .86, .68)); area((1.6, 3.4, 1.9), (0, 4.5, 1.5), .6, 24, (.90, .94, 1)); area((.02, 4.05, 1.15), (0, 4.4, 1.6), .15, 1.0, (.7, 1, .82)).visible_glossy = False
    recam([(0, (-.46, 2.62, 1.50), (.07, 4.5, 1.40), (0, 4.45, 1.5)), (22, (-.29, 3.00, 1.52), (.115, 4.5, 1.425), (0, 4.45, 1.5)), (92, (-.14, 3.06, 1.53), (.115, 4.5, 1.43), (0, 4.45, 1.5))], 34, 2.4, exposure=.12)
def b_bills():
    """Three new bills land on a dark marble desk."""
    world('lobby', .15, .8, bg=(.01, .008, .006)); box(3, 3, .05, marble('mb', (.012, .012, .013), (.42, .31, .16), .12), (0, 0, -.025)); m = [imgmat(f'sl{i}', TX+f'slip{i}.png', .6) for i in range(3)]
    for i, (x, y, a) in enumerate(((-.040, .034, 13), (.046, .010, -9), (-.004, -.030, 3))):
        p = plane(.140, .0933, m[i], (0, 0, 0)); f = [-4, 8, 19][i]; key(p, 'location', [(f, (x+.03, y+.26, .10)), (f+6, (x+.004, y, .010+.002*i)), (f+8, (x, y, .001+.0012*i))]); key(p, 'rotation_euler', [(f, (rad(-24), rad(16), rad(a+38))), (f+6, (rad(-2), 0, rad(a+3))), (f+8, (0, 0, rad(a)))])
    area((-.5, .5, .8), (0, 0, 0), .4, 9, (1, .82, .60)); area((.5, -.3, .7), (0, 0, 0), .35, 4, (1, .90, .80)); camera([(0, (.03, -.20, .47), (0, .0, 0), (0, 0, 0)), (44, (-.02, -.17, .42), (0, .0, 0), (0, 0, 0))], 40, 5); quality(exposure=.45); s = sc().render; s.use_border = True; s.use_crop_to_border = False; s.border_min_x, s.border_max_x, s.border_min_y, s.border_max_y = 0, 1, .24, .76
def b_buy():
    """Showroom: the buyer and the dealer beside a new black car marked SOLD."""
    world('lobby', .22, .8, bg=(.010, .009, .010)); fl = mat('sfl', (.016, .015, .015), .10, coat=.6, coatr=.05); obj('f', [(-14, -14, 0), (14, -14, 0), (14, 14, 0), (-14, 14, 0)], [(0, 1, 2, 3)], fl); w = wood('swl', (.060, .034, .020), .4, (14, 14, 1)); box(20, .2, 5, w, (0, 6.2, 2.5)); g = gold(.25); led = emit('sled', (1, .74, .46), 7); [box(.05, .06, 4.6, led, (x, 6.06, 2.4)) for x in (-5.4, -3.6, -1.8, 0, 1.8, 3.6, 5.4)]; box(20, .5, .1, g, (0, 6.0, 4.75))
    for R, y in ((2.5, 1.6), (1.7, 1.6)): lathe([(R, 0), (R+.09, 0), (R+.09, .07), (R, .07)], led, 128, (.6, y, 3.5))
    car((.75, 1.6, 0), rad(24)); base_person(HERO, 'm_idle_breathe_01', (-1.12, -.85, 0), rad(56), 10); base_person('Business_Female_04', 'f_idle_breathe_01', (-.30, -.42, 0), rad(-70), 25)
    e = empty((.72, -1.25, 0), (0, 0, rad(-4))); under(e, [lathe([(0, 0), (.16, 0), (.16, .02), (.02, .03), (.016, .95)], g, 48), box(.46, .025, .26, g, (0, 0, 1.06), (rad(-12), 0, 0), .006), box(.44, .028, .24, mat('sd', (.010, .010, .011), .3, coat=.4), (0, -.002, 1.06), (rad(-12), 0, 0), .004), text('SOLD', .125, emit('sw', (1, .74, .40), 1.6), (0, -.019, 1.058), (rad(78), 0, 0), FT+'interb.ttf', .002)])
    area((.6, 1.6, 3.4), (.6, 1.6, 0), 3.4, 330, (1, .90, .76)); area((-3.4, -2.6, 2.4), (-.9, -.3, 1.3), 1.0, 130, (1, .82, .60)); area((3.6, -2.8, 2.0), (.6, .6, .7), 1.2, 110, (1, .90, .80)); area((-2.6, 3.6, 2.6), (-.9, -.3, 1.4), 1, 130, (1, .76, .50))
    camera([(0, (-.75, -5.5, 1.16), (.02, 0, 1.18), (-.6, -.6, 1.2)), (66, (.05, -5.1, 1.10), (.04, 0, 1.16), (-.6, -.6, 1.2))], 26, 3.2); quality(exposure=.5)
def b_shop():
    """Boutique: shopping bags in hand."""
    boutique(0); world('lobby', .25, .8, bg=(.01, .008, .006)); obj('f', [(-6, -5, 0), (6, -5, 0), (6, 5, 0), (-6, 5, 0)], [(0, 1, 2, 3)], mat('bfl', (.030, .024, .020), .14, coat=.5)); arm, b, r = base_person(HERO, 'm_walk_neutral_01', (-.35, 1.7, 0), rad(38), 6, folder='xy')
    pw = mat('paperw2', (.70, .64, .55), .5); pb = mat('paperb2', (.014, .014, .015), .35)
    for f in range(-2, 40, 2):
        sc().frame_set(f)
        for s, m in (('R', pw), ('L', pb)):
            h = (arm.matrix_world @ arm.pose.bones[f'Bip01 {s} Finger1'].matrix).translation.copy(); e = D.objects.get('bag'+s)
            if not e: e = shopbag(.34, .38, .13, m, h, 0); e = e if isinstance(e, bpy.types.Object) else e[0]; e.name = 'bag'+s
            e.location = h+Vector((0, 0, -.50)); e.rotation_euler = (0, rad(3)*sin(f*.25), rad(28)); e.keyframe_insert('location', frame=f); e.keyframe_insert('rotation_euler', frame=f)
    area((-1.4, -1.6, 2.6), (.4, 1.5, 1.2), 1.0, 150, (1, .84, .64)); camera([(0, (-.75, -2.0, 1.22), (.25, 1.8, 1.24), (.6, 1.5, 1.3)), (38, (-.55, -1.9, 1.24), (.72, 1.8, 1.24), (.3, 1.5, 1.3))], 30, 2.2); quality(exposure=.45)
def b_home():
    """The new apartment: designer sofas, marble, skyline."""
    pent()
    for o in list(D.objects):
        if o.type == 'MESH' and abs(o.location.y-.3) < 1e-3 and o.location.z > 1.9: o.hide_render = True
    recam([(0, (-2.7, -2.5, 1.18), (.35, .75, .98), (0, .4, .7)), (66, (-1.5, -2.95, 1.30), (.30, .85, 1.02), (0, .4, .7))], 25, 4, 'linear', exposure=.55)
def b_bars():
    """Dashboard: income and expenses grow together, savings stay flat. Heights to scale."""
    world('night', .10, .8, bg=(.012, .008, .006)); obj('f', [(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], [(0, 1, 2, 3)], mat('fl', (.010, .009, .009), .14, coat=.5, coatr=.07)); bokeh(60, ((-5, 5), (6, 9), (.3, 5)), 12, (.04, .10), 2.2, ((1, .50, .16), (1, .64, .28), (1, .78, .48)))
    dw = cardmat('dashwall', .9); dw.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .85; dw.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0; dw.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 0; plane(2.30, 1.50, dw, (0, .42, .79), (pi/2, 0, 0)); u = 1.02/6500; w = .40; F = FT+'interb.ttf'; g = gold(.2); wt = emit('wt', (.96, .92, .84), 1.05); gd = emit('gd', (1, .62, .22), 1.25); rd = emit('rd', (1, .10, .04), 1.5); pl = mat('plt', (.010, .010, .011), .35, .3, coat=.4)
    B = ((-.62, 'INCOME', 5000, 6500, mat('go', (.95, .66, .30), .20, 1), gd, 50), (0, 'EXPENSES', 4800, 6280, mat('rx', (.34, .035, .022), .26, .5, coat=.6, coatr=.08), rd, 50), (.62, 'SAVINGS', 200, 220, mat('sv', (.80, .78, .72), .22, 1), wt, 10))
    for x, n, v0, v1, m, tm, st in B:
        b = box(w, w, 1, m, (x, 0, .5), bev=.0); b.modifiers.clear(); q0 = v0*u; T = {}; NB = empty((x, -.05, 0)); f0 = 16 if n == 'INCOME' else 26
        for f in range(-1, 122):
            v = v0+(v1-v0)*ez((f-f0)/54); h = v*u*ez((f+9)/16); b.scale.z = max(h, .004); b.location.z = max(h, .004)/2; b.keyframe_insert('scale', frame=f); b.keyframe_insert('location', frame=f); NB.location.z = h+.075; NB.keyframe_insert('location', frame=f); T.setdefault(v1 if f >= f0+54 else min(v1, round(v/st)*st), []).append(f)
        for v, fs in T.items():
            t = text(f'${v:,}', .150, tm, (0, 0, 0), (pi/2, 0, 0), F, .004); t.parent = NB; t.matrix_parent_inverse.identity()
            for f, hid in ((-2, True), (fs[0], False), (fs[-1]+1, True)): t.hide_render = hid; t.keyframe_insert('hide_render', frame=f)
        e = empty((x, -.98, .062)); under(e, [box(.532, .016, .122, g, (0, .006, 0), bev=.006), box(.52, .018, .110, pl, (0, 0, 0), bev=.006), text(n, .072, wt, (0, -.013, 0), (pi/2, 0, 0), F, .0015)])
    k = empty((.62, -.05, .36)); under(k, [text('+$20', .20, wt, (0, 0, 0), (pi/2, 0, 0), F, .004)]); pop(k, 80)
    area((-2.6, -2.4, 3.2), (0, 0, .5), 1.4, 70, (1, .80, .55)); area((2.8, -1.2, 2.4), (0, 0, .6), .5, 50, (1, .70, .40), 2.6); area((0, -5.2, 1.5), (0, 0, .4), 4.0, 60, (1, .90, .76), 1.8)
    camera([(0, (-1.00, -4.9, 1.10), (0, 0, .52), (0, -.2, .5)), (72, (-.10, -4.5, 1.06), (.0, 0, .52), (0, -.2, .5)), (120, (.40, -3.95, 1.0), (.17, 0, .44), (.4, -.2, .3))], 41, 2.4); quality(exposure=.45)
WS = [(0, .64, .465), (3, .66, .465), (20, .82, .455), (30, .84, .44), (44, .92, .42)]; RV = lambda: reveal('kp', 'extraA', 'extraB', .30, .53, [(0, .60), (3, .62), (20, .84), (26, .90)])
def _tone():
    """writing() poses its own cast member: give it the toned shirt and eyes on the page."""
    def p(*a, **k): o = base_person(*a, **k); nod(o[0], 'Head', (1, 0, 0), rad(15)); nod(o[0], 'Head', (0, 0, 1), rad(-16)); return o
    Z.base_person = p
def b_plan():
    """Minimal desk, morning light: he plans the month by hand."""
    _tone(); writing(HERO, 'm_sit_table_breathe_01', RV(), 'week', WS, [(0, (-1.25, -2.15, 1.42), (-.02, -.18, 1.02), (0, -.1, 1.2)), (46, (-.78, -2.05, 1.36), (-.02, -.18, 1.02), (0, -.1, 1.2))], 34, 3.0, table=dkw(), jit=.0014, look=.34, extra=lambda: area((-1.3, -1.5, 1.9), (0, -.1, 1.2), .9, 60, (1, .88, .74)))
def b_write():
    _tone(); writing(HERO, 'm_sit_table_breathe_01', RV(), 'week', WS, [(0, (.10, -.17, 1.03), (-.085, -.40, .765), (-.095, -.40, .765)), (42, (.03, -.19, .985), (-.092, -.40, .765), (-.095, -.40, .765))], 46, 2.6, table=dkw(), jit=.0014)
def b_ring():
    """The raise as a ring of four real segments: savings, investing, goals, fun."""
    world('night', .10, .8, bg=(.012, .008, .006)); obj('f', [(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], [(0, 1, 2, 3)], mat('fl', (.010, .009, .009), .14, coat=.5, coatr=.07)); bokeh(60, ((-5, 5), (6, 9), (.3, 5)), 12, (.04, .10), 2.2, ((1, .50, .16), (1, .64, .28), (1, .78, .48))); F = FT+'interb.ttf'; wt = emit('wt', (.96, .92, .84), 1.05); gd = emit('gd', (1, .62, .22), 1.25)
    a = 90; M = (mat('r0', (.95, .62, .25), .18, 1), mat('r1', (.66, .34, .10), .22, 1), mat('r2', (.88, .84, .76), .20, 1), mat('r3', (.10, .10, .11), .25, .8, coat=.5))
    for i, (n, v, m) in enumerate(zip(('SAVINGS', 'INVESTING', 'GOALS', 'FUN'), (600, 400, 300, 200), M)):
        d = 360*v/1500; A = [rad(a-1.6-(d-3.2)*j/40) for j in range(41)]; a -= d; p = prism([(.50*cos(t), .50*sin(t)) for t in A]+[(.315*cos(t), .315*sin(t)) for t in A[::-1]], .13, m, (0, 0, 0), bev=.010); mid = (A[0]+A[-1])/2; e = empty((0, 0, .92), (pi/2, 0, 0)); under(e, [p]); f = 2+i*4; key(e, 'scale', [(f-1, (.001,)*3), (f, (.5,)*3), (f+6, (1.05,)*3), (f+9, (1,)*3)])
    c = empty((0, -.05, .92)); under(c, [text('+$1,500', .145, gd, (0, 0, .02), (pi/2, 0, 0), F, .004), text('A MONTH', .062, wt, (0, 0, -.10), (pi/2, 0, 0), F, .002)]); pop(c, 0)
    for i, (n, v, m, x, z) in enumerate((('SAVINGS', '$600', gd, -.36, .27), ('INVESTING', '$400', gd, .36, .27), ('GOALS', '$300', wt, -.36, .105), ('FUN', '$200', wt, .36, .105))): e = empty((x, -.42, z)); under(e, [box(.66, .016, .138, gold(.2), (0, .006, 0), bev=.006), box(.65, .018, .128, mat('plt', (.010, .010, .011), .35, .3, coat=.4), (0, 0, 0), bev=.006), text(n, .060, wt, (-.115, -.013, 0), (pi/2, 0, 0), F, .0015), text(v, .078, m, (.215, -.013, 0), (pi/2, 0, 0), F, .0015)]); pop(e, 8+i*4, 1.04)
    area((-2.4, -2.6, 2.8), (0, 0, .8), 1.2, 95, (1, .82, .56)); area((2.6, -1.4, 2.2), (0, 0, .9), .6, 60, (1, .72, .42), 2.4); area((0, -5.2, 1.5), (0, 0, .7), 4.0, 70, (1, .90, .76), 1.8); camera([(0, (-.95, -4.3, 1.02), (0, 0, .70), (0, -.2, .8)), (52, (.42, -3.95, .92), (0, 0, .70), (0, -.2, .8))], 40, 2.6); quality(exposure=.45)
def b_sun():
    """The sun climbs over the city."""
    world('sunrise', .55, 1.6, bg=(1.0, .46, .17), bgtop=((.17, .22, .44), .60)); r = next(n for n in sc().world.node_tree.nodes if n.type == 'VALTORGB').color_ramp; e = r.elements.new(.10); e.color = (1.0, .56, .26, 1); e = r.elements.new(.28); e.color = (.68, .43, .40, 1); clouds(.8, (1.0, .60, .36)); downtown(citymat('dawn', .06, (.95, .44, .18), .00075, 1.4), 4, night=False, peak=(-90, 380), hmax=250)
    for R, k, c, p in ((62, 12, (1, .74, .42), 1.2), (420, .6, (1, .55, .2), 3)): s = sunball((600, 2400+R*.1, 160), R, k, c, p); key(s, 'location', [(0, (600, 2400+R*.1, 170)), (60, (600, 2400+R*.1, 420))])
    sun((rad(81), 0, rad(176)), 8, (1, .60, .32), .03); camera([(0, (30, -300, 165), (20, 330, 165), None), (58, (10, -215, 200), (20, 330, 172), None)], 31, None, 'linear'); quality(exposure=.25)
SHOTS4 = {k: v for k, v in globals().items() if k.startswith('b_')}
