group('03   /   Rem   •   silhouette')
# The pear-shaped body and bent, digitigrade hindlegs are fused before adding the tufts.
skins=[]
skins.append(rings('Rem  /  silhouette',pelt,[(0,.041,.831,.15,.21),(0,.021,.943,.428,.324),(-.019,-.008,1.18,.576,.456),(-.021,-.038,1.39,.575,.487),(-.024,-.067,1.65,.488,.422),(-.041,-.105,2.113,.391,.345),(-.051,-.126,2.377,.401,.298),(-.062,-.191,2.594,.244,.26),(-.092,-.212,2.8,.237,.209)],42))
for s in (-1,1):
    y=.165 if s<0 else -.243
    x=.503*s
    skins.append(rings('Hindlimb',pelt,[(x,y-.064,.081,.113,.125),(x,y,.162,.139,.167),(x,y+.1,.293,.157,.142),(x*.938,y+.057,.488,.167,.176),(x*.989,y-.022,.681,.222,.237),(x*.902,y-.064,.849,.282,.281),(x*.673,.005,1.143,.261,.259),(x*.635,.01,1.298,.137,.135)],26))
    skins.append(ball('Hindpaw',pelt,(x,y-.159,.112),(.192,.265,.114),rot=(0,0,.24*s)))
    for j in (-1,0,1):
        p=V((x+.128*j+.046*s,y-.336+.042*j*j+.018*s*j,.101))
        skins.append(ball('Toe',pelt,p,(.085,.139,.101)))
bpy.context.view_layer.update()
for o in skins:o.select_set(True)
bpy.context.view_layer.objects.active=skins[0]
bpy.ops.object.join()
fur=skins[0];fur.data.remesh_voxel_size=.027
bpy.ops.object.voxel_remesh()
for f in fur.data.polygons:f.use_smooth=True
sm=fur.modifiers.new('Relax','SMOOTH');sm.factor=.68;sm.iterations=4
su=fur.modifiers.new('Soft silhouette','SUBSURF');su.levels=1;su.render_levels=1
fur.select_set(False)
for s in (-1,1):
    y=.165 if s<0 else -.243;x=.503*s
    for j in (-1,0,1):
        p=V((x+.128*j+.046*s,y-.336+.042*j*j+.018*s*j,.101))
        sweep('Paw  /  toenail',claw,[(*p,.037),(*(p+V((.013*s,-.103,0))),.047),(*(p+V((.024*s,-.152,-.023))),.03),(*(p+V((.029*s,-.178,-.065))),.003)],12,3,Z)
    for j in range(14):
        t=rand.random()*tau;z=rand.uniform(.526,.896)
        d=V((sin(t),-cos(t),0));p=V((x*.97,y+.014-(z-.53)*.246,z));r=.176+(z-.536)*.27
        tubeleaf('Hock  /  tufts',blueblack if j%4==0 else pelt,p+(r-.063)*d,p+(r+.003)*d-Z*rand.uniform(.091,.138),.048,V((d.x,d.y,0)))
for i in range(14):
    z=rand.uniform(1.03,1.94);x=rand.uniform(-.167,.167);y=-.505+.322*(z-1.39)**2+.91*x*x
    tubeleaf('Tummy  /  tufts',pelt,(x,y+.042,z),(x+.021,y-.029,z-.092),.029)
sweep('Tail  /  long fuse',pelt,[(0,.218,1.051,.169),(-.32,.561,1.012,.126),(-.687,.827,.942,.083),(-1.23,1.022,.684,.063),(-1.918,.89,.481,.055),(-2.299,.481,.592,.052),(-2.287,.062,.909,.053),(-2.121,-.093,1.192,.06)],18,7,Z)
sweep('Tail  /  brush',dark,[(-2.206,-.051,1.063,.061),(-2.092,-.157,1.253,.146),(-1.965,-.21,1.403,.203),(-1.888,-.216,1.568,.146),(-1.766,-.236,1.827,.003)],20,6)
for i in range(17):
    z=rand.uniform(1.15,1.49);a=rand.uniform(0,tau);d=V((.79*cos(a),sin(a),-.46*cos(a)))
    p=V((-2.154+(z-1.15)*.703,-.161-.193*(z-1.15),z))
    sweep('Brush  /  tuft',blueblack if i%4==0 else pelt,[(*p,.073),(*(p+.146*d+V((.065,0,.081))),.084),(*(p+.191*d+V((.117,-.019,.168))),.043),(*(p+.216*d+V((.119,-.037,.266))),.002)],10,4)
sweep('Tail  /  ribbon',red,[(-2.237,-.014,1.01,.086),(-2.193,-.059,1.078,.095),(-2.144,-.104,1.147,.091)],22,4)
bell((-2.225,-.161,.961),.087)
for obj in col.objects:
    if obj.name.startswith(('Tail','Brush','Bell')):
        for v in obj.data.vertices:
            p=v.co
            r=min(1,max(0,(-p.x-.73)/.968))
            if p.x<-1.5 and p.z>.962:
                p.x-=.405*(p.z-.962)*r
            p.z-=r*min(.46,max(0,p.z-.51)*.405)
            p.x-=r*.037
            p.y+=r*.16
        obj.data.update()
