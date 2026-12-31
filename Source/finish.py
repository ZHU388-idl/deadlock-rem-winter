# Add separate origin handles for the accessories and group the meshes.
bpy.context.view_layer.update()
def getcol(prefix):return next(c for c in sc.collection.children if c.name.startswith(prefix))
col=getcol('05')
for prefix,label,pivot in [(('Wick','Candl','Ghost fire'),'Ghostlight',(-1.042,-1.198,2.087)),(('Watch','Luna','Clock'),'Watch & chain',(-.187,-.53,2.158)),(('Sling','Buckle'),'Shoulder strap',(.443,-.204,2.549))]:
    bind([o for o in col.objects if o.name.startswith(prefix)],label,pivot)
for prefix,label,pivot in [('03','REM   |   Body',(0,0,1.013)),('04','REM   |   Flannel shirt',(-.059,-.122,2.414))]:
    col=getcol(prefix);bind(list(col.objects),label,pivot)
bpy.context.view_layer.update()
for o in sc.objects:
    if o.type!='MESH':continue
    ctr=sum((V(b) for b in o.bound_box),V((0,0,0)))/8.
    o.data.transform(Matrix.Translation(-ctr))
    o.location+=o.matrix_basis.to_3x3()@ctr
    o.select_set(False)
bpy.context.view_layer.objects.active=None
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            sp=area.spaces.active;sh=sp.shading
            sh.type='SOLID';sh.color_type='MATERIAL';sh.light='STUDIO';sh.studio_light='paint.sl'
            sh.show_cavity=True;sh.cavity_type='WORLD';sh.curvature_ridge_factor=1.23
            sh.background_type='WORLD';sp.overlay.show_overlays=False
            rv=sp.region_3d;rv.view_distance=6.8;rv.view_rotation=sc.camera.rotation_euler.to_quaternion()
            rv.view_location=(.05,.215,2.015);rv.view_perspective='ORTHO'
bpy.context.view_layer.update()
sc.cycles.samples=24;sc.cycles.adaptive_threshold=.038
sc.render.resolution_x=sc.render.resolution_y=1920
sc.render.filepath='//Rem_Render.png'
sc['Title']='REM   •   The Midwinter Watch'
sc['Design']='A holiday fan sculpture inspired by Valve’s Deadlock. Static presentation model.'
sc['Notes']='Select the collection handles to reposition props. F12 renders the main view. The night sky and damask are packed. Cameras live in 09.'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(output/'Rem_Winter_v2.blend'),compress=True)
# For the interchange copy, bake subdivision and consolidate loose pieces by collection.
def export_mesh():
    bpy.ops.object.select_all(action='DESELECT')
    for o in sc.objects:
        if o.type=='MESH':o.select_set(True)
    bpy.context.view_layer.objects.active=next(o for o in sc.objects if o.type=='MESH')
    bpy.ops.object.convert(target='MESH')
    bpy.ops.object.select_all(action='DESELECT')
    for c in list(sc.collection.children):
        if c.name.startswith(('06','09')):continue
        allgroups={}
        for ob in c.objects:
            if ob.type!='MESH': continue
            key=ob.parent.name if ob.parent else c.name
            allgroups.setdefault(key,[]).append(ob)
        for key,meshes in allgroups.items():
            if len(meshes)<=1:continue
            ob=max(meshes,key=lambda o:len(o.data.vertices))
            for part in meshes:part.select_set(True)
            bpy.context.view_layer.objects.active=ob
            bpy.ops.object.join()
            ob.name=key+'  |  Mesh'
            bpy.ops.object.select_all(action='DESELECT')
    for m in bpy.data.materials:
        if not m.use_nodes:continue
        bs=m.node_tree.nodes.get('Principled BSDF')
        if not bs:continue
        for n in ['Normal']:
            pi=bs.inputs[n]
            for li in list(pi.links):m.node_tree.links.remove(li)

        bs.inputs['Sheen Weight'].default_value=0
    for ob in list(sc.objects):
        if ob.parent==None and ob.type in ['MESH','EMPTY']:
            ob.location*=.219
            ob.scale*=.219
        ob.select_set(ob.type in ['MESH','EMPTY'])
    bpy.context.view_layer.update()
    bpy.ops.export_scene.gltf(filepath=str(output/'Rem_Winter_v2.glb'),export_format='GLB',export_apply=True,export_texcoords=True,export_normals=True,export_materials='EXPORT',export_vertex_color='ACTIVE',export_image_format='AUTO',export_yup=True,use_selection=True,export_cameras=False,export_lights=False,export_animations=False)
export_mesh()
