# sürətli baxış: Blender-də xam model
import bpy,sys,numpy as np
def clear():bpy.ops.wm.read_factory_settings(use_empty=True)
def load(n):
    d=np.load(f'/tmp/art/{n}.npz');v=d['v'];m=bpy.data.meshes.new(n);V=np.stack([v[:,0],-v[:,2],v[:,1]],1);m.from_pydata(V.tolist(),[],d['f'].tolist());a=m.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([d['c'],np.ones((len(v),1))],1).astype(np.float32).ravel());m.polygons.foreach_set('use_smooth',[True]*len(m.polygons));o=bpy.data.objects.new(n,m);bpy.context.collection.objects.link(o);return o
def mat(n='Col',ro=.6):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=ro;c=t.nodes.new('ShaderNodeVertexColor');c.layer_name='Col';t.links.new(c.outputs[0],b.inputs['Base Color']);b.inputs['Subsurface Weight'].default_value=.08;return m
if __name__=='__main__':
    clear();S=bpy.context.scene
    for i,n in enumerate(('ravin','cow')):o=load(n);o.data.materials.append(mat());o.location.x=(-1.1,.9)[i];o.rotation_euler.z=(.25,-.6)[i]
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.87,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.7
    l=bpy.data.lights.new('s','SUN');l.energy=3.4;l.angle=.12;l.color=(1,.93,.8);lo=bpy.data.objects.new('s',l);lo.rotation_euler=(.75,.25,.5);S.collection.objects.link(lo);bpy.ops.mesh.primitive_plane_add(size=30)
    c=bpy.data.cameras.new('c');c.lens=62;co=bpy.data.objects.new('c',c);co.location=(0,-7.6,2.5);co.rotation_euler=(1.4,0,0);S.collection.objects.link(co);S.camera=co;S.render.engine='CYCLES';S.cycles.samples=40;S.cycles.use_denoising=True;S.render.resolution_x=1300;S.render.resolution_y=820;S.view_settings.view_transform='Standard';S.render.filepath='/tmp/art/look.png';bpy.ops.render.render(write_still=True)
