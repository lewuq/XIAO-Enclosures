import cadquery as cq
import trimesh, math, os, zipfile, json, sys
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
W=cq.Workplane
def pair(x,y):return [(x,y),(x,-y)]
boards={}
def add(name,keys,h=.53,mic=None,pcb=1.6):
    boards[name]=(keys,h,None,pcb)
    if mic:boards[name+'-Sense']=(keys,h,mic,pcb)
add('SAMD21',[(6.72,5.59)],.65)
add('RP2040',pair(-9.17,4.06),1.5)
add('RP2350',[(-9.48,4.7),(-9.48,-4.78)])
add('RA4M1',pair(-9.15,4.06),1.5)
add('nRF52840',[(8.57,5.72)],.53,(-8.95,-4.57))
for suffix in ('','-Sense'):boards['nRF52840'+suffix+'-Plus']=boards['nRF52840'+suffix]
add('nRF54L15',pair(-5.38,4.56),1.5,(-5.38,-.16))
add('nRF54LM20A',pair(9.29,6.7),.53,(-8.96,4.33))
add('MG24',[(9.395,6.582)],.53,(-5.76,-5.174))
add('ESP32C3',pair(-8.89,4.445),1.5)
add('ESP32C5',pair(-9.01,4.24),1.5,pcb=1.21)
add('ESP32C6',pair(9.46,6.58))
add('ESP32S3',pair(8.89,5.842),.53,(-2.79,6.35))
add('ESP32S3-Plus',pair(8.89,5.842))
add('STM32C5',pair(9.29,6.7))
add('CH32X035',[(-8.98,4.24),(-8.98,-3.88)],1.5)
def block(x,y,z,w,d,h,r=0):
    b=W('XY').box(w,d,h,centered=(True,True,False))
    if r:b=b.edges('|Z').fillet(r)
    return b.translate((x,y,z))
def pin(x,y,z,r,h):
    return W('XY').circle(r).extrude(h).translate((x,y,z))

def obj(i,m,color):
    v=''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>'%tuple(v) for v in m.vertices)
    f=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(t) for t in m.faces)
    return f'<object id="{i}" type="model" pid="1" pindex="{color}"><mesh><vertices>{v}</vertices><triangles>{f}</triangles></mesh></object>'

def shell(z,h,face):
    return block(0,0,z,27,30.6,h,4).faces(face).edges().chamfer(.8)
def snaps(base,lid,hole_x=0):
    bore=pin(hole_x,12.45,-1,1.8,17)
    base=base.cut(bore)
    lid=lid.cut(bore)
    rise=1.2 if hole_x else 0
    for x in (-7,7):
        for side in (-1,1):
            profile=[(12.15,3.7),(13.35,3.7),(13.35,7.4),
                     (13.95,8.0),(13.95,8.35),(13.23,9.45),(12.15,9.45)]
            arm=(W('YZ').polyline([(side*y,z+rise if z>4 else z) for y,z in profile])
                 .close().extrude(4).translate((x-2,0,0)))
            base=base.union(arm)
            lid=lid.cut(block(x,side*12.35,4,4.7,2.6,5.8+rise,.25))
            window=block(x,side*14.5,7.5+rise+(0 if rise else .1),4.8,3.6,1.95).edges('|Y').fillet(.3)
            lid=lid.cut(window)
    return base,lid

