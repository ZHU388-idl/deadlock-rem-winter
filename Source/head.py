group('01   /   Rem   •   inset eyes & beak')
# The eyes, their socket walls, the beak and the crease under it all belong to this one connected skin.
def build_head(helper=False):
    from math import asin,atan2
    W,D,H=.721,.643,.685
    verts=[];faces=[];slots=[];key={}
    def add(p):
        verts.append(p)
        return len(verts)-1
    def connect(f,s=0):
        f=tuple(dict.fromkeys(f))
        if len(f)>2:faces.append(f);slots.append(s)
    def vtx(t,h,depth=0):
        k=sqrt(max(0,1-(h/H)**2))
        x=W*k*sin(t);y=-D*k*cos(t)
        z=h
        cheek=exp(-((h+.111)/.184)**2)
        x*=1+.056*cheek*(1-exp(-(t/.83)**4))
        if abs(t)>1.05:
            loc=exp(-((abs(t)-1.414)/.237)**2)
            n=sum(a*exp(-((h-b)/w)**2) for a,b,w in [(.057,-.036,.035),(.105,-.121,.044),(.082,-.211,.048),(.045,-.28,.033)])
            x+=(1 if t>0 else -1)*loc*n
            z+=.21*loc*n
        if abs(t)<pi/2 and not helper:
            f=exp(-((abs(x)/.202)**1.43+(abs(h+.198)/.164)**1.54))*cos(t)**4
            u=max(0.,min(1.,(((abs(x)-.306)/.218)**2+((h-.074)/.245)**2-1.03)*1.45))
            f*=u*u*(3.-2*u)
            y-=.432*f
            z-=.085*f
            # The mouth is a sharply pinched fold under the bill with a very short return at its corners.
            c=abs(x)/.206
            if c<1.21:
                lift=.015*exp(-((h+.224)/.043)**2)*c*c*min(1,max(0,(1.21-c)*3))
                z+=lift
                crease=exp(-((h+.219)/.0092)**2)*max(0,1-c**2)**.7
                y+=.022*crease;z+=.006*crease
        p=V((x,y,z))
        if depth:
            p-=depth*V((.55*x/W,-1,.37*z/H)).normalized()
        return p
    # Rectangular openings in the latitude grid are routed to concentric oval loops.
    center_steps=5; width_steps=52
    tgrid=list(np.linspace(0,.042,center_steps,endpoint=False))+list(np.linspace(.042,1.104,width_steps,endpoint=False))+list(np.linspace(1.104,pi,56,endpoint=False))
    steps=len(tgrid);ts=[-pi]+[-x for x in reversed(tgrid[1:])]+tgrid
    hgrid=[-H*cos(u*pi*.5) for u in np.linspace(0,.704,23,endpoint=False)]
    hgrid+=[-.291,-.27,-.252,-.24,-.233,-.226,-.222,-.219,-.216,-.211,-.206,-.202,-.198]
    a=len(hgrid);b=a+38
    hgrid+=list(np.linspace(-.194,.376,b-a,endpoint=False))
    hgrid+=[H*sin(u) for u in np.linspace(asin(.376/H),pi/2,20)]
    assert all(q>p for p,q in zip(hgrid,hgrid[1:]))
    def ix(i,j):
        i=i%len(ts)
        if j==0 or j==len(hgrid)-1:i=0
        if (i,j) not in key:key[i,j]=add(vtx(ts[i],hgrid[j]))
        return key[i,j]
    for j,h in enumerate(hgrid[:-1]):
        for i,t in enumerate(ts):
            if a<=j<b and center_steps<abs(i-steps+.5)<width_steps+center_steps:continue
            flag=int(not helper and -.224<h<-.2161 and abs(t)<.278)
            connect((ix(i,j),ix(i+1,j),ix(i+1,j+1),ix(i,j+1)),flag)
    for side in [-1,1]:
        l=min(steps+side*center_steps,steps+side*(center_steps+width_steps));r=l+width_steps
        border=[(i,a) for i in range(l,r)]+[(r,j) for j in range(a,b)]+[(i,b) for i in range(r,l,-1)]+[(l,j) for j in range(b,a,-1)]
        angles=[atan2((j-a)*2/(b-a)-1,(i-l)*2/(r-l)-1) for i,j in border]
        prev=[ix(i,j) for i,j in border]
        def bridge(cur,slot=0):
            for i in range(len(cur)):connect((prev[i-1],prev[i],cur[i],cur[i-1]),slot)
        for ratio,depth,remain,slot in [(1.105,0,.72,0),(1.093,0,.43,0),(1.082,0,.15,0),(1.064,-.0008,0,0),(1.032,-.0012,0,0),(1.009,.0004,0,0),(.992,.005,0,1),(.981,.026,0,1),(.974,.038,0,2),(.966,.047,0,2),(.947,.053,0,2),(.875,.055,0,3),(.78,.062,0,3),(.6,.074,0,3),(.4,.083,0,3),(.23,.088,0,3),(.082,.091,0,3)]:
            cur=[]
            for (i,j),theta in zip(border,angles):
                u=cos(theta);v=sin(theta)
                z=.076+.226*ratio*v-.008*side*u*ratio
                x=.312*side+.182*ratio*u*(1-.026*v+.036*v*v)-.01*side*v*ratio
                if helper:
                    x=.274*side+.215*ratio*u;z=.056+.229*ratio*v
                t=asin(x/(W*sqrt(1-(z/H)**2)))
                p=vtx(t*(1-remain)+ts[i]*remain,z*(1-remain)+hgrid[j]*remain,depth)
                cur.append(add(p))
            bridge(cur,slot);prev=cur
        ctr=add(vtx(asin((.274 if helper else .312)*side/(W*sqrt(1-(.074/H)**2))),.068,.091))
        for i in range(len(prev)):connect((prev[i-1],prev[i],ctr),3)
    ob=mesh('Rem   /   face • recessed lanterns and bill',pelt,verts,faces,sub=1)
    for item in (night,eyeshade,eye):ob.data.materials.append(item)
    ob.data.polygons.foreach_set('material_index',np.array(slots,dtype='int32'))
    bm=bmesh.new();bm.from_mesh(ob.data)
    print('FACE vertices',len(bm.verts),'nonmanifold edges',sum(not e.is_manifold for e in bm.edges))
    assert all(e.is_manifold for e in bm.edges)
    bm.free()
    if helper:
        ob.name='Helper   /   lantern eyes'
        ob.data.transform(Matrix.Translation((0,0,.433))@Matrix.Diagonal((.548,.513,.465,1.)))
        ob.modifiers.clear()
