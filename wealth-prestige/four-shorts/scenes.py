"""Scenes of the four Shorts, built on the kit of ../looking-rich. Local frame 0 is the cut. usage: scenes.py <shot> <outdir> <scale%> <samples> f1 f2 ... | a-b[:step]"""
import sys, os, time; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE+'/../looking-rich')
os.environ.setdefault('TEX', '/tmp/claude-0/s/228881881251/scratchpad/four/tex')
import shots as K; from shots import *; from mathutils import noise, Quaternion
base_person = K.person
def recast(**over):
    """Reuse an earlier set with another cast member or clip."""
    K.person = lambda name, anim=None, loc=(0, 0, 0), rz=0, offset=0, folder='static', **k: base_person(over.get('name', name), over.get('anim', anim), over.get('loc', loc), over.get('rz', rz), over.get('offset', offset), over.get('folder', folder), **{**k, **over.get('kw', {})})
def recam(keys, lens, fstop, interp='smooth', **q): sc().camera and D.objects.remove(sc().camera); camera(keys, lens, fstop, interp); q and quality(**q)
def uvq(o, q=((0, 0), (1, 0), (1, 1), (0, 1))):
    u = o.data.uv_layers.new(name='UVMap'); [setattr(u.data[i], 'uv', z) for i, z in enumerate(q)]; return o
def plane(w, h, m, loc=(0, 0, 0), rot=(0, 0, 0)): return uvq(obj('pl', [(-w/2, -h/2, 0), (w/2, -h/2, 0), (w/2, h/2, 0), (-w/2, h/2, 0)], [(0, 1, 2, 3)], m, False, loc, rot))
def reveal(name, a, b, v0, v1, kv, rough=.8, cal=False):
    """Paper printed with image a; image b appears left to right (between v0 and v1) as the keyed value grows."""
    m = mat(name, rough=rough); t, N, L = nodes(m); A, B2 = N.new('ShaderNodeTexImage'), N.new('ShaderNodeTexImage'); A.image, B2.image = D.images.load(TX+a+'.png'), D.images.load(TX+b+'.png'); uv = N.new('ShaderNodeTexCoord'); s = N.new('ShaderNodeSeparateXYZ'); L(uv.outputs['UV'], s.inputs[0]); k = N.new('ShaderNodeValue'); [L(uv.outputs['UV'], q.inputs[0]) for q in (A, B2)]
    def M(op, *v):
        n = N.new('ShaderNodeMath'); n.operation = op
        for i, x in enumerate(v): (n.inputs[i].__setattr__('default_value', x) if isinstance(x, (int, float)) else L(x, n.inputs[i]))
        return n.outputs[0]
    if cal: row = M('FLOOR', M('DIVIDE', M('SUBTRACT', 1-310/1500, s.outputs[1]), 297/1500)); f = M('LESS_THAN', M('ADD', M('MULTIPLY', row, 7), M('MULTIPLY', s.outputs[0], 7)), k.outputs[0])
    else: f = M('MULTIPLY', M('LESS_THAN', s.outputs[0], k.outputs[0]), M('MULTIPLY', M('GREATER_THAN', s.outputs[1], v0), M('LESS_THAN', s.outputs[1], v1)))
    x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L(f, x.inputs['Factor']); L(A.outputs[0], x.inputs[6]); L(B2.outputs[0], x.inputs[7]); L(x.outputs[2], N['Principled BSDF'].inputs['Base Color'])
    for fr, v in kv: k.outputs[0].default_value = v; k.outputs[0].keyframe_insert('default_value', frame=fr)
    for c in t.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
        for q in c.keyframe_points: q.interpolation = 'LINEAR'
    return m
# ---------- props
def laptop(loc, rz=0, scr='doc', k=1.5):
    """Returns (root, lid pivot); lid.rotation_euler[0]: 0 = shut, rad(108) = open. The user sits on the +y side at rz=0."""
    al = mat('lapal', (.20, .20, .21), .32, 1); dk = mat('lapk', (.02, .02, .022), .5); w, d = .325, .225; e = empty(loc, (0, 0, rz)); O = [box(w, d, .011, al, (0, 0, .0075), bev=.004), box(w*.86, d*.44, .0006, dk, (0, -d*.17, .0132)), box(w*.36, d*.30, .0005, mat('pad', (.16, .16, .17), .3, .9), (0, d*.27, .0132))]
    ky = mat('lky', (.045, .045, .05), .55); O += [box(.0165, .0145, .0012, ky, (-.129+.0199*i+(.004 if j % 2 else 0), -d*.36+.0185*j, .0140), bev=.0006, seg=1) for j in range(5) for i in range(14)]
    P = empty((0, -d/2+.004, .0145)); L = [box(w, d, .0055, al, (0, d/2, .003), bev=.0022), box(w*.985, d*.97, .0008, mat('bez', (.004, .004, .005), .12), (0, d/2, -.0001))]
    s = obj('lscr', [(w*.475, .006, -.0007), (-w*.475, .006, -.0007), (-w*.475, d-.008, -.0007), (w*.475, d-.008, -.0007)], [(0, 1, 2, 3)], imgmat('lscrm', TX+scr+'.png', .2, k)); uvq(s, ((0, 0), (1, 0), (1, 1), (0, 1))); L.append(s); under(P, L); O.append(P); under(e, O); return e, P
def pen(tipmat=None):
    P2 = empty(); pk = mat('pen', (.012, .012, .014), .15, .5, coat=1); under(P2, [lathe([(0, 0), (.0008, .002), (.0035, .016), (.0048, .03), (.005, .085)], tipmat or pk, 24), lathe([(.0052, .085), (.0055, .087), (.0055, .135), (.003, .138), (0, .138)], pk, 24), lathe([(.0056, .083), (.0056, .088)], gold(), 24), box(.0015, .003, .04, gold(), (0, .0066, .11), bev=.0005)]); return P2
