"""WeSelf · 15-second 2D motion-comic test (vertical 1080x1920, 24 fps).

Usage (Blender 5.3 as Python module, bpy):
  python scene.py -- preview 1,60,100,180,280,340   # low-res stills of chosen frames
  python scene.py -- frames 1 360                     # full-res PNG frames into ../frames/
"""
import bpy, math, os, sys
from mathutils import Vector
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import gp
from gp import Draw, text, lin

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['preview', '1']
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = 24
sc.frame_start, sc.frame_end = 1, 360

# brand
INK = '#1E2B5C'; MUTED = '#5A6488'; TEAL = '#1E9E9E'; TEAL_SOFT = '#A8E6DD'; TEAL_DARK = '#0F6F6F'
PERI = '#4A5BE8'; PERI_SOFT = '#DDE0FB'; CORAL = '#F09B7C'; CORAL_SOFT = '#FBE3D8'
SURF = '#FBF8F5'; SUNK = '#F3EEE8'; WHITE = '#FFFFFF'
F900 = bpy.data.fonts.load(f'{D}/nunito900.ttf')
F800 = bpy.data.fonts.load(f'{D}/nunito800.ttf')
LW = 0.09  # standard ink width


def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None); sc.collection.objects.link(e)
    e.location = loc
    if parent: e.parent = parent
    return e


def kf(ob, path, frame, value, index=-1):
    if index >= 0:
        getattr(ob, path)[index] = value
    else:
        setattr(ob, path, value)
    ob.keyframe_insert(path, index=index, frame=frame)


def pop(ob, f, dur=7, final=1.0):
    """scale 0 -> overshoot -> final, starting at frame f"""
    for fr, s in ((f - 1, 0.0), (f, 0.001), (f + int(dur * 0.6), final * 1.12), (f + dur, final)):
        ob.scale = (s, s, s); ob.keyframe_insert('scale', frame=max(fr, 0))


def unpop(ob, f, dur=5, start=1.0):
    for fr, s in ((f, start), (f + dur, 0.0)):
        ob.scale = (s, s, s); ob.keyframe_insert('scale', frame=fr)


def visible(ob, frames_on):
    """frames_on: list of (on, off) intervals; hide_render keyed (constant)"""
    ob.hide_render = True; ob.keyframe_insert('hide_render', frame=0)
    for on, off in frames_on:
        ob.hide_render = False; ob.keyframe_insert('hide_render', frame=on)
        if off:
            ob.hide_render = True; ob.keyframe_insert('hide_render', frame=off)


def linear(ob):
    ad = ob.animation_data
    if ad and ad.action:
        for fc in ob.animation_data.action.fcurves if hasattr(ad.action, 'fcurves') else []:
            for k in fc.keyframe_points: k.interpolation = 'LINEAR'
    _set_interp(ob, 'LINEAR')


def _set_interp(ob, mode):
    ad = ob.animation_data
    if not ad or not ad.action: return
    act = ad.action
    curves = []
    if hasattr(act, 'layers'):  # layered actions (Blender 4.4+)
        for layer in act.layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    curves += list(bag.fcurves)
    if hasattr(act, 'fcurves'):
        try: curves += list(act.fcurves)
        except Exception: pass
    for fc in curves:
        for k in fc.keyframe_points: k.interpolation = mode


# ---------------------------------------------------------------- framing
PANEL = (-4.1, -5.3, 4.1, 3.2)       # x0, z0, x1, z1 (Reels safe area)
CAP = (-4.1, 3.75, 4.1, 5.75)        # caption box


def frame_box(parent, name, box, fill, depth, r=0.35, shadow=True):
    d = Draw(name, (0, 0), parent, depth)
    x0, z0, x1, z1 = box
    if shadow:
        d.rrect(x0 + 0.16, z0 - 0.16, x1 + 0.16, z1 - 0.16, r, fill=INK)
    d.rrect(x0, z0, x1, z1, r, fill=fill, stroke=INK, width=0.13)
    return d


