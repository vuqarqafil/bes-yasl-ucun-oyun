# bake.py ad üçbucaq faktura : yüksək model -> yüngül model + faktura (rəng*AO, normal) -> GLB
import bpy,sys,numpy as np;sys.path.insert(0,'.');from look import clear,load
n,tri,tx=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);clear();S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=24;S.render.bake.margin=6;C=bpy.context
def sel(*o):
    bpy.ops.object.select_all(action='DESELECT')
    for x in o:x.select_set(True)
    C.view_layer.objects.active=o[-1]
sdf=n in('ravin','cow')
if sdf:hi=load(n)
else:
    import house;getattr(house,'build' if n=='house' else n)();sel(*house.OBJ);bpy.ops.object.join();hi=C.object
lo=hi.copy();lo.data=hi.data.copy();C.collection.objects.link(lo);sel(lo);t0=sum(len(p.vertices)-2 for p in lo.data.polygons)
if t0>tri:d=lo.modifiers.new('d','DECIMATE');d.ratio=tri/t0;bpy.ops.object.modifier_apply(modifier='d')
lo.data.materials.clear();bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.0025 if sdf else .0012);bpy.ops.object.mode_set(mode='OBJECT')
m=bpy.data.materials.new('low');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];lo.data.materials.append(m)
def img(k,srgb):
    i=bpy.data.images.new(k,tx,tx,float_buffer=not srgb);i.colorspace_settings.name='sRGB' if srgb else 'Non-Color';q=t.nodes.new('ShaderNodeTexImage');q.image=i;return i,q
if sdf:
    hm=bpy.data.materials.new('hi');hm.use_nodes=True;ht=hm.node_tree;e=ht.nodes.new('ShaderNodeEmission');c=ht.nodes.new('ShaderNodeVertexColor');c.layer_name='Col';ht.links.new(c.outputs[0],e.inputs[0]);ht.links.new(e.outputs[0],ht.nodes['Material Output'].inputs[0]);hi.data.materials.append(hm)
R=S.render.bake;R.use_selected_to_active=True;R.cage_extrusion=.03 if sdf else .012;R.max_ray_distance=.06 if sdf else .03
def bk(ty,node,**k):t.nodes.active=node;sel(hi,lo);bpy.ops.object.bake(type=ty,**k)
ci,cq=img('col',True);bk('EMIT' if sdf else 'DIFFUSE',cq,**({} if sdf else {'pass_filter':{'COLOR'}}))
ni,nq=img('nor',False);bk('NORMAL',nq)
# AO: yer müstəvisi ilə birlikdə
bpy.ops.mesh.primitive_plane_add(size=40);w=bpy.data.worlds.new('w');S.world=w;w.light_settings.distance=.7 if sdf else 1.2
S.cycles.samples=64;ai,aq=img('ao',False);hi.hide_render=True;R.use_selected_to_active=False;t.nodes.active=aq;sel(lo);bpy.ops.object.bake(type='AO')
g=lambda i:np.array(i.pixels[:],np.float32).reshape(tx,tx,4);C1=g(ci);A=g(ai)[...,:1]
from scipy.ndimage import gaussian_filter
A=gaussian_filter(A,(.8,.8,0));A=np.clip(A,0,1)
# kölgə isti çalarlı olur (rəssam üsulu), rəng bir az doyğunlaşır
tint=np.array([.62,.46,.44] if sdf else [.5,.38,.38],np.float32);c=C1[...,:3];l=c.mean(-1,keepdims=True);c=np.clip(l+(c-l)*1.1,0,1);c=c*(tint+(1-tint)*A**.9);C1[...,:3]=c;ci.pixels=C1.ravel();ci.update()
L=t.links.new;L(cq.outputs[0],b.inputs['Base Color']);nm=t.nodes.new('ShaderNodeNormalMap');L(nq.outputs[0],nm.inputs[1]);L(nm.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=.62;t.nodes.remove(aq)
for i,k in((ci,'col'),(ni,'nor')):i.filepath_raw=f'/tmp/art/{n}_{k}.png';i.file_format='PNG';i.save();i.pack()
sel(lo);bpy.ops.export_scene.gltf(filepath=f'/tmp/art/{n}.glb',use_selection=True,export_format='GLB',export_yup=True,export_image_format='JPEG',export_jpeg_quality=88,export_vertex_color='NONE');print('HAZIR',n,sum(len(p.vertices)-2 for p in lo.data.polygons),'ilkin',t0)