def writing(who, clip, right, left, stroke, cam, lens=44, fstop=2.6, table=None, day=True, wrz=0, look=.1, extra=None, tipmat=None, jit=.002, n=12, sat=1):
    """Over-the-shoulder notebook shot. right = page material; stroke = [(frame, u, v)] pen path on that page."""
    if day: dayworld(); officeshell(); sun((rad(58), 0, rad(160)), 2.2); area((1.6, -.6, 2.2), (0, -.4, .75), 1.6, 70, (1, .93, .84))
    desk(m=table); chair((0, .02, 0)); arm, b, r = base_person(who, clip, (0, 0, 0), 0, 5); O = notebook((-.02, -.42, .746), pi+rad(-6)); pages = [o for o in D.objects if o.name.startswith('page')]; pages[1].data.materials[0] = right; pages[0].data.materials[0] = left if not isinstance(left, str) else imgmat('pl', TX+left+'.png', .8)
    free(arm, 'R'); free(arm, 'L'); P2 = pen(tipmat); reach(arm, 'L', (.155, -.33, .785), (-.62, -.72, -.12), (0, 0, -1), (.6, .3, -.5), (.12, .2, .15), .1, frame=0); dr = Vector((-.42, .50, .76)).normalized(); P2.rotation_euler = dr.to_track_quat('Z', 'Y').to_euler(); bpy.context.view_layer.update(); W = Matrix.Translation((-.02, -.42, .746)) @ Matrix.Rotation(pi+rad(-6), 4, 'Z'); zf = lambda u: .008+.011*sin(min(1, u*1.35)*pi)**.7*(1-u*.25)+.002; w = None
    f0, f1 = stroke[0][0], stroke[-1][0]
    for f in range(f0, f1+1, 2):
        i = max(0, next((j for j in range(len(stroke)-1) if f <= stroke[j+1][0]), len(stroke)-2)); a, c = stroke[i], stroke[i+1]; q = (f-a[0])/(c[0]-a[0]); u, v = lerp(a[1], c[1], q), lerp(a[2], c[2], q)+(jit*(-1)**(f//2)*8 if jit else 0); lift = (a[3] if len(a) > 3 else 0)*4*q*(1-q); tip = W @ Vector((u*.147, -.103+v*.206, zf(u)+.0004+lift)); w = tip+Vector((-.10, .06, .07))
        for _ in range(4): B = reach(arm, 'R', w, (.45, -.86, -.24), (.62, .05, -.78), (-.7, .4, -.5), ((.75, .6, .3), (.85, .75, .4), (1.0, .85, .4), (1.1, .9, .4)), (.35, .3, .2), frame=f); dw = (tip+dr*.036)-(B('Finger12')*.45+B('Finger02')*.55); w = w+dw*.8
        os.environ.get('DBG') and print('DBG', f, tuple(round(q, 2) for q in w), tuple(round(q, 2) for q in tip));
        last = tip; P2.location = tip; P2.keyframe_insert('location', frame=f)
    extra and extra(); camera(cam, lens, fstop); sc().camera.data.clip_start = .20; quality(exposure=look); return arm
def lidhand(arm, side, e, P, kv, grip, rest, n=2, hl=.155):
    """Keep one hand on the lid edge while the pivot follows kv; before/after grip frames it eases to rest."""
    free(arm, side); d = .225; f0, f1 = grip; last = None
    for f, v in kv: P.rotation_euler[0] = rad(v); P.keyframe_insert('rotation_euler', index=0, frame=f)
    for f in range(kv[0][0], kv[-1][0]+1, n):
        sc().frame_set(f); bpy.context.view_layer.update(); a = P.rotation_euler[0]; M = P.matrix_world; edge = M @ Vector((.05*(-1 if side == 'R' else 1), d, .003)); out = (M.to_3x3() @ Vector((0, 1, 0))).normalized(); nz = (M.to_3x3() @ Vector((0, 0, 1))).normalized(); q = 0 if f0 <= f <= f1 else min(1, (f0-f)/12 if f < f0 else (f-f1)/12); q = q*q*(3-2*q); up = Vector((0, hl, .022)); w = (edge+up).lerp(Vector(rest), q)+Vector((0, 0, .03*4*q*(1-q))); al = Vector((0, -1, -.10)); pa = Vector((0, .1, -1)); reach(arm, side, w, al, pa, (-.7 if side == 'R' else .7, .4, -.6), (.28, .35, .25), (.15, .15, .1), frame=f)
# ---------- skylines
def sunset_sky(z=-120, seed=21, sunx=-75, lit=.30, k=.16):
    world('sunrise', k, 1.6, bg=(1.0, .42, .14), bgtop=((.16, .20, .40), .60)); r = next(n for n in sc().world.node_tree.nodes if n.type == 'VALTORGB').color_ramp; e = r.elements.new(.10); e.color = (1.0, .52, .22, 1); e = r.elements.new(.28); e.color = (.66, .40, .38, 1)
    city(citymat('dawn', lit, (.95, .42, .16), .0017, 1.6), seed, 300, 90, 900, (.12, pi-.12), 230, 45, z=z, gap=(-26, 14)); sunball((sunx, 1500, 95), 60); sunball((sunx, 1510, 95), 330, .55, (1, .55, .2), 3)
def sunrot(name, az):
    """World rotation that puts the panorama's sun at compass angle az."""
    import numpy as np; im = D.images.load(HD+name+'.exr'); w, h = im.size; a = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, -1)[..., :3].sum(2); y, x = np.unravel_index(a.argmax(), a.shape); return -((x+.5)/w-.5)*2*pi-az
def panes(xs, dark=True):
    k = mat('mull', (.015, .015, .017), .35, .7); [box(.07, .14, 3.3, k, (x, 3, 1.65)) for x in xs]; box(18, .16, .08, k, (0, 3, .04)); box(18, .14, .1, k, (0, 3, 3.25)); g = obj('pane', [(-9, 3, 0), (9, 3, 0), (9, 3, 3.3), (-9, 3, 3.3)], [(0, 1, 2, 3)], glass('pane', (.95, .95, .95), .5)); g.visible_shadow = False
def downtown(m, seed=1, P=46, nx=13, ny=26, peak=(0, 330), hmax=270, sig=170, street=True, night=True):
    """City blocks on a street grid, tallest around `peak`; the ground shader draws streets and traffic."""
    r = random.Random(seed); V, F, UV, S = [], [], [], []
    def tower(x, y, w, d, z0, z1, sd):
        i = len(V); X0, X1, Y0, Y1 = x-w/2, x+w/2, y-d/2, y+d/2; V.extend([(X0, Y0, z0), (X1, Y0, z0), (X1, Y1, z0), (X0, Y1, z0), (X0, Y0, z1), (X1, Y0, z1), (X1, Y1, z1), (X0, Y1, z1)])
        for q, W in (((0, 1, 5, 4), w), ((1, 2, 6, 5), d), ((2, 3, 7, 6), w), ((3, 0, 4, 7), d)): F.append(tuple(i+j for j in q)); UV.extend([(0, z0), (W, z0), (W, z1), (0, z1)]); S.append(sd)
        F.append((i+4, i+5, i+6, i+7)); UV.extend([(0, 0)]*4); S.append(sd)
    for ix in range(-nx, nx+1):
        for iy in range(-2, ny):
            cx, cy = ix*P, iy*P; g = math.exp(-((cx-peak[0])**2+(cy-peak[1])**2)/(2*sig**2)); four = r.random() < .55-.4*g
            for ox, oy in (((-1, -1), (1, -1), (-1, 1), (1, 1)) if four else ((0, 0),)):
                w = d = (P*.36 if four else P*.68); w *= r.uniform(.75, 1.05); d *= r.uniform(.75, 1.05); h = 16+r.uniform(0, 34)+hmax*g*r.random()**1.1*(.7 if four else 1); sd = r.random(); x, y = cx+ox*P*.19, cy+oy*P*.19; tower(x, y, w, d, 0, h, sd)
                if h > 70: tower(x, y, w*.72, d*.72, h, h*1.16, sd); tower(x+r.uniform(-3, 3), y, w*.3, d*.3, h*1.16, h*1.2, sd); r.random() < .5 and tower(x, y, 1.1, 1.1, h*1.2, h*1.42, sd)
                else: [tower(x+r.uniform(-w/3, w/3), y+r.uniform(-d/3, d/3), 3, 3, h, h+3, sd) for _ in range(2)]
    o = obj('city', V, F, m); u = o.data.uv_layers.new(name='uv')
    for i, q in enumerate(UV): u.data[i].uv = q
    at = o.data.attributes.new('seed', 'FLOAT', 'FACE'); at.data.foreach_set('value', S)
    gm = mat('ground', (.012, .012, .014) if night else (.10, .10, .105), .55); t, N, L = nodes(gm)
    def M(op, *v):
        n = N.new('ShaderNodeMath'); n.operation = op
        for i, x in enumerate(v): (n.inputs[i].__setattr__('default_value', x) if isinstance(x, (int, float)) else L(x, n.inputs[i]))
        return n.outputs[0]
    if night:
        c = N.new('ShaderNodeNewGeometry'); s = N.new('ShaderNodeSeparateXYZ'); L(c.outputs['Position'], s.inputs[0]); em = None
        for a, b in ((0, 1), (1, 0)):
            st = M('ABSOLUTE', M('SUBTRACT', M('FRACT', M('DIVIDE', M('ADD', s.outputs[a], 4600), P)), 0.0)); st = M('LESS_THAN', M('ABSOLUTE', M('SUBTRACT', st, .5)), .115); cv = N.new('ShaderNodeCombineXYZ'); L(M('FLOOR', M('DIVIDE', s.outputs[b], 5.5)), cv.inputs[0]); L(M('FLOOR', M('DIVIDE', s.outputs[a], 2.6)), cv.inputs[1]); wn = N.new('ShaderNodeTexWhiteNoise'); L(cv.outputs[0], wn.inputs[0]); v = M('MULTIPLY', st, M('ADD', .16, M('MULTIPLY', M('GREATER_THAN', wn.outputs[0], .80), 4.0))); em = v if em is None else M('MAXIMUM', em, v)
        p = N['Principled BSDF']; p.inputs['Emission Color'].default_value = (1, .50, .17, 1); L(em, p.inputs['Emission Strength'])
    obj('gr', [(-1400, -600, 0), (1400, -600, 0), (1400, 1230, 0), (-1400, 1230, 0)], [(0, 1, 2, 3)], gm); return o
def clouds(k=.8, col=(1.0, .66, .44), scale=(1.6, 1.6, 9)):
    t = sc().world.node_tree; N, L = t.nodes, t.links.new; r = next(q for q in N if q.type == 'VALTORGB'); b = r.outputs[0].links[0].to_socket; c = N.new('ShaderNodeTexCoord'); m = N.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = scale; n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.5; n.inputs['Detail'].default_value = 9; n.inputs['Distortion'].default_value = .5; L(c.outputs['Generated'], m.inputs[0]); L(m.outputs[0], n.inputs['Vector']); g = N.new('ShaderNodeMapRange'); g.inputs[1].default_value = .50; g.inputs[2].default_value = .74; g.inputs[4].default_value = k; L(n.outputs[0], g.inputs[0]); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L(g.outputs[0], x.inputs['Factor']); L(r.outputs[0], x.inputs[6]); x.inputs[7].default_value = (*col, 1); L(x.outputs[2], b)
# ========== VIDEO 1: the luxury lifestyle
def l_watch():
    world('lobby', .10, .6, bg=(.012, .008, .005)); watch(dial=(.012, .009, .006), secs=[(0, 21), (60, 23)], h=10, mi=9); area((-6, 6, 7), (0, 0, 0), 4, 420, (1, .72, .42), 2); area((8, 1, 3), (0, 0, 0), .8, 210, (1, .80, .52), 8); area((-4, 9, 12), (0, .4, 0), 2.2, 120, (1, .80, .54), .5); area((3, -9, 4), (1.5, 0, 0), 2, 120, (1, .7, .42), 1)
    next(n for n in D.materials['crys'].node_tree.nodes if n.type == 'MATH').inputs[1].default_value = .07; D.materials['dial'].node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .06; D.materials['dial'].node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .22      # keep the soft boxes off the dial
    bokeh(60, ((-14, 14), (9, 40), (-22, -4)), 9, (.12, .34), 13, ((1, .55, .2), (1, .72, .38), (1, .85, .62), (1, .4, .15)))
    camera([(0, (4.9, -5.2, 5.0), (.75, .85, .2), (.9, -.5, .35)), (60, (-.4, -5.0, 7.4), (-.1, .95, .1), (0, -.3, .3))], 54, .14); quality(exposure=.35)
def coast(n=90):
    w = world('sunset', .85, 2.0, bg=(1.0, .50, .22), bgtop=((.20, .32, .58), .55)); r = next(q for q in sc().world.node_tree.nodes if q.type == 'VALTORGB').color_ramp; e = r.elements.new(.12); e.color = (.98, .62, .38, 1); e = r.elements.new(.27); e.color = (.60, .54, .60, 1); clouds()
    car((0, 0, 0), 0); spin = 22/30/.38
    for o in list(D.objects):
        if o.type == 'EMPTY' and o.name.startswith('Wheel') and o.name[-2:] in ('tL', 'tR', 'rL', 'rR'):
            o.rotation_mode = 'XYZ'; a = o.rotation_euler[0]; o.keyframe_insert('rotation_euler', index=0, frame=0); fc = o.animation_data.action.layers[0].strips[0].channelbags[0].fcurves[0]; k0 = fc.keyframe_points[0]; k0.interpolation = 'LINEAR'; fc.keyframe_points.insert(n, a-spin*n); fc.extrapolation = 'LINEAR'; [setattr(q, 'interpolation', 'LINEAR') for q in fc.keyframe_points]
    E = empty(); O = []; as_ = mat('asph', (.035, .034, .034), .78); t, N, L = nodes(as_); bump(as_, 45, .8, dist=.006, detail=8); an = N.new('ShaderNodeTexNoise'); an.inputs['Scale'].default_value = 1.3; an.inputs['Detail'].default_value = 12; an.inputs['Roughness'].default_value = .8; ao = N.new('ShaderNodeTexCoord'); L(ao.outputs['Object'], an.inputs['Vector']); ar = N.new('ShaderNodeValToRGB'); ar.color_ramp.elements[0].position, ar.color_ramp.elements[1].position = .35, .68; ar.color_ramp.elements[0].color = (.018, .017, .017, 1); ar.color_ramp.elements[1].color = (.075, .070, .064, 1); L(an.outputs[0], ar.inputs[0]); L(ar.outputs[0], N['Principled BSDF'].inputs['Base Color']); O.append(obj('road', [(-4.2, -150, 0), (5.2, -150, 0), (5.2, 900, 0), (-4.2, 900, 0)], [(0, 1, 2, 3)], as_)); wl = mat('line', (.62, .58, .50), .6); yl = mat('yl', (.60, .36, .08), .6)
    for y in range(-140, 700, 9): O.append(box(.05, .05, .01, yl, (4.9, y, .004)))
    O += [box(.13, 1050, .006, wl, (x, 375, .003)) for x in (-2.6, 4.7)]; O += [box(.11, 1050, .006, yl, (x, 375, .003)) for x in (1.45, 1.68)]; st = mat('rail', (.42, .41, .40), .35, .8)
    V, F = [], []
    for i in range(500): y = -150+i*2; V += [(-3.45, y, .42), (-3.42, y, .50), (-3.47, y, .57), (-3.42, y, .64), (-3.45, y, .72)]
    F = [(i*5+j, i*5+j+1, i*5+j+6, i*5+j+5) for i in range(499) for j in range(4)]; O.append(obj('rl', V, F, st, True)); O += [box(.09, .12, .7, st, (-3.55, y, .35)) for y in range(-150, 500, 4)]
    def terr(xs, ys, h, m):
        V = [(x+1.6*noise.noise(Vector((x*.1, y*.05, 3))), y, h(x, y)) for y in ys for x in xs]; k = len(xs); return obj('terr', V, [(j*k+i, j*k+i+1, j*k+k+i+1, j*k+k+i) for j in range(len(ys)-1) for i in range(k-1)], m, True)
    rock = mat('rock', (.2, .13, .08), .9); t, N, L = nodes(rock); c = N.new('ShaderNodeNewGeometry'); s = N.new('ShaderNodeSeparateXYZ'); L(c.outputs['Normal'], s.inputs[0]); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .5; nz.inputs['Detail'].default_value = 10; oc = N.new('ShaderNodeTexCoord'); L(oc.outputs['Object'], nz.inputs['Vector']); ad = N.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = .7; L(nz.outputs[0], ad.inputs[0]); L(s.outputs[2], ad.inputs[2]); rp = N.new('ShaderNodeValToRGB'); q = rp.color_ramp.elements; q[0].position, q[1].position = .55, 1.18 if False else 1.0; q[0].color = (.23, .145, .085, 1); q[1].color = (.055, .06, .022, 1); x = q.new(.8); x.color = (.17, .12, .06, 1); L(ad.outputs[0], rp.inputs[0]); L(rp.outputs[0], N['Principled BSDF'].inputs['Base Color']); b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .9; b.inputs['Distance'].default_value = .5; L(nz.outputs[0], b.inputs['Height']); L(b.outputs[0], N['Principled BSDF'].inputs['Normal'])
    nn = lambda x, y, s, z=0: noise.fractal(Vector((x*s, y*s, z)), 1.0, 2.0, 6)
    ys = [-150+i*3 for i in range(340)]; O.append(terr([5.2, 5.8, 6.4, 7.2, 8.4, 10, 12, 15, 19, 24, 31, 40, 55, 75, 100, 140], ys, lambda x, y: (max(0, x-5.4)**.86)*(1.05+.5*nn(x, y, .035))+.9*nn(x, y, .22, 5)*min(1, max(0, x-5.4)), rock)); O.append(terr([-4.2, -4.8, -5.6, -7, -9, -11, -14, -19, -26, -36], ys, lambda x, y: -.02-(max(0, -x-4.4)**1.12)*(1.0+.4*nn(x, y, .05, 9))-.6*nn(x, y, .3, 2)*min(1, max(0, -x-4.4)), rock)); under(E, O)
    # far headlands and the sea stay put: distance hides their motion
    hd = emit('head', (.62, .33, .20), .75); hd2 = emit('head2', (.80, .45, .27), .85)
    for m, y, x0, x1, H, sd in ((hd, 1500, -420, 420, 150, 1), (hd2, 2600, -1200, 500, 210, 7)):
        P = [(x0+(x1-x0)*i/90, max(0, H*(i/90)**1.3*(1+.5*nn(i*3, 0, .06, sd)))) for i in range(91)]; V = [(x, y, -32) for x, h in P]+[(x, y, h-30) for x, h in P]; obj('hd', V, [(i, i+1, 91+i+1, 91+i) for i in range(90)], m)
    sea = mat('sea', (.012, .030, .042), .12, spec=.6); bump(sea, .35, .55, dist=.6, detail=8, stretch=(1, .45, 1)); obj('sea', [(-4000, -500, -30), (60, -500, -30), (60, 5000, -30), (-4000, 5000, -30)], [(0, 1, 2, 3)], sea)
    key(E, 'location', [(-2, -22/30*2), (n+2, 22/30*(n+2))], 1); fc = E.animation_data.action.layers[0].strips[0].channelbags[0].fcurves[0]; [setattr(q, 'interpolation', 'LINEAR') for q in fc.keyframe_points]
    sunball((-150, 3000, 190), 120, 14, (1, .72, .40)); sunball((-150, 3010, 190), 620, .7, (1, .55, .24), 3); sun((rad(79), 0, rad(182)), 4.2, (1, .68, .38), .03); a = area((-3.5, -7.5, 3.4), (0, -1, .5), 4, 170, (1, .84, .66), 1.2); area((5.0, -5.5, 2.4), (0, -1, .6), .7, 190, (1, .78, .54), 5)
    camera([(0, (-2.2, -5.5, .40), (.02, .3, 1.02), (-.5, -2, .6)), (n, (-1.15, -5.9, .58), (.02, .3, 1.10), (-.2, -2, .6))], 24, 4); s = sc(); quality(exposure=.05); s.render.motion_blur_shutter = .5
def pent():
    sunset_sky(sunx=-40, lit=.34); fl = wood('dkoak', (.10, .058, .032), .22, (1.2, 9, 1)); obj('f', [(-9, -9, 0), (9, -9, 0), (9, 3, 0), (-9, 3, 0)], [(0, 1, 2, 3)], fl); box(18, 12, .1, mat('ce', (.30, .27, .24), .8), (0, -3, 3.4)); panes((-6.4, -3.2, 0.9, 4.1)); wl = mat('wl', (.20, .165, .135), .75); box(.1, 12, 3.4, wl, (5.4, -3, 1.7)); box(.1, 12, 3.4, wl, (-5.6, -3, 1.7)); led = emit('cv', (1, .66, .36), 7); box(.04, 11, .03, led, (5.3, -3, 3.28)); g = gold(.22)
    cr = bump(mat('cream', (.52, .46, .38), .85, sheen=.4), 240, .35); ch = bump(mat('char', (.035, .033, .032), .8, sheen=.4), 240, .35)
    def sofa(loc, rz, w=2.5, m=cr): e = empty(loc, (0, 0, rz)); n = 3 if w > 2 else 1; O = [box(w, .95, .16, m, (0, 0, .20), bev=.05, seg=5), box(w, .22, .56, m, (0, .40, .48), bev=.08, seg=6)]+[box(.20, .92, .42, m, (s*(w/2-.08), 0, .38), bev=.08, seg=6) for s in (-1, 1)]+[box((w-.4)/n-.01, .74, .17, m, ((i-(n-1)/2)*(w-.4)/n, -.07, .365), bev=.055, seg=6) for i in range(n)]+[box((w-.42)/n-.03, .17, .38, m, ((i-(n-1)/2)*(w-.4)/n, .24, .62), (rad(-12), 0, 0), .07, 6) for i in range(n)]+[box(w*.9, .7, .05, g, (0, 0, .10))]; return under(e, O)
    sofa((1.75, .55, 0), rad(-62), 2.7); sofa((-1.9, .95, 0), rad(58), 1.05, ch); e = [box(.42, .15, .36, m, p, r, .07, 6) for m, p, r in ((ch, (1.72, 1.25, .66), (rad(-18), 0, rad(-50))), (bump(mat('ru', (.30, .15, .06), .85, sheen=.5), 240, .3), (1.32, -.02, .64), (rad(-18), 0, rad(-72))))]
    box(3.8, 3.0, .025, bump(mat('rug', (.36, .32, .27), .95), 120, .7), (0, .3, .012)); lathe([(0, 0), (.52, 0), (.54, .03), (.54, .06), (0, .06)], marble('mb', (.02, .02, .022), (.5, .38, .2)), 96, (0, .25, .36)); lathe([(.20, 0), (.05, .02), (.04, .34), (.24, .36)], g, 64, (0, .25, 0)); gltf('GlassVaseFlowers', (-.12, .32, .42), .4, 1.5); [box(.26, .19, h, m, (.20, .12, z), (0, 0, a)) for h, m, z, a in ((.03, mat('b1', (.03, .03, .035), .5), .435, .3), (.025, mat('b2', (.45, .38, .28), .6), .4625, .45))]
    lathe([(0, 0), (.15, 0), (.15, .02), (.015, .03), (.012, 1.45)], g, 48, (2.75, 1.9, 0)); lathe([(.20, 1.42), (.15, 1.72)], emit('shade', (1, .62, .32), 3.2), 64, (2.75, 1.9, 0)); area((2.75, 1.9, 1.40), (2.75, 1.9, 0), .3, 22, (1, .68, .38)); gltf('DiffuseTransmissionPlant', (-3.4, 2.1, 0), .4, 1.25)
    for x, z in ((-.55, 2.35), (-.25, 2.05), (.1, 2.45)): lathe([(.004, .1), (.004, 1.4)], g, 12, (x, .3, z)); lathe([(.09*sin(pi*i/16), .09-.09*cos(pi*i/16)) for i in range(17)], emit('gl', (1, .70, .42), 5), 32, (x, .3, z-.08))
    sun((rad(82), 0, rad(181)), 3.0, (1, .60, .30), .03); area((-3.5, -4, 3.0), (0, .5, .5), 2.5, 150, (1, .74, .48)); area((4, -4, 2.8), (1, .5, .4), 2, 70, (1, .82, .62)); camera([(0, (-2.0, -4.6, 1.42), (.35, 1.2, 1.10), (0, .4, .8)), (90, (-.55, -3.5, 1.46), (.12, 1.4, 1.14), (0, .4, .8))], 27, 4, 'linear'); quality(exposure=.6)
def lobby():
    world('lobby', .30, 0); fl = marble('mfl', (.50, .45, .38), (.22, .15, .08), .07); obj('f', [(-9, -6, 0), (9, -6, 0), (9, 40, 0), (-9, 40, 0)], [(0, 1, 2, 3)], fl); g = gold(.2); dk = mat('inlay', (.02, .018, .017), .1, coat=.5); [box(.22, 46, .003, dk, (x, 17, .0015)) for x in (-2.0, 2.0)]; [box(4, .10, .003, dk, (0, y, .0016)) for y in range(-4, 34, 3)]
    wl = wood('pan', (.12, .065, .035), .35, (14, 14, 1)); cl = marble('col', (.035, .032, .03), (.55, .40, .22), .12); led = emit('ld', (1, .70, .40), 9); ce = mat('cel', (.42, .37, .31), .8); box(18, 46, .2, ce, (0, 17, 5.3)); [box(.12, 46, 5.2, wl, (s*5.2, 17, 2.6)) for s in (-1, 1)]
    for y in range(-3, 32, 4):
        for s in (-1, 1): box(.75, .75, 5.2, cl, (s*3.3, y, 2.6), bev=.02); box(.80, .80, .16, g, (s*3.3, y, .08), bev=.01); box(.80, .80, .10, g, (s*3.3, y, 4.9), bev=.01); box(.06, .3, 1.1, led, (s*2.90, y, 2.3)); box(.05, .36, 1.2, g, (s*2.92, y, 2.3), bev=.01); box(.06, 1.5, 3.2, D.materials.get('sconce') or mat('sconce', (.18, .10, .055), .3, coat=.4), (s*5.12, y+2, 2.3)); box(.03, .05, 4.6, led, (s*5.12, y+.9, 2.5))
        lathe([(1.05, 0), (1.10, .03), (1.10, .16), (1.05, .19)], g, 80, (0, y+2, 4.25)); lathe([(1.04, .02), (1.04, .17)], emit('rg', (1, .74, .46), 6), 80, (0, y+2, 4.25)); [box(.01, .01, .9, g, (cos(a)*1.05, y+2+sin(a)*1.05, 4.8)) for a in (0, 2.1, 4.2)]
        area((0, y+2, 4.15), (0, y+2, 0), 1.4, 120, (1, .80, .56))
    box(5.5, .3, 1.1, wood('rec', (.05, .03, .02), .3), (0, 24, .55)); box(5.6, .5, .05, g, (0, 23.95, 1.12)); box(10.4, .1, 5.2, mat('bk', (.05, .035, .025), .4), (0, 27, 2.6)); box(4.2, .06, 2.4, g, (0, 26.9, 2.9), bev=.02); box(4.0, .06, 2.2, emit('bkl', (1, .60, .28), .55), (0, 26.86, 2.9)); [gltf('DiffuseTransmissionPlant', (s*4.3, 10, 0), .3, 1.5) for s in (-1, 1)]
    a, b, r = person('Business_Male_01', 'm_walk_neutral', (.0, 1.2, 0), pi, 4, 'xy', gamma=1.4, loop=True); v = 1.5/32; area((-2, -2, 2.8), (0, 3, 1.2), 1.2, 60, (1, .82, .60)); camera([(0, (-.55, -1.55, 1.18), (.10, 4.2, 1.50), (0, 1.2, 1.3)), (90, (.35, -1.35+90*v, 1.26), (-.02, 4.6+90*v, 1.52), (0, 1.2+90*v, 1.3))], 32, 2.4, 'linear'); quality(exposure=.15)
def aerial(night=True, n=60):
    if night:
        world('night', .25, 0, bg=(.045, .026, .022), bgtop=((.004, .006, .016), .35)); downtown(citymat('night', .26, (.060, .034, .026), .0011, 2.6), 4); area((0, 0, 900), (0, 300, 0), 500, 1.6e6, (.45, .55, .9)); camera([(0, (-95, -330, 235), (5, 330, 95), None), (n, (-35, -285, 222), (5, 330, 100), None)], 30, None, 'linear'); quality(exposure=.55)
    else:
        world('sunset', .9, sunrot('sunset', rad(-112)), bg=(.93, .74, .56), bgtop=((.14, .29, .56), .5)); clouds(.7); m = citymat('day', .02, (.62, .50, .42), .00018, .2); p = next(q for q in m.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); p.inputs['Metallic'].default_value = 1; x = next(q for q in m.node_tree.nodes if q.type == 'MIX'); x.inputs[6].default_value = (.045, .043, .042, 1); x.inputs[7].default_value = (.55, .62, .70, 1); L = m.node_tree.links; at = next(q for q in m.node_tree.nodes if q.type == 'ATTRIBUTE')
        downtown(m, 9, night=False, peak=(20, 340), hmax=290); sun((rad(72), 0, rad(-22)), 7, (1, .72, .44), .02); camera([(0, (110, -330, 215), (0, 330, 105), None), (n, (45, -280, 205), (-5, 330, 108), None)], 30, None, 'linear'); quality(exposure=.5, look='AgX - High Contrast')
def l_desk():
    world('night', .30, 1.0, bg=(.012, .012, .022), bgtop=((.003, .005, .014), .5)); city(citymat('night', .40, (.020, .018, .030), .0024, 1.8), 5, 260, 70, 520, (.1, pi-.1), 190, 30, z=-70, gap=(-12, 12)); bokeh(80, ((-60, 60), (60, 180), (-42, -8)), 5, (.22, .5), 22); panes((-4.2, 3.6)); t = box(2.6, 1.3, .06, wood('dkw', (.060, .032, .018), .20), (0, 0, .87), bev=.008); 
    e = empty((-.085, -.13, .9), (0, 0, .35)); under(e, [box(.15, .13, .022, bump(mat('tray', (.03, .017, .011), .42), 200, .18), (0, 0, .011), bev=.006), box(.11, .09, .03, mat('vel', (.035, .022, .016), .95), (0, .005, .034), bev=.014)]); _, W = new(watch, secs=[(0, 40), (60, 42)], wrist=False, dial=(.012, .009, .006)); w = empty((-.083, -.140, .985), (rad(38), 0, .32), .0142); under(w, W)
    gl = mat('gls', (1, 1, 1), .0, trans=1); gl.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value = 1.45; wa = mat('wat', (.97, .99, 1), 0, trans=1); wa.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value = 1.33; G2 = [lathe([(0, .0), (.030, .0), (.033, .004), (.037, .125), (.0355, .126), (.0315, .013), (0, .011)], gl, 96, (.068, -.02, .9)), lathe([(0, .0113), (.0312, .0133), (.0341, .088), (0, .088)], wa, 96, (.068, -.02, .9))]; [setattr(o, 'visible_shadow', False) for o in G2]
    P2 = pen(); P2.location = (.02, -.29, .9065); P2.rotation_euler = (rad(90), 0, rad(62)); area((-1.0, -.5, 2.1), (0, -.1, .95), .7, 34, (1, .74, .46)).visible_glossy = False; area((-.35, -.8, 1.5), (-.08, -.14, .98), .14, 12, (1, .84, .62)); area((.9, .5, 1.6), (0, 0, .95), .4, 34, (1, .70, .40), 1.2); area((-.5, .8, 1.5), (0, 0, 1), .3, 12, (.7, .82, 1), 1)
    camera([(0, (-.15, -.50, 1.10), (-.030, .0, 1.025), (-.08, -.15, .985)), (60, (-.07, -.68, 1.12), (-.005, .05, 1.065), (-.07, -.14, .985))], 38, 1.6); quality(exposure=.45); sc().cycles.transmission_bounces = 8; sc().cycles.max_bounces = 9
# ========== VIDEO 2: the business mindset
WHO2 = 'Business_Male_04'; dkw = lambda: wood('dkwood', (.075, .040, .022), .26)
def morning(): dayworld(); officeshell(); sun((rad(66), 0, rad(150)), 3.4, (1, .80, .56)); r = next(q for q in sc().world.node_tree.nodes if q.type == 'VALTORGB').color_ramp; r.elements[0].color = (.98, .82, .64, 1); box(.1, 8, 3.4, wood('pn', (.16, .09, .05), .4, (14, 14, 1)), (3.6, -1, 1.7)); box(.03, 1.5, 1.0, mat('art', (.03, .035, .04), .6), (3.53, .3, 1.75)); box(.02, 1.56, 1.06, gold(), (3.54, .3, 1.75))
def m_laptop():
    morning(); desk(m=dkw()); chair((0, .05, 0)); arm, b, r = person(WHO2, 'm_sit_table_breathe_01', (0, 0, 0), 0, 5); e, P = laptop((0, -.50, .745), 0, 'doc', 1.2); cup((-.27, -.60, .745)); free(arm, 'L'); reach(arm, 'L', (.29, -.36, .787), (-.75, -.66, -.05), (0, 0, -1), (.7, .3, -.4), (.3, .35, .25), .1, frame=0); lidhand(arm, 'R', e, P, [(-2, 1), (6, 2), (34, 100), (40, 106), (60, 106)], (4, 34), (-.13, -.36, .80)); area((-2.2, -2.2, 2.2), (0, -.5, .8), 1.2, 60, (1, .88, .72)); camera([(0, (-.50, -1.12, 1.00), (-.03, -.44, .865), (-.05, -.5, .80)), (60, (-.36, -1.18, 1.04), (-.02, -.44, .89), (0, -.5, .84))], 42, 2.0); quality(exposure=.35)
def m_goals(): writing(WHO2, 'm_sit_table_breathe_01', reveal('gp', 'goalsA', 'goalsB', .30, .70, [(0, .22), (10, .24), (62, .61), (70, .7)]), 'week', [(0, .22, .52, 0), (10, .236, .497), (62, .60, .497), (76, .66, .46, .01), (92, .70, .44)], [(0, (.14, -.27, 1.05), (-.065, -.44, .765), (-.08, -.415, .765)), (90, (.05, -.29, 1.02), (-.085, -.44, .765), (-.085, -.415, .765))], 46, 2.4, table=dkw(), jit=0)
def m_read(): recast(name=WHO2); K.seated = lambda *a, **k: base_person(WHO2, 'm_sit_table_breathe_01', (0, 0, 0), 0, 5); book(); recam([(0, (.62, -1.10, 1.24), (.0, -.22, 1.06), (.0, -.35, 1.0)), (30, (.50, -1.14, 1.21), (.0, -.22, 1.06), (.0, -.35, 1.0))], 44, 1.8, exposure=.2)
def m_high(): hl = mat('hlt', (.85, .55, .10), .5); writing(WHO2, 'm_sit_table_breathe_01', reveal('hp', 'printA', 'printB', .30, .70, [(0, .10), (3, .12), (26, .90), (30, .92)]), 'printA', [(0, .13, .50), (3, .14, .50), (26, .88, .50), (32, .92, .50)], [(0, (.10, -.17, 1.02), (-.085, -.42, .765), (-.09, -.42, .765)), (30, (.04, -.19, 1.0), (-.095, -.42, .765), (-.095, -.42, .765))], 46, 2.4, table=dkw(), jit=0, tipmat=hl)
def m_screen(): dayworld(); officeshell(); desk(m=dkw()); monitor((0.02, -.86, 1.125), pi, k=1.5); cup((-.42, -.50, .745)); area((2.2, .2, 2.6), (0, -1, .9), 1.8, 70, (1, .90, .76)); area((-1.5, -1.5, 3.0), (-.6, -5, 1.8), 2.5, 90, (1, .84, .66)); camera([(0, (.34, -.28, 1.20), (.06, -.86, 1.13), (.06, -.86, 1.13)), (30, (.22, -.24, 1.18), (.02, -.86, 1.13), (.04, -.86, 1.13))], 40, 2.2); quality(exposure=.05)
def m_work():
    morning(); desk(m=dkw()); chair((0, .05, 0)); arm, b, r = person(WHO2, 'm_sit_table_breathe_01', (0, 0, 0), 0, 5); e, P = laptop((0, -.52, .745), 0, 'doc', 1.4); P.rotation_euler[0] = rad(106); cup((-.33, -.55, .745)); nod(arm, 'Head', (1, 0, 0), rad(12)); lids(arm); typing(arm, 90); area((.2, -1.5, 1.7), (0, -.1, 1.2), .8, 26, (1, .90, .78)); area((-2.6, -1.0, 2.2), (0, 0, 1.1), 1.4, 90, (1, .84, .64)); box(.05, .05, .9, gold(), (.62, -.80, 1.2)) if False else None
    camera([(0, (-1.60, -.52, 1.25), (.02, -.12, 1.17), (0, -.1, 1.2)), (90, (-.86, -1.18, 1.27), (.02, -.10, 1.20), (0, -.1, 1.25))], 40, 2.0); quality(exposure=.0)
def typing(arm, n, y=-.45, z=.795):
    free(arm, 'L'); free(arm, 'R'); r = random.Random(3)
    for s, x in (('L', .085), ('R', -.085)):
        for f in range(-1, n+4, 4): c = [(.35+r.uniform(-.1, .12), .45, .3) for _ in range(4)]; reach(arm, s, (x+r.uniform(-.006, .006), y+.075+r.uniform(-.004, .004), z+r.uniform(-.002, .004)), (-x*1.2, -1, -.12), (0, 0, -1), (x*8, .4, -.6), c, (.2, .15, .1), frame=f)
SHOTS = dict(l_watch=l_watch, l_coast=coast, l_pent=pent, l_lobby=lobby, l_aerial=aerial, l_desk=l_desk, m_laptop=m_laptop, m_goals=m_goals, m_read=m_read, m_high=m_high, m_screen=m_screen, m_work=m_work, m_aerial=lambda: aerial(False))
if __name__ == '__main__': from scenes2 import SHOTS2; SHOTS.update(SHOTS2)
if __name__ == '__main__': from scenes3 import SHOTS3; SHOTS.update(SHOTS3); from scenes4 import SHOTS4; from scenes5 import SHOTS5; from scenes6 import SHOTS6; from scenes7 import SHOTS7; SHOTS.update({**SHOTS4, **SHOTS5, **SHOTS6, **SHOTS7})
if __name__ == '__main__':
    n, out, sca, smp = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); fr = []
    for a in sys.argv[5:]:
        if '-' in a: r, _, st = a.partition(':'); x, y = map(int, r.split('-')); fr += range(x, y, int(st or 1))
        else: fr.append(float(a) if '.' in a else int(a))      # 12.345 = a moment between two frames
    reset(); SHOTS[n](); s = sc(); import wide; wide.apply(n); s.render.resolution_percentage = sca; s.cycles.samples = smp; s.cycles.adaptive_threshold = float(os.environ.get('NOISE', .08)); os.makedirs(out, exist_ok=True); s.render.threads_mode = 'FIXED'; s.render.threads = int(os.environ.get('THR', 4))
    for f in fr:
        p = f'{out}/{n}_{f:08.3f}.png' if isinstance(f, float) else f'{out}/{n}_{f:04d}.png'
        if os.path.exists(p) and not os.environ.get('FORCE'): continue
        t = time.time(); s.frame_set(int(f), subframe=f-int(f)); s.render.filepath = p+'.tmp.png'; bpy.ops.render.render(write_still=True); os.rename(p+'.tmp.png', p); print(f'>> {n} {f} {time.time()-t:.1f}s', flush=True)
