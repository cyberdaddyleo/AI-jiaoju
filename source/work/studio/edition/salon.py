"""Framing, lighting and initial viewport for editable classroom exhibits."""
import math,bpy,numpy as np
from mathutils import Vector
from .positioning import pose
def points(o):
 d=o.data
 x=np.empty(3*len(d.vertices),dtype='f')
 d.vertices.foreach_get('co',x)
 b=np.array(o.matrix_world,dtype='d')
 return x.reshape((-1,3))@b[:3,:3].T+b[:3,3]
def add_cam(sc,path):
 v=bpy.data.cameras.new('正交相机')
 c=bpy.data.objects.new('课堂机位',v);sc.collection.objects.link(c);sc.camera=c
 direction=Vector((.12,-1,.29))
 if path.stem=='balance':direction=Vector((.04,-1,.128))
 if path.stem=='Meadow':direction=Vector((.21,-1,.691))
 if path.stem=='CellSections':direction=Vector((-.076,-1,-.793))
 if path.stem=='Cardiac':direction=Vector((.028,-1,.079))
 if sc.name=='earth':direction=Vector((.580,-1,.209))
 c.rotation_euler=(-direction).to_track_quat('-Z','Y').to_euler()
 sc.render.resolution_x=1600;sc.render.resolution_y=1250
 return c
def lighting(s,centre,span,relative=False):
 # Keep studio lighting supplied by the sculptor. Install a neutral rig for
 # the older collections which used the shared web renderer exclusively.
 for i,(u,p,cl) in enumerate([((-.67,-.7,1.05),11.5,(1,.96,.91)),((.8,-.47,.52),6.1,(.83,.94,1.)),((.25,.68,.9),13.4,(.88,.935,1.))]):
  light=bpy.data.lights.new(['柔光','补光','轮廓光'][i],'AREA')
  light.energy=p*span*span;light.size=.61*span;light.shape='DISK';light.color=cl
  ob=bpy.data.objects.new(light.name,light)
  s.collection.objects.link(ob)
  v=Vector(u)
  if relative:v=s.camera.rotation_euler.to_matrix()@Vector((v.x,v.z,-v.y))
  ob.location=centre+v*span;ob.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
 if relative:
  extra=bpy.data.lights.new('柔光条','AREA');extra.energy=3.11*span*span;extra.shape='RECTANGLE';extra.size=.139*span;extra.size_y=.667*span
  v=s.camera.rotation_euler.to_matrix()@Vector((-.495,.32,.946))
  one=bpy.data.objects.new(extra.name,extra);s.collection.objects.link(one)
  one.location=centre+v*span;one.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
 w=bpy.data.worlds.new('柔和天光');w.color=(.54,.62,.75);s.world=w