build_head()
for s in (-1,1):
    # Swept double-pronged ears, dark raised outer rim
    earctrl=[(.31,.02,.202,.169,.136),(.485,.01,.393,.219,.142),(.696,.014,.633,.194,.113),(.824,.071,.877,.114,.081),(.932,.117,1.094,.057,.042),(1.013,.12,1.314,.002,.002)]
    sweep('Ear / outer',dark,[(s*x,y,z,w,d) for x,y,z,w,d in earctrl],24,6,axis=V((-s*.36,.94,0)))
    inctrl=[(.452,-.105,.337,.054,.03),(.535,-.114,.446,.146,.054),(.705,-.086,.645,.143,.049),(.815,-.008,.859,.083,.032),(.955,.071,1.155,.003,.003)]
    sweep('Ear  /  violet down',ear,[(s*x,y,z,w,d) for x,y,z,w,d in inctrl],22,5,axis=V((-s*.34,.94,0)))
    for i,(x,z,w,dx,dz) in enumerate([(.543,.42,.125,.256,.105),(.671,.594,.143,.258,.202),(.778,.837,.084,.171,.167),(.878,1.012,.047,.133,.19)]):
        y=-.014+i*.04
        sweep('Ear  /  points',blueblack if i==0 else dark,[(s*x,y,z,w,.09),(s*(x+dx*.55),y-.011,z+dz*.31,w*.65,.06),(s*(x+dx),y-.024,z+dz,.003,.003)],12,4)
    for i in range(3):
        x=.454+.07*i;z=.265+.052*i
        tubeleaf('Ear  /  down',earshadow,(s*x,-.122,z),(s*(x+.119),-.18,z+.117-i*.02),.047)
