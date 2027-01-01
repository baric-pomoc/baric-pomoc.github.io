"""16:9 versions of the sets: with WIDE set, the frame turns to landscape and each shot gets its own lens factor and shift."""
import os, bpy
SETUP = {'n_wallet': (1.75, .02, .0), 'l_desk': (2.0, -.02, -.16), 'b_shop': (1.75, -.16, 0), 'k_lux': (1.75, -.14, 0), 'b_buy': (1.85, -.02, -.07), 'd_night': (1.5, 0, -.05), 'r_window': (1.85, .06, -.03, 1.4), 'b_raise': (1.4, .05, -.08), 'm_read': (1.35, 0, .05), 'n_ask': (1.6, .05, .04), 'n_build': (1.6, .05, -.02)}      # shot: (lens factor, shift x, shift y[, time factor of the camera move]); shift in frame heights, + = look right / up
def apply(n):
    if not os.environ.get('WIDE'): return
    s = bpy.context.scene; c = s.camera.data; s.render.use_border = s.render.use_crop_to_border = False; k, dx, dy, *ts = SETUP.get(n, (1.5, 0, 0)); s.render.resolution_x, s.render.resolution_y = 1920, 1080; c.lens *= k; c.shift_x += dx; c.shift_y += dy
    for f in (c.animation_data.action.layers[0].strips[0].channelbags[0].fcurves if c.animation_data and c.animation_data.action else []):
        if f.data_path == 'lens':
            for p in f.keyframe_points: p.co[1] *= k; p.handle_left[1] *= k; p.handle_right[1] *= k
    for q in ((s.camera, c, c.dof.focus_object) if ts else ()):
        if q and q.animation_data and q.animation_data.action:
            for f in q.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
                for p in f.keyframe_points: p.co[0] *= ts[0]; p.handle_left[0] *= ts[0]; p.handle_right[0] *= ts[0]
    if n in ('b_shop', 'k_lux', 'b_buy'):      # the widescreen frame sees past the set: close it with a dark wall (seen by the camera and in the floor)
        m = bpy.data.meshes.new('bk'); m.from_pydata([(-60, 12, -5), (60, 12, -5), (60, 12, 40), (-60, 12, 40), (20, -20, -5), (20, 12, -5), (20, 12, 40), (20, -20, 40)], [], [(0, 1, 2, 3), (4, 5, 6, 7)]); o = bpy.data.objects.new('bk', m); s.collection.objects.link(o); o.visible_diffuse = o.visible_shadow = False; a = bpy.data.materials.new('bk'); a.use_nodes = True; p = a.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (.006, .005, .004, 1); p.inputs['Specular IOR Level'].default_value = 0; m.materials.append(a)
