# ev: hər taxta, daş və kirəmit ayrıca, sonra bir fakturaya bişirilir
import bpy,bmesh,math,random,numpy as np
from mathutils import Vector,Matrix,noise
R=random.Random(4);MATS={}
def hx(h):h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return [((x+.055)/1.055)**2.4 if x>.04045 else x/12.92 for x in c]
def mat(name,c1,c2,kind='wood',ro=.7):
    name=PX+name
    if name in MATS:return MATS[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;L=t.links.new;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=ro;at=t.nodes.new('ShaderNodeAttribute');at.attribute_name='loc';rnd=t.nodes.new('ShaderNodeAttribute');rnd.attribute_name='rnd';mp=t.nodes.new('ShaderNodeMapping');add=t.nodes.new('ShaderNodeVectorMath');sc=t.nodes.new('ShaderNodeVectorMath');sc.operation='SCALE';sc.inputs[3].default_value=37;L(rnd.outputs['Color'],sc.inputs[0]);L(at.outputs['Vector'],add.inputs[0]);L(sc.outputs[0],add.inputs[1]);L(add.outputs[0],mp.inputs[0])
    n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Detail'].default_value=6;L(mp.outputs[0],n.inputs['Vector']);cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(*hx(c1),1);cr.color_ramp.elements[1].color=(*hx(c2),1);cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[1].position=.7
    if kind=='wood':mp.inputs['Scale'].default_value=(.55,7,7);n.inputs['Scale'].default_value=2.4;n.inputs['Distortion'].default_value=.6
    elif kind=='tile':mp.inputs['Scale'].default_value=(1,1,1);n.inputs['Scale'].default_value=5
    else:n.inputs['Scale'].default_value=4
    L(n.outputs[0],cr.inputs[0]);hs=t.nodes.new('ShaderNodeHueSaturation');ma=t.nodes.new('ShaderNodeMapRange');ma.inputs[3].default_value=.8 if kind!='flat' else .95;ma.inputs[4].default_value=1.16 if kind!='flat' else 1.05;L(rnd.outputs['Fac'],ma.inputs[0]);L(ma.outputs[0],hs.inputs['Value']);L(cr.outputs[0],hs.inputs['Color'])
    # kənarlar açıq (yeyilmiş boya)
    g=t.nodes.new('ShaderNodeNewGeometry');er=t.nodes.new('ShaderNodeValToRGB');er.color_ramp.elements[0].position=.52;er.color_ramp.elements[1].position=.62;L(g.outputs['Pointiness'],er.inputs[0]);mx=t.nodes.new('ShaderNodeMixRGB');mx.inputs[2].default_value=(1,.95,.82,1);mm=t.nodes.new('ShaderNodeMath');mm.operation='MULTIPLY';mm.inputs[1].default_value=.07 if kind=='tile' else .26;L(er.outputs[0],mm.inputs[0]);L(mm.outputs[0],mx.inputs[0]);L(hs.outputs[0],mx.inputs[1]);L(mx.outputs[0],b.inputs['Base Color'])
    bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.35 if kind=='wood' else .5;bp.inputs['Distance'].default_value=.02;L(n.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);MATS[name]=m;return m
OBJ=[]
PX=''
RF=(('#c43414','#ea5a26'),('#ad2c10','#d4481e'),('#d64a1c','#f4763a'),('#982410','#c03c18'))
def fin(bm,M,m,smooth=True):
    me=bpy.data.meshes.new('p');la=bm.verts.layers.float_vector.new('loc');rn=bm.verts.layers.float_color.new('rnd');q=R.random();w=R.random()
    for v in bm.verts:v[la]=v.co.copy();v[rn]=(q,w,q*w,1)
    bm.transform(M);bm.to_mesh(me);bm.free();me.materials.append(m)
    for p in me.polygons:p.use_smooth=smooth
    o=bpy.data.objects.new('p',me);bpy.context.collection.objects.link(o);OBJ.append(o);return o
def T(x,y,z,rx=0,ry=0,rz=0):return Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')
def box(sx,sy,sz,M,m,bv=.03,warp=.012,seg=2):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=bm.verts);L=max(sx,sy,sz);k=[sx,sy,sz].index(L)
    if L>1:
        ed=[e for e in bm.edges if abs((e.verts[0].co-e.verts[1].co)[k])>L*.9];bmesh.ops.subdivide_edges(bm,edges=ed,cuts=min(4,int(L/.7)))
    of=Vector([R.random()*50 for _ in range(3)])
    for v in bm.verts:v.co+=Vector([noise.noise(v.co*1.3+of+Vector((i*9,0,0)))*warp for i in range(3)])
    bmesh.ops.bevel(bm,geom=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle()>.5],offset=min(bv,min(sx,sy,sz)*.4),segments=seg,affect='EDGES',profile=.6);return fin(bm,M,m)