def model(name):
    window=name.startswith('Window-')
    closed=window or name.startswith('Closed-')
    snap=closed or name.startswith('Snap-')
    name=name.removeprefix('Window-').removeprefix('Snap-').removeprefix('Closed-')
    keys,h,mic,pcb=boards[name]
    if window:
        if name=='ESP32S3-Sense':
            raise ValueError('Camera board obscures shield')
        # USB is +X. Keep 0.8 mm or more between cutouts and button slots.
        edge=keys[0][0]
        left=max(-7.55,edge+3.1) if edge<0 else -7.55
        right=min(4.35,edge-3.1) if edge>0 else 4.35
        if mic and (left-1.1 < mic[0] < right+1.1 or abs(mic[0]-edge)<3.1):mic=None
    top=15.2 if name=='ESP32S3-Sense' else 10.6
    if name=='ESP32S3-Sense':keys=[];pcb=1.25
    roof=top-1.6
    base=shell(0,4.3,'<Z').cut(block(0,0,3.2,21.26,18.08,3,1.3))
    base=base.cut(block(0,0,1.3,18.6,14,4,1))
    lid=shell(4.3,top-4.3,'>Z').cut(block(0,0,4,24,19.4,roof-4,1))
    if not keys:
        base=block(1.15,0,0,29.3,30.6,4.3,4).faces('<Z').edges().chamfer(.8).cut(block(0,0,3.2,21.6,18.45,3,1.45)).cut(block(0,0,1.3,18.6,14,4,1))
        lid=block(1.15,0,4.3,29.3,30.6,top-4.3,4).faces('>Z').edges().chamfer(.8).cut(block(1.30,0,4,26.6,19.4,roof-4,1))
    if name.startswith('nRF54LM20A'):
        # Extra castellated pads project past the nominal PCB in the STEP.
        base=base.cut(block(0,0,3.2,16.7,19.02,2,.16)).cut(block(10.5,0,3.2,2.4,10.8,2,.2))
    for y in ([] if closed else [-7.62,7.62]):
        base=base.cut(block(0,y,-1,18.8,3.5,7,.48))
    if snap:base,lid=snaps(base,lid,-2.2 if not keys else 0)
    else:
        for x in [-8.3,8.3]:
            for y in [-12.22,12.22]:
                base=base.cut(pin(x,y,-1,1.15,7)).cut(pin(x,y,-1,2.1,2.8))
                lid=lid.cut(pin(x,y,4,.85,5.3))
    # Limit vertical play above USB while leaving the plug entry clear.
    usb_top=8.9 if not keys else (7.78 if name.startswith('ESP32S3') else 8.24)
    if keys:
        lid=lid.union(block(11.45,0,usb_top,2.9,1.0 if window else 4.8,roof-usb_top+.15,.32))
    port=block(12,0,3.28,11,12.4,usb_top-3.28).edges('|X').fillet(1.25)
    base=base.cut(port)
    lid=lid.cut(port)
    # Stops above the ends of the header rows
    for x in (-9.65,9.65):
        for y in (-8.9,8.9):
            if window and any(abs(x-a)<3.05 and y*b>0 for a,b in keys):continue
            if (keys and min(math.hypot(x-a,y-b) for a,b in keys)>3.25) :
                lid=lid.union(block(x,y,3.25+pcb,1.15,2.1,roof-3.05-pcb,.22))
    if window:
        opening=block((left+right)/2,0,roof-.5,right-left,13.8,3,1.15)
        lid=lid.cut(opening)
    if mic:
        for j in range(-2,3):
            for i in range(-2,3):
                x=mic[0]+1.94*(i+j/2)-(0 if keys else 1.3)
                y=(.84 if name=="nRF54L15-Sense" else mic[1] if keys else 5.8)+1.68*j
                if window and left-1.45<x<right+1.45:continue
                if abs(i+j)>2 or abs(x)>10.7 or abs(y)>(8.35 if keys else 8.86) or any((math.hypot(x-a,y-b)<3.44 or (abs(y-b)<3.5 and abs(x-a)<11.7)) for a,b in keys) or (not keys and x>1.65):continue
                lid=lid.cut(W('XY').polygon(6,1.58).extrude(3).rotate((0,0,0),(0,0,1),30).translate((x,y,roof-.3)))
    if not keys:lid=lid.cut(block(6.95,.64,roof-.5,11.2,11.2,3,1.55))
    camera=not keys
    if camera:
        keys=pair(8.9,9.08)
        for side in (-1,1):
            # Relief below the flexures with a printable 45 degree transition
            section=[(9.3,9),(9.7,9),(11.7,11),(11.7,roof),(9.3,roof)]
            relief=W('YZ').polyline([(side*u,v) for u,v in section]).close().extrude(11.85).translate((.15,0,0))
            lid=lid.cut(relief)
            lid=lid.union(block(5.8,side*9.32,4.62,1.4,1.6,4.3,.2))
    parts={'Base':base}
    # The open end at -L stays attached. Four 0.2 mm layers form the spring.
    for x,y in keys:
        target_y=y
        if window:
            y=math.copysign(min(5.85,max(4.6,abs(y))),y)
        L=11.35-abs(y) if window else 7.75 if camera else 10
        def place(tool):
            if window:tool=tool.rotate((0,0,0),(0,0,1),-90 if y>0 else 90)
            elif x<0:tool=tool.rotate((0,0,0),(0,0,1),180)
            return tool.translate((x,y,0))
        # Window keys have separate outboard roots. Flare each root from
        # 3.1 to 3.9 mm and round the slot ends to reduce stress concentration.
        flare=.4 if window else 0
        slot=(W('XY').moveTo(-L,-2.25-flare).lineTo(0,-2.25)
              .threePointArc((2.25,0),(0,2.25)).lineTo(-L,2.25+flare)
              .threePointArc((-L-.35,1.9+flare),(-L,1.55+flare)).lineTo(0,1.55)
              .threePointArc((1.55,0),(0,-1.55)).lineTo(-L,-1.55-flare)
              .threePointArc((-L-.35,-1.9-flare),(-L,-2.25-flare)).close()
              .extrude(3).translate((0,0,roof-.5)))
        lid=lid.cut(place(slot))
        if window:
            # Relieve the side wall under the moving beam, leaving four layers
            # above it and ending before the clip at |Y| = 12.15.
            pocket=block(-L/2+.55,0,roof-.45,L+2.2,4.46,1.25,.35)
        else:
            pocket=block(-L/2,0,roof-.2,L+3.7,3.7,1,1.84)
        lid=lid.cut(place(pocket))
        low=3.2+pcb+h+.18
        if window:
            # Place the stem over the switch while keeping the flexure transverse.
            r=1.45 if name=='SAMD21' else .87
            stem=(W('XY').workplane(offset=low).center(x,target_y).circle(r)
                  .workplane(offset=top-.48-low).center(0,y-target_y).circle(r).loft(ruled=True))
            lid=lid.union(stem)
        elif camera:
            # Broad contact shoe, biased toward USB to follow the bending tongue.
            # Keep the short dimension narrow for insertion past the camera flex.
            d=1 if y>0 else -1
            stem=(W('XY').workplane(offset=5.32).center(9.18,d*6.06).rect(3.3,1.48)
                  .workplane(offset=.42).rect(3.3,1.48)
                  .workplane(offset=4.08).center(-.31,d*3.02).rect(2.86,1.92)
                  .workplane(offset=1.15).center(-.22,0).rect(2.5,2.26)
                  .workplane(offset=3.59).rect(2.5,2.26).loft(ruled=True))
            lid=lid.union(stem)
        else:
            lid=lid.union(pin(x,y,low,1.48 if name=='SAMD21' else .82,top-low-.65))
        lid=lid.cut(pin(x,y,top-.2,1.05,1).cut(pin(x,y,top-.3,.55,2)))
    parts['Cover']=lid
    return parts,top
