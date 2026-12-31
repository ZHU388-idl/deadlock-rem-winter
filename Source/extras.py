group('05   /   Hands   •   candle and pillow')
# Tight-fitting back attachment, tucked behind the coat.
sweep('Sling  /  shoulder',leather,[(.811,.819,2.609,.139,.074),(.717,.586,2.593,.14,.071),(.608,.403,2.548,.136,.066),(.425,.14,2.539,.116,.056),(.382,-.079,2.558,.102,.042),(.412,-.397,2.414,.076,.033),(.508,-.422,2.22,.079,.03),(.623,-.158,1.957,.072,.03),(.682,.41,1.801,.094,.036)],14,5,axis=Z)
# The top of the leather sling has a reinforced ferrule at its anchorage.
anchor=V((.701,.555,2.589))
along=V((.475,.858,.198)).normalized()
across=Z.cross(along).normalized()
normal=along.cross(across)
loft('Buckle  /  shoulder ferrule',brass,[[anchor+along*k+across*(w*cos(a*tau/32))+normal*(h*sin(a*tau/32)) for a in range(32)] for k,w,h in [(-.064,.137,.067),(-.052,.156,.089),(.036,.161,.094),(.058,.147,.079)]],fix=True)
for side in (-1,1):
    ball('Buckle  /  stud',gold,anchor-.013*along+side*.148*across,.033,n=15,l=9)
# The paw wraps the compressed lower corner of the pillow.
sweep('Right  /  wrist',pelt,[(1.321,-.329,2.075,.129),(1.394,-.436,2.144,.119),(1.423,-.543,2.217,.117),(1.366,-.602,2.292,.136)],18,5,Z)
ball('Right  /  palm',pelt,(1.358,-.583,2.246),(.148,.124,.156),(.1,.2,.172))
for i in range(3):
    c=V((1.388+.012*i,-.586,2.162+.082*i));d=V((-.151-.031*i,-.137,.046+.026*i))
    p=c+d
    sweep('Hug  /  curled fingertips',pelt,[(*c,.063),(*(c+.366*d-.031*Y),.061),(*(c+.741*d-.029*Y),.047),(*p,.036)],12,4,Z)
    sweep('Hug  /  claw',claw,[(*(p-d*.14),.039),(*p,.032),(*(p+.198*d+.037*Y),.002)],12,3,Z)
sweep('Hug  /  thumb',pelt,[(1.471,-.517,2.216,.083),(1.486,-.503,2.318,.074),(1.479,-.473,2.415,.059),(1.438,-.443,2.456,.014)],12,4,X)
# A bent elbow. Fingers follow the small brass loop from behind, thumb opposed above the grip.
sweep('Left  /  wrist',pelt,[(-.859,-.702,2.091,.139),(-.892,-.845,2.141,.147),(-.902,-.973,2.161,.121),(-.919,-1.103,2.157,.137)],18,4,Z)
ball('Left  /  palm',pelt,(-.952,-1.052,2.159),(.118,.124,.122),(.211,-.312,.245))
cx,cy=-1.129,-1.665
candZ=2.057
U=V((.239,.971,0)).normalized();F=U.cross(Z)
grip=V((cx,cy,candZ))+U*.496+Z*.064
hoop('Candlestick  /  handle',brass,grip,.161,.151,.032,U,Z,44,10)
for i in range(3):
    p=grip+U*(.124+.01*i)+F*.059+Z*(.085-.079*i)
    a=p-U*.072+F*.096
    b=p-U*.143+F*.065
    c=p-U*.152+F*.011
    sweep('Left  /  holding loop',pelt,[(*(p+U*.093-F*.033),.058),(*p,.054),(*a,.047),(*b,.044),(*c,.034)],14,4,Z)
    sweep('Left  /  horn',claw,[(*b,.032),(*c,.036),(*(c+.019*U-F*.072-.015*Z),.003)],10,4,Z)
p=grip+U*.087+Z*.123
sweep('Left  /  thumb',pelt,[(*(p+U*.09-F*.042-Z*.031),.074),(*p,.075),(*(p-U*.095+F*.037+Z*.032),.057),(*(p-U*.154+F*.049+.012*Z),.03)],14,4,Z)
sweep('Left  /  thumbnail',claw,[(*(p-U*.137+F*.049+.012*Z),.036),(*(p-U*.177+F*.046),.015),(*(p-U*.196+F*.041-.032*Z),.002)],11,4,Z)
start_candle=set(col.objects)
rings('Candlestick  /  saucer',bronze,[(cx,cy,z,r,r) for z,r in [(2.149,.078),(2.159,.141),(2.207,.19),(2.271,.332),(2.323,.407),(2.342,.389),(2.295,.268),(2.278,.122)]],56,3)
for z,r,b in [(2.154,.12,.015),(2.224,.21,.014),(2.332,.403,.023),(2.312,.352,.01),(2.268,.151,.024)]:
    hoop('Candlestick  /  chasing',gold,(cx,cy,z),r,r,b,n=49)
rings('Candle  /  wax',wax,[(cx,cy,z,r,r) for z,r in [(2.274,.141),(2.323,.132),(2.57,.133),(2.753,.124),(2.811,.143),(2.783,.091),(2.735,.029)]],44,4,mod=lambda p,t,i:p+Z*(.028*sin(3*t+.6)+.017*cos(5*t))*i**5)
for i,t in enumerate([0,.34,1.133,1.817,3,4.2,5.32]):
    loc=V((cx+.124*sin(t),cy-.124*cos(t),2.794))
    h=[.12,.203,.084,.14,.196,.109,.251][i]
    sweep('Candle  /  running wax',wax,[(*loc,.023),(*(loc-Z*.047),.031),(*(loc-Z*h*.78),.015),(*(loc-Z*h),.022),(*(loc-Z*(h+.018)),.003)],12,4,Y)
