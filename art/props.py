# props.py səhifə : bir neçə model bir faktura səhifəsinə bişirilir
import bpy,sys,json,os,numpy as np;sys.path.insert(0,'.');from look import clear
from scipy.ndimage import gaussian_filter;from PIL import Image
import house
from sdf import hexc
WH=('#dfe9f2','#ffffff','#cfdeea','#f4faff');BL=('#2a72b8','#5aa6e6','#3482c8','#74b8f0')
H=lambda **k:(lambda:house.build(**k))
GEN=dict(house=(H(px='hs'),17000),home=(H(px='hm',wall=('#f2cf96','#ffeac2','#e6c084','#fbdcaa'),rf=(('#b84018','#e06c30'),('#a23410','#cc5822'),('#ca5220','#f0843e'),('#8e2c0c','#b84a1a')),sh=BL),17000),
 cot0=(H(px='c0',wall=('#bfe0c4','#e6f8e6','#aed4b4','#d8f0da'),rf=(('#3c8a5a','#6cbc86'),('#347c50','#5caa76'),('#489a68','#80cc98'),('#2c6e46','#4e9a68')),sh=('#a8623a','#d99466','#b87044','#e8a678'),chim=0),13000),
 cot1=(H(px='c1',wall=('#f2c4d0','#ffe6ec','#e8b4c2','#fbd8e0'),rf=(('#8a4aa0','#b87ace'),('#7c4092','#a86abe'),('#9a58b0','#c88cdc'),('#6e3684','#985ab0')),sh=('#fff2e0','#ffffff','#f0e0cc','#fffaf2'),dr=('#8a4aa0','#b87ace'),chim=0),13000),
 cot2=(H(px='c2',wall=('#f6dc8a','#fff4c4','#ecd07c','#fdebae'),rf=(('#d9822b','#f8b060'),('#c87420','#eaa050'),('#e8923a','#ffc078'),('#b86616','#dc9040')),sh=('#c8452e','#ee7a5c','#d8553c','#f88c70'),chim=0),13000),
 dairy=(H(px='da',wall=WH,rf=(('#2f7fc4','#5cabe8'),('#2870b2','#4c98d8'),('#3a90d6','#74bef2'),('#2464a2','#4488c4')),sh=BL,chim=0),13000),barn=(house.barn,17000),coop=(house.coop,7000),mill=(house.mill,7000),blades=(house.blades,1800),hay=(house.hay,1500),rk0=(house.rocks(0),64),rk1=(house.rocks(1),64),rk2=(house.rocks(2),64))
PAGE=dict(p1=['house','home','barn','dairy'],p2=['cot0','cot1','cot2','coop','mill','blades'],p3=['stall','gate','well','club','room','whb','whs','trp','trm','cart','goal'],p4=['fence','barrel','barrow','lamp','bench','birdhouse','gnome','arch','bed','pot0','pot1','pot2','cr0','cr1','cr2','cr3','hay','hive','sign','pier','swf','sws','scare','plot','gift','giftl','nest','tramp','fount','rk0','rk1','rk2','finish','chest','chestl'],p5=['sh_cow', 'sh_sheep', 'sh_horse', 'sh_goat', 'sh_rabbit', 'sh_goose', 'sh_turkey', 'sh_peacock', 'sh_donkey', 'sh_buffalo', 'sh_camel', 'sh_dog', 'sh_duck', 'rail', 'gatep', 'trough', 'silo', 'fbed'],p6=['slide', 'sandb', 'pool', 'tent', 'picnic', 'pinw', 'pinwb', 'mush', 'tile', 'garl', 'oboard'],p7=['xtree', 'khon', 'semb', 'semg', 'semr', 'logs', 'cake'])
LIM=dict(xtree=5200,khon=3200,semb=700,semg=900,semr=500,logs=1100,cake=3400,oboard=1800,slide=2200,sandb=2200,pool=2200,tent=1500,picnic=1800,pinw=600,pinwb=400,mush=2000,tile=260,garl=1100,sh_cow=2600,sh_sheep=2600,sh_horse=2600,sh_goat=2600,sh_rabbit=2600,sh_goose=2600,sh_turkey=2600,sh_peacock=2600,sh_donkey=2600,sh_buffalo=2600,sh_camel=2600,sh_dog=2600,sh_duck=2600,rail=150,gatep=300,trough=900,silo=1600,fbed=900,stall=9000,fence=330,arch=4600,bed=1500,pot0=560,pot1=560,pot2=560,cr0=1000,cr1=1000,cr2=1000,cr3=1000,whb=2600,whs=1700,room=11000,club=7000,gate=4200,well=4600);AIR={'pinwb','chestl','blades','whb','whs','sws','giftl'};S0=dict(room=.62,club=.7,fence=1.25,rk0=1.3,rk1=1.3,rk2=1.3,hay=.8,gate=.9)
pg=sys.argv[1];TX=int(sys.argv[2]);clear();S=bpy.context.scene;C=bpy.context;S.render.engine='CYCLES';S.render.bake.margin=4
D={e['n']:e for e in json.load(open('/tmp/art/d/d.json'))};DB=open('/tmp/art/d/d.bin','rb').read()
def sel(*o):
    bpy.ops.object.select_all(action='DESELECT')
    for x in o:x.select_set(True)
    C.view_layer.objects.active=o[-1]
