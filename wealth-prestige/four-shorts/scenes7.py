"""New sets for the long film (16:9): Why Most People Will Never Become Wealthy. Prefix n_."""
import math, __main__ as Z; from __main__ import *
from scenes2 import phone, home, nightroom, lamp, WHO2
from scenes4 import grin
from scenes6 import F12, mood, CALM
import scenes6 as _6, scenes as _1; base_person = _6.base_person
def n_wallet():
    """Almost nothing left: an open wallet, one small note, three coins."""
    world('lobby', .16, .8, bg=(.014, .010, .007)); box(3, 3, .05, dkw(), (0, 0, -.025)); le = mat('lea', (.085, .038, .018), .42, coat=.15); bump(le, 420, .35, 'ShaderNodeTexVoronoi', .0006); li = mat('lin', (.045, .022, .012), .6); st = mat('sti', (.55, .36, .18), .7)
    for s in (-1, 1):
        e = empty((0, 0, .0003), (0, rad(-s*1.2), 0)); O = [box(.108, .092, .005, le, (s*.055, 0, .0025), bev=.002)]
        for j in range(3): O.append(box(.096, .060-.017*j, .0022, le if j % 2 == 0 else li, (s*.056, -.012-.0085*j, .0062+.0021*j), bev=.0008)); O.append(box(.090, .0005, .0004, st, (s*.056, .0155-.017*j, .0076+.0021*j)))
        O += [box(.0006, .0026, .0006, st, (s*.1055, -.040+.0055*k, .0052)) for k in range(15)]+[box(.0026, .0006, .0006, st, (s*(.006+.0055*k), y, .0052)) for k in range(18) for y in (-.0435, .0435)]; under(e, O)
    c = mat('cd', (.50, .50, .52), .35, .5); e = empty((.056, .024, .0015), (0, rad(-1.2), rad(1.5))); under(e, [box(.0856, .020, .0009, c, (0, 0, 0), bev=.0004)])
    nt = imgmat('nt', TX+'note1.png', .8); p = plane(.150, .0635, nt, (-.062, .052, .0064), (rad(-6), rad(1), rad(7))); sub = None
    g = gold(.28); K = [(.045, -.082, .2), (.072, -.094, 1.1), (.10, -.072, 2.0)]
    for i, (x, y, a) in enumerate(K):
        o = lathe([(0, 0), (.0115, 0), (.012, .0004), (.012, .0016), (.0115, .002), (0, .0018)], g if i != 1 else mat('sil', (.62, .62, .63), .28, 1), 64, (x, y, .0002))
        if i == 2: key(o, 'location', [(0, (x-.02, y+.03, .10)), (9, (x, y, .0002)), (12, (x+.001, y, .008)), (15, (x, y, .0002))]); key(o, 'rotation_euler', [(0, (2.4, .5, a)), (9, (.35, .1, a)), (12, (-.2, .1, a)), (17, (0, 0, a))])
    area((-.5, .5, .7), (0, 0, 0), .35, 7, (1, .76, .48)); area((.6, .1, .5), (0, 0, 0), .25, 2.6, (.72, .82, 1)); camera([(0, (.03, -.40, .34), (.004, -.012, 0), (.0, -.02, .006)), (90, (-.03, -.31, .27), (.004, -.014, 0), (.0, -.02, .006))], 50, 3.2); quality(exposure=.35)