line('Wick',night,[(cx,cy,2.732),(cx+.011,cy,2.863)],.016)
rings('Candle  /  ghost fire',mint,[(cx+x,cy,z,w,w*.84) for z,x,w in [(2.816,0,.01),(2.911,-.013,.075),(2.992,.034,.09),(3.106,.073,.053),(3.211,.032,.026),(3.328,.044,.001)]],16,4)
rings('Candle  /  heart',flame,[(cx+x,cy-.067,z,w,w*.71) for z,x,w in [(2.842,0,.008),(2.918,0,.046),(2.973,.026,.041),(3.085,.067,.002)]],12,4)
for x,z,h in [(-.149,3.214,.048),(.166,3.117,.034),(-.082,3.437,.025)]:
    star('Ghost fire  /  embers',mint,(cx+x,cy,z),h)
light('Ghost fire   /   bounce','POINT',(cx+.12,cy-.093,3.039),'67F6FF',21,.238)
rings('Candle  /  puddle',wax,[(cx,cy,z,r,r) for z,r in [(2.302,.183),(2.308,.245),(2.319,.243),(2.322,.137)]],48,3,mod=lambda p,t,i:p+V((.022*sin(t*5),.014*sin(4*t),.005*sin(6*t))))
# Move the vessel as one piece so its rim meets the handle just above the pinky.
for obj in set(col.objects)-start_candle:
    obj.location.z+=candZ-2.317
# Crescent charm is an extruded lunar sliver, formed by two meeting arcs.
def moon(c,r,m,tilt=0):
    u=V((cos(tilt),0,-sin(tilt)));v=V((sin(tilt),0,cos(tilt)));vs=[];fs=[]
    for i in range(27):
        a=-1.79+3.58*i/26;z=sin(a);x=-cos(a)
        p=V(c)+v*(r*z);b=.641-.853*sqrt(max(0,1-.768*z*z))
        if i in [0,26]:b=x+.012
        for w,l in [(x,-.09),(b,-.09),(b,.09),(x,.09)]:vs.append(p+u*w*r+l*r*Y)
        if i:
            for j in range(4):fs.append((4*i-4+j,4*i-4+(j+1)%4,4*i+(j+1)%4,4*i+j))
    fs.extend([(0,1,2,3),(104,105,106,107)]);o=mesh('Luna  /  pendant',m,vs,fs,fix=True)
    be=o.modifiers.new('Satin edge','BEVEL');be.width=.004;be.segments=2
def chain(points,num):
    points=[V(p) for p in densify(points,12)]
    ds=[0]
    for i in range(1,len(points)):ds.append(ds[-1]+(points[i]-points[i-1]).length)
    def follow(t):
        l=t*ds[-1];j=next((i for i,d in enumerate(ds) if d>=l),len(ds)-1);j=max(1,j)
        return points[j-1].lerp(points[j],(l-ds[j-1])/(ds[j]-ds[j-1]))
    for i in range(num+1):
        u=(follow(min(1,(i+.18)/num))-follow(max(0,(i-.18)/num))).normalized()
        v=u.cross(Y).normalized()
        if i%2:v=Quaternion(u,1.164)@v
        hoop('Clock  /  chain',gold if i%2 else brass,follow(i/num),ds[-1]/num*.729,.022,.0081,u,v,13,6)
chain([(-.199,-.567,2.166),(-.402,-.624,1.758),(-.623,-.603,1.431),(-.781,-.486,1.388),(-.812,-.383,1.614)],33)
chain([(-.2,-.572,2.166),(-.166,-.594,2.041),(-.154,-.604,1.901)],7)
moon((-.131,-.599,1.802),.109,gold,-.27)
star('Luna  /  star',pale,(-.097,-.612,1.829),.037)
# pocket watch at 11:55
watch=V((-.743,-.434,1.49));u=V((.966,-.259,0));N=u.cross(Z).normalized()
ball('Watch  /  gold case',brass,watch,(.185,.055,.185),(0,0,-.262))
ball('Watch  /  enamel',cream,watch+N*.042,(.159,.027,.159),(0,0,-.262))
hoop('Watch  /  bezel',gold,watch+N*.059,.161,.161,.018,u,Z)
hoop('Watch  /  inner',bronze,watch+N*.066,.115,.115,.004,u,Z)
for i in range(12):
    a=i*pi/6;d=sin(a)*u+cos(a)*Z
    line('Watch  /  hour',night,[watch+N*.068+d*.121,watch+N*.068+d*.143],.006 if i%3==0 else .009,1,6)
for t,r in [(-.527,.128),(-.044,.092)]:
    line('Watch  /  hand',art,[watch+N*.076,watch+N*.077+(sin(t)*u+cos(t)*Z)*r],.008,1,7)
ball('Watch  /  pivot',gold,watch+N*.084,.017)
ball('Watch  /  crown',gold,watch+Z*.198,(.036,.029,.037))
hoop('Watch  /  loop',brass,watch+Z*.244,.041,.038,.01,u,Z)
line('Watch  /  tether',brass,[watch+Z*.271,(-.65,-.348,1.781),(-.464,-.227,1.841)],.019)