def dm():
    m=bpy.data.materials.new('dump');m.use_nodes=True;t=m.node_tree;L=t.links.new;nn=t.nodes.new;b=t.nodes['Principled BSDF'];at=lambda n:(lambda q:(setattr(q,'attribute_name',n),q)[1])(nn('ShaderNodeAttribute'));c=at('Col');l=at('loc');k=at('knd');sp=nn('ShaderNodeSeparateColor');L(k.outputs['Color'],sp.inputs[0]);out=None
    def nz(scale,vs,det=5,dis=.5):
        mp=nn('ShaderNodeMapping');mp.inputs['Scale'].default_value=vs;L(l.outputs['Vector'],mp.inputs[0]);q=nn('ShaderNodeTexNoise');q.inputs['Scale'].default_value=scale;q.inputs['Detail'].default_value=det;q.inputs['Distortion'].default_value=dis;L(mp.outputs[0],q.inputs['Vector']);return q.outputs[0]
    def rng(x,a,bb):r=nn('ShaderNodeMapRange');r.inputs[1].default_value=.3;r.inputs[2].default_value=.7;r.inputs[3].default_value=a;r.inputs[4].default_value=bb;L(x,r.inputs[0]);return r.outputs[0]
    w=rng(nz(2.6,(.5,7,7),6,.7),.68,1.24);s=rng(nz(4.2,(1,1,1)),.74,1.2);p=rng(nz(3,(1,1,1),4),.93,1.06)
    def mx(f,a,b_):q=nn('ShaderNodeMix');q.data_type='FLOAT';L(f,q.inputs[0]);L(a,q.inputs[2]);L(b_,q.inputs[3]);return q.outputs[0]
    f=mx(sp.outputs[0],p,w);f=mx(sp.outputs[1],f,s);bv=nn('ShaderNodeBevel');bv.samples=6;bv.inputs[0].default_value=.03;g=nn('ShaderNodeNewGeometry');dt=nn('ShaderNodeVectorMath');dt.operation='DOT_PRODUCT';L(bv.outputs[0],dt.inputs[0]);L(g.outputs['True Normal'],dt.inputs[1]);ed=nn('ShaderNodeMapRange');ed.inputs[1].default_value=.995;ed.inputs[2].default_value=.85;ed.inputs[3].default_value=1;ed.inputs[4].default_value=1.22;L(dt.outputs['Value'],ed.inputs[0]);mu=nn('ShaderNodeMath');mu.operation='MULTIPLY';L(f,mu.inputs[0]);L(ed.outputs[0],mu.inputs[1]);vm=nn('ShaderNodeVectorMath');vm.operation='SCALE';L(c.outputs['Color'],vm.inputs[0]);L(mu.outputs[0],vm.inputs[3]);e=nn('ShaderNodeEmission');L(vm.outputs[0],e.inputs[0]);L(e.outputs[0],t.nodes['Material Output'].inputs[0]);return m
