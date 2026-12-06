"""Small helper library: flat 2D comic drawing with Grease Pencil (Blender 5.x)."""
import bpy, math
from mathutils import Vector

def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]

_mats={}
def gpmat(fill=None, stroke=None):
    key=(fill,stroke)
    if key in _mats: return _mats[key]
    m=bpy.data.materials.new(f'gp {fill} {stroke}'); bpy.data.materials.create_gpencil_data(m)
    g=m.grease_pencil
    g.show_stroke = stroke is not None
    if stroke: g.color=(*lin(stroke),1)
    g.show_fill = fill is not None
    if fill: g.fill_color=(*lin(fill),1)
    _mats[key]=m; return m

class Draw:
    """One GP object; shapes are added in the XZ plane (camera looks +Y). Later shapes draw on top."""
    def __init__(self, name, loc=(0,0,0), parent=None, depth=0.0):
        data=bpy.data.grease_pencils.new(name)
        self.ob=bpy.data.objects.new(name, data); bpy.context.scene.collection.objects.link(self.ob)
        self.ob.location=(loc[0], depth, loc[1]) if len(loc)==2 else loc
        if parent: self.ob.parent=parent
        self.data=data; self.layer=data.layers.new('ink'); self.layer.use_lights=False; self.dr=self.layer.frames.new(1).drawing
        self.mats=[]
    def _mi(self, m):
        if m not in self.mats: self.mats.append(m); self.data.materials.append(m)
        return self.mats.index(m)
    def poly(self, pts, fill=None, stroke=None, width=0.06, cyclic=True):
        self.dr.add_strokes([len(pts)]); s=self.dr.strokes[-1]
        s.cyclic=cyclic; s.material_index=self._mi(gpmat(fill, stroke))
        for p,(x,z) in zip(s.points, pts):
            p.position=(x,0,z); p.radius=width/2 if stroke else 0.001
        if fill:
            self.nfill=getattr(self,'nfill',0)+1; s.fill_id=self.nfill; s.fill_opacity=1.0
        return s
    def circle(self, cx, cz, r, n=64, **kw):
        return self.poly([(cx+r*math.cos(2*math.pi*i/n), cz+r*math.sin(2*math.pi*i/n)) for i in range(n)], **kw)
    def ellipse(self, cx, cz, rx, rz, n=64, **kw):
        return self.poly([(cx+rx*math.cos(2*math.pi*i/n), cz+rz*math.sin(2*math.pi*i/n)) for i in range(n)], **kw)
    def rrect(self, x0, z0, x1, z1, r=0.2, n=10, **kw):
        pts=[]
        for cx,cz,a0 in ((x1-r,z1-r,0),(x0+r,z1-r,90),(x0+r,z0+r,180),(x1-r,z0+r,270)):
            for i in range(n+1):
                a=math.radians(a0+90*i/n); pts.append((cx+r*math.cos(a), cz+r*math.sin(a)))
        return self.poly(pts, **kw)
    def line(self, pts, stroke, width=0.06):
        return self.poly(pts, None, stroke, width, cyclic=False)
    def arc(self, cx, cz, r, a0, a1, stroke, width=0.06, n=24, rz=None):
        rz=rz or r
        return self.line([(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)), cz+rz*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)], stroke, width)

_tm={}
def flatmat(col):
    if col in _tm: return _tm[col]
    m=bpy.data.materials.new(f'flat {col}'); m.use_nodes=True
    nt=m.node_tree; nt.nodes.clear()
    e=nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value=(*lin(col),1)
    o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], o.inputs[0])
    _tm[col]=m; return m

def text(body, font, size, col, loc, depth=-0.5, align='CENTER', parent=None, width=None):
    """Text converted to Grease Pencil, so it layers correctly with the drawings."""
    cu=bpy.data.curves.new('txt','FONT'); cu.body=body; cu.font=font; cu.size=size
    cu.align_x=align; cu.align_y='CENTER'
    if width: cu.text_boxes[0].width=width
    o=bpy.data.objects.new('Text '+body[:20], cu); bpy.context.scene.collection.objects.link(o)
    o.rotation_euler=(math.radians(90),0,0)
    for x in bpy.context.selected_objects: x.select_set(False)
    bpy.context.view_layer.objects.active=o; o.select_set(True)
    bpy.ops.object.convert(target='GREASEPENCIL')
    o=bpy.context.object; o.name='Text '+body[:20]
    o.data.materials.clear(); o.data.materials.append(gpmat(fill=col))
    for l in o.data.layers:
        l.use_lights=False
        for fr in l.frames:
            for s in fr.drawing.strokes: s.material_index=0
    o.location=(loc[0], depth, loc[1])
    if parent: o.parent=parent
    return o

def key(ob, frame, **props):
    for k,v in props.items():
        setattr(ob, k, v); ob.keyframe_insert(k, frame=frame)

def show(ob, f_on, f_off=None):
    """visible from f_on (until f_off) using scale pop"""
    for o in [ob]:
        o.hide_render=True; o.keyframe_insert('hide_render', frame=0)
        o.hide_render=False; o.keyframe_insert('hide_render', frame=f_on)
        if f_off is not None:
            o.hide_render=True; o.keyframe_insert('hide_render', frame=f_off)
