"""Blender kit for the Wealth & Prestige live-action style Shorts: materials, people, car, watch, city, camera."""
import bpy, math, random, os
from mathutils import Vector, Matrix
from math import pi, sin, cos, radians as rad
RB = os.environ.get('ROCKETBOX', '/home/user/microsoft/microsoft-rocketbox')+'/Assets/'
KH = os.environ.get('KHRONOS', '/home/user/khronosgroup/gltf-sample-assets')+'/Models/'
HD = os.environ.get('HDRI', '/tmp/claude-0/s/228881881251/scratchpad/rich/hdri')+'/'
D = bpy.data; GOLD = (.83, .58, .27)
sc = lambda: bpy.context.scene
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = sc(); s.world = D.worlds.new('w'); s.render.fps = 30; return s
# ---------- materials
def mat(name, col=(.5, .5, .5), rough=.5, metal=0, **k):
    m = D.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*col, 1); p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal
    for a, v in k.items():
        n = {'coat': 'Coat Weight', 'coatr': 'Coat Roughness', 'spec': 'Specular IOR Level', 'aniso': 'Anisotropic', 'trans': 'Transmission Weight', 'sheen': 'Sheen Weight', 'sss': 'Subsurface Weight', 'alpha': 'Alpha', 'emit': 'Emission Strength'}[a]; p.inputs[n].default_value = v
        if a == 'emit': p.inputs['Emission Color'].default_value = (*col, 1)
        if a == 'sss': p.inputs['Subsurface Radius'].default_value = (.012, .005, .003)
    return m
def nodes(m): t = m.node_tree; return t, t.nodes, (lambda a, b: t.links.new(a, b))
def bump(m, scale=300, k=.2, kind='ShaderNodeTexNoise', dist=.001, detail=4, stretch=None):
    t, N, L = nodes(m); n = N.new(kind); n.inputs['Scale'].default_value = scale; b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = k; b.inputs['Distance'].default_value = dist
    c = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); L(c.outputs['Object'], mp.inputs[0]); L(mp.outputs[0], n.inputs['Vector']); mp.inputs['Scale'].default_value = stretch or (1, 1, 1)
    if 'Detail' in n.inputs: n.inputs['Detail'].default_value = detail
    L(n.outputs[0], b.inputs['Height']); L(b.outputs[0], N['Principled BSDF'].inputs['Normal']); return m
def emit(name, col, k):
    m = D.materials.new(name); m.use_nodes = True; t, N, L = nodes(m); N.clear(); e = N.new('ShaderNodeEmission'); o = N.new('ShaderNodeOutputMaterial'); e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = k; L(e.outputs[0], o.inputs[0]); return m
def glass(name='glass', tint=(1, 1, 1), refl=1.0, rough=0.0):
    """Clear pane: fresnel reflection over plain transparency (no caustic noise)."""
    m = D.materials.new(name); m.use_nodes = True; t, N, L = nodes(m); N.clear(); g = N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = rough; tr = N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (*tint, 1); f = N.new('ShaderNodeFresnel'); f.inputs[0].default_value = 1.45; mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = refl; x = N.new('ShaderNodeMixShader'); o = N.new('ShaderNodeOutputMaterial'); L(f.outputs[0], mu.inputs[0]); L(mu.outputs[0], x.inputs[0]); L(tr.outputs[0], x.inputs[1]); L(g.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); return m
