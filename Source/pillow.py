group('10   /   Rem   •   pillow')
# Two joined panels with a shaped seam, softened box pleats and a pressed-in corner.
flannel=material('Pillow • midnight cornflower','434E96',.79,noise=122,fiber=.16)
shadow=material('Pillow • dark piping','252754',.79,noise=84)
centercloth=material('Pillow • inset panel','353D73',.8,noise=115,fiber=.19)
edgeblue=material('Pillow • cord','5865A8',.69,fiber=.11)
silvertip=material('Pillow • moon star','E0EDFF',.67,em=.134,noise=93)
tuft=material('Pillow • silk tassels','3F457E',.59,noise=90)
PC=V((.964,-.414,2.569))
PM=Euler((.059,.192,.255)).to_matrix()
PU,PV,PN=PM@X,PM@Z,PM@(-Y)
def cush(u,v,face=1,extra=0):
    a=abs(u);b=abs(v)
    x=.575*u*(.985+.169*b**4-.029*exp(-(v/.091)**2))
    z=.537*v*(.986+.193*a**5-.062*exp(-(u/.123)**2))
    k=max(0,1-u*u)*max(0,1-v*v)
    thickness=.283*k**.481
    fold=.023*exp(-((u-.092*v)/.063)**2)*b**3
    fold+=.034*(exp(-((a-b+.135)/.033)**2)+.67*exp(-((a-b-.172)/.042)**2))*a*b
    fold+=.023*exp(-((v-.053*u)/.06)**2)*a**4
    hold=exp(-((u-.746)/.238)**2-((v+.371)/.28)**2)
    cheek=exp(-((u+.74)/.33)**2-((v-.724)/.42)**2)
    y=face*(thickness-fold*k**.19-.071*hold*k**.23-.065*cheek*k**.166+extra)
    x+=.083*cheek-.079*hold
    z-=.081*cheek+.017*hold
    return PC+x*PU+z*PV+(y+.028*sin(u*4+v*2)+.054*u*v+.042*v*v)*PN
def pillowcase():
    n=60;verts=[];idx={};faces=[];slot=[]
    def vert(i,j,s):
        key=i,j,(s if 0<i<n and 0<j<n else 0)
        if key not in idx:
            idx[key]=len(verts)
            verts.append(cush(sin(pi*(i/n-.5)),sin(pi*(j/n-.5)),s))
        return idx[key]
    for s in (-1,1):
        for i in range(n):
            for j in range(n):
                q=[vert(i,j,s),vert(i+1,j,s),vert(i+1,j+1,s),vert(i,j+1,s)]
                faces.append(q[::s])
                u,v=sin(pi*((i+.5)/n-.5)),sin(pi*((j+.5)/n-.5))
                slot.append(int(max(abs(u),abs(v))<.516))
    ob=mesh('Dream pillow   /   cotton shell',flannel,verts,faces,sub=1)
    ob.data.materials.append(centercloth);ob.data.polygons.foreach_set('material_index',np.array(slot,dtype='int32'))
pillowcase()
def squareloop(k,s,extra):
    pts=[]
    for i in range(4):
        for j in range(38):
            a=k*(j/19-1)
            u,v=[(a,-k),(k,a),(-a,k),(-k,-a)][i]
            pts.append(cush(u,v,s,extra))
    return pts
line('Pillow  /  side seam',shadow,squareloop(1,1,0),.012,1,8,True)
for s in [-1,1]:
    for radius,w in [(.516,.0106),(.786,.0105)]:
        line('Pillow  /  square piping',shadow,squareloop(radius,s,.0032),w,1,8,True)
    # The eight points are offset a half-step so that the notches lie on the cardinal axes.
    for m,scale,height in [(shadow,.407,.005),(silvertip,.351,.01)]:
        outline=[]
        for i in range(16):
            a=pi*i/8;r=scale*(1 if i%2 else .537)
            outline.append((r*cos(a),r*sin(a)))
        vs=[cush(0,0,s,height)];faces=[]
        for j in range(1,8):
            for i in range(16):
                q=(i+1)%16
                u,v=outline[i]
                vs.append(cush(u*j/7,v*j/7,s,height))
                p=1+(j-1)*16
                faces.append(((0,p+i,p+q) if j==1 else (p+i-16,p+i,p+q,p+q-16))[::s])
        o=mesh('Pillow  /  eight-point star',m,vs,faces)
        mod=o.modifiers.new('Appliqué','SOLIDIFY');mod.thickness=.003
# Each tied corner has its own droop.
for u,v in [(-1,-1),(-1,1),(1,1),(1,-1)]:
    p=cush(u,v)
    d=V((.64*u,.22,v*.69)).normalized()
    q=p+d*.072
    if u<0 and v>0:d=V((-.08,.89,.15))
    free=V((.18*u,.15,-1)).normalized() if v<0 else V((.89*u,.188,-.668)).normalized()
    end=q+free*.213
    line('Pillow  /  tie',shadow,[p-.025*d,p,q],.027,3,10)
    ball('Pillow  /  gathered knot',edgeblue,q,.055,n=18,l=11)
    axis=free.cross(Y).normalized()
    def pleat(pos,ang,t):
        return pos+(.006+.006*t)*cos(ang*8)*t*(axis*cos(ang)+Y*sin(ang))
    sweep('Pillow  /  tassel',tuft,[(*q,.025),(*(q+free*.063+.014*Z),.044),(*(q+free*.164+.005*Z),.086),(*end,.095)],32,4,Y,mod=pleat)
    for i in range(5):
        t=pi*(i/4)
        line('Fringe  /  strand',edgeblue,[q+free*.025,q+free*.109+.057*(axis*cos(t)-Y*sin(t)),end+.094*(axis*cos(t)-Y*sin(t))],.00465,3,6)
bind(list(col.objects),'REM  |  Pillow',PC)
