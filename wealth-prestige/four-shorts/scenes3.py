"""Video 5 (18 s): Looking Rich Can Cost You Your Freedom. Built on scenes.py and scenes2.py."""
import math, __main__ as Z; from __main__ import *
import scenes2 as Y; from scenes2 import phone
def street():
    world('night', .5, 2.2, bg=(.010, .009, .014), bgtop=((.002, .002, .006), .5)); city(citymat('night', .20, (.030, .020, .018), .0036, 1.3), 3, 240, 70, 460, (.12, pi-.12), 170, gap=(-14, 12)); obj('road', [(-90, -30, 0), (90, -30, 0), (90, 420, 0), (-90, 420, 0)], [(0, 1, 2, 3)], wet()); car((0, 0, 0), 0)
    bokeh(70, ((-12, 12), (25, 150), (.6, 7)), 5, (.10, .24), 45, ((1, .55, .22), (1, .75, .45), (1, .85, .65), (1, .30, .12)))
    area((0, -.3, 3.4), (0, -.5, .5), 4.2, 520, (1, .88, .72), 1.0); area((-4.2, -2.6, 1.3), (0, -1, .6), .6, 230, (1, .76, .50), 5.0); area((3.8, 2.6, 2.0), (0, .3, .9), .6, 170, (.80, .86, 1), 4); area((-2.6, 4.2, 2.6), (0, 0, 1.1), 3.0, 190, (1, .74, .46), .8)
def w_car():
    """Low hero shot: wet street, headlights on."""
    street(); camera([(0, (-2.75, -5.35, .62), (.10, -.6, 1.02), (-.5, -1.9, .7)), (48, (-1.70, -5.05, .50), (.06, -.6, .98), (-.3, -1.9, .7))], 27, .9); quality(exposure=.55)
def cardmat(im, k):
    m = imgmat('m'+im, TX+im+'.png', .18, k, .3); return m
def w_pay():
    """The payment card springs up beside the car."""
    street(); e = empty((-1.12, -2.85, .98), (rad(4), 0, rad(-15))); rim = box(1.33, .030, .866, gold(.25), (0, .020, 0), bev=.014, seg=3); bk = box(1.31, .036, .846, mat('cb', (.012, .012, .014), .3, .3), (0, .014, 0), bev=.012); p = plane(1.27, .813, cardmat('pay', 1.15), (0, -.0055, 0), (pi/2, 0, 0)); under(e, [rim, bk, p])
    key(e, 'scale', [(-1, (.55, .55, .55)), (0, (.62,)*3), (4, (1.08,)*3), (7, (.985,)*3), (10, (1,)*3)]); area((-1.2, -4.2, 2.4), (-.9, -2.7, .9), .5, 14, (1, .85, .65)); camera([(0, (-1.55, -7.3, 1.02), (-.42, 0, 1.02), (-1.1, -2.85, .9)), (42, (-1.35, -6.6, .98), (-.46, 0, 1.02), (-1.1, -2.85, .9))], 31, 1.1); quality(exposure=.5)
def night_desk():
    world('lobby', .12, .8, bg=(.010, .007, .005)); d = wood('dkd', (.045, .026, .016), .24); box(2.6, 1.4, .05, d, (0, 0, -.025), bev=.006); box(6, .1, 3, mat('bw', (.022, .017, .013), .7), (0, 3.2, 0)); bokeh(46, ((-2.2, 2.2), (1.9, 3.0), (-.3, 1.5)), 8, (.018, .045), 9, ((1, .55, .2), (1, .72, .38), (1, .85, .62)))
    area((-.7, .35, .75), (0, 0, 0), .5, 11, (1, .72, .42), .12); area((.6, .5, .6), (0, 0, 0), .3, 6, (1, .80, .56), .8); area((0, -.6, .9), (0, 0, 0), .5, 2.2, (.8, .88, 1), .5)