def imgmat(name, path, rough=.4, emitk=0, coat=0):
    m = mat(name, rough=rough, coat=coat); t, N, L = nodes(m); i = N.new('ShaderNodeTexImage'); i.image = D.images.load(path); p = N['Principled BSDF']; L(i.outputs[0], p.inputs['Base Color'])
    if emitk: L(i.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = emitk
    return m
# ---------- geometry
def obj(name, verts, faces, m=None, smooth=False, loc=(0, 0, 0), rot=(0, 0, 0)):
    me = D.meshes.new(name); me.from_pydata(verts, [], faces); me.update(); o = D.objects.new(name, me); sc().collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    if m: me.materials.append(m)
    if smooth: me.shade_smooth()
    return o
def bevel(o, w, seg=3): b = o.modifiers.new('b', 'BEVEL'); b.width = w; b.segments = seg; b.limit_method = 'ANGLE'; o.data.shade_smooth(); b.harden_normals = True; return o
def box(w, d, h, m, loc=(0, 0, 0), rot=(0, 0, 0), bev=0, seg=3):
    x, y, z = w/2, d/2, h/2; v = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]; o = obj('box', v, [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, False, loc, rot); return bevel(o, bev, seg) if bev else o
def lathe(prof, m, n=96, loc=(0, 0, 0), rot=(0, 0, 0), smooth=True, bev=0):
    v = [(r*cos(2*pi*j/n), r*sin(2*pi*j/n), z) for r, z in prof for j in range(n)]; f = [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(len(prof)-1) for j in range(n)]
    if prof[0][0] > 1e-6: pass
    o = obj('lathe', v, f, m, smooth, loc, rot)
    if bev: bevel(o, bev, 2)
    elif smooth: o.data.set_sharp_from_angle(angle=rad(35))
    return o
def prism(pts, h, m, loc=(0, 0, 0), rot=(0, 0, 0), bev=0):
    n = len(pts); o = obj('prism', [(x, y, 0) for x, y in pts]+[(x, y, h) for x, y in pts], [tuple(range(n))[::-1], tuple(range(n, 2*n))]+[(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], m, False, loc, rot); return bevel(o, bev, 2) if bev else o
def curve(pts, r, m, cyclic=False, res=12, taper=None):
    c = D.curves.new('c', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 4; c.resolution_u = res; c.use_fill_caps = True; s = c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1); s.use_cyclic_u = cyclic
    for p, q in zip(s.bezier_points, pts): p.co = q[:3]; p.handle_left_type = p.handle_right_type = 'AUTO'; p.radius = q[3] if len(q) > 3 else 1
    o = D.objects.new('c', c); sc().collection.objects.link(o); c.materials.append(m); return o
FONTS = {}
def text(s, size, m, loc, rot=(0, 0, 0), font=None, depth=0, align='CENTER'):
    c = D.curves.new('t', 'FONT'); c.body = s; c.size = size; c.align_x = align; c.align_y = 'CENTER'; c.extrude = depth
    if font: c.font = FONTS.setdefault(font, D.fonts.load(font))
    o = D.objects.new('t', c); sc().collection.objects.link(o); o.location = loc; o.rotation_euler = rot; c.materials.append(m); return o
def empty(loc=(0, 0, 0), rot=(0, 0, 0), s=1): e = D.objects.new('e', None); sc().collection.objects.link(e); e.location = loc; e.rotation_euler = rot; e.scale = (s,)*3; return e
def under(e, objs):
    for o in objs:
        if o.parent is None and o is not e: o.parent = e
    return e
def new(fn, *a, **k): n = set(D.objects); r = fn(*a, **k); return r, [o for o in D.objects if o not in n]
# ---------- light, world, camera
def area(loc, to, size, power, col=(1, 1, 1), sy=None, cam=False):
    l = D.lights.new('a', 'AREA'); l.energy = power; l.color = col; l.size = size
    if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    o = D.objects.new('a', l); sc().collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = cam; return o
def world(hdri=None, k=1, rot=0, bg=None, bgtop=None):
    """HDRI lights the set; bg (and bgtop) is the plain sky colour the camera sees."""
    w = sc().world; w.use_nodes = True; t = w.node_tree; N, L = t.nodes, t.links.new; N.clear(); o = N.new('ShaderNodeOutputWorld'); b = N.new('ShaderNodeBackground'); b.inputs[1].default_value = k
    if hdri:
        e = N.new('ShaderNodeTexEnvironment'); e.image = D.images.load(HD+hdri+'.exr'); m = N.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value = (0, 0, rot); c = N.new('ShaderNodeTexCoord'); L(c.outputs['Generated'], m.inputs[0]); L(m.outputs[0], e.inputs[0]); L(e.outputs[0], b.inputs[0])
    else: b.inputs[0].default_value = (0, 0, 0, 1)
    if bg is None: L(b.outputs[0], o.inputs[0]); return
    b2 = N.new('ShaderNodeBackground'); b2.inputs[0].default_value = (*bg, 1); lp = N.new('ShaderNodeLightPath'); x = N.new('ShaderNodeMixShader'); L(lp.outputs['Is Camera Ray'], x.inputs[0]); L(b.outputs[0], x.inputs[1]); L(b2.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0])
    if bgtop is not None:
        c = N.new('ShaderNodeTexCoord'); s = N.new('ShaderNodeSeparateXYZ'); r = N.new('ShaderNodeValToRGB'); L(c.outputs['Generated'], s.inputs[0]); L(s.outputs[2], r.inputs[0]); L(r.outputs[0], b2.inputs[0]); r.color_ramp.elements[0].color = (*bg, 1); r.color_ramp.elements[1].color = (*bgtop[0], 1); r.color_ramp.elements[1].position = bgtop[1]
        for p, col in bgtop[2:]: r.color_ramp.elements.new(p).color = (*col, 1)
def camera(keys, lens=50, fstop=2.8, interp='smooth'):
    """keys: [(frame, position, look-at, focus point or None)]; positions are eased between keys."""
    c = D.cameras.new('cam'); o = D.objects.new('cam', c); s = sc(); s.collection.objects.link(o); s.camera = o; c.lens = lens; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.clip_start = .01; c.clip_end = 3000; c.dof.use_dof = fstop is not None; c.dof.aperture_fstop = fstop or 8; c.dof.aperture_blades = 9
    f0, f1 = keys[0][0], keys[-1][0]
    for f in range(f0-1, f1+2):
        i = max(0, min(len(keys)-2, next((j for j in range(len(keys)-1) if f <= keys[j+1][0]), len(keys)-2))); a, b = keys[i], keys[i+1]; k = (f-a[0])/(b[0]-a[0]); k = k if interp == 'linear' else k*.55+.45*(max(0, min(1, k))**2*(3-2*max(0, min(1, k))))
        p = Vector(a[1]).lerp(Vector(b[1]), k); l = Vector(a[2]).lerp(Vector(b[2]), k); g = Vector(a[3] or a[2]).lerp(Vector(b[3] or b[2]), k); o.location = p; o.rotation_euler = (l-p).to_track_quat('-Z', 'Y').to_euler(); fw = (l-p).normalized(); c.dof.focus_distance = max(.02, (g-p).dot(fw)); o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f); c.dof.keyframe_insert('focus_distance', frame=f)
    return o
