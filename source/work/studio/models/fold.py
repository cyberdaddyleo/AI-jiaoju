import bpy,sys,math,os
from pathlib import Path
from math import pi
path=Path(__file__).resolve().parent
bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(n,h,metal=0,r=.42):
 m=bpy.data.materials.new(n);m.use_nodes=True
 rgb=tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4))+(1.,);m.diffuse_color=rgb
 bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=rgb;bs.inputs['Roughness'].default_value=r;bs.inputs['Metallic'].default_value=metal
 return m
book=mat('Binder','245ab6',.06);sheet=mat('Ivory','fdfdfc');edge=mat('Paper edge','c8d9ef');alloy=mat('Chrome','bed0dc',.4,.23);shade=mat('Lip','112b62')
def box(n,whd,xyz,c,b):
 bpy.ops.mesh.primitive_cube_add(location=xyz);o=bpy.context.object;o.name=n;o.dimensions=whd
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 o.data.materials.append(c);m=o.modifiers.new('Skived edge','BEVEL');m.segments=6;m.width=b;o.modifiers.new('Normals','WEIGHTED_NORMAL')
box('Outer cover',(8.16,.32,4.83),(0,.015,0),book,.15)
for d in [-1,1]:
 for j in range(3):box('Stock',(8-.04*j,.062,4.68-j*.033),(0,d*(.183+.058*j),0),sheet if j==2 else edge,.03)
for x in [-2.75,-2.32,-1.89,1.89,2.32,2.75]:
 for d in [-1,1]:
  bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=.108,depth=.022,rotation=(pi/2,0,0),location=(x,d*.335,2.072));bpy.context.object.data.materials.append(shade)
 bpy.ops.mesh.primitive_torus_add(major_segments=36,minor_segments=10,major_radius=.419,minor_radius=.048,location=(x,0,2.33),rotation=(0,pi/2,0));bpy.context.object.data.materials.append(alloy);bpy.ops.object.shade_smooth()
bpy.ops.wm.save_as_mainfile(filepath=str(path/'class-card.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(path/'card.glb'),export_apply=True,export_yup=True)
