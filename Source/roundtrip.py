import bpy,bmesh
from pathlib import Path
from mathutils import Vector as V
folder=Path(__file__).resolve().parent
src=folder/'Rebuild'
bpy.ops.wm.open_mainfile(filepath=str(src/'Rem_Winter_v2.blend'))
s=bpy.context.scene
print('packed',[(im.name,im.packed_file is not None,im.size[:]) for im in bpy.data.images])
print('meshes',sum(o.type=='MESH' for o in s.objects),'materials',len(bpy.data.materials))
print('external',bpy.utils.blend_paths(absolute=True,packed=False))
assert not [im.name for im in bpy.data.images if im.source=='FILE' and im.packed_file is None]
face=next(o for o in s.objects if o.name.startswith('Rem   /   face'))
bm=bmesh.new()
bm.from_mesh(face.data)
bm.verts.ensure_lookup_table()
seen=set()
todo=[bm.verts[0]]
while todo:
    v=todo.pop()
    if v in seen:continue
    seen.add(v)
    todo.extend(e.other_vert(v) for e in v.link_edges)
assert len(seen)==len(bm.verts)
assert all(e.is_manifold for e in bm.edges)
assert {f.material_index for f in bm.faces}=={0,1,2,3}
print('Connected face, closed surface:',len(seen),'vertices.',[m.name for m in face.data.materials])
bm.free()
assert sum(o.type=='CAMERA' for o in s.objects)==7
print('Collections:',[c.name for c in s.collection.children])
for obj in list(s.objects):
    if obj.type=='MESH':bpy.data.objects.remove(obj,do_unlink=True)
before=set(s.objects)
bpy.ops.import_scene.gltf(filepath=str(src/'Rem_Winter_v2.glb'))
added=set(s.objects)-before
bpy.context.view_layer.update()
points=[obj.matrix_world@V(v) for obj in added if obj.type=='MESH' for v in obj.bound_box]
print('Height limits', min(p.z for p in points),max(p.z for p in points))
print('GLB import meshes',sum(o.type=='MESH' for o in added))
assert 4.45<max(p.z for p in points)<5.05 and -.39<min(p.z for p in points)<-.26
assert sum(o.type=='MESH' for o in added)==17
assert sum(o.name.startswith('Big Ball') and o.type=='MESH' for o in added)==6
s.render.resolution_x=s.render.resolution_y=736
s.render.threads=3
s.cycles.samples=4;s.render.filepath=str(src/'roundtrip.png')
bpy.ops.render.render(write_still=True)
