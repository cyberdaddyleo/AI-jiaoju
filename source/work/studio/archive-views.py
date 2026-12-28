"""Optional packaging pass. Frame every editable scene without changing its geometry.
From work/studio run Blender in background with -P archive-views.py -- /path/to/new/folder.
A second optional argument is a space-separated list of individual file stems.
"""
from pathlib import Path as P
import os,sys,math,bpy,json,numpy as np
from mathutils import Vector
root=P(__file__).resolve().parent
sys.path.insert(0,str(root))
pose_dir=P(os.environ.get('VIEW_DATA',root/'qa'/'poses'))
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
dest=P(args[0]).expanduser().resolve() if args else root/'qa'/'framed'
dest.mkdir(parents=True,exist_ok=True)
def location(name):
 return root/(name+'.blend')
files=sorted((root/'edition').glob('*.blend'))
files+=[location(s) for s in [
 'art/ClassroomGallery','human/ReadingWorlds','human/SceneEnglish','human/DraftingInstruments','human/Mathematics',
 'life/Biometry','life/Cardiac','life/CellSections','life/LifeAtlas','life/Meadow','life/NaturalHistory','life/RegionalAtlas',
 'physical/ChemistryApparatus','physical/ClassroomInstruments','physical/ScienceApparatus','physical/balance']]
if len(args)>1:files=[p for p in files if p.stem in args[1:]]
assert files and dest!=root
from edition.salon import shape, openview
def stage(src):
 out=dest/src.relative_to(root)
 if src.resolve()==out.resolve():raise ValueError('Write into a different folder')
 out.parent.mkdir(parents=True,exist_ok=True)
 bpy.ops.wm.open_mainfile(filepath=str(src),load_ui=True,use_scripts=False)
 bpy.context.preferences.filepaths.save_version=0
 bpy.data.use_autopack=False
 old=bpy.context.scene
 stats={}
 for image in bpy.data.images:
  if image.packed_file and image.source=='FILE':
   image.filepath_raw='//'+P(image.filepath).name
   for item in image.packed_files:item.filepath=image.filepath_raw
 for scene in bpy.data.scenes:
  bpy.context.window.scene=scene;bpy.context.view_layer.update()
  stats[scene.name]=shape(scene,src,pose_dir)
 if src.stem=='CellSections':old=bpy.data.scenes.get('plant')or old
 if src.stem=='ReadingWorlds':old=next((z for z in bpy.data.scenes if '桃花源' in z.name),old)
 if src.stem=='Landforms':old=next((z for z in bpy.data.scenes if 'volcanoCut' in z.name),old)
 if src.stem=='ComparativeAnatomy':old=next((z for z in bpy.data.scenes if 'heartRooms'in z.name),old)
 openview(old,stats)
 assert 'FINISHED' in bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True,relative_remap=False)
 print('STAGED',out.name,len(stats),flush=True)
 return stats
report={}
for file in files:
 report[str(file.relative_to(root))]=stage(file)
(dest/'camera-index.json').write_text(json.dumps(report,ensure_ascii=False,indent=1))
print('DONE',len(report),sum(len(row)for row in report.values()))