def caption(parent, lines, f_in, f_out=None, size=0.6):
    """caption text inside the caption box; pops in at f_in"""
    cz = (CAP[1] + CAP[3]) / 2
    t = text(lines, F800, size, INK, (0, cz), depth=-0.8, parent=parent)
    pop(t, f_in, 8)
    if f_out: unpop(t, f_out, 5)
    return t


def scene_root(name, f_in, f_out):
    """scene slides in from the right at f_in, out to the left at f_out"""
    e = empty(name, (0, 0, 0))
    if f_in > 1:
        kf(e, 'location', f_in - 10, 10.5, 0); kf(e, 'location', f_in, 0.0, 0)
    if f_out:
        kf(e, 'location', f_out, 0.0, 0); kf(e, 'location', f_out + 10, -10.5, 0)
    return e


# ---------------------------------------------------------------- character
def character(name, parent, x, z, s=1.0, shirt=TEAL, skin='#F2C9A8', hair=INK, depth=-0.3, hair_style=0):
    root = empty(name, (x, depth, z), parent); root.scale = (s, s, s)
    P = {'root': root}
    # legs (origin at hip)
    for side, sx in (('L', -0.3), ('R', 0.3)):
        leg = Draw(f'{name} leg {side}', (sx, 0), root, 0.06)
        leg.line([(0, 0), (0, -1.55)], INK, 0.42)
        leg.line([(0, 0), (0, -1.55)], MUTED, 0.26)
        leg.ellipse(0.1, -1.66, 0.32, 0.16, fill=INK)
        P['leg' + side] = leg.ob
    body = Draw(f'{name} body', (0, 0), root, 0.0)
    body.rrect(-0.7, -0.25, 0.7, 1.75, 0.5, fill=shirt, stroke=INK, width=LW)
    body.arc(0, 1.78, 0.28, 200, 340, INK, 0.07)  # collar
    P['body'] = body.ob
    for side, sx in (('L', -0.62), ('R', 0.62)):
        arm = Draw(f'{name} arm {side}', (sx, 1.45), root, -0.05)
        ex = -0.18 if side == 'L' else 0.18
        arm.line([(0, 0), (ex, -1.3)], INK, 0.36)
        arm.line([(0, 0), (ex, -1.3)], shirt, 0.22)
        arm.circle(ex, -1.38, 0.19, fill=skin, stroke=INK, width=0.07)
        P['arm' + side] = arm.ob
    head = Draw(f'{name} head', (0, 1.75), root, -0.02)
    head.rrect(-0.16, -0.05, 0.16, 0.3, 0.08, fill=skin, stroke=INK, width=0.07)  # neck
    head.circle(-0.86, 0.95, 0.17, fill=skin, stroke=INK, width=0.07)  # ears
    head.circle(0.86, 0.95, 0.17, fill=skin, stroke=INK, width=0.07)
    head.circle(0, 0.95, 0.86, fill=skin, stroke=INK, width=LW)
    hp = []
    if hair_style == 0:   # short hair with side fringe
        for i in range(33):
            a = math.radians(-8 + 196 * i / 32); hp.append((0.93 * math.cos(a), 0.95 + 0.93 * math.sin(a)))
        hp += [(-0.88, 1.05), (-0.45, 1.25), (0.05, 1.12), (0.5, 1.38), (0.92, 0.85)]
    elif hair_style == 1:  # curly round
        for i in range(48):
            a = math.radians(-20 + 220 * i / 47); r = 0.98 + 0.07 * math.sin(i * 1.3)
            hp.append((r * math.cos(a), 0.95 + r * math.sin(a)))
        hp += [(-0.8, 1.15), (0, 1.35), (0.8, 1.1)]
    else:  # bun
        head.circle(0, 2.05, 0.33, fill=hair, stroke=INK, width=0.07)
        for i in range(33):
            a = math.radians(-5 + 190 * i / 32); hp.append((0.92 * math.cos(a), 0.95 + 0.92 * math.sin(a)))
        hp += [(-0.9, 1.0), (0, 1.42), (0.9, 1.0)]
    head.poly(hp, fill=hair, stroke=INK, width=0.07)
    P['head'] = head.ob
    eyes = Draw(f'{name} eyes', (0, 0.92), head.ob, -0.02)
    eyes.ellipse(-0.3, 0, 0.09, 0.13, fill=INK); eyes.ellipse(0.3, 0, 0.09, 0.13, fill=INK)
    eyes.circle(-0.27, 0.05, 0.03, fill=WHITE); eyes.circle(0.33, 0.05, 0.03, fill=WHITE)
    P['eyes'] = eyes.ob
    smile = Draw(f'{name} smile', (0, 0.92), head.ob, -0.02)
    smile.circle(-0.52, -0.25, 0.13, fill=CORAL_SOFT); smile.circle(0.52, -0.25, 0.13, fill=CORAL_SOFT)
    smile.arc(0, -0.22, 0.27, 200, 340, INK, 0.08)
    P['smile'] = smile.ob
    frown = Draw(f'{name} frown', (0, 0.92), head.ob, -0.02)
    frown.arc(0, -0.55, 0.22, 35, 145, INK, 0.08)
    frown.line([(-0.48, 0.27), (-0.16, 0.38)], INK, 0.07)   # worried brows
    frown.line([(0.48, 0.27), (0.16, 0.38)], INK, 0.07)
    P['frown'] = frown.ob
    neutral = Draw(f'{name} neutral', (0, 0.92), head.ob, -0.02)
    neutral.arc(0, -0.1, 0.2, 240, 300, INK, 0.08)
    P['neutral'] = neutral.ob
    return P


