import bpy, bmesh, os, sys, math, random, time
from math import sin,cos,pi,tau,exp,sqrt,atan2,radians
from mathutils import Vector as V, Quaternion, Euler, Matrix
import numpy as np
from pathlib import Path
folder=Path(__file__).resolve().parent
output=folder/'Rebuild'
output.mkdir(exist_ok=True,parents=True)
flags=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.name="REM    /    The Midwinter Watch"
bpy.context.preferences.edit.use_global_undo=False
rand=random.Random(725)
X,Y,Z=V((1,0,0)),V((0,1,0)),V((0,0,1))
def group(name):
    global col
    col=bpy.data.collections.new(name)
    sc.collection.children.link(col)
def linear(x):
    return x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4
def color(h): return tuple(linear(int(h[i:i+2],16)/255.) for i in (0,2,4))+(1.,)
def material(name,h,r=.58,mt=0,em=0,noise=0,fiber=0):
    a=bpy.data.materials.new(name); a.diffuse_color=color(h)
    a.use_nodes=True
    tr=a.node_tree; bs=tr.nodes.get('Principled BSDF');bs.location=(80,260)
    bs.inputs['Base Color'].default_value=color(h)
    bs.inputs['Metallic'].default_value=mt
    bs.inputs['Roughness'].default_value=r
    if not mt:bs.inputs['Specular IOR Level'].default_value=.24
    if em:
        bs.inputs['Emission Color'].default_value=color(h);bs.inputs['Emission Strength'].default_value=em
    if fiber:
        bs.inputs['Sheen Weight'].default_value=fiber;bs.inputs['Sheen Tint'].default_value=color(h)
    if noise:
        n=tr.nodes.new('ShaderNodeTexNoise');n.location=(-660,-160);n.inputs['Scale'].default_value=noise;n.inputs['Detail'].default_value=2.8
        b=tr.nodes.new('ShaderNodeBump');b.location=(-230,-160);b.inputs['Strength'].default_value=.24;b.inputs['Distance'].default_value=.012
        tr.links.new(n.outputs['Fac'],b.inputs['Height']);tr.links.new(b.outputs[0],bs.inputs['Normal'])
    return a
def textile():
    size=768
    j,i=np.mgrid[0:size,0:size]/size
    i=i*3; j=j*3
    wave=.053*np.cos(j*tau*2)+.015*np.cos(j*tau*4)
    d=abs((i+.5)%1-.5)-(.228+wave)
    mix=np.clip(d*230+.5,0,1)
    rgb=np.array([107,175,204])+(np.array([87,95,176])-np.array([107,175,204]))*mix[:,:,None]
    rgb-=np.clip(1-abs(d)*52,0,1)[:,:,None]*[42,44,23]

    for x,y,c in [(0,0,[70,86,158]),(.5,.25,[149,179,217]),(0,.5,[65,92,158]),(.5,.75,[149,179,217])]:
        a=abs((i+.5-x)%1-.5);b=abs((j+.5-y)%1-.5)
        mask=np.minimum(a*.43+b*1.55,b*.43+a*1.55)<.053
        mask|=((a+b)*.48+np.abs(b-a)*1.15)<.071
        rgb[mask]=c
    rgb+=np.random.default_rng(15).normal(0,3,(size,size,1))
    im=bpy.data.images.new('Moonflower • hand printed flannel',width=size,height=size,alpha=False)
    im.colorspace_settings.name='sRGB'
    im.pixels.foreach_set(np.concatenate((np.clip(rgb/255,0,1),np.ones((size,size,1))),axis=2).astype('float32').ravel());im.pack()
    a=material('Pajamas • dream damask','687FC4',.78,noise=180,fiber=.15)
    tr=a.node_tree;tex=tr.nodes.new('ShaderNodeTexImage');tex.location=(-490,370);tex.image=im
    tr.links.new(tex.outputs['Color'],tr.nodes.get('Principled BSDF').inputs['Base Color'])
    return a