def export(name):
    parts,top=model(name)
    folder=Path('windows' if name.startswith('Window-') else 'closed' if name.startswith('Closed-') else 'pendants' if name.startswith('Snap-') else 'models')/name
    folder.mkdir(exist_ok=True,parents=True)
    tmp=Path('.cache')/name
    tmp.mkdir(exist_ok=True,parents=True)
    asm=cq.Assembly(name=name)
    meshes=[]
    for label,p in parts.items():
        assert p.val().isValid() and len(p.solids().vals())==1,label
        for prev in list(parts.values())[:len(meshes)]:
            assert sum(s.Volume() for s in p.intersect(prev).solids().vals())<1e-6,label
        asm.add(p,name=label,color=cq.Color(.07,.79,.79))
        if label!='Base':p=p.rotate((0,0,0),(1,0,0),180).translate((0,0,top))
        file=str(tmp/(label+'.stl'))
        cq.exporters.export(p,file,tolerance=.012,angularTolerance=.12)
        m=trimesh.load(file)
        assert m.is_volume and m.body_count==1 and abs(m.bounds[0,2])<.001,label
        meshes.append(m)
    asm.export(str(folder/(name+'.step')))
    assert len(meshes)==2
    pack(folder,name,meshes)
    print(name,'OK',flush=True)
def pack(folder,name,meshes):


    xml="""<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021"><metadata name="Application">BambuStudio-02.04.00.00</metadata><metadata name="BambuStudio:3mfVersion">1</metadata><resources><basematerials id="1"><base name="Cyan" displaycolor="#12C9CA"/></basematerials>"""
    items=cfg=''
    for i,m in enumerate(meshes,2):
        xml+=obj(i,m,0)
        x,y=(108,128) if i==2 else (148,128)
        label='Base' if i==2 else 'Cover'
        items+=f'<item objectid="{i}" transform="1 0 0 0 1 0 0 0 1 {x} {y} 0"/>'
        cfg+=f'<object id="{i}"><metadata key="name" value="{label}"/><metadata key="extruder" value="1"/><part id="{i}" subtype="normal_part"><metadata key="name" value="{label}"/></part></object>'
    xml+='</resources><build>'+items+'</build></model>'
    profile=dict(printer_model='Bambu Lab P2S',printer_variant='0.4',printer_settings_id='Bambu Lab P2S 0.4 nozzle',nozzle_diameter=['0.4'],print_settings_id='0.20mm Standard @BBL P2S',layer_height='0.2',filament_settings_id=['Bambu PLA Basic @BBL P2S'],filament_type=['PLA'],filament_colour=['#12C9CA'],printable_area=['0x0','256x0','256x256','0x256'],printable_height='256')
    with zipfile.ZipFile(folder/(name+'.3mf'),'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('Metadata/project_settings.config',json.dumps(profile))
        z.writestr('Metadata/model_settings.config','<config>'+cfg+'</config>')
        z.writestr('3D/3dmodel.model',xml)
        z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    scene=trimesh.load_scene(folder/(name+'.3mf'))
    assert len(scene.geometry)==len(meshes) and all(m.is_volume for m in scene.geometry.values())
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as pool:pool.map(export,sys.argv[1:] or list(boards)+[prefix+n for prefix in ('Snap-','Closed-') for n in boards]+['Window-'+n for n in boards if n!='ESP32S3-Sense'])