def carkey(loc, rz):
    """Key fob: gloss black shell, gold band, soft buttons, leather strap on a ring."""
    e = empty(loc, (0, 0, rz)); bl = mat('kb', (.006, .006, .007), .10, .2, coat=1, coatr=.02); g = gold(.16); ru = mat('kr', (.030, .030, .032), .6); st = mat('kst', (.55, .55, .56), .22, 1); ls = bump(mat('kl', (.030, .014, .008), .5), 700, .3)
    prof = [(.0175*(1-.16*((i/12)*2-1)**2 if i > 6 else .98), -.036+.072*i/12) for i in range(13)]; pts = [(x, y) for x, y in prof]+[(-x, y) for x, y in prof[::-1]]
    O = [prism(pts, .0125, bl, (0, 0, .001), bev=.0048), prism([(x*1.035, y*1.02) for x, y in pts], .0022, g, (0, 0, .0062), bev=.0008)]; O += [box(.017, .0115, .0016, ru, (0, -.020+.0145*i, .0138), bev=.0007) for i in range(3)]; O += [lathe([(0, 0), (.0042, 0), (.0042, .0010), (0, .0010)], g, 40, (0, .0265, .0134))]
    for i in range(3): O.append(box((.0055, .0065, .0048)[i], .0010, .0004, D.materials.get('kic') or mat('kic', (.80, .78, .74), .5), (0, -.020+.0145*i, .0148)))
    O.append(curve([(.0125*cos(a)+.0, .0465+.0125*sin(a), .0060+.0018*sin(a)) for a in [2*pi*i/10 for i in range(10)]], .0011, st, True)); O.append(curve([(.0, .058, .006, 1), (.006, .080, .0045, 1), (.020, .104, .0040, 1), (.040, .122, .0040, 1)], .0050, ls)); O[-1].scale = (1, 1, .55); O.append(lathe([(0, 0), (.0032, 0), (.0032, .0016), (0, .0020)], g, 32, (.008, .083, .0068))); return under(e, O)
def lit(m, kv):
    p = m.node_tree.nodes['Principled BSDF']
    for f, v in kv: p.inputs['Emission Strength'].default_value = v; p.inputs['Emission Strength'].keyframe_insert('default_value', frame=f)
def screen_of(e): return next(o for o in e.children if any(m and m.node_tree and any(n.type == 'TEX_IMAGE' for n in m.node_tree.nodes) for m in o.data.materials))
def deskphone(im, loc, rz): e, O = phone(im); e.location = loc; e.rotation_euler = (0, 0, rz); return e
def w_key():
    """Key in focus; behind it the phone wakes with the bill."""
    night_desk(); carkey((-.030, -.060, 0), rad(24)); e = deskphone('lock', (.052, .070, .005), rad(-9)); m = screen_of(e).data.materials[0]; p = m.node_tree.nodes['Principled BSDF']; [m.node_tree.links.remove(l) for l in list(p.inputs['Base Color'].links)]; p.inputs['Base Color'].default_value = (.004, .004, .005, 1); lit(m, [(-1, 0), (19, 0), (22, .95), (60, .85)])
    camera([(0, (-.130, -.300, .125), (-.012, -.010, .006), (-.030, -.070, .012)), (20, (-.100, -.285, .150), (.002, .005, .006), (-.026, -.055, .012)), (42, (-.045, -.250, .195), (.022, .030, .004), (.045, .055, .008))], 42, 3.2); quality(exposure=.55)
def w_bill():
    """Push in to the notification."""
    night_desk(); carkey((-.075, -.030, 0), rad(38)); e = deskphone('lock', (0, .0, .005), rad(-5)); lit(screen_of(e).data.materials[0], [(0, .8), (50, .8)]); camera([(0, (-.045, -.235, .285), (-.002, .010, 0), (0, 0, .009)), (42, (-.010, -.115, .185), (.0, .006, .0), (0, 0, .009))], 46, 3.2); quality(exposure=.5)
def w_balance():
    """The balance runs down on the same phone."""
    night_desk(); carkey((.085, .015, 0), rad(-30)); e = deskphone('bal_0000', (0, 0, .005), rad(5)); m = screen_of(e).data.materials[0]; lit(m, [(0, .95), (50, .95)]); n = next(q for q in m.node_tree.nodes if q.type == 'TEX_IMAGE'); im = [D.images.load(TX+f'bal_{i:04d}.png') for i in range(40)]
    def tick(s, *_): n.image = im[max(0, min(39, s.frame_current))]
    bpy.app.handlers.frame_change_pre.append(tick); camera([(0, (.060, -.225, .250), (.004, -.004, 0), (0, .0, .009)), (42, (.025, -.200, .235), (.002, -.002, 0), (0, .0, .009))], 44, 3.6); quality(exposure=.5)
