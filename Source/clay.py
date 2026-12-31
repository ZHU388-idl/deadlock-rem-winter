"""Render the facial relief without emissive surfaces. This pass leaves the saved model unchanged."""
import bpy
from pathlib import Path
from mathutils import Vector as V
from math import sin,cos
out=Path(__file__).resolve().parent/'Rebuild'
bpy.ops.wm.open_mainfile(filepath=str(out/'Rem_Winter_v2.blend'))
sc=bpy.context.scene
cam=sc.camera
aim=V((.013,-.442,3.612))
az=.604
cam.location=aim+V((sin(az),-cos(az),.076))*12
cam.rotation_euler=(aim-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.ortho_scale=2.775
for c in sc.collection.children:
    if c.name.startswith(('06','07','08')):c.hide_render=True
for o in sc.objects:
    if o.type=='LIGHT':o.hide_render=True
    if o.name.startswith(('Ghost fire','Candlestick','Candle  /','Wick')):o.hide_render=True
mat=bpy.data.materials.new('Porcelain')
mat.use_nodes=True
bs=mat.node_tree.nodes.get('Principled BSDF')
bs.inputs['Base Color'].default_value=(.454,.489,.53,1)
bs.inputs['Roughness'].default_value=.78
bs.inputs['Specular IOR Level'].default_value=.15
bpy.context.view_layer.material_override=mat
def addlight(label,delta,w,sz,shade):
    data=bpy.data.lights.new(label,'AREA')
    data.color=shade
    data.energy=w
    data.shape='DISK'
    data.size=sz
    obj=bpy.data.objects.new(label,data)
    sc.collection.objects.link(obj)
    obj.location=aim+V(delta)
    obj.rotation_euler=(aim-obj.location).to_track_quat('-Z','Y').to_euler()
addlight('Relief key',(-1.63,-2.31,3.29),298,1.43,(1,.889,.751))
addlight('Porcelain fill',(3.04,-1.243,.112),39,2.24,(.62,.762,1))
addlight('Contour',(.031,2.067,2.343),207,1.91,(.53,.828,1))
sc.world.node_tree.nodes.get('Background').inputs[0].default_value=(.018,.044,.082,1)
sc.world.node_tree.nodes.get('Background').inputs[1].default_value=.73
sc.render.film_transparent=False
sc.render.use_compositing=False
sc.render.resolution_x=sc.render.resolution_y=1320
sc.render.threads=3
sc.cycles.samples=16
sc.cycles.adaptive_threshold=.05
sc.render.filepath=str(out/'Rem_Clay.png')
bpy.ops.render.render(write_still=True)