DM=dm();HI=[];LO=[];off={}
def dump(n):
    V=[];F=[];Cc=[];Lc=[];Kd=[];o=0;rg=np.random.default_rng(abs(hash(n))%999)
    for q in D[n]['parts']:
        a=q['o'];v=np.frombuffer(DB,'<f4',q['v']*3,a).reshape(-1,3);c=np.frombuffer(DB,'<f4',q['v']*3,a+q['v']*12).reshape(-1,3);i=np.frombuffer(DB,'<u4',q['i'],a+q['v']*24).reshape(-1,3);_,u1,iv=np.unique(np.round(v/5e-4).astype(int),axis=0,return_index=True,return_inverse=True);v=v[u1];c=c[u1];i=iv.ravel()[i];i=i[(i[:,0]!=i[:,1])&(i[:,1]!=i[:,2])&(i[:,0]!=i[:,2])];x=v-v.mean(0);w,E=np.linalg.eigh(np.cov(x.T)+np.eye(3)*1e-9);lc=x@E[:,::-1]+rg.random(3)*40;r_,g_,b_=c.mean(0);mxx=max(r_,g_,b_);mn=min(r_,g_,b_);sat=(mxx-mn)/max(mxx,1e-5);wood=r_>g_>b_ and r_<.62 and .035<(g_/max(r_,1e-5))-.0<.72 and g_/r_>.24 and sat>.45;stone=sat<.3 and .12<mxx<.75;k=(1.,0,0,1) if wood else (0,1.,0,1) if stone else (0,0,0,1);sh=1+rg.uniform(-.07,.07);V.append(v);F.append(i+o);Cc.append(c*sh);Lc.append(lc);Kd.append(np.tile(k,(len(v),1)));o+=len(v)
    V,F,Cc,Lc,Kd=map(np.concatenate,(V,F,Cc,Lc,Kd));me=bpy.data.meshes.new(n);me.from_pydata(np.stack([V[:,0],-V[:,2],V[:,1]],1).tolist(),[],F.tolist());me.color_attributes.new('Col','FLOAT_COLOR','POINT').data.foreach_set('color',np.c_[Cc,np.ones(len(Cc))].astype('f4').ravel());me.attributes.new('loc','FLOAT_VECTOR','POINT').data.foreach_set('vector',Lc.astype('f4').ravel());me.color_attributes.new('knd','FLOAT_COLOR','POINT').data.foreach_set('color',Kd.astype('f4').ravel());me.materials.append(DM);ob=bpy.data.objects.new(n,me);S.collection.objects.link(ob);return ob
for j,n in enumerate(PAGE[pg]):
    if n in GEN:house.OBJ.clear();house.R.seed(4+j);GEN[n][0]();sel(*house.OBJ);bpy.ops.object.join();h=C.object;lim=GEN[n][1]
    else:h=dump(n);lim=LIM.get(n)
    h.name=n;off[n]=(j*40.,0,6. if n in AIR else 0);sel(h);bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    lo=h.copy();lo.data=h.data.copy();S.collection.objects.link(lo);t=sum(len(p.vertices)-2 for p in lo.data.polygons);sel(lo)
    if lim and t>lim:q=lo.modifiers.new('d','DECIMATE');q.ratio=lim/t;bpy.ops.object.modifier_apply(modifier='d')
    bpy.ops.object.shade_smooth_by_angle(angle=.75);a=lo.data.attributes.new('pid','INT','FACE');a.data.foreach_set('value',[j]*len(lo.data.polygons));lo.data.materials.clear()
    for u in list(lo.data.uv_layers):lo.data.uv_layers.remove(u)
    lo.data.uv_layers.new(name='UV');bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=0);bpy.ops.object.mode_set(mode='OBJECT')
    # uv sahəsi həqiqi sahəyə uyğun
    lm=lo.data;uv=np.zeros(len(lm.loops)*2,'f4');lm.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,2);lm.calc_loop_triangles();T3=np.array([list(t.loops) for t in lm.loop_triangles]);u=uv[T3];au=np.abs(np.cross(np.c_[u[:,1]-u[:,0],np.zeros(len(u))],np.c_[u[:,2]-u[:,0],np.zeros(len(u))])[:,2]).sum()/2;ar=sum(t.area for t in lm.loop_triangles);uv*=np.sqrt(ar/au)*S0.get(n,1);lm.uv_layers[0].data.foreach_set('uv',uv.ravel())
    h.location=lo.location=off[n];HI.append(h);LO.append(lo);print('hazır',n,t,'->',len(lm.loop_triangles),flush=True)