def report(loc, rz): m = imgmat('rep', TX+'report.png', .7); return plane(.21, .285, m, loc, (0, 0, rz))
def w_office():
    """Morning office: laptop, notebook and plan on the desk, city behind."""
    morning(); desk(m=dkw()); chair((.05, .22, 0), rad(12)); e, P = laptop((.26, -.60, .745), rad(-14), 'dash', 1.5); P.rotation_euler[0] = rad(-72+0); P.rotation_euler[0] = rad(106); notebook((-.20, -.62, .746), rad(8)); report((-.60, -.60, .7462), rad(-9)); report((-.56, -.63, .7470), rad(4)); cup((.62, -.52, .745)); p = pen(); p.location = (-.36, -.86, .7515); p.rotation_euler = (rad(90), 0, rad(70)); gltf('DiffuseTransmissionPlant', (-1.75, 1.9, 0), .4, 1.2); area((1.8, -2.6, 2.6), (0, -.5, .8), 1.8, 130, (1, .88, .70)); [setattr(o, 'visible_glossy', False) for o in D.objects if o.type == 'LIGHT' and o.data.type == 'AREA']
    e.rotation_euler[2] = pi+rad(-14); camera([(0, (-1.05, -1.95, 1.34), (.06, -.20, 1.02), (0, -.6, .8)), (48, (-.42, -1.80, 1.26), (.08, -.20, .99), (0, -.6, .8))], 30, 3); quality(exposure=.12)
def w_keep():
    """A hand writes and circles what is kept."""
    writing('Business_Male_02', 'm_sit_table_breathe_01', reveal('kp', 'keepA', 'keepB', .30, .53, [(0, .60), (3, .62), (20, .84), (26, .90)]), 'week', [(0, .64, .465), (3, .66, .465), (20, .82, .455), (30, .84, .44), (44, .92, .42)], [(0, (.08, -.19, 1.02), (-.085, -.40, .765), (-.095, -.40, .765)), (42, (.02, -.20, .99), (-.092, -.40, .765), (-.095, -.40, .765))], 46, 2.6, table=dkw(), jit=.0014, extra=lambda: report((-.33, -.47, .7462), pi+.2))