def cyl(r1,r2,h,M,m,n=16):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r1,radius2=r2,depth=h);bmesh.ops.bevel(bm,geom=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle()>.9],offset=min(r1,r2,h)*.25,segments=2,affect='EDGES');return fin(bm,M,m)
def rock(r,M,m,s=(1,1,1)):
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=3,radius=r);of=Vector([R.random()*50 for _ in range(3)])
    for v in bm.verts:
        c=v.co.copy();b=Vector([max(-r*.72,min(r*.72,x)) for x in c]);v.co=(c*.35+b*.75)*(1+noise.noise(c*2.2/r*.5+of)*.22);v.co=Vector((v.co.x*s[0],v.co.y*s[1],v.co.z*s[2]))
    return fin(bm,M,m)
def tile(w,l,th,M,m):
    bm=bmesh.new();n=6;vs=[]
    for j,(y,k) in enumerate(((-l/2,1.12),(0,1.04),(l/2,.94))):
        for s in(1,-1):
            row=[]
            for i in range(n+1):a=math.pi*(i/n);x=-math.cos(a)*w/2*k;z=math.sin(a)*w*.2*k+(.0 if s>0 else -th);row.append(bm.verts.new((x,y+.02*R.random(),z+(.035 if j==0 else 0))))
            vs.append(row)
    for j in(0,2):
        for i in range(n):bm.faces.new((vs[j][i],vs[j][i+1],vs[j+2][i+1],vs[j+2][i]));bm.faces.new((vs[j+1][i+1],vs[j+1][i],vs[j+3][i],vs[j+3][i+1]))
        bm.faces.new((vs[j][0],vs[j+2][0],vs[j+3][0],vs[j+1][0]));bm.faces.new((vs[j][n],vs[j+1][n],vs[j+3][n],vs[j+2][n]))
    for i in range(n):bm.faces.new((vs[0][i+1],vs[0][i],vs[1][i],vs[1][i+1]));bm.faces.new((vs[4][i],vs[4][i+1],vs[5][i+1],vs[5][i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);return fin(bm,M,m)
def roof(hw,h,d,y0,z0,cx=0,cy=0,cw=.42,rl=.5):
    a=math.atan2(h,hw);L=math.hypot(hw,h);C=[mat('tl%d'%i,c,e,'tile',.6) for i,(c,e) in enumerate(RF)];n=int(L/rl);m=round(d/cw);cw=d/m
    for s in(-1,1):
        box(L+.1,d-.08,.1,T(cx+s*hw/2,cy,z0+h/2-.09,0,s*a,0),mat('under','#6b2a1a','#7d3522'),.02)
        for i in range(n+1):
            for j in range(m):
                t=(i+.35)/n
                if t>1.02:continue
                x=s*(hw*(1-t)+.08);z=z0+h*t+.03;q=T(cx+x,cy-d/2+(j+.5)*cw,z,0,0,0)@Matrix.Rotation(s*math.pi/2,4,'Z')@Matrix.Rotation(a-.1,4,'X')@Matrix.Rotation(R.uniform(-.05,.05),4,'Z')@Matrix.Translation((0,0,R.uniform(0,.02)));tile(cw*1.02,rl*1.35,.045,q,R.choices(C,(5,4,2,2))[0])
        for e in(-1,1):box(L+.42,.13,.3,T(cx+s*(hw/2+.06),cy+e*(d/2+.05),z0+h/2-.07,0,s*a,0),mat('trim','#f3e6cd','#fffaf0'),.035)
    for j in range(m):cyl(.17,.19,cw*1.12,T(cx,cy-d/2+(j+.5)*cw,z0+h+.09,math.pi/2),C[j%2],12)
def window(x,y,z,w,h,sh):
    tr=mat('trim','#f3e6cd','#fffaf0');gl=mat('glass','#7cc3ea','#c3ecff','flat',.15);cu=mat('cur','#ffe9d6','#fff8f0','flat');box(w,.06,h,T(x,y+.04,z),gl,.005,0,1)
    for s in(-1,1):box(.34*w,.05,h*.95,T(x+s*w*.34,y+.0,z,0,s*.06),cu,.03,.02);box(.13,.17,h+.3,T(x+s*(w/2+.05),y,z),tr,.03);box(w+.32,.18,.14,T(x,y,z+s*(h/2+.06)),tr,.03)
    box(.06,.12,h,T(x,y,z),tr,.015);box(w,.12,.06,T(x,y,z),tr,.015);box(w+.6,.34,.1,T(x,y-.08,z-h/2-.16),tr,.03);box(w+.55,.26,.12,T(x,y-.05,z+h/2+.19),tr,.03)
    for s in(-1,1):
        X=x+s*(w/2+.42);box(.5,.09,h+.3,T(X,y,z),sh[0],.025)
        for i in range(6):box(.36,.05,.13,T(X,y-.07,z-h/2+.12+i*(h/5.4),.5),sh[1],.02)
def flowerbox(w,x,y,z):
    box(w,.38,.32,T(x,y,z),mat('pl','#9a6234','#c98a50'),.04)
    for s in(-1,1):box(.09,.3,.3,T(x+s*w*.36,y+.1,z-.22),mat('pl','#9a6234','#c98a50'),.02)
    lf=mat('leaf','#3f8f2e','#8bcf4a','flat')
    for i in range(int(w*16)):
        p=(x+R.uniform(-w/2,w/2),y+R.uniform(-.2,.17),z+.17+R.random()*.2);bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=6,v_segments=4,radius=.11);bmesh.ops.scale(bm,vec=(1,.55,.25),verts=bm.verts);fin(bm,T(*p,R.uniform(-.8,.8),R.uniform(-.8,.8),R.random()*6),lf)
    F=[mat('f%d'%i,*c,'flat') for i,c in enumerate((('#e8325a','#ff6f8f'),('#ffc21f','#ffe06a'),('#fff4fa','#ffffff'),('#e56bc0','#ff9fe0')))]
    for i in range(int(w*9)):
        p=Vector((x+R.uniform(-w/2,w/2),y+R.uniform(-.24,.1),z+.33+R.random()*.16));f=F[R.randrange(4)];A=T(*p,R.uniform(.3,1.1),R.uniform(-.5,.5),R.random()*.8)
        for k in range(5):
            a=k*1.2566;bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=7,v_segments=4,radius=.055);bmesh.ops.scale(bm,vec=(1.15,.8,.35),verts=bm.verts);fin(bm,A@Matrix.Rotation(a,4,'Z')@Matrix.Translation((.06,0,0)),f)
        bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=6,v_segments=4,radius=.035);fin(bm,A@Matrix.Translation((0,0,.02)),mat('mid','#f0a01a','#ffd84a','flat'))