silk=textile()
night=material('Ink • deepest night','10101E',.86)
pelt=material('Fur • chimney soot','1E2031',.88,noise=80,fiber=.16)
blueblack=material('Fur • midnight','2B2C46',.87,noise=70,fiber=.15)
ear=material('Ear • hyacinth','494581',.8,noise=55,fiber=.18)
earshadow=material('Ear • indigo','333053',.82,noise=64)
dark=material('Feather tips','191826',.83)
claw=material('Claws • horn','15101E',.43)
eye=material('Eyes • moonlight','C2FFFF',.45,em=1.76)
eyeshade=material('Eyes • cold edge','72D6E9',.53,em=.68)
ice=material('Cotton • powder blue','99CDE5',.77,noise=105,fiber=.14)
piping=material('Bound edge • periwinkle','868CD8',.65)
inkblue=material('Hem • indigo','373765',.74)
plum=material('Patch • iris','595390',.84,noise=60)
cream=material('Sherpa • warm ivory','FFF5E7',.88,noise=96,fiber=.25)
snow=material('Fresh snow','D7ECFC',.88,noise=155)
red=material('Velvet • hollyberry','C72138',.82,noise=180,fiber=.24)
wine=material('Velvet • shadow','7F112B',.78,noise=120)
candy=material('Jingle • lacquer','EC3533',.27,.24)
brass=material('Brass • engraved','C47732',.35,.64)
gold=material('Brass • polished','FFC466',.29,.65)
pale=material('Thread • gilt','FFDE96',.48,.22)
bronze=material('Bronze • patina','794125',.47,.5)
leather=material('Leather • saddle','67302C',.62,noise=120)
pine=material('Holly • pine','126053',.56)
jade=material('Holly • spruce','228873',.49)
mint=material('Witch fire • mint','52DAFF',.31,em=2.9)
flame=material('Witch fire • core','E4FFFF',.36,em=4.6)
wax=material('Ghostwax','62E2B3',.64,em=.22,noise=74)
art=material('Dial • obsidian','182334',.46,.18)
def mesh(name,m,verts,faces,sub=0,smooth=True,uv=None,fix=False):
    d=bpy.data.meshes.new(name)
    d.from_pydata(verts,[],faces);d.update()
    if m:d.materials.append(m)
    if smooth:d.polygons.foreach_set('use_smooth',np.ones(len(d.polygons),dtype=bool))
    if uv is not None:
        l=d.uv_layers.new(name="Pattern")
        l.data.foreach_set('uv',np.array(uv,dtype='float32').ravel())
    if fix:
        bm=bmesh.new();bm.from_mesh(d);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bm.to_mesh(d);bm.free()
    o=bpy.data.objects.new(name,d);col.objects.link(o)
    if sub:
        f=o.modifiers.new('Tailored surface','SUBSURF');f.levels=sub;f.render_levels=sub
    return o
def loft(name,m,rows,sub=0,wrap=True,cap=True,circle=False,smooth=True,uvscale=None,fix=False):
    n=len(rows[0]);h=len(rows);faces=[];uv=[]
    for i in range(h if circle else h-1):
        k=(i+1)%h
        for j in range(n if wrap else n-1):
            b=(j+1)%n
            faces.append((i*n+j,i*n+b,k*n+b,k*n+j))
            if uvscale:
                u=uvscale[0]/(n if wrap else n-1);v=uvscale[1]/(h-1)
                uv.extend([(j*u,i*v),((j+1)*u,i*v),((j+1)*u,(i+1)*v),(j*u,(i+1)*v)])
    if cap and not circle and wrap:
        faces.extend([tuple(reversed(range(n))),tuple(range(n*(h-1),n*h))]);uv+=[(0,0)]*n*2
    return mesh(name,m,[p for row in rows for p in row],faces,sub,smooth,uv if uvscale else None,fix)
def densify(ctrl,k=4,loop=False):
    out=[]
    for i in range(len(ctrl) if loop else len(ctrl)-1):
        a,b,c,d=[ctrl[j%len(ctrl) if loop else max(0,min(len(ctrl)-1,j))] for j in (i-1,i,i+1,i+2)]
        for j in range(k):
            t=j/k
            out.append(tuple(y+.5*t*(z-x+t*(2*x-5*y+4*z-w+t*(3*(y-z)+w-x))) for x,y,z,w in zip(a,b,c,d)))
    return out if loop else out+[ctrl[-1]]
def rings(name,m,ctrl,n=32,k=3,sub=0,uv=None,mod=None):
    rows=[]
    for i,(x,y,z,w,d) in enumerate(densify(ctrl,k)):
        row=[]
        for j in range(n):
            a=j*tau/n
            p=V((x+w*sin(a),y-d*cos(a),z));row.append(mod(p,a,i/(k*(len(ctrl)-1))) if mod else p)
        rows.append(row)
    return loft(name,m,rows,sub,uvscale=uv)
