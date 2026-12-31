"""Rem's unsecured soul orb. Perforated, spherically projected panels."""
def build_sack():
    import bpy, bmesh, math
    from math import sin,cos,pi,tau,acos,asin,sqrt,atan2,tan
    from mathutils import Vector as V, Matrix
    from itertools import product
    from collections import defaultdict
    C=V((.61,1.59,1.715))
    radius=1.356
    rot=Matrix.Rotation(-.459,3,'Z')
    collection=bpy.data.collections.new('06   /   Big Ball   •   Unsecured Souls')
    bpy.context.scene.collection.children.link(collection)
    result=[]
    def alloy(label,h,r,metal=0,glow=0):
        m=bpy.data.materials.new('Soul orb   /   '+label)
        rgb=[int(h[i:i+2],16)/255 for i in (0,2,4)]
        m.diffuse_color=tuple(((x+.055)/1.055)**2.4 for x in rgb)+(1.,)
        m.use_nodes=True
        bs=m.node_tree.nodes.get('Principled BSDF')
        bs.inputs['Base Color'].default_value=m.diffuse_color
        bs.inputs['Roughness'].default_value=r
        bs.inputs['Metallic'].default_value=metal
        if glow:
            bs.inputs['Emission Color'].default_value=m.diffuse_color
            bs.inputs['Emission Strength'].default_value=glow
        return m
    shell=alloy('Cast silver','8B94A6',.439,.701)
    rim=alloy('Polished edge','B4BDCF',.353,.76)
    tin=alloy('Nickel','768398',.414,.709)
    shade=alloy('Gunmetal','414C64',.353,.672)
    well=alloy('Oxidized recess','203644',.43,.53)
    light=alloy('Unsecured souls','18B58F',.395,.278,.33)
    core=alloy('Inner mist','32D0A2',.45,.166,.44)
    batches=defaultdict(lambda:[[],[],[]])
    def add(label,m,verts,faces):
        vs,fs,ms=batches[label]
        n=len(vs)
        vs.extend(verts)
        for f in faces:
            fs.append(tuple(n+j for j in f))
            ms.append(m)
    def flush(label,thick=0,bevel=0,weld=True,reverse=False):
        vs,fs,ms=batches.pop(label)
        me=bpy.data.meshes.new('Big Ball   /   '+label)
        me.from_pydata([(rot@v)*radius+C for v in vs],[],fs)
        mats=list(dict.fromkeys(ms))
        for m in mats:me.materials.append(m)
        me.polygons.foreach_set('material_index',[mats.index(m) for m in ms])
        me.polygons.foreach_set('use_smooth',[True]*len(fs))
        me.update()
        bm=bmesh.new();bm.from_mesh(me)
        if weld:bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.000027)
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
        if reverse and sum((f.calc_center_median()-C).dot(f.normal) for f in bm.faces)<0:bmesh.ops.reverse_faces(bm,faces=bm.faces[:])
        for e in bm.edges:
            if e.is_manifold and e.calc_face_angle()>.675:e.smooth=False
        bm.to_mesh(me);bm.free()
        ob=bpy.data.objects.new(me.name,me);collection.objects.link(ob);result.append(ob)
        if thick:
            md=ob.modifiers.new('Cast wall','SOLIDIFY')
            md.thickness=thick*radius;md.offset=-1;md.use_rim=True
        if bevel:
            md=ob.modifiers.new('Machined fillet','BEVEL')
            md.width=radius*bevel;md.segments=3;md.harden_normals=True;md.angle_limit=.621
            if thick:md.use_clamp_overlap=False
        return ob
    X,Y,Z=(V((1,0,0)),V((0,1,0)),V((0,0,1)))
    # Build each octant from three ruled vent panels. Adjacent sectors are
    # welded at their cap meridians. The small circular opening is continuous.
    cut=.783
    phi=asin(sqrt((1-cut*cut)*.5))
    h=.112
    D=(X+Y+Z).normalized()
    P=(Y-X).normalized()
    T=(2*Z-X-Y).normalized()
    def makecap(s,t):
        return (X*cos(pi*.25+s)+Y*sin(pi*.25+s))*cos(t)+Z*sin(t)
    def border():
        out=[]
        side0=pi*.25-acos(cut)
        for i in range(12):out.append(makecap(side0*(i/6-1),0))
        side=[]
        for i in range(17):
            t=phi*i/16
            side.append(makecap(pi*.25-acos(cut/cos(t)),t))
        last=D*cos(h)+(P*sin(pi/3)-T*cos(pi/3))*sin(h)
        for i in range(1,11):side.append(side[16].lerp(last,i/10).normalized())
        out.extend(side[:-1])
        for i in range(12):
            a=pi/3-pi*i/18
            out.append(D*cos(h)+(P*sin(a)-T*cos(a))*sin(h))
        out.extend([V((p.y,p.x,p.z)) for p in side[::-1][:-1]])
        return out
    def points_rounded():
        # Construct the three rounded corners, sample contour at equal radial steps.
        verts=[V((0,.105)),V((.156,.431)),V((-.156,.431))]
        arr=[]
        for i,b in enumerate(verts):
            a,b2=b.lerp(verts[i-1],.096),b.lerp(verts[(i+1)%3],.096)
            for k in range(6):
                t=k/6
                arr.append(a*(1-t)**2+2*b*t*(1-t)+b2*t*t)
            arr.append(b2)
        return arr
    edge=border()
    inner=points_rounded()
    zero=V((0,.306))
    def ring_point(p):
        direction=V((atan2(p.y,p.x)-pi/4,asin(p.z)))-zero
        def cross(a,b):return a.x*b.y-a.y*b.x
        for a,b in zip(inner,inner[1:]+inner[:1]):
            den=cross(direction,b-a)
            if abs(den)<1e-9:continue
            t=cross(a-zero,b-a)/den
            s=cross(a-zero,direction)/den
            if 0<t<1 and -.0001<s<1.0001:
                u,v=zero+t*direction
                return makecap(u,v)
        raise ValueError('Vent intersection')
    n=len(edge)
    panel=[]
    for i in range(8):
        r=i/7
        panel.extend([ring_point(p).lerp(p,r).normalized() for p in edge])
    faces=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(7) for j in range(n)]
    for sx,sy,sz in product([-1,1],repeat=3):
        for k in range(3):
            add('01  Pierced mantle',shell,[V((sx*p[k],sy*p[(k+1)%3],sz*p[(k+2)%3])) for p in panel],faces)
    body=flush('01  Pierced mantle',.051,.008,reverse=True)
    for vert in body.data.vertices:
        off=vert.co-C
        if abs(off.z)<.00003:vert.co=C+off*.992
    def lathe(label,axis,u,v,profile,n=72):
        for i,(a,b) in enumerate(zip(profile,profile[1:])):
            r0,z0,m=a
            r1,z1,_=b
            verts=[axis*z+(u*cos(j*tau/n)+v*sin(j*tau/n))*r for r,z in ((r0,z0),(r1,z1)) for j in range(n)]
            add(label,m,verts,[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)])
    # Milled arched teeth between cylindrical recesses.
    def sector(label,m,axis,u,v,z0,z1,r0,r1,a,b):
        slices=6
        vs=[]
        for i in range(slices+1):
            t=a+(b-a)*i/slices
            for r,z in [(r0,z0),(r1,z0),(r1,z1),(r0,z1)]:
                vs.append(axis*z+(u*cos(t)+v*sin(t))*r)
        fs=[(0,1,2,3),(-4+len(vs),-3+len(vs),-2+len(vs),-1+len(vs))]
        for i in range(slices):
            for j in range(4):fs.append((i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j))
        add(label,m,vs,fs)
    dials='03  Concentric bezels'
    bridge='04  Slotted races'
    spindle='05  Tri-spoke rotors'
    ends='06  End caps'
    for axis in [X,Y,-X,-Y,Z,-Z]:
        top=abs(axis.z)>.5
        u=X if top else Z.cross(axis)
        v=axis.cross(u)
        lathe(dials,axis,u,v,[(.647,.714,shade),(.619,.785,rim),(.612,.788,tin),(.604,.775,shade),(.599,.742,well),(.596,.699,shade),(.647,.714,shade)])
        if top:
            lathe(ends,axis,u,v,[(0,.985,shell),(.246,.965,shell),(.404,.92,shell),(.461,.894,rim),(.477,.884,rim),(.485,.875,tin),(.485,.831,shade),(.461,.823,well),(.444,.746,well),(0,.746,well),(0,.985,well)])
            for i in range(4):
                a=i*pi*.5
                sector(bridge,shade,axis,u,v,.724,.765,.424,.61,a-.072,a+.072)
            continue
        lathe(dials,axis,u,v,[(.477,.739,well),(.502,.827,tin),(.503,.849,rim),(.488,.871,shell),(.426,.893,rim),(.408,.882,shade),(.395,.853,shade),(.393,.759,well),(.436,.734,well),(.477,.739,well)])
        for i in range(16):
            a=i*tau/16
            sector(bridge,tin if i%2 else shell,axis,u,v,.73,.765,.475,.624,a-.071,a+.071)
        lathe(spindle,axis,u,v,[(0,.788,shade),(.159,.787,tin),(.164,.911,shell),(.157,.954,rim),(.148,.96,tin),(.115,.962,shade),(.105,.938,well),(.101,.909,rim),(.088,.909,shell),(.082,.963,shell),(.07,.97,shell),(0,.976,shell),(0,.788,shade)],48)
        for i in range(3):
            a=tau*i/3+pi*.5
            sector(bridge,tin,axis,u,v,.728,.748,.122,.429,a+.31,a+1.087)
            sector(bridge,shade,axis,u,v,.73,.755,.124,.414,a+.938,a+1.087)
            blade=[(.121,-.054),(.31,-.080),(.417,-.13),(.437,-.04),(.395,.061),(.29,.073),(.22,.08),(.124,.058)]
            vec=u*cos(a)+v*sin(a);perp=-u*sin(a)+v*cos(a)
            vs=[vec*x+perp*y+axis*z for z in [.789,.839] for x,y in blade]
            add(spindle,tin if i%2 else shell,vs,[tuple(range(8)),tuple(range(8,16))]+[(i,(i+1)%8,8+(i+1)%8,8+i) for i in range(8)])
    # The core itself is almost spherical, recessed locally to clear the slotted windows.
    vs=[]
    n=80
    for i in range(41):
        angle=pi*(i/40-.5)
        for j in range(n):
            dir=V((cos(angle)*cos(tau*j/n),cos(angle)*sin(tau*j/n),sin(angle)))
            f=sum(abs(c)**10 for c in dir)**.1
            vs.append(dir*min(.887,.73/f))
    for i in range(40):
        for j in range(n):
            idx=[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j]
            p=vs[i*n+j]
            m=core if max(abs(x) for x in p)<.706 else light
            add('02  Unsecured souls',m,[vs[l] for l in idx],[(0,1,2,3)])
    flush('02  Unsecured souls')
    flush(dials)
    flush(bridge,0,.005)
    flush(spindle,0,.006)
    flush(ends)
    return result