def build(px='',wall=('#f3dca8','#fff5d8','#ead09a','#fdecc4'),rf=None,sh=('#2f7a4c','#58ab74','#3a8a58','#6cc088'),dr=None,chim=1):
    global PX,RF
    PX=px;RF=rf or RF;dr=dr or sh
    W=mat('wall',*wall[:2]);W2=mat('wall2',*wall[2:]);tr=mat('trim','#f3e6cd','#fffaf0');ST=[mat('st%d'%i,*c,'stone',.85) for i,c in enumerate((('#8f8578','#c0b6a6'),('#a2978a','#d3cabb'),('#7f766c','#aaa093')))];gr=(mat('g1',*sh[:2]),mat('g2',*sh[2:]));br=mat('door',*dr[:2])
    box(6.1,4.7,3.1,T(0,0,1.95),mat('in','#d9bd88','#e6cc98'),.02,0,1)
    for q in(-1,1):
        n=9
        for i in range(n):z=.72+i*.36;box(6.35,.16,.375,T(0,q*2.42,z,q*.07),R.choice((W,W,W2)),.035);box(.16,4.85,.375,T(q*3.1,0,z,0,-q*.07),R.choice((W,W,W2)),.035)
        for i in range(7):
            z=3.95+i*.36;w=6.0*(1-(i+.75)/7.6)
            box(w,.16,.375,T(0,q*2.42,z,q*.07),R.choice((W,W,W2)),.035)
        for s in(-1,1):box(.3,.3,3.4,T(s*3.12,q*2.42,2.2),tr,.05)
    for k in range(3):
        for s in(-1,1):
            x=-3.35
            while x<3.4:w=R.uniform(.45,.8);rock(.3,T(x+w/2,s*2.62,.16+k*.27),R.choice(ST),(w*1.75,.9,.62));x+=w
            y=-2.6
            while y<2.6:w=R.uniform(.45,.8);rock(.3,T(s*3.32,y+w/2,.16+k*.27),R.choice(ST),(.9,w*1.75,.62));y+=w
    roof(3.95,3.0,6,0,3.35)
    window(-2.05,-2.55,2.3,1.15,1.2,gr);window(2.05,-2.55,2.3,1.15,1.2,gr);window(0,-2.55,4.75,.75,.8,gr)
    flowerbox(1.75,-2.05,-2.86,1.35);flowerbox(1.75,2.05,-2.86,1.35)
    # qapı, artırma
    box(1.75,.2,2.65,T(0,-2.52,1.75),tr,.05)
    for i in range(5):box(.265,.14,2.35,T(-.54+i*.27,-2.62,1.66),br,.03)
    for z in(1.1,2.3):box(1.2,.05,.1,T(0,-2.72,z),mat('iron','#2c2a30','#4a4850','flat',.4),.02)
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=14,v_segments=8,radius=.075);fin(bm,T(.42,-2.76,1.62),mat('brass','#c98a12','#ffd95a','flat',.25))
    for i in range(6):box(.42,1.5,.13,T(-1.05+i*.42,-3.2,.42),mat('deck','#a9713f','#d9a066'),.03)
    rock(.5,T(-.55,-4.15,.12),ST[1],(1.25,.8,.42));rock(.5,T(.5,-4.2,.12),ST[0],(1.25,.8,.42))
    for s in(-1,1):box(.2,.2,2.7,T(s*1.15,-3.8,1.75),tr,.04);box(.12,.95,.1,T(s*1.15,-3.3,2.92),tr,.03);box(.09,.7,.09,T(s*1.15,-3.52,2.72,.78),tr,.02)
    n0=len(OBJ);roof(1.5,.85,1.6,0,3.05,0,-3.25,.4,.42);box(1.9,.1,.62,T(0,-3.98,3.32),W,.03)
    # baca: kərpiclər
    BR=[mat('b%d'%i,*c,'stone') for i,c in enumerate((('#a84a34','#cf7255'),('#94402c','#b95f45'),('#bb5b40','#de8a6b')))]
    for k in range(9 if chim else 0):
        for i in range(2):
            for s in(-1,1):o=.0 if k%2 else .2;box(.42,.24,.21,T(1.75+s*.21,.95+(-.33 if i else .33),5.05+k*.235),R.choice(BR),.03);box(.24,.42,.21,T(1.75+s*.33,.95,5.05+k*.235),R.choice(BR),.03)
    if chim:box(1.12,1.12,.2,T(1.75,.95,7.18),ST[1],.05);cyl(.24,.2,.4,T(1.75,.95,7.45),BR[0]);box(.5,.5,2.2,T(1.75,.95,6),mat('soot','#2a2224','#3a3030','flat'),.01)
    # fənər
    ir=mat('iron','#2c2a30','#4a4850','flat',.4);box(.06,.4,.06,T(1.15,-2.75,2.65),ir,.01);box(.2,.2,.28,T(1.15,-2.95,2.42),mat('lamp','#ffd36a','#fff0b0','flat'),.03);box(.28,.28,.07,T(1.15,-2.95,2.59),ir,.02);box(.25,.25,.05,T(1.15,-2.95,2.26),ir,.02)
    return OBJ

