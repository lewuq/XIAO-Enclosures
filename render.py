import bpy, os, math
from mathutils import Vector
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='CYCLES'
prefs=bpy.context.preferences.addons['cycles'].preferences
try:
 prefs.compute_device_type='OPTIX'
 prefs.get_devices()
 for d in prefs.devices:d.use=(d.type=='OPTIX')
 if any(d.use for d in prefs.devices):s.cycles.device='GPU'
except Exception:pass
s.cycles.samples=6
s.cycles.denoiser="OPTIX" if s.cycles.device=="GPU" else "OPENIMAGEDENOISE"
s.render.use_persistent_data=True
s.cycles.use_denoising=True
s.render.resolution_x=1100
s.render.resolution_y=700
s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Studio')
s.world.color=(.22,.29,.4)
def finish(o,color):
 m=bpy.data.materials.new('PLA')
 m.diffuse_color=(*color,1)
 m.use_nodes=True
 bs=m.node_tree.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=(*color,1)
 bs.inputs['Roughness'].default_value=.38
 o.data.materials.append(m)
def aim(o):
 o.rotation_euler=(Vector((0,0,5))-o.location).to_track_quat('-Z','Y').to_euler()

bpy.ops.mesh.primitive_plane_add(size=400,location=(0,0,-.05))
finish(bpy.context.object,(.012,.026,.043))
bpy.ops.object.camera_add(location=(32,-46,69))
s.camera=bpy.context.object
s.camera.data.type='ORTHO'
s.camera.data.ortho_scale=60
aim(s.camera)
for loc,power in [((-30,-30,48),38000),((15,40,35),46000),((50,-15,16),13000)]:
 bpy.ops.object.light_add(type='AREA',location=loc)
 l=bpy.context.object
 l.data.energy=power
 l.data.size=35
 aim(l)

import sys
names=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
def draw(name,bottom=False):
 top=15.2 if name.endswith('ESP32S3-Sense') else 10.6
 s.camera.data.ortho_scale=69 if top>12 else 60
 s.camera.location=(-14,-5,62) if name.startswith('Window-') else (32,-46,69)
 aim(s.camera)
 objects=[]
 for part in sorted((Path('.cache')/name).glob('*.stl')):
    if part.stem not in ('Base','Cover'):continue
    bpy.ops.wm.stl_import(filepath=str(part.resolve()))
    o=bpy.context.object
    objects.append(o)
    if (part.stem!='Base')!=bottom:
        o.rotation_euler.x=math.pi
        o.location.z=top
    finish(o,(.005,.53,.56))
    mod=o.modifiers.new('Edge highlights','BEVEL')
    mod.width=.065
    mod.segments=3
 s.render.filepath=os.path.abspath(('windows/' if name.startswith('Window-') else 'closed/' if name.startswith('Closed-') else 'pendants/' if name.startswith('Snap-') else 'models/')+name+('/bottom.png' if bottom else '/preview.png'))
 bpy.ops.render.render(write_still=True)
 for o in objects:bpy.data.objects.remove(o,do_unlink=True)
for name in names or sorted(p.name for root in ('models','pendants','closed','windows') for p in Path(root).iterdir()):
 draw(name)
 if name.endswith(('MG24-Sense','ESP32S3-Sense')):draw(name,True)