def key(o, path, kv, idx=-1):
    for f, v in kv:
        setattr(o, path, v) if idx < 0 else getattr(o, path).__setitem__(idx, v); o.keyframe_insert(path, index=idx, frame=f)
def quality(scale=100, samples=24, exposure=0, look='AgX - Medium High Contrast', blur=True, bounces=5):
    s = sc(); s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .04; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'FAST'; c.max_bounces = bounces; c.diffuse_bounces = 2; c.glossy_bounces = 4; c.transmission_bounces = 4; c.transparent_max_bounces = 12; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.sample_clamp_direct = 30; c.use_light_tree = True; c.seed = 7
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = 1080, 1920, scale; s.render.use_persistent_data = True; s.render.use_motion_blur = blur; s.render.motion_blur_shutter = .4; s.view_settings.view_transform = 'AgX'; s.view_settings.look = look; s.view_settings.exposure = exposure; s.render.image_settings.file_format = 'PNG'; s.render.image_settings.compression = 15
# ---------- people (Microsoft Rocketbox, MIT) with recorded motion
def person(name, anim=None, loc=(0, 0, 0), rz=0, offset=0, folder='static', speed=1, sub=1, gamma=1, sat=1, loop=False, inplace=False):
    """offset = clip frame shown at scene frame 0."""
    n = set(D.objects); bpy.ops.wm.fbx_import(filepath=f'{RB}Avatars/Professions/{name}/Export/{name}.fbx'); O = [o for o in D.objects if o not in n]; arm = next(o for o in O if o.type == 'ARMATURE'); body = next(o for o in O if o.type == 'MESH'); T = f'{RB}Avatars/Professions/{name}/Textures/'
    for m in body.data.materials:
        t, N, L = nodes(m); p = N['Principled BSDF']; tx = {}
        for i in [x for x in N if x.type == 'TEX_IMAGE']:
            f = os.path.basename((i.image.filepath if i.image else '').replace('\\', '/')); im = D.images.load(T+f, check_existing=True); i.image = im
            for k in ('color', 'specular', 'normal'):
                if f.endswith(k+'.tga'): tx.setdefault(k, i)
            if 'color' not in f: im.colorspace_settings.name = 'Non-Color'
        head = 'head' in m.name
        if sat != 1 and not head and 'color' in tx: g = N.new('ShaderNodeHueSaturation'); g.inputs['Saturation'].default_value = sat; L(tx['color'].outputs[0], g.inputs['Color']); w = N.new('ShaderNodeVectorMath'); w.operation = 'MULTIPLY'; w.inputs[1].default_value = (1, .84, .64); L(g.outputs[0], w.inputs[0]); L(w.outputs[0], p.inputs['Base Color'])
        if gamma != 1 and not head and 'color' in tx: g = N.new('ShaderNodeGamma'); g.inputs[1].default_value = gamma; L(tx['color'].outputs[0], g.inputs[0]); L(g.outputs[0], p.inputs['Base Color'])
        for q in ('Roughness', 'Metallic', 'Specular IOR Level', 'Specular Tint'):
            for l in list(p.inputs[q].links): t.links.remove(l)
        p.inputs['Metallic'].default_value = 0; p.inputs['Roughness'].default_value = .5 if head else .62; p.inputs['Specular IOR Level'].default_value = .4
        if head: p.inputs['Subsurface Weight'].default_value = .12; p.inputs['Subsurface Radius'].default_value = (.01, .004, .002); p.inputs['Subsurface Scale'].default_value = 1
        if 'opacity' not in m.name:
            for l in list(p.inputs['Alpha'].links): t.links.remove(l)
            p.inputs['Alpha'].default_value = 1
    if sub: q = body.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = sub
    body.data.shade_smooth(); root = empty(loc, (0, 0, rz)); arm.parent = root
    if anim:
        n = set(D.objects); bpy.ops.wm.fbx_import(filepath=f'{RB}Animations/all_animations_max_motextr_{folder}/{anim}.max.fbx'); A = [o for o in D.objects if o not in n]; src = next(o for o in A if o.type == 'ARMATURE'); act, slot = src.animation_data.action, src.animation_data.action_slot
        # Clip and avatar rest poses differ, so copy each bone's armature-space rotation instead of the raw curves.
        a, b = act.frame_range; arm.animation_data_clear(); arm.animation_data_create(); order = [x for x in arm.data.bones if x.name in src.pose.bones]; RL = {x.name: ((x.parent.matrix_local.inverted() @ x.matrix_local) if x.parent else x.matrix_local).to_quaternion().inverted() for x in order}; last = {}; sc().frame_set(int(a)); l0 = src.matrix_world.translation.copy(); sc().frame_set(int(b)); stride = src.matrix_world.translation-l0
        for f in range(-3, 140):
            u = offset+f*speed; L2 = b-a; lap = math.floor(u/L2) if loop else 0; u = u-lap*L2 if loop else u % (2*L2) if folder == 'static' else max(0, min(L2, u)); u = 2*L2-u if u > L2 else u; sc().frame_set(int(a+u), subframe=(a+u) % 1); P = {x.name: src.pose.bones[x.name].matrix.to_quaternion() for x in order}
            for x in order:
                q = RL[x.name] @ ((P[x.parent.name].inverted() @ P[x.name]) if x.parent else P[x.name]); p0 = last.get(x.name)
                if p0 and p0.dot(q) < 0: q.negate()
                last[x.name] = q; pb = arm.pose.bones[x.name]; pb.rotation_quaternion = q; pb.keyframe_insert('rotation_quaternion', frame=f)
            l, q, _ = src.matrix_world.decompose(); arm.rotation_mode = 'QUATERNION'; arm.location = l*(0 if inplace else 1)+(Vector((0, 0, l.z)) if inplace else stride*lap); arm.rotation_quaternion = q; arm.keyframe_insert('location', frame=f); arm.keyframe_insert('rotation_quaternion', frame=f)
        sc().frame_set(0)
        for o in A: D.objects.remove(o)
    arm['root'] = root; return arm, body, root