def n_modest():
    """A small, plain flat in the evening; on the old table, a serious portfolio."""
    world('night', .10, 1.0, bg=(.012, .014, .028), bgtop=((.004, .005, .014), .5)); city(citymat('night', .4, (.014, .016, .032), .0026, 1.1), 7, 160, 60, 420, (.1, pi-.1), 120, 20, z=-30); wl = mat('wl', (.42, .36, .28), .85); bump(wl, 90, .15, dist=.002); fl = wood('pine', (.26, .15, .08), .5, (1.2, 7, 1)); obj('f', [(-3, -3.5, 0), (3, -3.5, 0), (3, 1.7, 0), (-3, 1.7, 0)], [(0, 1, 2, 3)], fl); wt = mat('wt', (.62, .59, .53), .5)
    # back wall with one small window
    for a in ((1.75, 2.9, (-1.925, 1.35)), (2.55, 2.9, (1.525, 1.35))): box(a[0], .1, a[1]-.2, wl, (a[2][0], 1.75, a[2][1]))
    box(1.35, .1, .95, wl, (-.375, 1.75, .475)); box(1.35, .1, .50, wl, (-.375, 1.75, 2.45)); [box(.06, .07, 1.3, wt, (x, 1.70, 1.57)) for x in (-1.05, -.375, .30)]; [box(1.41, .07, .06, wt, (-.375, 1.70, z)) for z in (.95, 2.20)]; box(1.5, .2, .04, wt, (-.375, 1.64, .93)); cu = mat('cur', (.40, .24, .15), .9, sheen=.4)
    for x0 in (-1.30, .30): obj('cu', [(x0+i*.0125+0, 1.62+.022*sin(i*1.05), z) for z in (.55, 2.42) for i in range(24)], [(i, i+1, i+25, i+24) for i in range(23)], cu, True)
    box(.1, 6, 2.7, wl, (-3, -1, 1.35)); box(.1, 6, 2.7, wl, (2.6, -1, 1.35)); box(6, 6, .1, mat('ce', (.5, .46, .40), .9), (0, -1, 2.72)); r = random.Random(8)
    box(1.5, .55, .04, wood('ct', (.20, .12, .07), .4), (1.85, 1.42, .90)); box(1.5, .5, .88, mat('cab', (.30, .33, .29), .6), (1.85, 1.44, .44)); [box(.012, .012, .12, mat('hn', (.5, .46, .4), .35, .8), (x, 1.18, .74)) for x in (1.45, 2.0)]; lathe([(0, 0), (.085, 0), (.095, .05), (.075, .13), (.03, .16), (0, .165)], mat('ket', (.55, .12, .07), .3, coat=.5), 48, (1.6, 1.40, .92)); box(1.3, .22, .03, D.materials['ct'], (1.8, 1.58, 1.62)); [lathe([(0, 0), (.035, 0), (.038, .09), (.034, .09), (.03, .01), (0, .01)], mat(f'mg{i}', c, .4), 32, (1.35+i*.16, 1.58, 1.635)) for i, c in enumerate(((.55, .5, .42), (.2, .28, .33), (.5, .2, .12), (.55, .5, .42)))]
    gltf('DiffuseTransmissionPlant', (-1.75, 1.15, 0), .4, 1.05)
    desk(m=wood('old', (.24, .14, .075), .5)); chair((0, .05, 0)); arm, b, q = base_person(WHO2, 'm_sit_table_breathe_01', (0, 0, 0), 0, 5); nod(arm, 'Head', (1, 0, 0), rad(6)); grin(arm, -2, -1, .6); e, P = laptop((.02, -.52, .745), 0, 'folio', 1.2); P.rotation_euler[0] = rad(106); cup((-.36, -.50, .745)); cup((.40, -.62, .745)) if 0 else None; lamp((.58, -.42, .745), 20, -1)
    lathe([(.16, 0), (.14, .05), (.05, .16), (.03, .17)], mat('ls', (.52, .44, .30), .8), 64, (-.5, .9, 1.98)); lathe([(0, 0), (.04, .01), (.045, .05), (0, .09)], emit('lb', (1, .66, .34), 24), 32, (-.5, .9, 1.99)); area((-.5, .9, 1.95), (-.4, .4, .6), .25, 36, (1, .70, .40)); area((.02, -.60, .98), (0, -.05, 1.25), .25, 2.6, (.80, .88, 1)); area((-1.5, -1.6, 2.2), (0, 0, 1.1), 1.0, 22, (1, .78, .54))
    camera([(0, (-1.10, -1.90, 1.34), (-.02, .15, 1.13), (0, -.1, 1.2)), (96, (-.78, -1.62, 1.30), (.02, .10, 1.12), (0, -.1, 1.2))], 30, 3.5); quality(exposure=.55)
def n_folio():
    """Over his shoulder: what the plain room hides."""
    home(); desk(m=wood('old', (.24, .14, .075), .5)); chair((0, .10, 0)); arm, b, r = base_person(WHO2, 'm_sit_table_breathe_01', (0, .05, 0), 0, 5); e, P = laptop((0, -.54, .745), 0, 'folio', 1.7); P.rotation_euler[0] = rad(108); cup((-.33, -.60, .745)); lamp((.62, -.74, .745), 12, -1); camera([(0, (-.50, .02, 1.28), (.0, -.66, .92), (0, -.68, .90)), (70, (-.26, -.06, 1.15), (.0, -.66, .92), (0, -.68, .90))], 42, 2.8); sc().camera.data.clip_start = .15; quality(exposure=.15)
ASKC = [(0, (.06, -.15, 1.05), (-.090, -.40, .765), (-.095, -.40, .765)), (100, (.01, -.18, 1.0), (-.094, -.40, .765), (-.095, -.40, .765))]
def n_ask(): writing(F12, 'f_sit_table_breathe_01', reveal('ap', 'askA', 'askB', .58, .70, [(6, .11), (46, .86)]), 'week', [(0, .12, .66, 0), (6, .12, .635), (46, .86, .635), (56, .95, .60)], ASKC, 46, 3.2, table=dkw(), jit=.0022)
def n_build(): writing(F12, 'f_sit_table_breathe_01', reveal('ap', 'bldA', 'bldB', .31, .44, [(6, .11), (50, .94)]), 'week', [(0, .12, .39, 0), (6, .12, .375), (50, .93, .375), (60, .97, .33)], [(f, (x, y-.0, z), (a, b-.03, c), (d, e-.03, g)) for f, (x, y, z), (a, b, c), (d, e, g) in ASKC], 46, 3.2, table=dkw(), jit=.0022)
def n_final():
    """Sunset: one long, slow flight around the skyline."""
    world('sunrise', .50, 1.9, bg=(1.0, .40, .13), bgtop=((.10, .13, .34), .62)); r = next(n for n in sc().world.node_tree.nodes if n.type == 'VALTORGB').color_ramp; e = r.elements.new(.09); e.color = (1.0, .50, .20, 1); e = r.elements.new(.28); e.color = (.60, .32, .36, 1); clouds(.85, (1.0, .50, .30)); downtown(citymat('dawn', .16, (.80, .30, .13), .00046, .9), 15, night=False, peak=(40, 430), hmax=285)
    sunball((640, 2400, 235), 84); sunball((640, 2410, 235), 480, .5, (1, .50, .17), 3); sun((rad(83), 0, rad(164)), 9, (1, .54, .26), .03); camera([(0, (-190, -330, 250), (20, 340, 165), None), (120, (-20, -300, 236), (70, 340, 165), None)], 30, None, 'linear'); quality(exposure=.2)
SHOTS7 = {k: v for k, v in globals().items() if k[:2] == 'n_'}