def mood(P, intervals):
    """intervals: list of (mood, start, end)"""
    for m in ('smile', 'frown', 'neutral'):
        visible(P[m], [(a, b) for (mm, a, b) in intervals if mm == m])


def blink(P, frames):
    e = P['eyes']
    for f in frames:
        for fr, s in ((f - 1, 1), (f + 1, 0.1), (f + 3, 1)):
            e.scale = (1, 1, s); e.keyframe_insert('scale', frame=fr)


def walk(P, f0, f1, period=16, amp=24):
    for f in range(f0, f1 + 1, period // 4):
        ph = (f - f0) / period * 2 * math.pi
        a = math.radians(amp) * math.sin(ph)
        kf(P['legL'], 'rotation_euler', f, a, 1); kf(P['legR'], 'rotation_euler', f, -a, 1)
        kf(P['armL'], 'rotation_euler', f, -a * 0.8, 1); kf(P['armR'], 'rotation_euler', f, a * 0.8, 1)
        kf(P['body'], 'location', f, 0.06 * abs(math.cos(ph)), 2)
        kf(P['head'], 'location', f, 1.75 + 0.06 * abs(math.cos(ph)), 2)
    for k in ('legL', 'legR', 'armL', 'armR'):
        kf(P[k], 'rotation_euler', f1 + 4, 0.0, 1)


def wave(P, side, f0, f1, period=12):
    arm = P['arm' + side]
    base = math.radians(-150 if side == 'R' else 150)
    kf(arm, 'rotation_euler', f0 - 4, 0.0, 1)
    kf(arm, 'rotation_euler', f0, base, 1)
    for i, f in enumerate(range(f0 + period // 2, f1, period // 2)):
        kf(arm, 'rotation_euler', f, base + math.radians(18 if i % 2 == 0 else -18) * (-1 if side == 'R' else 1), 1)
    kf(arm, 'rotation_euler', f1, base, 1)


def heart_pts(cx, cz, s, n=60):
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        x = 16 * math.sin(t) ** 3
        z = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + x * s / 16, cz + z * s / 16))
    return pts


# ================================================================ SCENE 1 · desk (frames 1-120)
S1 = scene_root('S1 Desk', 1, 116)
frame_box(S1, 'S1 caption box', CAP, WHITE, 0.5, r=0.3)
frame_box(S1, 'S1 panel', PANEL, PERI_SOFT, 1.0)
bg = Draw('S1 room', (0, 0), S1, 0.9)
# window with night sky
bg.rrect(-3.5, 0.3, -1.3, 2.7, 0.15, fill=PERI, stroke=INK, width=LW)
bg.circle(-2.0, 2.05, 0.38, fill=WHITE)
bg.circle(-1.85, 2.15, 0.33, fill=PERI)
for (sx, sz, r) in ((-3.0, 2.25, 0.06), (-2.7, 1.3, 0.05), (-3.15, 0.8, 0.045), (-1.7, 0.9, 0.05)):
    bg.circle(sx, sz, r, fill=WHITE, n=16)
bg.line([(-2.4, 0.3), (-2.4, 2.7)], INK, 0.07)
bg.line([(-3.5, 1.5), (-1.3, 1.5)], INK, 0.07)
# clock
clock = Draw('S1 clock', (2.55, 1.75), S1, 0.85)
clock.circle(0, 0, 0.78, fill=WHITE, stroke=INK, width=0.1)
for i in range(12):
    a = 2 * math.pi * i / 12
    clock.line([(0.62 * math.cos(a), 0.62 * math.sin(a)), (0.7 * math.cos(a), 0.7 * math.sin(a))], INK, 0.05)
for nm, L, w, turns in (('hour', 0.38, 0.09, 1.5), ('min', 0.58, 0.06, 9)):
    h = Draw(f'S1 clock {nm}', (2.55, 1.75), S1, 0.8)
    h.line([(0, 0), (0, L)], INK, w)
    kf(h.ob, 'rotation_euler', 1, 0.0, 1); kf(h.ob, 'rotation_euler', 120, turns * 2 * math.pi, 1)
    _set_interp(h.ob, 'LINEAR')
clock.circle(0, 0, 0.07, fill=INK)

# character sitting behind the desk
C1 = character('S1 person', S1, 0, -2.75, 1.05, shirt=TEAL, depth=0.3)
mood(C1, [('neutral', 0, 46), ('frown', 46, None)])
blink(C1, [20, 88])
# head tilts and slumps after laptop closes
kf(C1['head'], 'rotation_euler', 50, 0.0, 1); kf(C1['head'], 'rotation_euler', 60, math.radians(-8), 1)

desk = Draw('S1 desk', (0, 0), S1, 0.0)
desk.rrect(-3.9, -1.75, 3.9, -1.35, 0.12, fill='#E4DACD', stroke=INK, width=LW)
desk.poly([(-3.6, -1.75), (3.6, -1.75), (3.6, -5.3), (-3.6, -5.3)], fill=SUNK, stroke=INK, width=LW)
desk.rrect(1.0, -2.6, 3.0, -2.0, 0.08, fill=SUNK, stroke=INK, width=0.07)
desk.line([(1.8, -2.3), (2.2, -2.3)], INK, 0.08)
# mug
desk.rrect(-3.1, -1.35, -2.45, -0.6, 0.12, fill=CORAL, stroke=INK, width=0.08)
desk.arc(-2.45, -0.95, 0.2, -80, 80, INK, 0.08)
# laptop: base + lid (origin at hinge, closes by shrinking in height)
base = Draw('S1 laptop base', (0.35, -1.35), S1, -0.05)
base.rrect(-1.25, -0.05, 1.25, 0.12, 0.05, fill=MUTED, stroke=INK, width=0.07)
lid = Draw('S1 laptop lid', (0.35, -1.25), S1, -0.1)
lid.rrect(-1.1, 0, 1.1, 1.05, 0.1, fill='#8A93B5', stroke=INK, width=0.08)
lid.poly(heart_pts(0, 0.55, 0.22), fill=WHITE)
for f, s in ((30, 1.0), (40, 0.1)):
    lid.ob.scale = (1, 1, s); lid.ob.keyframe_insert('scale', frame=f)
# "click" burst when the lid closes
burst = Draw('S1 click', (0.35, -1.1), S1, -0.15)
for i in range(6):
    a = math.radians(30 + i * 24)
    burst.line([(0.75 * math.cos(a) * 1.6, 0.75 * math.sin(a)), (1.05 * math.cos(a) * 1.6, 1.05 * math.sin(a))], INK, 0.07)
visible(burst.ob, [(40, 48)])
# thoughts that keep going: scribble cloud + work icons above the head
scrib = Draw('S1 scribble', (0.0, 2.15), S1, -0.2)
pts = []
for i in range(220):
    t = i / 219 * 6 * math.pi
    r = 0.55 + 0.12 * math.sin(5.3 * t)
    pts.append((r * math.cos(t) * 1.35 + 0.08 * math.sin(t * 0.5), r * math.sin(t) * 0.8))
scrib.line(pts, INK, 0.055)
pop(scrib.ob, 60, 8)
kf(scrib.ob, 'rotation_euler', 60, 0.0, 1); kf(scrib.ob, 'rotation_euler', 116, math.radians(-50), 1)
_set_interp(scrib.ob, 'LINEAR')
icons = []
# envelope
env = Draw('S1 icon mail', (-1.9, 2.2), S1, -0.25)
env.rrect(-0.42, -0.3, 0.42, 0.3, 0.06, fill=WHITE, stroke=INK, width=0.07)
env.line([(-0.4, 0.26), (0, -0.05), (0.4, 0.26)], INK, 0.07)
# chat bubble with dots
chat = Draw('S1 icon chat', (1.95, 2.35), S1, -0.25)
chat.rrect(-0.45, -0.28, 0.45, 0.3, 0.14, fill=WHITE, stroke=INK, width=0.07)
chat.poly([(-0.2, -0.27), (-0.32, -0.5), (0.0, -0.27)], fill=WHITE)
for dx in (-0.2, 0, 0.2): chat.circle(dx, 0.01, 0.055, fill=INK, n=16)
# exclamation
exc = Draw('S1 icon alert', (-1.45, 0.75), S1, -0.25)
exc.circle(0, 0, 0.32, fill=CORAL, stroke=INK, width=0.07)
exc.line([(0, 0.15), (0, -0.04)], WHITE, 0.09); exc.circle(0, -0.15, 0.045, fill=WHITE, n=12)
for ob, f in ((env.ob, 66), (chat.ob, 72), (exc.ob, 78)):
    pop(ob, f, 7)
    for fr in range(f + 8, 117, 12):  # little jitter
        kf(ob, 'location', fr, ob.location[2] + 0.06, 2); kf(ob, 'location', fr + 6, ob.location[2], 2)
# sweat drop
drop = Draw('S1 sweat', (0.95, 0.6), S1, -0.25)
drop.poly([(0, 0.18)] + [(0.11 * math.cos(math.radians(a)), -0.05 + 0.11 * math.sin(math.radians(a))) for a in range(-200, 21, 10)], fill='#BFE9F2', stroke=INK, width=0.05)
pop(drop.ob, 84, 6)
kf(drop.ob, 'location', 90, 0.6, 2); kf(drop.ob, 'location', 116, 0.25, 2)

caption(S1, "C'è chi chiude il computer…", 4, 56)
caption(S1, "…ma la testa\nresta al lavoro.", 62)

# ================================================================ SCENE 2 · walk (121-240)
S2 = scene_root('S2 Walk', 126, 236)
frame_box(S2, 'S2 caption box', CAP, WHITE, 0.5, r=0.3)
frame_box(S2, 'S2 panel', PANEL, CORAL_SOFT, 1.0)
land = Draw('S2 land', (0, 0), S2, 0.9)
land.circle(2.55, 1.85, 0.72, fill=CORAL, stroke=INK, width=LW)  # sunset sun
# hills (clipped to panel width)
def hill(z0, amp, freq, phase, fill):
    pts = [(-4.05, -5.25)]
    for i in range(41):
        x = -4.05 + 8.1 * i / 40
        pts.append((x, z0 + amp * math.sin(freq * x + phase)))
    pts.append((4.05, -5.25))
    land.poly(pts, fill=fill, stroke=INK, width=LW)
hill(-0.4, 0.45, 0.8, 0.5, TEAL_SOFT)
hill(-1.6, 0.35, 1.1, 2.0, '#6CC5BE')
land.poly([(-4.05, -3.5), (4.05, -3.5), (4.05, -5.25), (-4.05, -5.25)], fill=SUNK, stroke=INK, width=LW)
for x in (-3.2, -1.2, 0.8, 2.8):
    land.line([(x, -4.4), (x + 0.6, -4.4)], '#D8CCBE', 0.08)
# trees
for (tx, tz, r) in ((-3.0, -1.1, 0.75), (3.1, -1.4, 0.6), (-0.6, -0.4, 0.5)):
    land.rrect(tx - 0.1, tz - 1.5, tx + 0.1, tz - 0.2, 0.05, fill=INK)
    land.circle(tx, tz, r, fill=TEAL, stroke=INK, width=LW)
    land.arc(tx - r * 0.25, tz + r * 0.15, r * 0.45, 100, 170, TEAL_SOFT, 0.08)
# birds
birds = Draw('S2 birds', (-1.0, 2.3), S2, 0.85)
for (bx, bz) in ((0, 0), (0.6, 0.25), (1.1, -0.1)):
    birds.arc(bx - 0.13, bz, 0.13, 20, 160, INK, 0.05); birds.arc(bx + 0.13, bz, 0.13, 20, 160, INK, 0.05)
kf(birds.ob, 'location', 126, -1.4, 0); kf(birds.ob, 'location', 236, 0.4, 0); _set_interp(birds.ob, 'LINEAR')

C2 = character('S2 person', S2, -2.3, -2.05, 0.82, shirt=TEAL, depth=0.3)
kf(C2['root'], 'location', 130, -2.3, 0); kf(C2['root'], 'location', 228, 1.2, 0)
_set_interp(C2['root'], 'LINEAR')
walk(C2, 130, 228)
mood(C2, [('neutral', 0, 168), ('smile', 168, None)])
blink(C2, [150, 200])
# 10-minute badge
badge = Draw('S2 badge', (-2.55, 1.85), S2, 0.2)
badge.circle(0.06, -0.06, 0.78, fill=INK)
badge.circle(0, 0, 0.78, fill=WHITE, stroke=INK, width=LW)
badge.arc(0, 0, 0.62, 90, -210, TEAL, 0.12, n=48)
bt = text("10'", F900, 0.55, TEAL_DARK, (-2.55, 1.85), depth=0.1, parent=S2)
pop(badge.ob, 150, 8); pop(bt, 152, 8)
caption(S2, "Un piccolo passo:\n10 minuti a piedi, ogni sera.", 136)

# ================================================================ SCENE 3 · together (241-312)
S3 = scene_root('S3 Together', 246, 306)
frame_box(S3, 'S3 caption box', CAP, WHITE, 0.5, r=0.3)
frame_box(S3, 'S3 panel', PANEL, PERI_SOFT, 1.0)
gr = Draw('S3 ground', (0, 0), S3, 0.9)
gr.poly([(-4.05, -3.9), (4.05, -3.9), (4.05, -5.25), (-4.05, -5.25)], fill=SUNK, stroke=INK, width=LW)
for (cx, cz, col) in ((-3.3, 2.4, TEAL_SOFT), (3.2, 2.6, CORAL_SOFT), (-2.6, 0.6, WHITE), (3.4, 0.2, TEAL_SOFT), (0.2, 2.7, WHITE)):
    gr.circle(cx, cz, 0.12, fill=col, stroke=INK, width=0.04, n=20)
CM = character('S3 person', S3, 0, -2.25, 0.82, shirt=TEAL, depth=0.25)
CA = character('S3 friend A', S3, -2.45, -2.35, 0.78, shirt=PERI, skin='#C68B63', hair='#3B2A22', depth=0.3, hair_style=1)
CB = character('S3 friend B', S3, 2.45, -2.35, 0.78, shirt=MUTED, skin='#8D5A3B', hair='#1A1A2E', depth=0.3, hair_style=2)
for P in (CM, CA, CB): mood(P, [('smile', 0, None)])
pop(CA['root'], 254, 8, 0.78); pop(CB['root'], 260, 8, 0.78)
blink(CM, [290]); blink(CA, [284]); blink(CB, [296])
wave(CM, 'R', 266, 304); wave(CA, 'L', 270, 304); wave(CB, 'R', 274, 304)
for i, (hx, hz, f) in enumerate(((-1.2, 1.2, 268), (1.3, 1.5, 274), (0.1, 2.3, 280))):
    h = Draw(f'S3 heart {i}', (hx, hz), S3, -0.1)
    h.poly(heart_pts(0, 0, 0.42), fill=CORAL, stroke=INK, width=0.07)
    pop(h.ob, f, 8)
    kf(h.ob, 'location', f + 8, hz, 2); kf(h.ob, 'location', 306, hz + 0.5, 2)
caption(S3, "Un'abitudine alla volta.\nMeglio se insieme.", 252)

# ================================================================ END CARD (306-360)
S4 = scene_root('S4 End', 316, None)
endbg = Draw('S4 bg', (0, 0), S4, 1.0)
endbg.rrect(-4.1, -5.3, 4.1, 5.75, 0.35, stroke=INK, width=0.13)
# logo as image plane
img = bpy.data.images.load(os.path.join(D, '..', '..', '..', 'brand', 'logo', 'weself-logo-vertical-transparent-for-light.png'))
bpy.ops.mesh.primitive_plane_add(size=6.4)
logo = bpy.context.object; logo.name = 'S4 logo'
logo.rotation_euler = (math.radians(90), 0, 0); logo.parent = S4; logo.location = (0, 0.5, 1.4)
m = bpy.data.materials.new('logo'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = img; tex.interpolation = 'Cubic'
em = nt.nodes.new('ShaderNodeEmission'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mix = nt.nodes.new('ShaderNodeMixShader')
out = nt.nodes.new('ShaderNodeOutputMaterial')
nt.links.new(tex.outputs['Color'], em.inputs['Color']); nt.links.new(tex.outputs['Alpha'], mix.inputs['Fac'])
nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], out.inputs[0])
try: m.surface_render_method = 'BLENDED'
except Exception: pass
logo.data.materials.append(m)
pop(logo, 320, 10)
t1 = text("Piccole abitudini, insieme.", F800, 0.56, INK, (0, -2.35), depth=0.5, parent=S4)
t2 = text("weself.app", F900, 0.8, PERI, (0, -3.45), depth=0.5, parent=S4)
pop(t1, 330, 8); pop(t2, 336, 8)
for P in (CM, CA, CB):
    pass

# ---------------------------------------------------------------- camera, world, render
cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = 'ORTHO'; cam.data.ortho_scale = 16; cam.location = (0, -20, 0); cam.rotation_euler = (math.radians(90), 0, 0)
cam.data.clip_end = 100
w = bpy.data.worlds.new('World'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (*lin(SURF), 1)
sc.render.engine = 'BLENDER_EEVEE'
sc.eevee.taa_render_samples = 16
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.image_settings.file_format = 'PNG'

# make hide_render toggles step (constant)
for ob in sc.objects:
    ad = ob.animation_data
    if not ad or not ad.action: continue

if argv[0] != 'frames':
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(D, '..', 'weself-comic-test.blend'))

mode = argv[0]
if mode == 'preview':
    sc.render.resolution_percentage = 40
    outdir = os.path.join(D, '..', 'preview'); os.makedirs(outdir, exist_ok=True)
    for f in [int(x) for x in argv[1].split(',')]:
        sc.frame_set(f); sc.render.filepath = os.path.join(outdir, f'p{f:04d}.png')
        bpy.ops.render.render(write_still=True)
elif mode == 'frames':
    a, b = int(argv[1]), int(argv[2])
    outdir = os.path.join(D, '..', 'frames'); os.makedirs(outdir, exist_ok=True)
    for f in range(a, b + 1):
        sc.frame_set(f); sc.render.filepath = os.path.join(outdir, f'f{f:04d}.png')
        bpy.ops.render.render(write_still=True)
print('done')
