sackobjs=build_sack()
col=sackobjs[0].users_collection[0]
bind(sackobjs,'REM   |   Big Ball',(.61,1.59,1.715))
light('Souls   /   spill','POINT',(.984,.264,1.828),'52FFE2',7,.46)
group('07   /   Little helper')
build_head(True)
for s in (-1,1):

    sweep('Helper  /  ears',dark,[(s*.216,0,.532,.112,.073),(s*.365,0,.632,.081,.058),(s*.509,.036,.791,.001,.002)],14,5)
    sweep('Helper  /  inner',ear,[(s*.272,-.051,.53,.047,.025),(s*.351,-.052,.611,.047,.021),(s*.478,-.006,.753,.001,.002)],12,4)
    for i in range(3):
        tubeleaf('Helper  /  fluff',blueblack,(s*.287,-.064,.32+i*.077),(s*(.409+i*.02),-.083,.29+i*.093),.049)
    sweep('Helper  /  feet',blueblack,[(s*.072,0,.222,.089),(s*.117,.003,.103,.052),(s*.135,-.002,.035,.049),(s*.183,-.098,.025,.053),(s*.246,-.143,.023,.001)],12,3,X)
sweep('Helper  /  nightcap',red,[(0,0,.633,.29,.242),(0,0,.727,.219,.197),(-.025,.009,.876,.153,.141),(-.089,.023,1.024,.082,.074),(-.159,.019,1.067,.055,.049),(-.257,0,.965,.014,.014)],24,5,uv=(1,.58))
hoop('Helper  /  trim',cream,(0,0,.66),.266,.23,.038)
ball('Helper  /  pompom',cream,(-.27,0,.955),.071,mod=fuzz)
transform(list(col.objects),(1.627,-.721,.012),(-.002,-.081,.17),.944)
bind(list(col.objects),'Little helper',(1.627,-.721,.012))
group('08   /   Snow clock   •   display base')
bx,by=.014,.305
B=V((bx,by,0))
basalt=material('Plinth • blue slate','23314B',.54,.23,noise=56)
edge=material('Plinth • enamel','112139',.33,.41)
rings('Clock  /  cut bronze',edge,[(bx,by,z,r,r) for z,r in [(-.319,2.36),(-.313,2.525),(-.26,2.616),(-.242,2.615),(-.201,2.573),(-.095,2.576),(-.062,2.632),(-.038,2.636),(-.023,2.609)]],112,2)
for z,r,b in [(-.305,2.527,.021),(-.248,2.61,.019),(-.071,2.617,.027),(-.018,2.591,.016),(-.018,2.285,.021)]:
    hoop('Clock  /  gilt trim',gold if z>-.09 else brass,B+z*Z,r,r,b,n=144)
rings('Clock  /  inner ring',basalt,[(bx,by,-.026,2.591,2.591),(bx,by,-.014,2.586,2.586)],136,1)
for i in range(60):
    a=i*tau/60;d=V((sin(a),-cos(a),0));u=V((cos(a),sin(a),0))
    if not i%5:
        star('Clock  /  compass',gold,B+2.445*d-.011*Z,.133,4,.316,u=u*.65,v=d,th=.133)
        star('Clock  /  side',pale,B+2.581*d-.157*Z,.071,4,.34,u=u,v=Z,th=.16)
    else:
        line('Clock  /  minute hash',brass,[B+r*d-.011*Z for r in (2.417,2.535)],.01,1,6)
def powder(p,a,t):
    p+=.037*(sin(5*a)+.72*cos(16*a)+.38*sin(37*a))*V((sin(a),-cos(a),0))
    p.z+=.017*(sin(7*a)+.53*sin(13*a)+.21*cos(31*a))*sin(t*pi)
    return p
rings('Clock  /  snowcap',snow,[(bx,by,z,r,r) for z,r in [(-.041,2.231),(-.009,2.292),(.013,2.249),(.016,2.178),(.014,2.042),(.013,1.607),(.012,1.186),(.012,.744)]],168,2,mod=powder)
for i in range(48):
    a=rand.random()*tau;q=B+(2.27+rand.uniform(-.116,.029))*V((sin(a),-cos(a),0))
    r=rand.uniform(.031,.131)
    ball('Clock  /  snow drift',snow,q,(r,r*.78,r*.338),n=12,l=7)