def fence():
    tr=mat('trim','#f3e6cd','#fffaf0')
    for x in(-1,1):box(.2,.2,1.35,T(x,0,.66),tr,.04);cyl(.15,.01,.18,T(x,0,1.42),tr,4)
    for i in range(4):
        x=-.6+i*.4;box(.19,.08,1.05,T(x,-.07,.56,0,R.uniform(-.03,.03)),tr,.03);cyl(.13,.01,.15,T(x,-.07,1.15,0,0,.785),tr,4)
    for z in(.38,.88):box(2.05,.08,.16,T(0,.03,z,0,R.uniform(-.015,.015)),tr,.03)
    return OBJ

STN=(('#8f8578','#c0b6a6'),('#a2978a','#d3cabb'),('#7f766c','#aaa093'))
def ring(w,d,k,x0=0,y0=0,r=.3,gap=None):
    ST=[mat('st%d'%i,*c,'stone',.85) for i,c in enumerate(STN)]
    for q in range(k):
        for s in(-1,1):
            x=-w/2
            while x<w/2:
                u=R.uniform(.45,.8)
                if not(gap and s<0 and abs(x+u/2)<gap):rock(r,T(x0+x+u/2,y0+s*d/2,.16+q*.27),R.choice(ST),(u*.52/r,.9,.62))
                x+=u
            y=-d/2
            while y<d/2:u=R.uniform(.45,.8);rock(r,T(x0+s*w/2,y0+y+u/2,.16+q*.27),R.choice(ST),(.9,u*.52/r,.62));y+=u