def bone(arm, name): bpy.context.view_layer.update(); return arm.matrix_world @ arm.pose.bones['Bip01 '+name].matrix
# ---------- car (CarConcept, CC BY 4.0), repainted black and unbadged
CARZ = 0
def car(loc=(0, 0, 0), rz=0):
    n = set(D.objects); bpy.ops.import_scene.gltf(filepath=KH+'CarConcept/glTF-Binary/CarConcept.glb'); O = [o for o in D.objects if o not in n]
    paint = mat('paint', (.004, .0045, .006), .22, .3, coat=1, coatr=.015); trim = mat('trim', (.012, .012, .014), .28, .2, coat=.6, coatr=.05); lea = bump(mat('lea', (.03, .028, .027), .45), 200, .15); tan = bump(mat('tan', (.16, .075, .035), .45), 200, .15); rim = mat('rim', (.35, .34, .33), .22, 1); rimd = mat('rimd', (.03, .03, .032), .3, .8); rub = mat('rub', (.012, .012, .012), .75)
    M = {'Paint 1': paint, 'Paint 2': trim, 'Glass': glass('cg', (.10, .11, .12), 1.0), 'Headlight': emit('hl', (1, .93, .82), 26), 'Brakelight': emit('bl', (1, .02, .01), 14), 'Signallight': emit('sl', (1, .25, .02), .6), 'Interior 1': lea, 'Interior 2': lea, 'Interior 3': tan, 'Tireside': rub, 'Rim1': rim, 'Rim2': rimd, 'License': trim, 'Hardware': rim, 'Dashboard': lea, 'Panel Sides': lea, 'Mirror': mat('mir', (.9, .9, .9), .02, 1), 'Brake': mat('br', (.5, .3, .08), .3, .7)}
    for o in O:
        if o.type == 'MESH':
            for s in o.material_slots:
                k = next((v for q, v in M.items() if s.material.name.startswith(q)), None)
                if k: s.material = k
    e = empty((loc[0], loc[1], loc[2]+CARZ), (0, 0, rz)); return under(e, O)
