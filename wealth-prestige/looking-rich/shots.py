"""The shots of 'Looking Rich vs Being Rich'. Each builder sets one scene; local frame 0 is the cut. usage: shots.py <shot> <outdir> <scale%> <samples> f1 f2 ... | a-b[:step]"""
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
def watch_macro():
    world('night', .35, 1.0, bg=(.004, .006, .012)); watch(secs=[(0, 21), (60, 23)]); area((-5, 5, 9), (0, 0, 0), 5, 260, (1, .86, .68), 2); area((7, -3, 6), (0, 0, 0), 1.2, 90, (.7, .82, 1), 7); area((0, 9, 3), (0, 0, 0), 6, 120, (1, .75, .5), 1); area((-1, 4, 16), (0, 0, 0), 5, 260, (1, .95, .9))
    bokeh(60, ((-14, 14), (10, 40), (-26, -12)), 4, (.12, .3), 14)
    camera([(0, (-2.8, -5.0, 11.2), (-.35, .75, 0), (-.4, -.3, .3)), (50, (1.8, -4.0, 10.8), (.2, .55, 0), (.2, -.2, .3))], 62, .055); quality(exposure=.6)
def car_night():
    s = world('night', .55, 2.2, bg=(.006, .009, .02), bgtop=((.002, .003, .008), .5)); city(citymat('night', .36, (.012, .016, .03), .0030, 1.5), 3, 240, 80, 460, (.12, pi-.12), 190, gap=(-14, 9)); f = obj('road', [(-90, -30, 0), (90, -30, 0), (90, 420, 0), (-90, 420, 0)], [(0, 1, 2, 3)], wet())
    car((1.0, 3.2, 0), rad(28)); arm, body, root = person('Business_Male_01', 'm_idle_breathe_01', (-.88, .75, 0), rad(14), 10, gamma=1.5)
    bokeh(70, ((-9, 10), (30, 160), (.5, 6)), 5, (.10, .22), 60)
    area((0, 2.2, 4.6), (.6, 2.2, 0), 5.5, 260, (1, .92, .82), .5); area((-4.5, -1.5, 2.6), (-.8, .6, 1.2), 1.2, 210, (1, .80, .58), 2.2); area((3.6, 5.8, 2.6), (-.8, .6, 1.3), 1, 240, (.6, .76, 1), 2.4); area((5, -2.5, 1.3), (1, 2, .5), .4, 130, (1, .9, .78), 3.5)
    camera([(0, (-1.35, -2.3, 1.10), (-.60, .9, 1.30), (-1.0, .5, 1.3)), (50, (-.05, -3.3, 1.02), (.26, 1.4, 1.20), (-.6, .7, 1.2))], 28, .9); quality(exposure=.6)