for ob in col.objects:
    if ob.name.startswith('Ear'):
        for v in ob.data.vertices:
            k=max(0,v.co.z-.314)
            v.co.x+=(1 if v.co.x>0 else -1)*(.041*k+.008)
            v.co.z-=.045*k
hcenter=V((.06,-.321,3.241));hrot=(.032,.339,.127)
transform(list(col.objects),hcenter,hrot)
roothead=bind(list(col.objects),'REM   |   Look',hcenter)
group('02   /   Winter 2026   •   soft cap')
def bell(ctr,r):
    p=V(ctr)
    ball('Bell  /  gilt',gold,p,(r,r,r*1.03),n=26,l=16)
    hoop('Bell  /  rolled edge',brass,p+Z*.014,r*1.007,r*1.007,r*.077)
    hoop('Bell  /  hanger',brass,p+Z*r*1.104,r*.194,r*.239,r*.072,X,Z,18)
    for s in (-1,1):
        ball('Bell  /  cutout',night,p+V((s*.342,-.849,-.378))*r,r*.105,n=12,l=8)
        line('Bell  /  slit',night,[p+V((s*.34,-.849,-.38))*r,p+V((s*.198,-.706,-.686))*r,p+V((0,-.466,-.932))*r],r*.036,3,6)
def fuzz(p,t,a):return p*(1+.019*sin(11*t+1.3*sin(5*a))*cos(a)+.014*sin(a*13+cos(t*8)))
def capfold(p,t,i):
    d=.015*(1-i)*(sin(5*t+2*i)+.472*sin(8*t-7*i))
    return p+V((cos(t)*d-.041*i,sin(t)*d-.038*i,.009*sin(t*4+7*i)*(1-i)-.092*sin(pi*i)**2))
# Small untrimmed scarlet cone: white band and a single trailing fold, like the winter event.
sweep('Cap  /  folded red felt',red,[(0,0,.467,.406,.412),(-.019,0,.603,.396,.411),(-.035,.003,.757,.348,.361),(-.057,0,.935,.263,.279),(-.022,-.034,1.075,.158,.185),(.152,-.087,1.089,.184,.179),(.352,-.146,1.012,.173,.144),(.559,-.191,.869,.115,.092),(.706,-.219,.695,.057,.054),(.759,-.244,.571,.012,.012)],20,3,mod=capfold)
def brim(a):return V((.443*sin(a),-.465*cos(a),.518-.035*cos(a)-.015*sin(a)))
def prof(a):
    return (math.copysign(abs(cos(a))**.64,cos(a)),math.copysign(abs(sin(a))**.64,sin(a)))
loft('Cap  /  snow white band',cream,[[brim(tau*i/80)+V((sin(tau*i/80)*.087*prof(tau*j/20)[0],-cos(tau*i/80)*.087*prof(tau*j/20)[0],.105*prof(tau*j/20)[1]))*(1+.023*sin(8*tau*i/80+j*.18)) for j in range(20)] for i in range(80)],circle=True,fix=True)
ball('Cap  /  small pom',cream,(.716,-.286,.548),.082,n=24,l=17,mod=fuzz)
transform(list(col.objects),hcenter,hrot)
hat=bind(list(col.objects),'REM   |   Santa hat',hcenter)
hat.parent=roothead;hat.location=(0,0,0)