# ---------- dress watch, modelled here. 1 unit = 1 cm; dial faces +z, 12 o'clock is +y.
def watch(metal='gold', dial=(.004, .005, .009), secs=None, strap=True, wrist=True, h=10, mi=9):
    g = mat('wgold', (.87, .60, .33), .13, 1) if metal == 'gold' else mat('wsteel', (.72, .73, .75), .13, 1); gb = mat('wbr', (.80, .56, .31) if metal == 'gold' else (.6, .61, .63), .34, 1, aniso=.6); O = []
    A = lambda o: (O.append(o), o)[1]
    A(lathe([(0, -.55), (1.75, -.55), (1.95, -.42), (2.0, -.2), (2.0, .16), (1.95, .24)], gb, 128)); A(lathe([(1.95, .22), (2.03, .27), (2.05, .34), (2.0, .43), (1.88, .5), (1.78, .515), (1.74, .5), (1.73, .40), (1.73, .2)], g, 160))
    dm = mat('dial', dial, .3, .75, coat=1, coatr=.03); t, N, L = nodes(dm); c = N.new('ShaderNodeTexCoord'); gr = N.new('ShaderNodeTexGradient'); gr.gradient_type = 'RADIAL'; L(c.outputs['Object'], gr.inputs[0]); nz = N.new('ShaderNodeTexNoise'); nz.noise_dimensions = '1D'; nz.inputs['Scale'].default_value = 260; L(gr.outputs[0], nz.inputs['W']); mr = N.new('ShaderNodeMapRange'); mr.inputs[3].default_value = .2; mr.inputs[4].default_value = .5; L(nz.outputs[0], mr.inputs[0]); L(mr.outputs[0], N['Principled BSDF'].inputs['Roughness'])
    A(lathe([(0, .2), (1.73, .2)], dm, 128)); wh = mat('wprint', (.8, .76, .68), .5); A(lathe([(1.73, .2), (1.70, .24), (1.60, .24), (1.585, .205)], mat('reh', (.006, .007, .01), .3, .4), 160))
    for i in range(60): a = pi/2-2*pi*i/60; A(box(.075 if i % 5 else .10, .010 if i % 5 else .02, .004, wh, (1.648*cos(a), 1.648*sin(a), .242), (0, 0, a)))
    for i in range(12):
        a = pi/2-2*pi*i/12
        if i in (3, 6, 9): A(box(.13, .06, .055, g, (1.50*cos(a), 1.50*sin(a), .225), (0, 0, a), .012)); continue
        for d in ((-.055, .055) if i == 0 else (0,)): A(box(.40, .066, .06, g, (1.36*cos(a)-d*sin(a), 1.36*sin(a)+d*cos(a), .228), (0, 0, a), .014))
    sdm = mat('sub', (.012, .013, .018), .35, .8); 
    for j, (x, y) in enumerate(((.78, 0), (-.78, 0), (0, -.78))):
        A(lathe([(0, .204), (.43, .204)], sdm, 64, (x, y, 0))); A(lathe([(.43, .203), (.445, .222), (.47, .222), (.485, .203)], g, 96, (x, y, 0)))
        for i in range(12): a = 2*pi*i/12; A(box(.06, .011, .003, wh, (x+.37*cos(a), y+.37*sin(a), .206), (0, 0, a)))
        a = (2.2, .7, -1.0)[j]; A(box(.36, .022, .012, g, (x+.12*cos(a), y+.12*sin(a), .222), (0, 0, a))); A(lathe([(0, .235), (.035, .235), (.04, .21)], g, 24, (x, y, 0)))
    def hand(l, w, z, ang, m2): e = empty((0, 0, z), (0, 0, ang)); o = prism([(-w*.35, -.28), (w*.35, -.28), (w, .22), (0, l), (-w, .22)], .022, m2, bev=.012); o.parent = e; O.append(e); return e
    hand(.98, .075, .27, -2*pi*(h+mi/60)/12, g); hand(1.45, .058, .30, -2*pi*mi/60, g); e = empty((0, 0, .335)); s = box(.016, 2.0, .010, g, (0, .52, 0)); s2 = lathe([(0, .012), (.07, .012), (.075, -.01)], g, 32); s3 = box(.05, .3, .012, g, (0, -.42, 0), bev=.005)
    for q in (s, s2, s3): q.parent = e
    O.append(e); a = secs or [(0, 0), (60, 2)]; key(e, 'rotation_euler', [(f, -2*pi*v/60) for f, v in a], 2)
    ca = lathe([(0, .505), (1.4, .505), (1.70, .49), (1.735, .46), (1.735, .43)], glass('crys', (1, 1, 1), .55), 96); ca.visible_shadow = False; A(ca)
    k = [(r*(1.06 if i % 2 else 1), i) for i, r in enumerate([.27]*48)]; cr = obj('crown', [(r*cos(2*pi*i/48), r*sin(2*pi*i/48), z) for z in (0, .26) for r, i in k], [tuple(range(48))[::-1], tuple(range(48, 96))]+[(i, (i+1) % 48, 48+(i+1) % 48, 48+i) for i in range(48)], g, loc=(2.02, 0, -.08), rot=(0, pi/2, 0)); bevel(cr, .012, 2); A(cr)
    for y in (.95, -.95): q = lathe([(0, .3), (.13, .3), (.15, .27), (.15, .12), (.09, .1), (.09, -.2)], g, 40, (1.72, y, -.08), (0, pi/2, 0)); q.rotation_euler = (0, pi/2, math.atan2(y, 1.72)); A(q)
    for sx in (-1, 1):
        for sy in (-1, 1): A(prism([(sx*.98-.17, sy*1.55), (sx*.98+.17, sy*1.55), (sx*.98+.15, sy*2.42), (sx*.98-.15, sy*2.42)][::sy], .5, g, (0, 0, -.42), (sy*-.16, 0, 0), .05))
    a, b = 3.0, 2.45; zc = -.45-b      # wrist ellipse: a = half width (y), b = half height (z)
    if strap:
        st = bump(mat('strap', (.012, .009, .008), .42, coat=.15, coatr=.3), 7, .55, 'ShaderNodeTexVoronoi', .03); stm = mat('stitch', (.55, .42, .28), .7); V, F = [], []; n = 90; W = 1.62
        for i in range(n+1):
            th = lerp(.52, 2*pi-.52, i/n); y, z = (a+.1)*sin(th), zc+(b+.12)*cos(th); ny, nz = sin(th), cos(th); w = W*(1-.12*min(1, min(i, n-i)/20))/2; tk = .2+.1*max(0, 1-min(i, n-i)/14)
            for x, e in ((-w, 0), (-w*.86, tk*.85), (0, tk), (w*.86, tk*.85), (w, 0)): V.append((x, y+ny*e, z+nz*e))
        for i in range(n):
            for j in range(4): F.append((i*5+j, i*5+j+1, i*5+j+6, i*5+j+5))
        A(obj('strap', V, F, st, True))
        for i in range(2, n-2):
            for x in (-1, 1): p, q = Vector(V[i*5+(1 if x < 0 else 3)]), Vector(V[(i+1)*5+(1 if x < 0 else 3)]); d = q-p; m1 = (p+q)/2+Vector((0, 0, 0)); o = box(.035, d.length*.62, .03, stm, m1, (math.atan2(d.z, d.y), 0, 0)); A(o)
    if wrist:
        sk = mat('skin', (.42, .235, .155), .45, sss=.2); bump(sk, 9, .25, dist=.03, detail=8); tube = lambda x0, x1, ra, rb, m2, z0=0, n=72, fold=0: obj('t', [(lerp(x0, x1, i/40), (ra(i/40)+fold*sin(5*2*pi*j/n+i*.3))*sin(2*pi*j/n), zc+z0+(rb(i/40)+fold*sin(3*2*pi*j/n+i*.5))*cos(2*pi*j/n)) for i in range(41) for j in range(n)], [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(40) for j in range(n)], m2, True)
        A(tube(-7, 5.5, lambda k: a+.02+.5*max(0, k-.7)**1.5*4, lambda k: b+.05, sk)); cl = bump(mat('shirt', (.80, .80, .81), .8, sheen=.3), 26, .25, 'ShaderNodeTexChecker', .006); su = mat('suit', (.010, .0105, .013), .78, sheen=.35); bump(su, 14, .5, 'ShaderNodeTexWave', .01, stretch=(1, 1, 1))
        for (x0, x1, r, m2, th) in ((-9, -2.35, .42, cl, .10), (-12, -2.85, .85, su, .2)):
            o = tube(x0, x1, lambda k, r=r: a+r+.1*(1-k), lambda k, r=r: b+r+.1*(1-k), m2, -.12, fold=.03); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = th; q.offset = 1; A(o); bevel(o, .05, 3)
    return O