def lamp(x,y,z):
    ir=mat('iron','#2c2a30','#4a4850','flat',.4);box(.06,.4,.06,T(x,y+.2,z+.23),ir,.01);box(.2,.2,.28,T(x,y,z),mat('lamp','#ffd36a','#fff0b0','flat'),.03);box(.28,.28,.07,T(x,y,z+.17),ir,.02);box(.25,.25,.05,T(x,y,z-.16),ir,.02)
def shingles(x0,z0,x1,z1,d,C,rl=.46,cw=.46):
    L=math.hypot(x1-x0,z1-z0);a=math.atan2(z1-z0,abs(x1-x0));s=1 if x0>0 else -1;n=round(L/rl);m=round(d/cw);w=d/m;box(L+.1,d-.1,.12,T((x0+x1)/2,0,(z0+z1)/2-.08,0,s*a,0),mat('under2','#3a3f4c','#4c5262'),.02)
    for i in range(n):
        for j in range(m+(i%2)):
            t=(i+.42)/n;y=-d/2+(j+.5-(.5 if i%2 else 0))*w
            if abs(y)>d/2-.05:continue
            box(w*.95,L/n*1.4,.07,T(x0+(x1-x0)*t,y,z0+(z1-z0)*t+.05)@Matrix.Rotation(s*math.pi/2,4,'Z')@Matrix.Rotation(a-.1,4,'X')@Matrix.Rotation(R.uniform(-.03,.03),4,'Z'),R.choice(C),.02,.008,1)
