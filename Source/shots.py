import bpy,sys,time
from pathlib import Path
path=Path(__file__).resolve().parent/'Rebuild'
bpy.ops.wm.open_mainfile(filepath=str(path/'Rem_Winter_v2.blend'))
s=bpy.context.scene
print('packed',[(im.name,im.packed_file is not None,im.size[:]) for im in bpy.data.images])
print('meshes',sum(o.type=='MESH' for o in s.objects),'materials',len(bpy.data.materials))
s.render.use_persistent_data=True
cams=sorted([o for o in s.objects if o.type=='CAMERA'],key=lambda x:x.name)
opts={'Hero':(0,2048,25),'Back':(1,1600,18),'Profile':(2,1440,16),'Front':(3,1600,17),'Portrait':(4,1680,19),'Grip':(5,1300,16),'Pillow':(6,1300,16)}
for name in sys.argv[sys.argv.index('--')+1:]:
    i,w,n=opts[name]
    s.camera=cams[i];s.render.resolution_x=s.render.resolution_y=w
    s.cycles.samples=n;s.cycles.adaptive_threshold=.035 if i==0 else .049
    s.render.filepath=str(path/('Rem_'+name+'.png'))
    bpy.ops.render.render(write_still=True)