def lerp(a, b, k): return a+(b-a)*k
# ---------- city: one mesh of towers; windows come from the shader
def citymat(mode='night', lit=.42, haze=(.02, .03, .06), hz=.004, k=1.0):
    m = D.materials.new('city'); m.use_nodes = True; t, N, L = nodes(m); N.clear(); o = N.new('ShaderNodeOutputMaterial'); uv = N.new('ShaderNodeUVMap'); uv.uv_map = 'uv'; at = N.new('ShaderNodeAttribute'); at.attribute_name = 'seed'; at.attribute_type = 'GEOMETRY'
    def M(op, a, b=None, c=None):
        n = N.new('ShaderNodeMath'); n.operation = op
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L(v, n.inputs[i])
        return n.outputs[0]
    s = N.new('ShaderNodeSeparateXYZ'); L(uv.outputs[0], s.inputs[0]); sd = at.outputs['Fac']; wx = M('ADD', 1.3, M('MULTIPLY', sd, 1.1)); u, v = M('DIVIDE', s.outputs[0], wx), M('DIVIDE', s.outputs[1], 3.6); fu, fv = M('FRACT', u), M('FRACT', v)
    win = M('MULTIPLY', M('MULTIPLY', M('GREATER_THAN', fu, .1), M('LESS_THAN', fu, .9)), M('MULTIPLY', M('GREATER_THAN', fv, .22), M('LESS_THAN', fv, .86))); cv = N.new('ShaderNodeCombineXYZ'); L(M('FLOOR', u), cv.inputs[0]); L(M('FLOOR', v), cv.inputs[1]); L(M('MULTIPLY', sd, 97), cv.inputs[2]); wn = N.new('ShaderNodeTexWhiteNoise'); L(cv.outputs[0], wn.inputs[0]); fl = N.new('ShaderNodeTexWhiteNoise'); cf = N.new('ShaderNodeCombineXYZ'); L(M('FLOOR', v), cf.inputs[1]); L(M('MULTIPLY', sd, 31), cf.inputs[2]); L(cf.outputs[0], fl.inputs[0])
    on = M('LESS_THAN', wn.outputs[0], M('MULTIPLY', lit, M('ADD', .35, M('MULTIPLY', fl.outputs[0], 1.3)))); ge = N.new('ShaderNodeNewGeometry'); sn = N.new('ShaderNodeSeparateXYZ'); L(ge.outputs['True Normal'], sn.inputs[0]); side = M('LESS_THAN', M('ABSOLUTE', sn.outputs[2]), .5); em = M('MULTIPLY', M('MULTIPLY', win, on), side); cr = N.new('ShaderNodeValToRGB'); L(M('FRACT', M('ADD', M('MULTIPLY', sd, 7.3), M('MULTIPLY', wn.outputs[0], .5))), cr.inputs[0]); E = cr.color_ramp; E.elements[0].color = (1, .62, .28, 1); E.elements[1].color = (.75, .86, 1, 1); E.elements.new(.7).color = (1, .74, .44, 1)
    p = N.new('ShaderNodeBsdfPrincipled'); mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L(M('MULTIPLY', win, side), mx.inputs['Factor']); C = {'night': ((.03, .032, .04), (.01, .013, .02)), 'day': ((.36, .36, .37), (.05, .08, .11)), 'dawn': ((.16, .14, .14), (.04, .05, .07))}[mode]; mx.inputs[6].default_value = (*C[0], 1); mx.inputs[7].default_value = (*C[1], 1); L(mx.outputs[2], p.inputs['Base Color']); L(M('SUBTRACT', .75, M('MULTIPLY', M('MULTIPLY', win, side), .65)), p.inputs['Roughness']); L(cr.outputs[0], p.inputs['Emission Color']); L(M('MULTIPLY', em, M('MULTIPLY', k, M('ADD', .3, wn.outputs[0]))), p.inputs['Emission Strength'])
    cd = N.new('ShaderNodeCameraData'); f = M('SUBTRACT', 1, M('EXPONENT', M('MULTIPLY', cd.outputs['View Distance'], -hz))); po = N.new('ShaderNodeSeparateXYZ'); L(ge.outputs['Position'], po.inputs[0]); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*haze, 1); x = N.new('ShaderNodeMixShader'); L(f, x.inputs[0]); L(p.outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); return m