TX = os.environ.get('TEX', '/tmp/claude-0/s/228881881251/scratchpad/rich/tex')+'/'; FT = os.environ.get('FONTS', '/tmp/claude-0/s/228881881251/scratchpad/rich/fonts')+'/'
# ---------- props
def marble(name='marble', col=(.018, .018, .02), vein=(.55, .42, .26), rough=.12):
    m = mat(name, col, rough, coat=.4, coatr=.04); t, N, L = nodes(m); c = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.2; n.inputs['Detail'].default_value = 9; n.inputs['Distortion'].default_value = 1.6; L(c.outputs['Object'], n.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .485; e[1].position = .515; e[0].color = e[1].color = (*col, 1); q = e.new(.5); q.color = (*vein, 1); L(n.outputs[0], r.inputs[0]); L(r.outputs[0], N['Principled BSDF'].inputs['Base Color']); return m
def wood(name, col, rough=.4, sc3=(1, 14, 14)):
    m = mat(name, col, rough, coat=.15, coatr=.2); t, N, L = nodes(m); c = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = sc3; n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.6; n.inputs['Detail'].default_value = 8; n.inputs['Distortion'].default_value = .8; L(c.outputs['Object'], mp.inputs[0]); L(mp.outputs[0], n.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[1].position = .32, .7; e[0].color = (*[v*.5 for v in col], 1); e[1].color = (*[v*1.35 for v in col], 1); L(n.outputs[0], r.inputs[0]); L(r.outputs[0], N['Principled BSDF'].inputs['Base Color']); return m
def gold(r=.18): return D.materials.get(f'gold{r}') or mat(f'gold{r}', (.86, .60, .30), r, 1)
def shopbag(w, h, d, m, loc, rz=0, emblem=True):
    e = empty(loc, (0, 0, rz)); x, y = w/2, d/2; V = [(-x, -y, 0), (x, -y, 0), (x, y, 0), (-x, y, 0), (-x, -y, h), (x, -y, h), (x, y, h), (-x, y, h), (-x+.012, 0, h*.55), (x-.012, 0, h*.55), (-x+.022, 0, h), (x-.022, 0, h)]
    o = obj('bag', V, [(0, 3, 2, 1), (0, 1, 5, 4), (2, 3, 7, 6), (0, 4, 10, 8), (3, 8, 10, 7), (0, 8, 3), (1, 9, 11, 5), (2, 6, 11, 9), (1, 2, 9)], m); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .0025; O = [o]; g = gold()
    for s in (-1, 1): O.append(curve([(-w*.2, s*(y+.002), h-.03), (-w*.2, s*(y+.004), h+.05), (-w*.1, s*(y-.01), h+.12), (w*.1, s*(y-.01), h+.12), (w*.2, s*(y+.004), h+.05), (w*.2, s*(y+.002), h-.03)], .0032, g))
    if emblem: O.append(text('ATELIER', w*.155, g, (0, -y-.0035, h*.47), (pi/2, 0, 0), FT+'cinzel.ttf', .0004)); O.append(box(w*.42, .001, .0016, g, (0, -y-.003, h*.38)))
    return under(e, O)
def handbag(m, loc, rz=0, s=1):
    e = empty(loc, (0, 0, rz), s); g = gold(.14); P = [(-.055, 0), (.055, 0), (.05, .10), (.03, .205), (-.03, .205), (-.05, .10)]; b = prism(P, .30, m, (-.15, 0, .008), (pi/2, 0, pi/2), .014); O = [b]; b.modifiers['b'].segments = 5
    fl = obj('flap', [(x*(1-.12*max(0, (k-.5))), y, z) for k, (y, z) in ((j/6, (lerp(-.034, -.062, min(1, j/2)), lerp(.217, .095, j/6))) for j in range(7)) for x in (-.152, -.05, .05, .152)], [(i*4+j, i*4+j+1, i*4+j+5, i*4+j+4) for i in range(6) for j in range(3)], m, True); q = fl.modifiers.new('s', 'SOLIDIFY'); q.thickness = .005; bevel(fl, .002, 2); O.append(fl)
    O += [box(.05, .012, .034, g, (0, -.068, .115), bev=.005), box(.016, .014, .016, gold(.3), (0, -.073, .115), bev=.003), curve([(-.10, 0, .20), (-.10, 0, .27), (-.05, 0, .335), (.05, 0, .335), (.10, 0, .27), (.10, 0, .20)], .0075, m)]
    for x in (-.10, .10): O.append(lathe([(.009, -.012), (.013, -.012), (.013, .012), (.009, .012)], g, 24, (x, 0, .215)))
    O.append(curve([(-.155+.31*i/12, -.02+.10*sin(pi*i/12), .19-.17*sin(pi*i/12)**.7) for i in range(13)], .0035, g)); return under(e, O)
def boutique(y0=0, w=9, back=4.6):
    """Warm shop interior: lit gold shelves with bags against dark walls."""
    wl = mat('wall', (.045, .036, .03), .55); st = wood('shelf', (.10, .055, .03), .35); g = gold(.25); led = emit('led', (1, .72, .42), 16); box(w, .1, 4, wl, (0, y0+back, 2)); box(w, back, .1, mat('ceil', (.03, .027, .025), .7), (0, y0+back/2, 3.5)); r = random.Random(3); ms = [bump(mat(f'l{i}', c, .4, coat=.2, coatr=.25), 160, .2) for i, c in enumerate(((.02, .017, .016), (.22, .10, .045), (.45, .36, .25), (.13, .018, .022), (.05, .06, .05)))]; pb = mat('paperb', (.012, .012, .013), .35); pw = mat('paperw', (.62, .56, .47), .5)
    for k in range(4):
        z = .62+k*.62; box(w*.86, .42, .03, st, (0, y0+back-.27, z)); box(w*.86, .02, .012, g, (0, y0+back-.485, z)); box(w*.86, .02, .008, led, (0, y0+back-.42, z-.022)); x = -w*.4
        while x < w*.4:
            c = r.random(); (handbag(r.choice(ms), (x, y0+back-.27, z+.015), r.uniform(-.25, .25), r.uniform(.95, 1.25)) if c < .62 else shopbag(.26, .34, .1, r.choice((pb, pw)), (x, y0+back-.27, z+.015), r.uniform(-.2, .2), False)); x += r.uniform(.42, .75)
    for x in (-w*.44, -w*.15, w*.15, w*.44): box(.05, .44, 2.9, g, (x, y0+back-.27, 1.45))
    for x in (-2.4, -.8, .8, 2.4): lathe([(0, .0), (.09, .0), (.085, .05), (.03, .16), (0, .17)], g, 32, (x, y0+back*.45, 2.45)); lathe([(0, -.004), (.08, -.004), (.08, .002)], led, 24, (x, y0+back*.45, 2.45)); area((x, y0+back*.45, 2.4), (x, y0+back*.45, 0), .25, 38, (1, .76, .50))
def desk(top=.745, y=-.62, w=1.9, d=.86, m=None): m = m or wood('walnut', (.20, .105, .055), .32); k = mat('leg', (.02, .02, .022), .35, .6); box(w, d, .04, m, (0, y, top-.02), bev=.006); [box(.05, d*.86, top-.04, k, (s*(w/2-.12), y, (top-.04)/2), bev=.004) for s in (-1, 1)]
def notebook(loc, rz=0):
    e = empty(loc, (0, 0, rz)); lea = bump(mat('nb', (.05, .022, .014), .5), 220, .2); O = [box(.31, .218, .006, lea, (0, 0, .003), bev=.002)]
    for s, im in ((-1, 'note2'), (1, 'note')):
        V, F = [], []; n = 14
        for i in range(n+1): u = i/n; x = s*u*.147; z = .008+.011*sin(min(1, u*1.35)*pi)**.7*(1-u*.25)+.002; V += [(x, -.103, z), (x, .103, z)]
        F = [(i*2, i*2+2, i*2+3, i*2+1)[::s] for i in range(n)]; o = obj('page', V, F, imgmat('p'+im, TX+im+'.png', .8), True); u = o.data.uv_layers.new(name='UVMap')
        for l in o.data.loops: c = V[l.vertex_index]; u.data[l.index].uv = ((c[0]/.147) if s > 0 else 1+c[0]/.147, (c[1]+.103)/.206)
        O.append(o); O.append(box(.146, .206, .007, mat('edge', (.75, .72, .65), .9), (s*.073, 0, .0075)))
    return under(e, O)
def officeshell(day=True, wallback=True):
    fl = wood('oak', (.34, .235, .15), .42, (1.2, 9, 1)); obj('f', [(-9, -8, 0), (9, -8, 0), (9, 3, 0), (-9, 3, 0)], [(0, 1, 2, 3)], fl); w = mat('white', (.78, .76, .73), .8); box(18, 11, .1, w, (0, -2.5, 3.35)); k = mat('mull', (.03, .03, .033), .35, .7)
    for x in range(-8, 9, 2): box(.06, .12, 3.3, k, (x+.6, 3, 1.65))
    box(18, .14, .08, k, (0, 3, .04)); box(18, .14, .1, k, (0, 3, 3.25)); g = obj('pane', [(-9, 3, 0), (9, 3, 0), (9, 3, 3.3), (-9, 3, 3.3)], [(0, 1, 2, 3)], glass('pane', (.93, .96, .97), .6)); g.visible_shadow = False
    if wallback:
        box(18, .1, 3.4, w, (0, -5, 1.7)); st = wood('sh', (.30, .19, .11), .45); r = random.Random(8); cols = [mat(f'bk{i}', c, .6) for i, c in enumerate(((.55, .5, .42), (.05, .08, .12), (.3, .1, .06), (.12, .16, .13), (.7, .66, .6)))]
        for k2 in range(5):
            z = .5+k2*.5; box(4.4, .34, .035, st, (-.6, -4.75, z)); x = -2.7
            while x < 1.4:
                if r.random() < .72: q = r.uniform(.025, .055); box(q*.94, .2, r.uniform(.2, .3), r.choice(cols), (x, -4.72, z+.145)); x += q
                else: x += r.uniform(.1, .35)
        for x in (-2.8, 1.6): box(.04, .34, 2.6, st, (x, -4.75, 1.5))
def dayworld(): world('city', .9, 2.4, bg=(.62, .76, .92), bgtop=((.20, .42, .75), .55)); city(citymat('day', .06, (.66, .77, .90), .0024, .6), 11, 260, 70, 700, (.1, pi-.1), 250, 40, z=-105)
def sun(rot, k, col=(1, .93, .82), ang=.02): l = D.lights.new('s', 'SUN'); l.energy = k; l.color = col; l.angle = ang; o = D.objects.new('s', l); sc().collection.objects.link(o); o.rotation_euler = rot
def monitor(loc, rz=0, im='screen', k=1.6):
    e = empty(loc, (0, 0, rz)); al = mat('alu', (.55, .55, .56), .3, 1); bz = mat('bz', (.008, .008, .009), .2); w, h = .70, .395; O = [box(w+.012, .022, h+.012, bz, (0, .013, 0), bev=.004)]; s = obj('scr', [(-w/2, 0, -h/2), (w/2, 0, -h/2), (w/2, 0, h/2), (-w/2, 0, h/2)], [(0, 1, 2, 3)], imgmat('scr', TX+im+'.png', .25, k)); u = s.data.uv_layers.new(name='UVMap'); [setattr(u.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; O += [s, box(.07, .02, .24, al, (0, .035, -.24), bev=.004), box(.26, .2, .012, al, (0, .05, -.36), bev=.004)]; return under(e, O)
def cup(loc): m = mat('cer', (.75, .74, .71), .25, coat=.5); O = [lathe([(0, 0), (.028, 0), (.036, .02), (.041, .085), (.038, .085), (.033, .022), (0, .012)], m, 48, loc), curve([(loc[0]+.038, loc[1], loc[2]+.07), (loc[0]+.066, loc[1], loc[2]+.06), (loc[0]+.06, loc[1], loc[2]+.03), (loc[0]+.034, loc[1], loc[2]+.022)], .0045, m), lathe([(0, .072), (.0375, .072)], mat('cof', (.05, .02, .008), .1), 40, loc)]; return O
def gltf(name, loc, rz=0, s=1): n = set(D.objects); bpy.ops.import_scene.gltf(filepath=f'{KH}{name}/glTF-Binary/{name}.glb'); e = empty(loc, (0, 0, rz), s); return under(e, [o for o in D.objects if o not in n])
def chair(loc, rz=0):
    e = empty(loc, (0, 0, rz)); le = bump(mat('chl', (.035, .03, .028), .42), 150, .2); k = mat('chm', (.6, .6, .61), .2, 1); O = [box(.52, .50, .09, le, (0, .02, .46), bev=.04, seg=5), box(.50, .08, .66, le, (0, .29, .86), (rad(-9), 0, 0), .035, 5), lathe([(.028, .06), (.028, .42)], k, 24)]
    for s in (-1, 1): O += [box(.05, .30, .03, le, (s*.29, .02, .66), bev=.012), box(.03, .03, .22, k, (s*.29, .08, .55))]
    for i in range(5): a = 2*pi*i/5+.3; O.append(box(.30, .04, .025, k, (.15*cos(a), .15*sin(a), .07), (0, 0, a), .008)); O.append(lathe([(0, -.028), (.02, -.028), (.028, 0), (.02, .028), (0, .028)], D.materials.get('bz') or mat('whl', (.01, .01, .01), .5), 16, (.29*cos(a), .29*sin(a), .03)))
    return under(e, O)
# ---------- scene 2: spending
def enter():
    world('night', .3, 1.2, bg=(.006, .009, .02)); obj('st', [(-20, -20, 0), (20, -20, 0), (20, 4, 0), (-20, 4, 0)], [(0, 1, 2, 3)], wet(r1=.35, scale=1.2)); boutique(4); obj('fl', [(-5, 4, .01), (5, 4, .01), (5, 9, .01), (-5, 9, .01)], [(0, 1, 2, 3)], marble()); s = bump(mat('stone', (.022, .022, .025), .4), 5, .15); g = gold(.2)
    box(9, .3, 1.7, s, (0, 4, 3.65)); [box(.5, .3, 3, s, (x, 4, 1.4)) for x in (-1.25, 1.25, -4.4, 4.4)]; [box(2.8, .3, .35, s, (x, 4, .175)) for x in (-2.8, 2.8)]
    for x in (-1, 1): box(.03, .34, 2.8, g, (x, 3.99, 1.4)); p = box(.02, .95, 2.65, glass('dg', (.95, .95, .95), .8), (x*.97, 4.55, 1.36)); p.visible_shadow = False; box(.03, .03, .8, g, (x*.93, 4.95, 1.2))
    box(2.03, .34, .03, g, (0, 3.99, 2.8)); wa = glass('wg', (.95, .95, .95), .8)
    for x in (-2.8, 2.8): p = box(2.6, .02, 2.45, wa, (x, 3.95, 1.58)); p.visible_shadow = False; shopbag(.5, .62, .2, mat('pb', (.012, .012, .013), .3), (x-.5, 4.5, .4), .2); handbag(bump(mat('hb', (.24, .11, .05), .4), 160, .2), (x+.35, 4.5, .4), -.2, 1.9)
    area((0, 6, 3.3), (0, 5.5, 0), 3, 260, (1, .74, .48), 3); area((-2.5, -1, 3.5), (0, 3, 1.2), 1.5, 90, (.65, .78, 1), 1.5)
    person('Business_Male_01', 'm_walk_neutral', (0, 2.75, 0), pi, 0, 'xy', gamma=1.4); camera([(0, (-.55, -1.5, 1.35), (0, 4, 1.72), (0, 3.2, 1.3)), (30, (-.25, -.5, 1.42), (0, 4.4, 1.7), (0, 4.4, 1.3))], 32, 2.0); quality(exposure=.55)
def card():
    world('lobby', .22, 0); boutique(1.3); box(2.6, .75, .05, marble(), (0, .12, .925), bev=.006); box(2.5, .7, .9, wood('ctr', (.05, .03, .02), .4), (0, .12, .45)); tm = mat('term', (.018, .018, .02), .32, coat=.3); T = empty((0, .10, .985), (rad(26), 0, 0)); O = [box(.082, .175, .03, tm, bev=.009, seg=4)]
    for n, vis in (('tap', lambda f: f < 17), ('ok', lambda f: f >= 17)):
        s = obj(n, [(-.032, .0, .0156), (.032, .0, .0156), (.032, .072, .0156), (-.032, .072, .0156)], [(0, 1, 2, 3)], imgmat(n, TX+n+'.png', .3, 2.2)); u = s.data.uv_layers.new(name='UVMap'); [setattr(u.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; O.append(s)
        for f in (0, 16, 17, 30): s.hide_render = not vis(f); s.keyframe_insert('hide_render', frame=f)
    ky = mat('key', (.08, .08, .085), .45); O += [box(.016, .0105, .004, ky, (-.021+.021*(i % 3), -.018-.0155*(i//3), .0155), bev=.002) for i in range(12)]; under(T, O); handbag(bump(mat('hb', (.20, .085, .035), .38, coat=.25, coatr=.2), 170, .22), (.26, .33, .95), -.35, 1.05)
    arm, b, root = person('Business_Male_01', 'm_idle_breathe_01', (.03, -.37, 0), pi, 5, gamma=1.4); free(arm, 'R'); C = empty(); ck = mat('card', (.010, .010, .011), .28, .6, coat=.3); w, h = .0856, .054; rc = [(sx*(w/2-.003)+.003*cos(a), sy*(h/2-.003)+.003*sin(a)) for sx, sy, a0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 1.5*pi)) for a in (a0, a0+pi/4, a0+pi/2)]
    CO = [prism(rc, .0009, ck), box(.0125, .0095, .0003, gold(.25), (-.024, .006, .00105), bev=.0001), text('PRESTIGE', .0085, gold(.2), (.012, -.017, .00108), (0, 0, 0), FT+'cinzel.ttf', .0001)]; under(C, CO)
    for f, u in ((-2, 0), (4, .15), (10, .74), (14, .9), (17, .9), (23, .52), (32, .46)):
        w0 = Vector((.17, -.17, 1.19)).lerp(Vector((.047, .005, 1.112)), u); al, pa = Vector((-.62, .70, -.32)), Vector((-.35, -.1, -.93)); B = reach(arm, 'R', w0, al, pa, (.6, -.3, -.7), ((.75, .5, .25), (.85, .7, .4), (1.0, .8, .5), (1.1, .9, .5)), (.35, .15, .1), frame=f); tip = (B('Finger12')+B('Finger02'))/2; C.location = tip+Vector((-.028, .036, -.02)); C.rotation_euler = (rad(-24), rad(-6), rad(38)); C.keyframe_insert('location', frame=f); C.keyframe_insert('rotation_euler', frame=f)
    area((-.9, -.3, 2.0), (0, .05, 1), .7, 26, (1, .84, .66)).visible_glossy = False; area((.9, .9, 1.7), (.1, 0, 1), .4, 22, (1, .78, .55), 1).visible_glossy = False; area((-.6, .9, 1.3), (0, 0, 1), .3, 6, (.8, .88, 1), 1)
    camera([(0, (-.50, -.50, 1.46), (.085, .05, 1.045), (.03, .05, 1.03)), (30, (-.40, -.52, 1.41), (.075, .05, 1.045), (.02, .06, 1.03))], 44, 1.8); quality(exposure=.4)
def bags():
    world('lobby', .22, 1.4); boutique(1.6); box(3, 1.2, .06, marble(), (0, 0, .87), bev=.006); pb = mat('pb', (.010, .010, .011), .32, coat=.25, coatr=.2); shopbag(.32, .42, .13, pb, (-.20, .20, .9), .28); shopbag(.24, .30, .10, mat('pw', (.55, .49, .40), .5), (.06, .30, .9), -.12); handbag(bump(mat('hb', (.16, .016, .02), .36, coat=.3, coatr=.2), 170, .22), (.17, .03, .9), -.42, 1.05)
    e = empty((-.10, -.13, .9), (0, 0, .5)); O = [box(.13, .11, .035, bump(mat('bx', (.012, .014, .02), .4), 200, .1), (0, 0, .018), bev=.004), box(.10, .08, .02, mat('vel', (.45, .38, .28), .95, sheen=1), (0, 0, .034), bev=.008)]; under(e, O); _, W = new(watch, secs=[(0, 40), (60, 42)], wrist=False); w = empty((-.10, -.128, .972), (rad(32), 0, .5), .0125); under(w, W)
    n = gltf('SunglassesKhronos', (.10, -.20, .902), -.5, 1.0); [setattr(s, 'material', mat('sgl', (.006, .006, .007), .08, coat=1)) for o in D.objects if o.parent and o.type == 'MESH' and (o.parent == n or o.parent.parent == n) for s in o.material_slots]
    area((-1.1, -.9, 2.0), (0, 0, 1), .8, 40, (1, .84, .64)); area((1.0, .7, 1.7), (0, 0, 1), .4, 34, (1, .78, .55), 1.2); area((.3, -1.3, 1.2), (0, 0, 1), .3, 8, (.8, .88, 1), 1.2)
    camera([(0, (-.42, -1.02, 1.26), (-.05, .05, 1.05), (-.10, -.12, .97)), (30, (.10, -1.06, 1.20), (.02, .05, 1.06), (.12, -.02, 1.0))], 44, 1.8); quality(exposure=.4)
# ---------- scene 3: building
def seated(anim='m_sit_table_breathe_01', off=5): return person('Business_Male_06', anim, (0, 0, 0), 0, off)
def notes():
    dayworld(); officeshell(); desk(); chair((0, .02, 0)); arm, b, r = seated(); notebook((-.02, -.42, .746), pi+rad(-6)); cup((.24, -.60, .745)); free(arm, 'R'); free(arm, 'L'); P2 = empty(); pk = mat('pen', (.012, .012, .014), .15, .5, coat=1); under(P2, [lathe([(0, 0), (.0008, .002), (.0035, .016), (.0048, .03), (.005, .085)], pk, 24), lathe([(.0052, .085), (.0055, .087), (.0055, .135), (.003, .138), (0, .138)], pk, 24), lathe([(.0056, .083), (.0056, .088)], gold(), 24), box(.0015, .003, .04, gold(), (0, .0066, .11), bev=.0005)])
    reach(arm, 'L', (.155, -.33, .785), (-.62, -.72, -.12), (0, 0, -1), (.6, .3, -.5), (.12, .2, .15), .1, frame=0)
    dr = Vector((-.42, .50, .76)).normalized(); P2.rotation_euler = dr.to_track_quat('Z', 'Y').to_euler(); a0 = Vector((-.073, -.366, .7655))
    for i in range(12):
        f = i*3-1; tip = a0+Vector((-.0030*i, .0004*i-.0022*(-1)**i, .0)); w = tip+Vector((-.05, .10, .035))
        for _ in range(4): B = reach(arm, 'R', w, (.45, -.86, -.24), (.62, .05, -.78), (-.7, .4, -.5), ((.75, .6, .3), (.85, .75, .4), (1.0, .85, .4), (1.1, .9, .4)), (.35, .3, .2), frame=f); w += (tip+dr*.036)-(B('Finger12')*.45+B('Finger02')*.55)
        P2.location = tip; P2.keyframe_insert('location', frame=f)
    sun((rad(58), 0, rad(160)), 2.2); area((1.6, -.6, 2.2), (0, -.4, .75), 1.6, 70, (1, .96, .9)); camera([(0, (.26, -.10, 1.17), (-.045, -.42, .76), (-.07, -.38, .765)), (30, (.235, -.135, 1.13), (-.05, -.42, .76), (-.08, -.38, .765))], 44, 2.6); quality(exposure=.1, look='AgX - Medium High Contrast')
def book():
    dayworld(); officeshell(); desk(); chair((0, .02, 0)); arm, b, r = seated(); free(arm, 'R'); free(arm, 'L'); nod(arm, 'Head', (1, 0, 0), rad(24)); lids(arm); c = Vector((0, -.37, .955)); E = empty(c, (rad(-24), 0, 0)); cv = imgmat('cv', TX+'cover.png', .42, coat=.2); bk = mat('bkc', (.004, .009, .011), .42, coat=.2); pg = bump(mat('pgs', (.72, .68, .58), .9), 40, .8, 'ShaderNodeTexWave', .002); O = []; w, h = .148, .222
    for s in (-1, 1):
        e = empty((0, 0, 0), (0, 0, s*rad(-20))); q = [box(w, .004, h, bk if s < 0 else imgmat('bkb', TX+'back.png', .42, coat=.2), (s*w/2, 0, 0), bev=.001), box(w*.96, .014, h*.965, pg, (s*w*.48, .009, 0), bev=.002)]
        if s < 0: f = obj('cov', [(-w, -.0024, -h/2), (0, -.0024, -h/2), (0, -.0024, h/2), (-w, -.0024, h/2)], [(0, 1, 2, 3)], cv); u = f.data.uv_layers.new(name='UVMap'); [setattr(u.data[i], 'uv', z) for i, z in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; q.append(f)
        if s > 0: f = obj('bcov', [(0, -.0024, -h/2), (w, -.0024, -h/2), (w, -.0024, h/2), (0, -.0024, h/2)], [(0, 1, 2, 3)], imgmat('bcv', TX+'back.png', .42, coat=.2)); u = f.data.uv_layers.new(name='UVMap'); [setattr(u.data[i], 'uv', z) for i, z in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; q[0].data.materials[0] = bk; q.append(f)
        under(e, q); O.append(e)
    under(E, O); fc = ((.5, .35, .2),)*4
    for s, x in (('L', 1), ('R', -1)): reach(arm, s, c+Vector((x*.165, .075, -.10)), (-x*.35, -.55, .75), (-x*.8, -.45, .1), (x*.8, .3, -.6), fc, (.1, .1, .1), frame=0)
    cup((.33, -.62, .745)); sun((rad(58), 0, rad(150)), 2.0); area((-1.5, -1.8, 2.0), (0, -.2, 1), 1.4, 46, (1, .95, .88)); camera([(0, (-.42, -1.22, 1.16), (.01, -.25, 1.015), (-.05, -.42, .97)), (30, (-.27, -1.16, 1.14), (.01, -.25, 1.02), (-.05, -.42, .97))], 44, 1.4); quality(exposure=.25)
def charts():
    dayworld(); officeshell(); desk(); chair((0, .04, 0)); arm, b, r = seated('m_sit_table_idle_look_around', 1); monitor((0.02, -.86, 1.125), pi, k=1.5); box(.44, .13, .012, mat('kb', (.6, .6, .6), .4, .5), (0, -.42, .753), bev=.004); cup((-.42, -.50, .745)); notebook((.45, -.50, .746), pi+.15); area((2.2, .2, 2.6), (0, -1, .9), 1.8, 120, (1, .96, .9)); area((-1.5, -1.5, 3.0), (-.6, -5, 1.8), 2.5, 160, (1, .93, .84)); camera([(0, (-.52, .86, 1.36), (-.02, -.86, 1.14), (.05, -.86, 1.12)), (30, (-.60, .74, 1.36), (-.04, -.86, 1.13), (.05, -.86, 1.12))], 36, 2.6); quality(exposure=.15)
def office():
    dayworld(); officeshell(); desk(); chair((0, .04, 0)); seated('m_sit_table_breathe_01', 1); monitor((.42, -.70, 1.125), pi-.5, k=1.3); notebook((-.06, -.46, .746), pi); cup((-.38, -.52, .745)); gltf('DiffuseTransmissionPlant', (-1.25, 1.9, 0), .4, 1); box(3.6, 2.6, .02, bump(mat('rug', (.42, .39, .35), .95), 120, .6), (0, -.3, .01)); sun((rad(62), 0, rad(155)), 3.0); area((-3, -3, 3), (0, -.3, .9), 2.5, 330, (1, .96, .9))
    camera([(0, (-2.5, -4.2, 1.55), (.15, .4, 1.28), (0, -.1, 1.1)), (60, (-1.7, -3.9, 1.5), (.1, .4, 1.26), (0, -.1, 1.1))], 30, 4); quality(exposure=.05)
# ---------- scene 4: freedom
def sunball(loc, R, k=12, col=(1, .74, .42), pw=1.2):
    m = D.materials.new('sun'); m.use_nodes = True; t, N, L = nodes(m); N.clear(); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = k; w = N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .5; a = N.new('ShaderNodeMath'); a.operation = 'SUBTRACT'; a.inputs[0].default_value = 1; b = N.new('ShaderNodeMath'); b.operation = 'POWER'; b.inputs[1].default_value = pw; x = N.new('ShaderNodeAddShader'); tr = N.new('ShaderNodeBsdfTransparent'); e2 = N.new('ShaderNodeMath'); e2.operation = 'MULTIPLY'; e2.inputs[1].default_value = k; o = N.new('ShaderNodeOutputMaterial'); L(w.outputs['Facing'], a.inputs[1]); L(a.outputs[0], b.inputs[0]); L(b.outputs[0], e2.inputs[0]); L(e2.outputs[0], e.inputs[1]); L(tr.outputs[0], x.inputs[0]); L(e.outputs[0], x.inputs[1]); L(x.outputs[0], o.inputs[0])
    s = lathe([(R*sin(pi*i/2/24), -R*cos(pi*i/2/24)) for i in range(25)], m, 96, loc, (rad(-90), 0, 0)); s.visible_diffuse = s.visible_glossy = False; return s
def window():
    world('sunrise', .16, 1.6, bg=(1.0, .42, .14), bgtop=((.16, .22, .42), .60)) ; w = sc().world.node_tree.nodes; r = next(n for n in w if n.type == 'VALTORGB').color_ramp; e = r.elements.new(.10); e.color = (1.0, .56, .26, 1); e = r.elements.new(.28); e.color = (.72, .46, .44, 1)
    city(citymat('dawn', .16, (.95, .44, .18), .0017, 1.2), 21, 300, 90, 900, (.12, pi-.12), 230, 45, z=-120, gap=(-26, 14)); sunball((-75, 1500, 95), 60); sunball((-75, 1510, 95), 330, .55, (1, .55, .2), 3)
    k = mat('mull', (.015, .015, .017), .35, .7); obj('f', [(-9, -8, 0), (9, -8, 0), (9, 3, 0), (-9, 3, 0)], [(0, 1, 2, 3)], mat('fl', (.03, .026, .024), .14, coat=.3, coatr=.05)); box(18, 11, .1, mat('ce', (.05, .045, .04), .8), (0, -2.5, 3.35))
    for x in (-5.1, -2.1, 1.5, 4.5): box(.07, .14, 3.3, k, (x, 3, 1.65))
    box(18, .16, .08, k, (0, 3, .04)); g = obj('pane', [(-9, 3, 0), (9, 3, 0), (9, 3, 3.3), (-9, 3, 3.3)], [(0, 1, 2, 3)], glass('pane', (.95, .95, .95), .5)); g.visible_shadow = False; sun((rad(80), 0, rad(183)), 3.4, (1, .66, .36), .03)
    person('Business_Male_06', 'm_idle_breathe_02', (.12, 1.75, 0), pi+.12, 5, sat=.35); chair((1.5, .9, 0), 2.6); area((-3, -1.5, 2.6), (0, 1.7, 1.2), 1.6, 75, (1, .74, .50), 1.6); area((3, -3, 2.6), (0, 1.7, 1.2), 2, 30, (1, .80, .60), 2)
    camera([(0, (-.75, -2.9, 1.42), (-.05, 3, 1.52), (.12, 1.75, 1.4)), (135, (-.1, -1.35, 1.52), (.0, 3, 1.60), (.12, 1.75, 1.4))], 32, 3.2, 'linear'); quality(exposure=.1)
SHOTS = dict(watch=watch_macro, car=car_night, enter=enter, card=card, bags=bags, notes=notes, book=book, charts=charts, office=office, window=window)
if __name__ == '__main__':
    n, out, sca, smp = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); fr = []
    for a in sys.argv[5:]:
        if '-' in a: r, _, st = a.partition(':'); x, y = map(int, r.split('-')); fr += range(x, y, int(st or 1))
        else: fr.append(int(a))
    reset(); SHOTS[n](); s = sc(); s.render.resolution_percentage = sca; s.cycles.samples = smp; os.makedirs(out, exist_ok=True); s.render.threads_mode = 'FIXED'; s.render.threads = int(os.environ.get('THR', 4))
    for f in fr:
        p = f'{out}/{n}_{f:04d}.png'
        if os.path.exists(p) and not os.environ.get('FORCE'): continue
        t = time.time(); s.frame_set(f); s.render.filepath = p+'.tmp.png'; bpy.ops.render.render(write_still=True); os.rename(p+'.tmp.png', p); print(f'>> {n} {f} {time.time()-t:.1f}s', flush=True)
