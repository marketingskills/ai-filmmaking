"""First Light | Blender 5.2. Build in an empty session before stage.py."""
import bpy as b
from math import sin, cos, pi, radians, exp
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s = b.context.scene
s.render.engine = 'CYCLES'
s.cycles.samples = 4
s.cycles.use_denoising = True
s.cycles.max_bounces = 3
s.render.use_persistent_data=True
s.world=b.data.worlds.new('Studio')
s.world.color=(.075,.095,.125)
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'

def mat(name,c,metal=0,rough=.37,glow=0):
    m=b.data.materials.new(name)
    m.diffuse_color=(*c,1)
    m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF').inputs
    p['Base Color'].default_value=(*c,1)
    p['Roughness'].default_value=rough
    p['Metallic'].default_value=metal
    p['Emission Color'].default_value=(*c,1)
    p['Emission Strength'].default_value=glow
    return m

case=mat('Blackened steel',(.016,.022,.026),.68)
face=mat('Petrol enamel',(.009,.051,.056),.48,.31)
rim=mat('Champagne nickel',(.68,.53,.31),.92,.21)
ivory=mat('Luminous porcelain',(.95,.83,.57),.22,.35,.42)
red=mat('Vermilion',(1,.042,.006),.26,.24,.63)
rubber=mat('Rubber',(.009,.013,.017),.04,.63)
def finish(name,material,bevel=0):
    obj=b.context.object
    obj.name=name
    obj.data.materials.append(material)
    if bevel:
        m=obj.modifiers.new('Rolled edge','BEVEL')
        m.width=bevel
        m.segments=3
        obj.modifiers.new('Normals','WEIGHTED_NORMAL')
    return obj

def disc(name,r,z,d,m,bevel=.012):
    b.ops.mesh.primitive_cylinder_add(vertices=128,radius=r,depth=d,location=(0,0,z))
    return finish(name,m,bevel)

def ring(name,r,z,w,m):
    b.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=w,major_segments=160,minor_segments=16,location=(0,0,z))
    ob=finish(name,m)
    for poly in ob.data.polygons: poly.use_smooth=True
    return ob

def box(name,xyz,size,m,angle=0):
    b.ops.mesh.primitive_cube_add(size=1,location=xyz)
    ob=b.context.object
    ob.dimensions=size
    b.ops.object.transform_apply(location=False,rotation=False,scale=True)
    ob.rotation_euler.z=-angle
    return finish(name,m,.003)

def label(text,x,y,z,size,m,spacing=1.0):
    b.ops.object.text_add(location=(x,y,z))
    ob=finish('Applied type '+text,m)
    d=ob.data
    d.body=text
    d.size=size
    d.space_character=spacing
    d.align_x='CENTER'
    d.align_y='CENTER'
    d.extrude=.002
    d.bevel_depth=.0007

disc('Dash',8,-.25,.25,rubber)
disc('Housing',1.62,-.13,.25,case,.07)
disc('Collar',1.51,-.015,.15,rubber,.05)
disc('Dial',1.39,.025,.11,face)
ring('Rim',1.445,.1,.065,rim)
ring('Gasket',1.37,.097,.022,case)
ring('Inner edge',1.33,.085,.009,rim)
ring('Hairline',.8,.081,.003,rim)
disc('Recess',.78,.082,.005,case,.001)
for i in range(41):
    a=radians(-135+i*6.75)
    dx,dy=sin(a),cos(a)
    major=i%5==0
    length=.163 if major else .075
    radius=1.285-length/2
    m=ivory if i<33 else red
    box('Graduation %02d'%i,(radius*dx,radius*dy,.09),(.035 if major else .012,length,.017),m,a)
    if major:
        label(str(i//5),.979*dx,.979*dy,.092,.218,m)
label('R P M',0,-.469,.095,.112,ivory,1.26)
label('× 1000',0,-.622,.095,.081,ivory,1.25)
label('S E R I E S   0 7 1',0,-1.06,.092,.061,ivory,1.06)
for x in (-.43,.43):
    screw=disc('Screw',.045,.097,.025,rim,.006)
    screw.location.x=x
    box('Slot',(x,0,.111),(.062,.011,.003),case,x)
b.ops.object.empty_add(location=(0,0,.18))
pivot=b.context.object
pivot.name='Crank and settle'
mesh=b.data.meshes.new('Taper')
verts=[(x,y,z) for z in (-.012,.012) for x,y in [(-.041,-.24),(.041,-.24),(.012,1.26),(-.012,1.26)]]
mesh.from_pydata(verts,[],[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)])
pointer=b.data.objects.new('Pointer',mesh)
s.collection.objects.link(pointer)
pointer.parent=pivot
pointer.data.materials.append(red)
bev=pointer.modifiers.new('Edge','BEVEL')
bev.width=.005
bev.segments=3
disc('Spindle',.15,.202,.084,case)
ring('Trim',.114,.242,.009,rim)
disc('Cap',.061,.248,.021,rim,.007)
for f in range(1,73):
    t=max(0,min(1,(f-12)/25))
    v=4.4*(.5-.5*cos(t*pi)) if f<=37 else .93+3.47*exp(-.135*(f-37))*cos(.185*(f-37))
    v+=.027*sin(.95*f) if f>50 else 0
    pivot.rotation_euler.z=-radians(-135+33.75*v)
    pivot.keyframe_insert('rotation_euler',frame=f)

def aim(o,pt):
    o.rotation_euler=(Vector(pt)-o.location).to_track_quat('-Z','Y').to_euler()
def camera(name,loc,at,lens):
    b.ops.object.camera_add(location=loc)
    o=b.context.object
    o.name=name
    aim(o,at)
    o.data.lens=lens
    return o
macro=camera('Macro',(-1.68,-1.65,2.1),(-1.04,-.43,.1),63)
macro.data.dof.use_dof=True
macro.data.dof.focus_distance=(macro.location-Vector((-1.02,-.45,.18))).length
macro.data.dof.aperture_fstop=.72
wide=camera('Reveal',(.36,-1.09,7.67),(0,0,.12),42)
for obj,lo,hi,scale in [(macro,1,24,.94),(wide,20,72,.955)]:
    obj.keyframe_insert('location',frame=lo)
    obj.location += obj.rotation_euler.to_matrix() @ Vector((0,0,-obj.location.z*(1-scale)))
    obj.keyframe_insert('location',frame=hi)

def area(name,loc,color,energy,size,height):
    b.ops.object.light_add(type='AREA',location=loc)
    ob=b.context.object
    ob.name=name
    aim(ob,(0,0,0))
    ob.data.shape='RECTANGLE'
    ob.data.size=size
    ob.data.size_y=height
    ob.data.color=color
    ob.data.energy=energy
    return ob
area('Window',(-3,2,2.6),(1,.81,.56),210,1.6,4)
area('Edge',(3,.45,1.5),(.32,.68,1),145,.49,3.8)
area('Return',(-1,-3,1.4),(1,.27,.11),45,2,.25)
lamp=area('Ignition',(0,2,1.9),(.67,.93,1),7,3.7,.32)
for f,v in [(1,5),(12,8),(20,105),(34,80),(72,80)]:
    lamp.data.energy=v
    lamp.data.keyframe_insert('energy',frame=f)