group('04   /   Nightshirt   •   flannel & collar')
coatctrl=[(.988,.785,.597,1.006,.028),(1.132,.801,.594,.917,.008),(1.415,.731,.568,.732,-.017),(1.74,.617,.529,.496,-.052),(2.061,.521,.451,.261,-.084),(2.307,.537,.406,.106,-.116),(2.452,.457,.349,.025,-.144),(2.535,.291,.296,.022,-.162)]
prof=densify(coatctrl,6)
def jacket(row,a):
    z,w,d,e,y=row
    t=(z-.988)/1.55
    bump=.027*(1-t*.76)*(sin(8*a+t*2)+.31*sin(13*a+t*3))+.008*sin(3*a+z*13)
    return V((-.056*t+(w+bump)*sin(a),y-(d+bump)*cos(a),z+.092*(1-t)**4*cos(a*3.1+.44)+.018*sin(a*4+t)))
rows=[]
for row in prof:
    e=row[3]
    rows.append([jacket(row,e+(tau-2*e)*j/104) for j in range(105)])
o=loft('Nightshirt  /  open double vent',silk,rows,wrap=False,cap=False,uvscale=(3.22,1.32))
def fabric(o,w=.026,b=.009):
    f=o.modifiers.new('Lining','SOLIDIFY');f.thickness=w;f.offset=0
    f=o.modifiers.new('Rolled edge','BEVEL');f.width=b;f.segments=2
fabric(o)
for j in (0,-1):
    line('Nightshirt  /  satin edge',piping,[row[j] for row in rows],.024,1,9)
    line('Nightshirt  /  inner seam',inkblue,[row[j+1 if j==0 else -2] for row in rows],.009,1,7)
line('Nightshirt  /  bound hem',piping,rows[0],.022,1,9)
# Folded sailor collar. Both tips sit forward of the shoulders.
for s in (-1,1):
    grid=[]
    for i in range(11):
        a=i/10
        pts=[]
        for x,y,z,xx,yy,zz in [(.015,-.478,2.574,.003,-.574,2.476),(.107,-.479,2.604,.115,-.571,2.393),(.216,-.422,2.643,.328,-.559,2.268),(.265,-.377,2.672,.462,-.465,2.365),(.335,-.249,2.692,.578,-.253,2.494),(.301,-.055,2.69,.57,.029,2.55),(.229,.101,2.655,.436,.236,2.494),(0,.137,2.629,-.017,.359,2.43)]:
            pts.append((s*(x*(1-a)+xx*a)-.059,(y*(1-a)+yy*a)-.036*sin(a*pi),z*(1-a)+zz*a+.008*sin(a*pi)))
        grid.append(densify(pts,4))
    o=loft('Collar  /  powder satin',ice,grid,sub=1,wrap=False,cap=False);fabric(o,.037,.014)
    line('Collar  /  piping',piping,grid[-1],.015,1)
ball('Collar  /  antique button',bronze,(-.058,-.589,2.453),(.102,.046,.102))
hoop('Collar  /  gold rim',gold,(-.058,-.622,2.453),.083,.083,.012,X,Z)
star('Collar  /  brass star',gold,(-.058,-.646,2.453),.068,6,.526)
# A left sleeve extending to the candle and a bent right elbow
L=[(-.356,-.122,2.331,.234),(-.519,-.162,2.245,.266),(-.706,-.217,2.105,.238),(-.812,-.352,1.983,.211),(-.865,-.524,2.022,.231),(-.879,-.763,2.109,.257)]
R=[(.298,-.122,2.295,.236),(.531,-.006,2.133,.232),(.781,.031,1.984,.237),(1.043,-.018,1.939,.24),(1.229,-.166,1.98,.221),(1.342,-.342,2.084,.211)]
for ctrl in (L,R):
    sweep('Sleeve  /  flannel',silk,ctrl,32,5,Z,uv=(1.375,.792))
    q=V(ctrl[-1][:3]);d=(q-V(ctrl[-2][:3])).normalized();r=ctrl[-1][3]
    sweep('Sleeve  /  folded cuff',silk,[(*(q+d*h),r+t) for h,t in [(-.126,-.014),(-.104,.023),(-.031,.05),(.067,.051),(.111,.027),(.107,-.019)]],36,4,Z,uv=(1.55,.36))
    sweep('Sleeve  /  lining',inkblue,[(*(q+d*h),r+t) for h,t in [(.094,-.001),(.113,-.013),(.122,-.064)]],32,2,Z)
    for h,rr in [(-.077,.038),(.092,.043)]:
        sweep('Cuff  /  piping',piping,[(*(q+d*(h+i)),r+rr+j) for i,j in [(-.015,-.012),(0,.004),(.015,-.009)]],32,2,Z)
# Decoratively whip-stitched patch
def patch(a0,z0,w,h):
    def pt(s,t):
        z=z0+h*t+.019*s
        idx=next((i for i,r in enumerate(prof) if r[0]>z),len(prof)-1)
        q=(z-prof[idx-1][0])/(prof[idx][0]-prof[idx-1][0])
        a=a0+s*w-.058*t
        return jacket([p*(1-q)+v*q for p,v in zip(prof[idx-1],prof[idx])],a)+.027*V((sin(a),-cos(a),0))
    grid=[[pt(j/5-1,i/5-1) for j in range(11)] for i in range(11)]
    o=loft('Flannel  /  patch',plum,grid,wrap=False,cap=False);fabric(o,.016,.005)
    for s in (-1,1):
        for i in [-.78,-.2,.524,.861]:
            for a in (1,-1):
                line('Patch  /  darning',pale,[pt(i+t*.113,s*(1+t*.193)) if a>0 else pt(s*(1+t*.139),i-t*.156) for t in (-1,0,1)],.008,2,6)
    star('Patch  /  eight-point',ice,pt(0,0)+V((.014,-.012,0)),.076,8,.471,u=V((cos(a0),sin(a0),0)))
patch(.833,1.763,.217,.143)
patch(-1.71,1.348,.2,.126)
