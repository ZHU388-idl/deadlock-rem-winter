# A packed studio backdrop, derived from compass and clock forms.
def plate(size=2048):
    import zlib,struct
    from numpy import sqrt,maximum,minimum,exp,abs,pi,clip
    r=random.Random(117)
    u=(np.arange(size,dtype='f')+.5)/size
    x=u[None,:]-.498;y=.438-u[:,None]
    rr=sqrt(x*x+y*y)
    a=np.arctan2(x,y)
    def gg(x,y,w,d):return exp(-(x/w)**2-(y/d)**2)
    c=np.zeros((size,size,3),dtype='f')
    c+=np.array([9,16,31],dtype='f')
    def add(field,rgb):
        for i in range(3):c[:,:,i]+=field*rgb[i]
    add(gg(x+.083,y-.091,.412,.395),[31,62,64])
    add(gg(x-.071,y+.202,.384,.153),[37,23,39])
    add(gg(x,y+.453,.459,.074),[17,16,18])
    # A faint green-blue moon behind the figure.
    h=clip((.3828-rr)*1487,0,1)
    add(h,[10,19,14]);add(gg(x+.317,y+.232,.135,.115),[21,38,43]);add(h*gg(x+.195,y-.065,.227,.303),[21,35,25])
    add(h*gg(x-.153,y+.169,.285,.155),[44,21,13])
    add(h*gg(x-.274,y-.201,.158,.274),[-7,6,7])
    def rule(rv,width):return clip((width+.00036-abs(rr-rv))*size,0,1)
    add(rule(.383,.00084)+rule(.399,.00037)*.65,[84,78,46])
    v=abs((a*60/(2*pi)+.5)%1-.5)
    w=abs((a*12/(2*pi)+.5)%1-.5)
    add((v<.019)*(rr>.387)*(rr<.393),[70,58,33])
    add((abs(rr-.393)*94+w*24<1),[128,101,55])
    # A row of snow-covered tenements and distant spires inside the disc
    for j in [0,1]:
        q=-.392
        while q<.392:
            ww=r.uniform(.011,.047)
            top=r.uniform(-.255,-.138)-j*.067+.033*cos(q*18)
            h0=round((.438-top)*size)
            x0=max(0,round((q+.498)*size));x1=min(size,round((q+ww+.498)*size))
            for dx,dy in [(0,0),(.18,.009),(.29,.017),(.42,r.uniform(.018,.089))]:
                xx=round((x1-x0)*dx); y0=round(h0-dy*size)
                tile=c[y0:,x0+xx:x1-xx]
                mask=h[y0:,x0+xx:x1-xx]
                tile-=mask[:,:,None]*(tile-np.array([19,31,45]))*(.218+j*.104)
            for k in range(2):
                for l in range(int(ww/.005)):
                    if r.random()>.26:continue
                    h1=h0+int((.007+.009*k)*size);xa=x0+int((.003+.005*l)*size)
                    c[h1:h1+6,xa:xa+3]+=h[h1,xa]*np.array([67,43,24])
            q+=ww
    for i in range(390):
        x0=r.randrange(size);y0=r.randrange(int(.85*size))
        rad=(r.uniform(.00042,.00187) if i>15 else r.uniform(.003,.0078))*size
        w1=int(rad*2.6)+2
        slc=(slice(max(0,y0-w1),y0+w1+1),slice(max(0,x0-w1),x0+w1+1))
        sx=(u[slc[1]]*size-x0)/rad;sy=(u[slc[0]]*size-y0)/rad
        sx=abs(sx[None,:]);sy=abs(sy[:,None])
        v1=gg(sx,sy,.792,.792) if i>15 else clip((1-np.sqrt(sx*1.51)-np.sqrt(sy*.881))*7,0,1)+gg(sx,sy,.911,.911)*.224
        c[slc]+=v1[:,:,None]*np.array([121,111,75] if i<=15 else [94,128,138])*r.uniform(.29,1)
    add(np.random.default_rng(65).normal(0,1.246,(size,size)).astype('f'),[1,1,1])
    rgb=clip(c,0,255).astype('uint8')
    def chunk(k,data):return struct.pack('>I',len(data))+k+data+struct.pack('>I',zlib.crc32(k+data))
    f=output/'Clockface.png'
    f.write_bytes(bytes([137,80,78,71,13,10,26,10])+chunk(b'IHDR',struct.pack('>IIBBBBB',size,size,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(b''.join(bytes([0])+row.tobytes() for row in rgb),4))+chunk(b'IEND',b''))
    im=bpy.data.images.load(str(f));im.name='The winter sky  •  clock dial';im.pack()
    return im
def compose():
    sc.use_nodes=True
    tree=sc.node_tree;tree.nodes.clear()
    def node(typ,x,y):
        n=tree.nodes.new('CompositorNode'+typ);n.location=x,y;return n
    def link(n,idx,m,i):tree.links.new(n.outputs[idx],m.inputs[i])
    render=node('RLayers',-670,190);bg=node('Image',-670,-180)
    bg.image=plate(1152 if 'test' in flags else 2048)
    fit=node('Scale',-405,-180);fit.space='RENDER_SIZE';link(bg,0,fit,0)
    over=node('AlphaOver',-100,215);link(fit,0,over,1);link(render,0,over,2)
    g=node('Glare',163,215);g.glare_type='FOG_GLOW';g.quality='HIGH'
    if 'Threshold' in g.inputs:
        g.inputs['Threshold'].default_value=1.44;g.inputs['Size'].default_value=.39;g.inputs['Strength'].default_value=.435
    else:g.threshold=1.44;g.size=7;g.mix=-.55
    link(over,0,g,0)
    complete=node('Composite',437,215);link(g,0,complete,0)
compose()
