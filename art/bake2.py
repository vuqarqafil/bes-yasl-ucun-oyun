# bake2.py ad... : npz -> yüngül mesh (uv, normal, sümük çəkiləri) + faktura (webp)
import bpy,sys,json,os,numpy as np;sys.path.insert(0,'.');from look import clear
from run import reg;from scipy.spatial import cKDTree;from scipy.ndimage import gaussian_filter;from PIL import Image
OUT='/tmp/art/out';os.makedirs(OUT,exist_ok=True)
def one(n):
    M=reg(n);d=np.load(f'/tmp/art/m/{n}.npz');V,F,Cc,K=d['v'],d['f'],d['c'],d['k'];sc=M.get('scale',1);tx=M['tex'];clear();S=bpy.context.scene;S.render.engine='CYCLES';S.render.bake.margin=4
    me=bpy.data.meshes.new(n);me.from_pydata(np.stack([V[:,0],-V[:,2],V[:,1]],1).tolist(),[],F.tolist());a=me.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([Cc,np.ones((len(V),1))],1).astype(np.float32).ravel());me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));hi=bpy.data.objects.new(n,me);S.collection.objects.link(hi);HN=np.zeros(len(V)*3,np.float32);me.vertices.foreach_get('normal',HN);HN=HN.reshape(-1,3);HN=np.stack([HN[:,0],HN[:,2],-HN[:,1]],1)
    lo=hi.copy();lo.data=me.copy();S.collection.objects.link(lo)
    def sel(*o):
        bpy.ops.object.select_all(action='DESELECT')
        for x in o:x.select_set(True)
        bpy.context.view_layer.objects.active=o[-1]
    sel(lo);q=lo.modifiers.new('d','DECIMATE');q.ratio=M['tri']/len(F);bpy.ops.object.modifier_apply(modifier='d');bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.004);bpy.ops.object.mode_set(mode='OBJECT')
    m=bpy.data.materials.new('l');m.use_nodes=True;t=m.node_tree;lo.data.materials.append(m);hm=bpy.data.materials.new('h');hm.use_nodes=True;ht=hm.node_tree;e=ht.nodes.new('ShaderNodeEmission');c=ht.nodes.new('ShaderNodeVertexColor');c.layer_name='Col';ht.links.new(c.outputs[0],e.inputs[0]);ht.links.new(e.outputs[0],ht.nodes['Material Output'].inputs[0]);me.materials.append(hm)
    def bk(ty,k,sa,sm):
        i=bpy.data.images.new(k,tx,tx,float_buffer=True);i.colorspace_settings.name='Non-Color';q=t.nodes.new('ShaderNodeTexImage');q.image=i;t.nodes.active=q;S.cycles.samples=sm;S.render.bake.use_selected_to_active=sa;sel(*((hi,lo) if sa else (lo,)));bpy.ops.object.bake(type=ty);return np.array(i.pixels[:],np.float32).reshape(tx,tx,4)[...,:3]
    ex=.02*max(1,(V.max(0)-V.min(0)).max()/2);S.render.bake.cage_extrusion=ex;S.render.bake.max_ray_distance=ex*2;col=bk('EMIT','c',True,4);hi.hide_render=True;w=bpy.data.worlds.new('w');S.world=w;w.light_settings.distance=.55*max(.6,(V.max(0)-V.min(0)).max()/2)
    if not n.startswith(('t_','h_')):bpy.ops.mesh.primitive_plane_add(size=30)
    ao=np.clip(gaussian_filter(bk('AO','a',False,48)[...,:1],(.7,.7,0)),0,1);tint=np.array([.62,.44,.42],np.float32);l=col.mean(-1,keepdims=True);col=np.clip(l+(col-l)*1.08,0,1)*(tint+(1-tint)*ao**.85);sr=np.where(col<.0031308,col*12.92,1.055*np.maximum(col,1e-6)**(1/2.4)-.055);Image.fromarray((np.clip(sr[::-1],0,1)*255+.5).astype(np.uint8)).save(f'{OUT}/{n}.webp',quality=90,method=6)
    L=lo.data;L.calc_loop_triangles();co=np.zeros(len(L.vertices)*3,np.float32);L.vertices.foreach_get('co',co);co=co.reshape(-1,3);co=np.stack([co[:,0],co[:,2],-co[:,1]],1);uv=np.zeros(len(L.loops)*2,np.float32);L.uv_layers.active.data.foreach_get('uv',uv);uv=uv.reshape(-1,2);vi=np.zeros(len(L.loops),int);L.loops.foreach_get('vertex_index',vi);lt=np.zeros(len(L.loop_triangles)*3,int);L.loop_triangles.foreach_get('loops',lt)
    key=np.concatenate([vi[lt][:,None],np.round(uv[lt]*8192).astype(int)],1);u,first,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);P=co[u[:,0]];U=uv[lt][first];kd=cKDTree(V);_,ix=kd.query(P,k=4);N=HN[ix].mean(1);N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6);gi=K[ix[:,0]];B=M['bones'];meta=dict(v=len(P),i=len(inv),s=sc)
    piv=np.array(M.get('pivot',(0,0,0)),np.float32)
    if B:
        W=np.zeros((len(P),len(B)),np.float32);H=(V.max(0)-V.min(0)).max();tau=.022*H/2+.012;eye=np.isin(gi,[i for i,g in enumerate(M['g']) if len(g)>3 and g[3]=='eye'])
        for j,(bn,pr,pv,seg) in enumerate(B):
            if seg is None:D=np.zeros(len(P)) if bn=='head' and len(B)==2 else np.linalg.norm(P-np.array(pv),axis=1)
            elif seg=='eye':D=np.full(len(P),99.)
            else:
                D=np.full(len(P),99.)
                for s in seg:a,b,r=np.array(s[0]),np.array(s[1]),s[2];ba=b-a;h=np.clip(((P-a)@ba)/max(ba@ba,1e-9),0,1);D=np.minimum(D,np.linalg.norm(P-a-h[:,None]*ba,axis=1)-r)
            W[:,j]=D
        W=np.exp(-(W-W.min(1,keepdims=True))/tau);j=[i for i,b in enumerate(B) if b[3]=='eye']
        if j:W[eye]=0;W[eye,j[0]]=1;W[~eye,j[0]]=0
        o=np.argsort(-W,1)[:,:4];
        if o.shape[1]<4:o=np.pad(o,((0,0),(0,4-o.shape[1])))
        w4=np.take_along_axis(W,o,1)
        if W.shape[1]<4:w4[:,W.shape[1]:]=0
        w4/=w4.sum(1,keepdims=True);q=np.round(w4*255).astype(int);q[:,0]+=255-q.sum(1);meta['b']=[[b[0],b[1],[round(float(x),4) for x in b[2]]] for b in B]
    else:P=P-piv
    mn,mx=P.min(0),P.max(0);meta['mn']=mn.round(5).tolist();meta['mx']=mx.round(5).tolist();buf=[np.round((P-mn)/(mx-mn)*65535).astype('<u2').tobytes(),np.round(np.clip(np.c_[U[:,0],1-U[:,1]],0,1)*65535).astype('<u2').tobytes(),inv.astype('<u2').tobytes(),np.round(np.c_[N,np.zeros(len(N))]*127).astype('i1').tobytes()]
    if B:buf+=[o.astype('u1').tobytes(),q.astype('u1').tobytes()]
    open(f'{OUT}/{n}.bin','wb').write(b''.join(b+b'\0'*(-len(b)%4) for b in buf));json.dump(meta,open(f'{OUT}/{n}.json','w'));print('OK',n,len(inv)//3,len(P),flush=True)
for n in sys.argv[1:]:
    try:one(n)
    except Exception as e:
        import traceback;print('XƏTA',n,traceback.format_exc()[-500:],flush=True)
