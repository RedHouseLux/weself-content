import bpy, json, math, sys, os
from mathutils import Vector
argv = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
RES = int(argv[0]) if argv else 600
SAMPLES = int(argv[1]) if len(argv)>1 else 32
OUT = argv[2] if len(argv)>2 else 'preview'
D = os.path.dirname(os.path.abspath(__file__))
sh = json.load(open(f'{D}/shapes.json'))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def hexc(h, a=1.0):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]
    return (*c, a)

def mat_grad(name, top, bot, rough=0.35, coat=0.4):
    m = bpy.data.materials.new(name); m.use_nodes=True
    nt=m.node_tree; N=nt.nodes; L=nt.links
    b=N['Principled BSDF']
    b.inputs['Roughness'].default_value=rough
    b.inputs['Coat Weight'].default_value=coat
    b.inputs['Coat Roughness'].default_value=0.15
    tc=N.new('ShaderNodeTexCoord'); sep=N.new('ShaderNodeSeparateXYZ')
    mr=N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=-0.33; mr.inputs['From Max'].default_value=0.30
    cr=N.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].color=hexc(bot); cr.color_ramp.elements[1].color=hexc(top)
    L.new(tc.outputs['Object'], sep.inputs[0]); L.new(sep.outputs['Y'], mr.inputs['Value'])
    L.new(mr.outputs['Result'], cr.inputs['Fac']); L.new(cr.outputs['Color'], b.inputs['Base Color'])
    return m

def mat_flat(name, col, rough=0.4, coat=0.3):
    m = bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=hexc(col); b.inputs['Roughness'].default_value=rough
    b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=0.2
    return m

M_TEAL = mat_grad('WeSelf Teal', '#9FDDD6', '#3FB8B2')
M_PERI = mat_grad('WeSelf Peri', '#A3ABF0', '#4A5BE8')
M_WHITE = mat_flat('WeSelf White', '#FFFFFF', 0.3, 0.2)
M_TEXT_P = mat_flat('WeSelf Text Peri', '#4A5BE8', 0.3, 0.5)
M_TEXT_T = mat_flat('WeSelf Text Teal', '#1E9E9E', 0.3, 0.5)
M_GROUND = mat_flat('Ground', '#F3EEE8', 0.8, 0.0)

heart = bpy.data.objects.new('WeSelf Heart', None); sc.collection.objects.link(heart)
heart.rotation_euler=(math.radians(90),0,0)

DEPTH=0.045; BEV=0.014
def curve_obj(name, polys, extrude, bevel, z, mat, offset=0.0):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'
    cu.extrude=extrude; cu.bevel_depth=bevel; cu.bevel_resolution=5; cu.offset=offset
    cu.resolution_u=1
    for p in polys:
        pts=p['pts']; sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1)
        for i,(x,y) in enumerate(pts): sp.points[i].co=(x,y,0,1)
        sp.use_cyclic_u=True
    o=bpy.data.objects.new(name,cu); sc.collection.objects.link(o)
    o.location.z=z; o.parent=heart; o.data.materials.append(mat)
    return o

curve_obj('Half Teal (Self)', sh['teal'], DEPTH, BEV, 0, M_TEAL, offset=-BEV*0.9)
curve_obj('Half Peri (We)', sh['peri'], DEPTH, BEV, 0, M_PERI, offset=-BEV*0.9)
FRONT = DEPTH+BEV
curve_obj('Circuit Lines', sh['white'], 0.004, 0.003, FRONT, M_WHITE)
for i,(x,y,r) in enumerate(sh['nodes']):
    if r*512 < 13: continue
    bpy.ops.mesh.primitive_torus_add(major_radius=r*0.62, minor_radius=r*0.2, major_segments=48, minor_segments=16,
                                     location=(x,y,FRONT+0.004))
    t=bpy.context.object; t.name=f'Circuit Node {i+1}'; t.parent=heart; t.data.materials.append(M_WHITE)
    bpy.ops.object.shade_smooth()