def w_split():
    """Income becomes three real blocks: expenses, savings, future goals. Heights are to scale (3,900 / 1,200 / 900)."""
    world('night', .10, .8, bg=(.012, .008, .006)); fl = mat('fl', (.010, .009, .009), .16, coat=.5, coatr=.08); obj('f', [(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], [(0, 1, 2, 3)], fl); bokeh(60, ((-5, 5), (6, 9), (.3, 5)), 12, (.04, .10), 2.2, ((1, .50, .16), (1, .64, .28), (1, .78, .48)))
    ex = mat('ex', (.060, .058, .060), .30, .75, coat=.5, coatr=.1); sv = mat('sv', (.66, .34, .09), .24, 1); go = mat('go', (.95, .70, .36), .20, 1); g = gold(.2); pl = mat('plt', (.010, .010, .011), .35, .3, coat=.4); w = .46; u = .74/3900; H = [3900*u, 1200*u, 900*u]; z0 = [0, H[0], H[0]+H[1]]; X = (-.60, .0, .60); wt = emit('wt', (.96, .92, .84), 1.05); gd = emit('gd', (1, .62, .22), 1.25); F = FT+'interb.ttf'; ez = lambda k: (lambda q: q*q*(3-2*q))(max(0, min(1, k)))
    pop = lambda o, f: key(o, 'scale', [(f-1, (.001,)*3), (f, (.6,)*3), (f+4, (1.06,)*3), (f+7, (1,)*3)])
    def plate(x, wd, ht, L, f, f1=None):
        e = empty((x, -.66, ht/2+.004)); under(e, [box(wd+.012, .016, ht+.012, g, (0, .006, 0), bev=.006), box(wd, .018, ht, pl, (0, 0, 0), bev=.006)]+[text(s, z, m, (0, -.013, dz), (pi/2, 0, 0), F, .0015) for s, z, m, dz in L]); pop(e, f); f1 and key(e, 'scale', [(f1, (1,)*3), (f1+4, (.001,)*3)]); return e
    for i, (h, m, n, v) in enumerate(zip(H, (ex, sv, go), ('EXPENSES', 'SAVINGS', 'GOALS'), ('$3,900', '$1,200', '$900'))):
        e = empty((0, 0, 0)); under(e, [box(w, w, h-.010, m, (0, 0, h/2), bev=.016, seg=4), box(w+.010, w+.010, .012, g, (0, 0, .007), bev=.004)]); s = 27+(2-i)*4
        for f in range(-1, 92):
            r = ez((f+4)/12); q = ez((f-s)/15); e.location = (X[i]*q, 0, (z0[i]*(1-q)+.16*sin(pi*q)*(i > 0))-(1-r)*1.3); e.keyframe_insert('location', frame=f)
        pop(text(v, .150, wt if i == 0 else gd, (X[i], -.05, h+.10), (pi/2, 0, 0), F, .004), s+14); plate(X[i], .50, .110, [(n, .074, wt, 0)], s+14)
    k2 = [text('YOU KEEP', .085, wt, (.30, -.05, .70), (pi/2, 0, 0), F, .002), text('$2,100', .20, gd, (.30, -.05, .55), (pi/2, 0, 0), F, .005), box(.98, .008, .009, g, (.30, -.05, .425))]; [pop(o, 55+i) for i, o in enumerate(k2)]
    plate(0, .86, .33, [('INCOME', .085, gd, .098), ('$6,000', .195, wt, -.042)], 4, 25)
    area((-2.6, -2.4, 3.2), (0, 0, .5), 1.4, 70, (1, .80, .55)); area((2.8, -1.2, 2.4), (0, 0, .6), .5, 50, (1, .70, .40), 2.6); area((0, 2.6, 2.6), (0, 0, .7), 2.4, 80, (1, .66, .34), .4).visible_glossy = False; area((0, -5.2, 1.5), (0, 0, .4), 4.0, 60, (1, .90, .76), 1.8)
    camera([(0, (-.95, -4.75, 1.02), (0, 0, .46), (0, -.3, .5)), (90, (.55, -4.45, .92), (0, 0, .48), (0, -.3, .5))], 43, 1.2); quality(exposure=.45)
def w_sky():
    """Sunrise flight over the city."""
    world('sunrise', .55, 1.6, bg=(1.0, .46, .17), bgtop=((.17, .22, .44), .60)); r = next(n for n in sc().world.node_tree.nodes if n.type == 'VALTORGB').color_ramp; e = r.elements.new(.10); e.color = (1.0, .56, .26, 1); e = r.elements.new(.28); e.color = (.68, .43, .40, 1); clouds(.8, (1.0, .60, .36)); downtown(citymat('dawn', .05, (.95, .44, .18), .00062, 1.4), 9, night=False, peak=(60, 420), hmax=270)
    sunball((-120, 2400, 290), 70); sunball((-120, 2410, 290), 420, .55, (1, .55, .2), 3); sun((rad(80), 0, rad(178)), 9, (1, .60, .32), .03); camera([(0, (-70, -330, 235), (-25, 330, 170), None), (48, (-40, -250, 225), (-30, 330, 170), None)], 30, None, 'linear'); quality(exposure=.25)
def w_free():
    """Calm at the window; the camera pulls back through the living room."""
    pent()
    for o in list(D.objects):
        if o.type == 'MESH' and abs(o.location.y-.3) < 1e-3 and o.location.z > 1.9: o.hide_render = True      # no pendant lamps: they would sit behind the title
    base_person('Business_Female_02', 'f_idle_breathe_01', (.0, 2.05, 0), pi, 8); area((-1.2, .2, 2.7), (0, 2.0, 1.2), .8, 26, (1, .74, .48)); recam([(0, (-.42, .35, 1.50), (-.05, 3.0, 1.62), (0, 2.05, 1.4)), (112, (-.80, -3.0, 1.50), (.02, 2.0, 1.42), (0, 2.05, 1.3))], 28, 3.6, 'linear', exposure=.6)
SHOTS3 = {k: v for k, v in globals().items() if k.startswith('w_')}
