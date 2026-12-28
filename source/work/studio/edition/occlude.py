"""Vertex-scale contact lighting for articulated Blender assemblies.

Local build tool. Compile life/ambient.cpp and set ATLAS_AO to its shared
library path. We do not alter the material ids or duplicate meshes. Repeated
instances use their mean illumination, which keeps instancing available.
"""
import bpy, ctypes, os
import numpy as np

def bake_assembly(objects,contrast=.83,samples=52):
 if not os.getenv('ATLAS_AO'):return
 bpy.context.view_layer.update()
 parts={};V=[];N=[];F=[];base=0
 for obj in objects:
  if obj.type!='MESH' or obj.hide_render:continue
  data=obj.data
  n=len(data.vertices)
  if not n or not len(data.polygons) or len(data.color_attributes):continue
  pos=np.empty((n,3),np.float32);normal=np.empty_like(pos)
  data.vertices.foreach_get('co',pos.ravel());data.vertices.foreach_get('normal',normal.ravel())
  mat=np.asarray(obj.matrix_world,dtype=np.float32)
  if abs(np.linalg.det(mat[:3,:3]))<1e-11:continue
  pos=pos@mat[:3,:3].T+mat[:3,3]
  normal=normal@np.linalg.inv(mat[:3,:3])
  normal/=np.maximum(1e-7,np.sqrt((normal*normal).sum(axis=1,keepdims=True)))
  data.calc_loop_triangles()
  indices=np.empty(len(data.loop_triangles)*3,dtype=np.int32)
  data.loop_triangles.foreach_get('vertices',indices)
  V.append(pos);N.append(normal);F.append(indices+base)
  parts.setdefault(data,[]).append(slice(base,base+n))
  base+=n
 if not base:return
 p=np.concatenate(V);lo,hi=p.min(axis=0),p.max(axis=0)
 p=np.ascontiguousarray((p-.5*(lo+hi))*(6.05/np.linalg.norm(hi-lo)),np.float32)
 n=np.ascontiguousarray(np.concatenate(N),np.float32)
 idx=np.ascontiguousarray(np.concatenate(F),np.int32)
 assert idx.min()>=0 and idx.max()<base and np.isfinite(n).all() and np.isfinite(p).all()
 ao=np.zeros(base,np.float32)
 fn=ctypes.CDLL(os.environ['ATLAS_AO']).sky
 fn.argtypes=[ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int]
 fn.restype=None
 fn(base,p.ctypes.data,n.ctypes.data,len(idx)//3,idx.ctypes.data,ao.ctypes.data,samples)
 for data,blocks in parts.items():
  light=np.mean([ao[sl] for sl in blocks],axis=0)
  # Downweight baked occlusion of tiny mobile pieces. Quantise weak changes
  # on large assemblies to reduce the cost of a self-contained lesson.
  w=contrast*(.54 if len(blocks)>8 else .84 if len(blocks)>2 else 1.)
  shadow=np.round(np.clip(light,.22,1.)*26.)/26.
  col=data.color_attributes.new(name='Soft contact',type='BYTE_COLOR',domain='POINT')
  data.color_attributes.active_color=col
  rgba=np.ones((len(light),4),np.float32)
  rgba[:,:3]=(1.-(1-shadow[:,None])*w*np.array([1.,.954,.867],dtype='f'))
  if data.get('shade')=='rose':
   x=np.empty((len(light),3),np.float32)
   data.vertices.foreach_get('co',x.ravel())
   length=np.clip(x[:,2]/x[:,2].max(),0.,1.)
   edge=(.61+.379*np.cos(length*6.28+.6))[:,None]
   mask=(.51+.491*np.sin(13.7*x[:,0]+length*7.922))**2
   rgba[:,:3]*=np.asarray([.964,.193,.338])+edge*np.asarray([.036,.793,.626])
   rgba[:,1:3]*=(.88+.117*mask)[:,None]
  col.data.foreach_set('color',rgba.ravel())
  data.update()
 print('Visibility •',len(parts),'meshes •',len(p),'samples')