# Wordmark
font=bpy.data.fonts.load(f'{D}/nunito900.ttf')
def text(body, mat):
    cu=bpy.data.curves.new(body,'FONT'); cu.body=body; cu.font=font; cu.size=0.30
    cu.extrude=0.03; cu.bevel_depth=0.008; cu.bevel_resolution=4; cu.offset=-0.006
    o=bpy.data.objects.new(f'Text {body}',cu); sc.collection.objects.link(o)
    o.data.materials.append(mat); o.rotation_euler=(math.radians(90),0,0)
    return o
tw=text('We', M_TEXT_P); ts=text('Self', M_TEXT_T)
bpy.context.view_layer.update()
def width(o):
    bb=[Vector(c) for c in o.bound_box]; return max(v.x for v in bb)-min(v.x for v in bb), min(v.x for v in bb)
ww,wx0=width(tw); sw,sx0=width(ts)
gap=0.012; total=ww+gap+sw
TY=-0.62
tw.location=(-total/2-wx0, 0, TY); ts.location=(-total/2+ww+gap-sx0, 0, TY)

# lift everything so bottom sits on ground
GROUND_Z=-0.70
heart.location=(0,0,0.0)
# seamless studio backdrop: floor -> curved cove -> wall
prof=[(-15,GROUND_Z)]
CY, R = 1.4, 1.2
for i in range(25):
    t=math.radians(90*i/24)
    prof.append((CY-R*math.cos(t)*0+ (CY-R) - (CY-R) + (CY-R) + R*math.sin(t) - 0, GROUND_Z + R - R*math.cos(t)))
prof.append((CY, 15))
verts=[]; faces=[]
for x in (-15,15):
    for (y,z) in prof: verts.append((x,y,z))
n=len(prof)
for i in range(n-1): faces.append((i, i+1, n+i+1, n+i))
me=bpy.data.meshes.new('Backdrop'); me.from_pydata(verts,[],faces); me.update()
g=bpy.data.objects.new('Studio Backdrop', me); sc.collection.objects.link(g)
for p in me.polygons: p.use_smooth=True
g.data.materials.append(M_GROUND)
TRANSPARENT = len(argv)>3 and argv[3]=='alpha'
if TRANSPARENT:
    g.hide_render=True; sc.render.film_transparent=True

# Lights
def area(name, loc, size, power, color='#FFFFFF'):
    l=bpy.data.lights.new(name,'AREA'); l.size=size; l.energy=power; l.color=hexc(color)[:3]
    o=bpy.data.objects.new(name,l); sc.collection.objects.link(o); o.location=loc
    d=Vector((0,0,-0.1))-Vector(loc); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    return o
area('Key', (-2.2,-2.6,2.4), 2.5, 260, '#FFF4EA')
area('Fill', (2.6,-2.2,0.6), 3.0, 70, '#EEF0FF')
area('Rim', (1.2,1.0,2.2), 1.5, 200, '#FFFFFF')

world=bpy.data.worlds.new('World'); sc.world=world; world.use_nodes=True
world.node_tree.nodes['Background'].inputs['Color'].default_value=hexc('#FBF8F5')
world.node_tree.nodes['Background'].inputs['Strength'].default_value=0.35

camd=bpy.data.cameras.new('Camera'); camd.lens=85
cam=bpy.data.objects.new('Camera',camd); sc.collection.objects.link(cam); sc.camera=cam
cam.location=(0.75,-3.9,0.55)
d=Vector((0,0,-0.12))-cam.location; cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
camd.dof.use_dof=False

r=sc.render; r.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=SAMPLES
sc.cycles.use_denoising=True
r.resolution_x=r.resolution_y=RES; r.resolution_percentage=100
sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'; sc.view_settings.exposure=-1.0
r.image_settings.file_format='PNG'
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(D,'..','weself-logo-3d.blend'))
r.filepath=os.path.join(D,'..',OUT+'.png')
bpy.ops.render.render(write_still=True)
print('done')