def barn():
    global PX
    PX='brn';RD=[mat('r%d'%i,*c) for i,c in enumerate((('#b52a1c','#dc4a34'),('#a52418','#cc3e2a'),('#c23423','#e85a42')))];tr=mat('trim','#f3e6cd','#fffaf0');C=[mat('sl%d'%i,*c,'tile',.7) for i,c in enumerate((('#56627a','#8390a8'),('#4a5468','#717d94'),('#626f88','#94a1b8')))];dk=mat('dark','#3a1712','#4e211a','flat')
    ring(7.6,7.2,2,gap=1.75);box(7.2,6.8,3.7,T(0,0,1.95),mat('in','#7f2018','#93281e'),.02,0,1)
    for q in(-1,1):
        for i in range(17):box(.42,.14,3.6,T(-3.44+i*.43,q*3.46,2.1),R.choice(RD),.035);box(.14,.42,3.6,T(q*3.64,-3.22+i*.403,2.1),R.choice(RD),.035)
        for i in range(17):
            x=-3.44+i*.43;h=(1.7+(2.6-abs(x))*1.1/2.6) if abs(x)<2.6 else (3.7-abs(x))/1.1*1.7
            h-=.34
            if h>.1:box(.42,.14,h,T(x,q*3.46,3.85+h/2),R.choice(RD),.03)
    box(4.6,6.4,1.5,T(0,0,4.5),mat('in','#7f2018','#93281e'),.02,0,1)
    for s in(-1,1):
        shingles(s*3.98,3.45,s*2.55,5.55,7.9,C);shingles(s*2.66,5.5,0,6.68,7.9,C)
        for e in(-1,1):box(2.62,.2,.3,T(s*3.3,e*3.98,4.45,0,s*.973),tr,.04);box(2.98,.2,.3,T(s*1.36,e*3.98,6.02,0,s*.416),tr,.04);box(.32,.32,3.8,T(s*3.66,e*3.5,2.1),tr,.05)
    for j in range(16):box(.34,.52,.12,T(0,-3.7+j*.495,6.8),R.choice(C),.03)
    # böyük qapı
    for s in(-1,1):
        for i in range(4):box(.39,.1,3,T(s*(.21+i*.39),-3.6,1.7),R.choice(RD),.025)
        for z in(.35,1.7,3.05):box(1.56,.09,.2,T(s*.8,-3.68,z),tr,.03)
        for x in(.1,1.5):box(.17,.09,2.9,T(s*x,-3.68,1.7),tr,.03)
        for z,k in((1.02,1),(2.38,-1)):box(1.75,.07,.15,T(s*.8,-3.67,z,0,-s*k*.74),tr,.025)
        box(.24,.16,3.5,T(s*1.78,-3.62,1.95),tr,.04);lamp(s*2.5,-3.95,2.7)
    box(3.9,.18,.28,T(0,-3.62,3.5),tr,.04)
    # tavan qapısı, ot, çarx
    box(1.75,.18,1.6,T(0,-3.56,5),tr,.05);box(1.4,.2,1.25,T(0,-3.58,5),dk,.02,0,1);hy=mat('hay','#d9a63a','#ffe08a','wood')
    for i in range(46):cyl(.022,.018,.62,T(R.uniform(-.55,.55),-3.72+R.uniform(-.1,.1),4.5+R.random()*.45,R.uniform(-1.4,1.4),R.uniform(-1.2,1.2)),hy,4)
    box(.2,1.3,.2,T(0,-4.0,6.2),mat('pl','#7a4a28','#a87040'),.03);cyl(.17,.17,.1,T(0,-4.45,6.0,0,math.pi/2),mat('iron','#2c2a30','#4a4850','flat'));cyl(.022,.022,1.3,T(0,-4.62,5.4),mat('rope','#c9a86a','#ecd29a'),6)
    g=mat('gold','#d99a1c','#ffe070','flat',.3);cyl(.04,.04,1.1,T(0,0,7.3),mat('iron','#2c2a30','#4a4850','flat'),6);box(1.1,.05,.05,T(0,0,7.55),g,.01);rock(.22,T(.05,0,7.85),g,(1.6,.4,1));cyl(.12,.01,.3,T(-.42,0,8.0,0,-.6),g,6);cyl(.12,.01,.3,T(.55,0,7.95,0,1),g,6)
    return OBJ