def sweep(name,m,ctrl,n=14,k=4,axis=Y,sub=0,uv=None,loop=False,smooth=True,mod=None):
    path=densify(ctrl,k,loop);p=[V(a[:3]) for a in path]; rows=[];v=V(axis)
    for i,(q,a) in enumerate(zip(p,path)):
        d=(p[(i+1)%len(p) if loop else min(i+1,len(p)-1)]-p[i-1 if loop else max(0,i-1)]).normalized()
        if abs(v.dot(d))>.996:v=X if abs(d.x)<.9 else Y
        u=v.cross(d).normalized();v=d.cross(u).normalized()
        row=[]
        for j in range(n):
            t=j*tau/n
            pt=q+(a[3]*cos(t))*u+(a[4] if len(a)>4 else a[3])*sin(t)*v
            row.append(mod(pt,t,i/(len(p)-1)) if mod else pt)
        rows.append(row)
    return loft(name,m,rows,sub,circle=loop,uvscale=uv,smooth=smooth)
def line(name,m,pts,r,k=4,n=8,loop=False,axis=Y):
    return sweep(name,m,[(*p,r) for p in pts],n,k,axis,loop=loop)
def ball(name,m,center,r,rot=None,n=22,l=14,sub=0,mod=None):
    x,y,z=center;w,d,h=r if hasattr(r,'__len__') else (r,)*3
    rows=[]
    for i in range(l+1):
        a=(i/l-.5)*(pi-.04);row=[]
        for j in range(n):
            t=tau*j/n;p=V((w*sin(t)*cos(a),-d*cos(t)*cos(a),h*sin(a)))
            if mod:p=mod(p,t,a)
            if rot:p=(Euler(rot) if type(rot)==tuple else rot).to_matrix()@p
            row.append(V(center)+p)
        rows.append(row)
    return loft(name,m,rows,sub)
def hoop(name,m,ctr,rx,ry,bore,u=X,v=Y,n=40,k=9):
    w=u.cross(v).normalized()
    return loft(name,m,[[V(ctr)+(rx+bore*cos(j*tau/k))*cos(i*tau/n)*u+(ry+bore*cos(j*tau/k))*sin(i*tau/n)*v+sin(j*tau/k)*bore*w for j in range(k)] for i in range(n)],circle=True,fix=True)
def star(name,m,ctr,r,points=4,inside=.3,u=X,v=Z,th=.2):
    a=V(ctr);w=u.cross(v).normalized()
    vs=[a+w*r*th,a-w*r*th];fs=[]
    for i in range(2*points):
        t=i*pi/points
        vs.append(a+(cos(t)*v+sin(t)*u)*r*(inside if i%2 else 1))
    for i in range(points*2):
        j=(i+1)%(points*2);fs.extend([(0,2+j,2+i),(1,2+i,2+j)])
    return mesh(name,m,vs,fs,smooth=False)
def tubeleaf(name,m,p,q,w,axis=Y):
    d=V(q)-V(p)
    return sweep(name,m,[(*p,.01,.008),(*(V(p)+d*.32),w,w*.42),(*(V(p)+d*.65+.03*Z),w*.68,w*.28),(*q,.001,.001)],10,3,axis)
def transform(objs,offset=(0,0,0),rot=(0,0,0),scale=1):
    mat=Matrix.Translation(V(offset))@Euler(rot).to_matrix().to_4x4()@Matrix.Scale(scale,4)
    for o in objs:o.matrix_world=mat@o.matrix_world
def bind(objs,name,center):
    parent=bpy.data.objects.new(name,None);col.objects.link(parent);parent.empty_display_size=.13;parent.location=center
    for o in objs:
        if o.parent is None and o!=parent:o.parent=parent;o.location-=V(center)
    return parent
def light(name,kind,loc,h,power,size,target=(0,0,2.2)):
    data=bpy.data.lights.new(name,kind);data.energy=power;data.color=color(h)[:3]
    o=bpy.data.objects.new(name,data);col.objects.link(o);o.location=loc
    if kind=='AREA':
        data.shape='DISK';data.size=size;o.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler()
    else:data.shadow_soft_size=size
    return o
def runfile(name):
    path=folder/(name+'.py')
    exec(compile(path.read_text(encoding='utf8'),str(path),'exec'),globals())
for script in ('head','body','extras','pillow','sack','stage'):
    runfile(script)