def city(m, seed=1, n=240, near=40, far=420, arc=(0, pi), hmax=170, hmin=14, z=0, gap=None, peak=None):
    """Towers in the half-plane +y as seen from the origin; gap = (x0, x1) avenue left open."""
    r = random.Random(seed); V, F, UV, S = [], [], [], []; T = []; tries = 0
    while len(T) < n and tries < n*60:
        tries += 1; a, d = r.uniform(*arc), near+(far-near)*r.random()**.8; x, y = d*cos(a), d*sin(a); w, dd = r.uniform(13, 28), r.uniform(13, 28)
        if gap and gap[0]-w/2 < x < gap[1]+w/2: continue
        if any(abs(x-q[0]) < (w+q[2])/2+3 and abs(y-q[1]) < (dd+q[3])/2+3 for q in T): continue
        T.append((x, y, w, dd)); pk = math.exp(-((x-peak)/90)**2) if peak is not None else 1; h = hmin+(hmax-hmin)*r.random()**2.2*(.25+.75*pk); sd = r.random(); L = [(w, dd, 0, h)]
        if h > 60 and r.random() > .35: L.append((w*.7, dd*.7, h, h*1.14)); r.random() > .5 and L.append((w*.12, dd*.12, h*1.14, h*1.36))
        for (ww, d2, z0, z1) in L:
            i = len(V); X0, X1, Y0, Y1 = x-ww/2, x+ww/2, y-d2/2, y+d2/2; V += [(X0, Y0, z0), (X1, Y0, z0), (X1, Y1, z0), (X0, Y1, z0), (X0, Y0, z1), (X1, Y0, z1), (X1, Y1, z1), (X0, Y1, z1)]
            for q, W in (((0, 1, 5, 4), ww), ((1, 2, 6, 5), d2), ((2, 3, 7, 6), ww), ((3, 0, 4, 7), d2)): F.append(tuple(i+j for j in q)); UV += [(0, z0), (W, z0), (W, z1), (0, z1)]; S.append(sd)
            F.append((i+4, i+5, i+6, i+7)); UV += [(0, 0)]*4; S.append(sd)
    o = obj('city', V, F, m, loc=(0, 0, z)); u = o.data.uv_layers.new(name='uv')
    for i, q in enumerate(UV): u.data[i].uv = q
    at = o.data.attributes.new('seed', 'FLOAT', 'FACE'); at.data.foreach_set('value', S); return o
def wet(name='wet', col=(.012, .013, .016), r0=.05, r1=.45, scale=.6):
    m = mat(name, col, .2); t, N, L = nodes(m); c = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 5; L(c.outputs['Object'], n.inputs['Vector']); r = N.new('ShaderNodeMapRange'); r.inputs[1].default_value = .4; r.inputs[2].default_value = .65; r.inputs[3].default_value = r0; r.inputs[4].default_value = r1; L(n.outputs[0], r.inputs[0]); L(r.outputs[0], N['Principled BSDF'].inputs['Roughness']); f = N.new('ShaderNodeTexNoise'); f.inputs['Scale'].default_value = 70; L(c.outputs['Object'], f.inputs['Vector']); b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .12; b.inputs['Distance'].default_value = .004; L(f.outputs[0], b.inputs['Height']); L(b.outputs[0], N['Principled BSDF'].inputs['Normal']); return m
def bokeh(n, box3, seed, size=(.03, .07), k=30, cols=((1, .62, .28), (1, .82, .6), (.7, .82, 1), (1, .25, .15))):
    r = random.Random(seed); ms = [emit(f'bk{i}', c, k) for i, c in enumerate(cols)]
    for i in range(n): s = r.uniform(*size); lathe([(0, -s), (s*.7, -s*.7), (s, 0), (s*.7, s*.7), (0, s)], ms[r.choices(range(len(ms)), (5, 4, 2, 1)[:len(ms)])[0]], 10, tuple(r.uniform(*q) for q in box3))

def channels(arm): a = arm.animation_data; return a.action.layers[0].strips[0].channelbag(a.action_slot).fcurves
# ---------- posing: analytic arm IK plus finger curl, on top of the recorded body motion
def free(arm, side):
    """Take one arm out of the recorded clip so it can be posed by hand."""
    c = channels(arm); [c.remove(f) for f in list(c) if any(f'Bip01 {side} {b}' in f.data_path for b in ('UpperArm', 'Forearm', 'Hand', 'Finger'))]