def coop():
    global PX,RF
    PX='cop';RF=(('#2f7fc4','#5cabe8'),('#2870b2','#4c98d8'),('#3a90d6','#74bef2'),('#2464a2','#4488c4'));Y=[mat('y%d'%i,*c) for i,c in enumerate((('#f0b43c','#ffd87a'),('#e8a830','#fbcc66')))];tr=mat('trim','#f3e6cd','#fffaf0');wd=mat('pl','#8a5a30','#c08a50');dk=mat('dark','#2e1a10','#44291a','flat')
    for x in(-1,1):
        for y in(-.65,.65):box(.2,.2,.95,T(x,y,.45),wd,.03);rock(.2,T(x,y,.05),mat('st0',*STN[0],'stone'),(1.1,1.1,.5))
    box(2.5,1.9,.14,T(0,0,.85),wd,.03);box(2.1,1.5,1.3,T(0,0,1.55),mat('in','#d99a2c','#e8ae44'),.02,0,1)
    for i in range(5):
        for q in(-1,1):box(2.35,.12,.29,T(0,q*.82,1.05+i*.28,q*.06),Y[i%2],.03);box(.12,1.62,.29,T(q*1.13,0,1.05+i*.28,0,-q*.06),Y[(i+1)%2],.03)
    for i in range(4):
        for q in(-1,1):box(2.2*(1-(i+.8)/4.6),.12,.29,T(0,q*.82,2.45+i*.28),Y[i%2],.03)
    for q in(-1,1):
        for s in(-1,1):box(.17,.17,1.45,T(s*1.13,q*.82,1.6),tr,.03)
    roof(1.65,1.35,2.6,0,2.2,0,0,.37,.42)
    cyl(.44,.44,.1,T(0,-.9,1.55,math.pi/2),tr,20);cyl(.35,.35,.14,T(0,-.9,1.55,math.pi/2),dk,20)
    for i in range(3):box(.21,.07,1.75,T(-.21+i*.21,-1.62,.48,-1.02),wd,.02)
    for i in range(6):box(.66,.07,.07,T(0,-1.02-i*.26,.83-i*.155,-1.02),mat('pl2','#6b4020','#8f5c34'),.02)
    hy=mat('hay','#d9a63a','#ffe08a','wood')
    for i in range(70):a=R.random()*6.28;q=R.random()*.45;cyl(.018,.014,.5,T(-1.95+math.cos(a)*q,-.85+math.sin(a)*q,.08+R.random()*.18,1.4+R.uniform(-.3,.3),R.uniform(-.4,.4),a),hy,4)
    for i in range(3):
        bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=12,v_segments=9,radius=.14);bmesh.ops.scale(bm,vec=(1,1,1.28),verts=bm.verts);fin(bm,T(-2.12+i*.17,-.9+(i%2)*.14,.36,.3*i),mat('egg','#f3e2cc','#fff8ee','flat'))
    box(1.2,.42,.22,T(2,-1,.13),wd,.03);box(1.04,.28,.1,T(2,-1,.24),mat('corn','#e8b32e','#ffe27a','stone'),.02);lamp(.85,-1.05,2.05);return OBJ
def mill():
    global PX,RF
    PX='mil';W=mat('pls','#ecdcc0','#fffaf0','stone',.9);wd=mat('pl','#7a4a28','#a87040');tr=mat('trim','#8a5a30','#b98450');ST=[mat('st%d'%i,*c,'stone',.85) for i,c in enumerate(STN)]
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=36,radius1=1.72,radius2=1.08,depth=6.2);bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if abs(e.verts[0].co.z-e.verts[1].co.z)>1],cuts=7)
    for v in bm.verts:v.co*=1+.025*noise.noise(v.co*1.1)
    fin(bm,T(0,0,3.2),W)
    for k in range(4):
        n=17;r=1.76-.045*k
        for i in range(n):a=(i+k*.5)/n*6.283;rock(.3,T(math.cos(a)*r,math.sin(a)*r,.17+k*.29,0,0,a+1.57),R.choice(ST),(1.02,.6,.62))
    for i in range(9):a=i*2.4;h=1.9+i*.42;r=1.72-.1*h;rock(.2,T(math.cos(a)*r,math.sin(a)*r,h,0,0,a+1.57),R.choice(ST),(1.3,.5,.8))
    for z in(3.1,5.6):bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=30,radius1=1.8-.107*z,radius2=1.78-.107*z,depth=.2);fin(bm,T(0,0,z),tr)
    for i in range(4):box(.27,.12,1.9,T(-.41+i*.27,-1.72,1.05,.08),mat('dr','#8a4a24','#bd7440'),.03)
    for s in(-1,1):box(.18,.24,2.1,T(s*.66,-1.68,1.1,.08),tr,.04)
    box(1.6,.28,.2,T(0,-1.6,2.18),tr,.04)
    for z,y in((3.9,-1.36),(5.0,1.2)):box(.95,.2,1.05,T(0,y,z),tr,.04);box(.7,.24,.8,T(0,y,z),mat('glass','#7cc3ea','#c3ecff','flat',.15),.01,0,1);box(.06,.28,.8,T(0,y,z),tr,.01);box(.7,.28,.06,T(0,y,z),tr,.01)
    C=[mat('tl%d'%i,c,e,'tile',.6) for i,(c,e) in enumerate(RF)]
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=24,radius1=1.4,radius2=.05,depth=1.75);fin(bm,T(0,0,7.1),mat('under','#6b2a1a','#7d3522'))
    for k in range(6):
        t=(k+.4)/6;r=1.5*(1-t)+.04;n=max(5,round(r*6.283/.42))
        for i in range(n):a=(i+k*.5)/n*6.283;box(6.283*r/n*1.03,.46,.07,T(math.cos(a)*r,math.sin(a)*r,6.3+t*1.78)@Matrix.Rotation(a+math.pi/2,4,'Z')@Matrix.Rotation(.87,4,'X'),R.choice(C),.02,.006,1)
    cyl(.12,.02,.5,T(0,0,8.15),mat('gold','#d99a1c','#ffe070','flat'),8);cyl(.15,.15,1.2,T(0,-1.35,6.1,math.pi/2),wd,10);return OBJ