sel(*HI);bpy.ops.object.join();hi=C.object;sel(*LO);bpy.ops.object.join();lo=C.object
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(margin=.0012,rotate=True,scale=True);bpy.ops.object.mode_set(mode='OBJECT')
m=bpy.data.materials.new('l');m.use_nodes=True;t=m.node_tree;lo.data.materials.append(m)
for q in lo.data.polygons:q.material_index=0
# generator materialları: DIFFUSE rəngi emissiyaya bağla
for mt in {s.material for s in hi.material_slots if s.material and s.material is not DM}:
    nt=mt.node_tree;b=nt.nodes.get('Principled BSDF');e=nt.nodes.new('ShaderNodeEmission');nt.links.new(b.inputs['Base Color'].links[0].from_socket,e.inputs[0]);nt.links.new(e.outputs[0],nt.nodes['Material Output'].inputs[0])
def bk(ty,sa,sm):
    i=bpy.data.images.new(ty,TX,TX,float_buffer=True);i.colorspace_settings.name='Non-Color';q=t.nodes.new('ShaderNodeTexImage');q.image=i;t.nodes.active=q;S.cycles.samples=sm;S.render.bake.use_selected_to_active=sa;sel(*((hi,lo) if sa else (lo,)));bpy.ops.object.bake(type=ty);return np.array(i.pixels[:],'f4').reshape(TX,TX,4)[...,:3]
S.render.bake.cage_extrusion=.025;S.render.bake.max_ray_distance=.06;col=bk('EMIT',True,6);hi.hide_render=True;w=bpy.data.worlds.new('w');S.world=w;w.light_settings.distance=1.1;bpy.ops.mesh.primitive_plane_add(size=4000)
ao=np.clip(gaussian_filter(bk('AO',False,40)[...,:1],(.8,.8,0)),0,1);tint=np.array([.5,.37,.36],'f4');l=col.mean(-1,keepdims=True);col=np.clip(l+(col-l)*1.1,0,1)*(tint+(1-tint)*ao**.9);sr=np.where(col<.0031308,col*12.92,1.055*np.maximum(col,1e-6)**(1/2.4)-.055);im=np.clip(sr[::-1],0,1);im[:6,:6]=1;Image.fromarray((im*255+.5).astype(np.uint8)).save(f'/tmp/art/out/{pg}.webp',quality=88,method=6)
L=lo.data;L.calc_loop_triangles();nv=len(L.vertices);co=np.zeros(nv*3,'f4');L.vertices.foreach_get('co',co);co=co.reshape(-1,3);mw=np.array(lo.matrix_world);co=co@mw[:3,:3].T+mw[:3,3];uv=np.zeros(len(L.loops)*2,'f4');L.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,2);vi=np.zeros(len(L.loops),int);L.loops.foreach_get('vertex_index',vi);nr=np.zeros(len(L.loops)*3,'f4');L.corner_normals.foreach_get('vector',nr);nr=nr.reshape(-1,3);lt=np.zeros(len(L.loop_triangles)*3,int);L.loop_triangles.foreach_get('loops',lt);lt=lt.reshape(-1,3);pi=np.zeros(len(L.polygons),int);L.attributes['pid'].data.foreach_get('value',pi);tp=np.zeros(len(lt),int);L.loop_triangles.foreach_get('polygon_index',tp)
for j,n in enumerate(PAGE[pg]):
    q=lt[pi[tp]==j].ravel();key=np.c_[vi[q],np.round(uv[q]*16384).astype(int),np.round(nr[q]*20).astype(int)];u,fi,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);a=q[fi];P=co[vi[a]]-np.array(off[n]);P=np.stack([P[:,0],P[:,2],-P[:,1]],1);Nn=nr[a];Nn=np.stack([Nn[:,0],Nn[:,2],-Nn[:,1]],1);U=uv[a];mn,mxx=P.min(0),P.max(0);assert len(P)<65536
    buf=[np.round((P-mn)/np.maximum(mxx-mn,1e-6)*65535).astype('<u2').tobytes(),np.round(np.clip(np.c_[U[:,0],1-U[:,1]],0,1)*65535).astype('<u2').tobytes(),inv.astype('<u2').tobytes(),np.round(np.c_[Nn,np.zeros(len(Nn))]*127).astype('i1').tobytes()];open(f'/tmp/art/out/{n}.bin','wb').write(b''.join(b+b'\0'*(-len(b)%4) for b in buf));json.dump(dict(v=len(P),i=len(inv),mn=mn.round(5).tolist(),mx=mxx.round(5).tolist(),p=pg),open(f'/tmp/art/out/{n}.json','w'));print('OK',n,len(inv)//3,len(P))