for x,y in [(-1.08,-.542),(.79,.31),(-.784,.224),(1.811,-.067)]:
    for j in range(4):
        r=rand.uniform(.034,.094)
        ball('Powder',snow,(x+rand.uniform(-.16,.16),y+rand.uniform(-.144,.144),.012),(r,r*.82,r*.55),n=10,l=7)
bind(list(col.objects),'Snow clock',(bx,by,0))
group('09   /   Studio   •   lighting & cameras')
world=bpy.data.worlds.new('Night sky');world.use_nodes=True
world.node_tree.nodes.get('Background').inputs[0].default_value=color('A5BAE3')
world.node_tree.nodes.get('Background').inputs[1].default_value=.296;sc.world=world
light('Key   /   candlelit window','AREA',(-3.27,-4.98,7.49),'FFE0BE',579,3.75)
light('Fill   /   moon','AREA',(4.78,-2.7,5.383),'BBD5FF',268,3.6)
light('Rim   /   cyan','AREA',(-2.65,3.92,5.16),'67E8FF',774,3.17)
light('Rim   /   gold','AREA',(4.71,3.771,4.96),'FFD79A',413,2.97)
light('Bounce   /   snow','AREA',(-.75,-3.763,.85),'E0C9FF',66,2.4)
light('Kicker   /   starlight','AREA',(.71,1.55,5.64),'6AE0FF',102,1.52,(0,0,3.2))
light('Candle   /   reflection','AREA',(-2.16,-1.674,3.9),'64FFD7',62,1.22,(0,0,3.1))
def camera(name,az,el,scale,target):
    cam=bpy.data.cameras.new(name)
    cam.type='ORTHO';cam.ortho_scale=scale
    o=bpy.data.objects.new(name,cam);col.objects.link(o)
    o.location=V(target)+V((sin(az)*cos(el),-cos(az)*cos(el),sin(el)))*14
    o.rotation_euler=(V(target)-o.location).to_track_quat('-Z','Y').to_euler()
    return o
angles={
'Hero':camera('01   /   The Midwinter Watch',.483,.153,6.287,(.018,.255,2.066)),
'Back':camera('02   /   Big Ball',3.405,.213,6.35,(.026,.303,2.061)),
'Side':camera('03   /   Profile',1.482,.177,6.443,(0,.401,2.074)),
'Front':camera('04   /   Rem',.005,.112,6.253,(0,.35,2.064)),
'Detail':camera('05   /   Lantern eyes',.424,.105,4.382,(-.119,-.353,3.059)),
'Grip':camera('06   /   Candle grip',.449,.145,1.745,(-1.185,-1.328,2.474)),
'Pillow':camera('07   /   Pillow',.137,.155,3.681,(.531,-.451,3.144))}
sc.camera=angles['Hero']
sc.render.engine='CYCLES';sc.cycles.device='CPU'
sc.cycles.max_bounces=4;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=2
sc.cycles.samples=12;sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.078
sc.render.resolution_percentage=100
sc.render.resolution_x=sc.render.resolution_y=1600
sc.render.image_settings.file_format='PNG'
sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA'
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.render.threads_mode='FIXED';sc.render.threads=7;sc.render.use_persistent_data=True
sc.unit_settings.system='METRIC';sc.unit_settings.scale_length=.219
def shoot(name,w,samples,savepath):
    sc.camera=angles[name];sc.render.resolution_x=w;sc.render.resolution_y=w;sc.cycles.samples=samples
    sc.render.filepath=str(savepath)
    bpy.ops.render.render(write_still=True)
runfile('plate')
if 'test' in flags:
    for name in flags[1:] or ('Hero','Front'):
        shoot(name,810,4,output/('draft_'+name+'.png'))
else:runfile('finish')