def blades():
    global PX
    PX='bld';wd=mat('pl','#7a4a28','#a87040');cl=mat('cloth','#f0e4cc','#fffaf0','stone',.9);rd=mat('red','#c9332a','#ee5a48','stone')
    for i in range(4):
        M=Matrix.Rotation(i*math.pi/2,4,'Y');box(.17,.14,3.4,M@T(0,0,1.65),wd,.03)
        for x in(.18,.78):box(.07,.08,2.5,M@T(x,-.04,2.05),wd,.02)
        for k in range(6):box(.72,.07,.06,M@T(.42,-.06,.85+k*.48),wd,.015)
        bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=4,y_segments=8,size=.5)
        for v in bm.verts:x,y=v.co.x,v.co.y;v.co=Vector((.46+x*.58,.02+.07*math.cos(x*3),2.05+y*2.35))
        fin(bm,M,cl if i%2 else rd)
    rock(.3,T(0,-.12,0),mat('gold','#d99a1c','#ffe070','flat'),(1,.8,1));return OBJ

def hay():
    global PX
    PX='hay';C=[mat('h%d'%i,*c) for i,c in enumerate((('#c9912e','#f2c964'),('#d9a23a','#ffdc80'),('#b88026','#e8b850')))]
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=40,radius1=.93,radius2=.93,depth=1.3);bmesh.ops.bevel(bm,geom=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle()>.9],offset=.09,segments=3,affect='EDGES');fin(bm,T(0,0,.95,0,math.pi/2),C[0])
    for i in range(330):
        a=R.random()*6.283;x=R.uniform(-.6,.6);l=R.uniform(.35,.8);cyl(.017,.013,l,T(x,-math.sin(a)*.945,.95+math.cos(a)*.945,a,0,0)@Matrix.Rotation(math.pi/2+R.uniform(-.12,.12),4,'X')@Matrix.Rotation(R.uniform(-.25,.25),4,'Y'),R.choice(C),4)
    for s in(-1,1):
        for k in range(9):
            r=.09+k*.093;n=max(6,int(r*30))
            for i in range(n):a=i/n*6.283+k*.4;cyl(.024,.02,6.283*r/n*1.35,T(s*(.655+R.random()*.02),math.cos(a)*r,.95+math.sin(a)*r)@Matrix.Rotation(a,4,'X')@Matrix.Rotation(R.uniform(-.12,.12),4,'X'),R.choice(C),4)
    for x in(-.32,.32):
        bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=False,segments=40,radius1=.968,radius2=.968,depth=.05);fin(bm,T(x,0,.95,0,math.pi/2),mat('tw','#8a5a2a','#b98446'))
    return OBJ
def rocks(k):
    def f():
        global PX
        PX='rk';C=[('#a89c8c','#d8ccba'),('#b8a894','#e6d8c2'),('#9a9084','#c8beb0')][k];rock(.3,T(0,0,.07),mat('rk%d'%k,*C,'stone',.85),((1.15,.9,.62),(1,1.1,.7),(1.3,.85,.55))[k]);return OBJ
    return f
