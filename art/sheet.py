# sheet.py çıxış ad... : xam modellərin lövhəsi
import bpy,sys,numpy as np,math;sys.path.insert(0,'.');from look import clear,mat
clear();S=bpy.context.scene;L=sys.argv[2:];W=math.ceil(math.sqrt(len(L)*1.7));m=mat();sp=float(__import__('os').environ.get('SP','1.6'))
for i,n in enumerate(L):
    X=(i%W-(W-1)/2)*sp;Z=-(i//W)*sp*1.55
    for q in n.split('+'):
        d=np.load(f'/tmp/art/m/{q}.npz');v=d['v'];me=bpy.data.meshes.new(q);me.from_pydata(np.stack([v[:,0],-v[:,2],v[:,1]],1).tolist(),[],d['f'].tolist());a=me.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([d['c'],np.ones((len(v),1))],1).astype(np.float32).ravel());me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(m);o=bpy.data.objects.new(q,me);S.collection.objects.link(o);o.location=(X,0,Z);o.rotation_euler.z=float(__import__('os').environ.get('RY','.4'))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.87,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.7
l=bpy.data.lights.new('s','SUN');l.energy=3.2;l.angle=.15;l.color=(1,.94,.84);lo=bpy.data.objects.new('s',l);lo.rotation_euler=(.85,.25,.5);S.collection.objects.link(lo)
R=math.ceil(len(L)/W);c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(W*sp,R*sp*1.55*1.5)*1.02;co=bpy.data.objects.new('c',c);co.location=(0,-20,-(R-1)*sp*1.55/2+float(__import__('os').environ.get('CY','1.15'))+2);co.rotation_euler=(1.4708,0,0);S.collection.objects.link(co);S.camera=co;S.render.engine='CYCLES';S.cycles.samples=16;S.cycles.use_denoising=True;S.render.resolution_x=1500;S.render.resolution_y=1000;S.view_settings.view_transform='Standard';S.render.filepath=sys.argv[1];bpy.ops.render.render(write_still=True)
