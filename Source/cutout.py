import bpy
from pathlib import Path
out=Path(__file__).resolve().parent/'Rebuild'
bpy.ops.wm.open_mainfile(filepath=str(out/'Rem_Winter_v2.blend'))
sc=bpy.context.scene
sc.render.use_compositing=False
sc.render.film_transparent=True
sc.render.image_settings.color_mode='RGBA'
sc.render.resolution_x=sc.render.resolution_y=1800
sc.cycles.samples=17
sc.cycles.adaptive_threshold=.046
sc.render.filepath=str(out/'Rem_Cutout.png')
for c in sc.collection.children:
    if c.name.startswith('08'):c.hide_render=True
sc.camera.data.ortho_scale=6.01
sc.camera.location.z+=.205
bpy.ops.render.render(write_still=True)