def turn(arm, name, q):
    pb = arm.pose.bones['Bip01 '+name]; M = arm.matrix_world @ pb.matrix; h = M.translation.copy(); pb.matrix = arm.matrix_world.inverted() @ (Matrix.Translation(h) @ q.to_matrix().to_4x4() @ Matrix.Translation(-h) @ M); pb.scale = (1, 1, 1); pb.location = (0, 0, 0); bpy.context.view_layer.update()
def reach(arm, side, wrist, along, palm, pole=(0, 0, -1), curl=(.3, .4, .3), thumb=.2, spread=None, frame=None):
    """Put the wrist at a world point with fingers pointing `along` and the palm facing `palm`."""
    B = lambda n: (arm.matrix_world @ arm.pose.bones[f'Bip01 {side} {n}'].matrix).translation.copy(); names = ['UpperArm', 'Forearm', 'Hand']+[f'Finger{i}{j}' for i in range(5) for j in ('', 1, 2)]; bpy.context.view_layer.update()
    for n in names: p = arm.pose.bones[f'Bip01 {side} {n}']; p.rotation_quaternion = (1, 0, 0, 0)
    bpy.context.view_layer.update(); s, e, w, t = B('UpperArm'), B('Forearm'), B('Hand'), Vector(wrist); a, b = (e-s).length, (w-e).length; d = min((t-s).length, (a+b)*.999); u = (t-s).normalized(); x = (a*a-b*b+d*d)/(2*d); h = math.sqrt(max(0, a*a-x*x)); pv = Vector(pole); pv = (pv-u*pv.dot(u)).normalized(); e2 = s+u*x+pv*h
    turn(arm, side+' UpperArm', (e-s).rotation_difference(e2-s)); turn(arm, side+' Forearm', (B('Hand')-B('Forearm')).rotation_difference(t-B('Forearm')))
    def basis(al, pa): al = al.normalized(); pa = (pa-al*pa.dot(al)).normalized(); return Matrix((al, pa, al.cross(pa))).transposed()
    def cur(): al = B('Finger2')-B('Hand'); ac = B('Finger1')-B('Finger4'); return al, (al.cross(ac) if side == 'L' else ac.cross(al))
    want = basis(Vector(along), Vector(palm)); q = (want @ basis(*cur()).transposed()).to_quaternion(); ax = (B('Hand')-B('Forearm')).normalized(); tw = 2*math.atan2(Vector((q.x, q.y, q.z)).dot(ax), q.w); tw = (tw+pi) % (2*pi)-pi; from mathutils import Quaternion as Q
    turn(arm, side+' Forearm', Q(ax, tw*.55)); turn(arm, side+' Hand', (want @ basis(*cur()).transposed()).to_quaternion()); al, pa = cur(); axis = al.cross(pa).normalized()
    for i in range(1, 5):
        k = curl[i-1] if isinstance(curl[0], (tuple, list)) else curl
        for j, n in enumerate(('', 1, 2)): turn(arm, f'{side} Finger{i}{n}', Q(axis, k[j]))
    th = thumb if isinstance(thumb, (tuple, list)) else (thumb, thumb, thumb)
    for j, n in enumerate(('', 1, 2)): turn(arm, f'{side} Finger0{n}', Q((al.normalized()*(1 if side == 'L' else 1)).normalized(), th[j]*(1 if side == 'L' else -1)))
    if frame is not None:
        for n in names: arm.pose.bones[f'Bip01 {side} {n}'].keyframe_insert('rotation_quaternion', frame=frame)
    return B
def nod(arm, name, axis, ang):
    """Constant extra rotation on an animated bone (head, spine) applied over the whole clip."""
    from mathutils import Quaternion as Q
    c = [f for f in channels(arm) if f.data_path == f'pose.bones["Bip01 {name}"].rotation_quaternion']; s = sc(); f0 = s.frame_current
    fr = range(-2, 130, 6); val = []
    for f in fr: s.frame_set(f); turn(arm, name, Q(Vector(axis), ang)); val.append(arm.pose.bones['Bip01 '+name].rotation_quaternion.copy())
    for x in c: channels(arm).remove(x)
    for f, v in zip(fr, val): arm.pose.bones['Bip01 '+name].rotation_quaternion = v; arm.pose.bones['Bip01 '+name].keyframe_insert('rotation_quaternion', frame=f)
    s.frame_set(f0)

def lids(arm, ang=.42):
    """Lower the upper eyelids so the eyes read as looking down at the page."""
    for b in ('REyeBlinkTop', 'LEyeBlinkTop'):
        c = channels(arm); [c.remove(f) for f in list(c) if f'Bip01 {b}"' in f.data_path]; pb = arm.pose.bones['Bip01 '+b]; pb.rotation_quaternion = (1, 0, 0, 0); bpy.context.view_layer.update(); h = arm.matrix_world @ pb.matrix; h.translation += Vector((0, 0, -.0045)); pb.matrix = arm.matrix_world.inverted() @ h