def shape(s,group,pose_dir=None):
 if group.stem=='SceneEnglish' and '片场编号'not in s:
  from .signage import place_signs
  place_signs(s)
 if pose_dir and group.parent.name=='edition' and not s.get('课堂装配'):
  if pose(s,pose_dir):print('POSED',s.name,flush=True)
 deps=bpy.context.evaluated_depsgraph_get()
 obs=[o for o in s.objects if o.type=='MESH' and not o.hide_get() and not o.hide_viewport and not o.hide_render and len(o.data.vertices)>0]
 if not obs:raise ValueError(group.name+' '+s.name)
 cam=s.camera or add_cam(s,group)
 if cam.parent is not None:raise ValueError('Unexpected parent '+cam.name)
 cam.data.type='ORTHO';cam.data.shift_x=0;cam.data.shift_y=0
 cameraAxes=cam.rotation_euler.to_matrix()
 co=np.array(cameraAxes)
 mi=np.array([math.inf]*3);ma=-mi.copy()
 for o in obs:
  v=points(o.evaluated_get(deps) if o.data.shape_keys else o)@co
  mi=np.minimum(v.min(axis=0),mi);ma=np.maximum(v.max(axis=0),ma)
 assert np.isfinite(mi).all() and np.isfinite(ma).all()
 c=Vector(co@((mi+ma)*.5))
 dx,dy,dz=ma-mi
 size=max(dx,dy,dz,.1)
 r=s.render
 if group.stem in ('DraftingInstruments','ScienceApparatus','ClassroomInstruments','ChemistryApparatus','Mathematics','NaturalHistory','RegionalAtlas','Biometry'):
  # A set of component trays can be tall or wide. Keep the tray legible.
  ratio=np.clip(dx/max(.005,dy),.72,1.67)
  r.resolution_x=int(1800*min(1.,ratio));r.resolution_y=int(1800*min(1.,1./ratio))
 r.resolution_percentage=100
 aspect=r.resolution_x*r.pixel_aspect_x/(r.resolution_y*r.pixel_aspect_y)
 cam.data.ortho_scale=max(dx*max(1,1/aspect),dy*max(1,aspect))/.891
 cam.location=c+cameraAxes@Vector((0,0,2.12*size))
 cam.data.clip_start=max(.001,.002*size);cam.data.clip_end=max(100,8*size)
 relative=group.parent.name=='sets' or group.stem=='CellSections'
 if not any(o.type=='LIGHT'and not o.hide_render for o in s.objects):lighting(s,c,size,relative)
 if relative:
  s.view_settings.view_transform='Khronos PBR Neutral'
  s.view_settings.exposure=.54 if group.stem=='CellSections' or s.get('编号')in ['cellMap','waterCell'] else .015
 
 if not relative:
  s.view_settings.view_transform='Khronos PBR Neutral'
  s.view_settings.exposure=.36 if group.parent.name=='edition' else .39
 s.render.engine='CYCLES';s.render.film_transparent=True;s.cycles.samples=36
 s.cycles.use_denoising=True
 r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';r.filepath='//renders/'+bpy.path.clean_name(s.name)+'-'
 r.use_file_extension=True
 s['课堂材质']='网页会按课程实时补充数字、刻度、标注与动画。场景与灯光可直接编辑。'
 return dict(objects=len(obs),camera=cam.name,faces=sum(len(o.data.polygons) for o in obs),vertices=sum(len(o.data.vertices)for o in obs),size=[r.resolution_x,r.resolution_y])
def openview(old,stats):
 bpy.context.window.scene=old;bpy.context.view_layer.update()
 for t in bpy.data.texts:
  if t.filepath:t.filepath='//'+P(t.filepath).name
 for w in bpy.context.window_manager.windows:
  for area in w.screen.areas:
   if area.type!='VIEW_3D':continue
   v=area.spaces.active
   v.use_local_camera=False;v.camera=old.camera;v.overlay.show_overlays=False
   v.shading.type='SOLID';v.shading.light='STUDIO'
   v.shading.color_type='VERTEX' if any(o.type=='MESH' and len(o.data.color_attributes) for o in old.objects)else'MATERIAL'
   v.shading.show_object_outline=False;v.shading.show_cavity=False
   v.shading.background_type='VIEWPORT';v.shading.background_color=(.782,.83,.89)
   v.region_3d.view_rotation=old.camera.rotation_euler.to_quaternion()
   v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=-1 if old.render.resolution_y>old.render.resolution_x else 9
 note=bpy.data.texts.get('00 · 模型与镜头') or bpy.data.texts.new('00 · 模型与镜头')
 note.clear()
 note.write('赛博老爸 AI 教具 4.0\n\n在顶栏的场景菜单选择教具或器具组。数字键盘 0 切换相机，Home 查看全部，选定物件后用数字键盘小数点聚焦。按 F12 可渲染当前场景。材质预览或渲染模式可查看透明外壁、仪器读数和镶嵌图形。\n场景可能含可替换造型和共用器具。导出实时授课版时，网页会装配联动机构、数字、标签和动画。\n\n'+'\n'.join(stats.keys()))
