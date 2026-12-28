"""Blender utility for rendering a chosen classroom assembly from the source kit.

From the source directory, for example:
blender -b -t 4 --factory-startup --disable-autoexec --python-exit-code 1 -P render-lesson.py -- bio-cellMap zh-peach
Use -- --list for the locator and -- --all for all assemblies. Does not save over the source.
"""
import argparse
from pathlib import Path
import os, json, sys, time
import bpy

root = Path(__file__).resolve().parent
names = {'语文': 'zh', '英语': 'en', '物理': 'phy', '数学': 'math',
         '地理': 'geo', '生物': 'bio', '化学': 'chem'}
index = json.loads((root / '模型定位表.json').read_text(encoding='utf-8'))
rows = {names[item['subject']] + '-' + item['id']: item for item in index}
parser = argparse.ArgumentParser(description='从 Blender 工程生成透明底教具图')
parser.add_argument('names', nargs='*', help='学科代号-教具编号，如 bio-cellMap')
parser.add_argument('--list', action='store_true', help='列出教具编号与名称')
parser.add_argument('--all', action='store_true', help='渲染全部场景')
parser.add_argument('--width', type=int, default=1280)
parser.add_argument('--samples', type=int, default=24)
parser.add_argument('--output', type=Path, default=root / '渲染结果')
parser.add_argument('--replace', action='store_true', help='覆盖同名图片')
args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [])
if args.width < 128 or args.width > 16384 or args.samples < 1:
    parser.error('请使用 128 到 16384 之间的像素宽度和正采样数。')
if args.list:
    for name, row in rows.items():
        print(f"{name}\t{row['title']}\t{row['src']}\t{row['stage']}")
    choices = []
elif args.all:
    choices = list(rows)
elif not args.names:
    parser.print_help()
    choices = []
else:
    missed = [key for key in args.names if key not in rows]
    if missed:
        parser.error('找不到对应教具，请查看 --list。' + ' '.join(missed))
    choices = list(dict.fromkeys(args.names))
folder = args.output.expanduser().resolve()
if choices:
    folder.mkdir(parents=True, exist_ok=True)
opened = None
count = 0
for key in sorted(choices, key=lambda k: (rows[k]['src'], rows[k]['stage'])):
    row = rows[key]
    file = (root / row['src']).resolve()
    if not file.is_relative_to(root) or file.suffix != '.blend':
        raise ValueError(row['src'])
    dest = folder / (key + '.png')
    if dest.exists() and not args.replace:
        print('已有图像，跳过', key)
        continue
    if file != opened:
        bpy.ops.wm.open_mainfile(filepath=str(file), load_ui=False, use_scripts=False)
        opened = file
    start = time.time()
    scene = bpy.data.scenes[row['stage']]
    bpy.context.window.scene = scene
    settings = scene.render
    ratio = settings.resolution_y / settings.resolution_x
    settings.resolution_percentage = 100
    settings.resolution_x = args.width
    settings.resolution_y = round(args.width * ratio)
    scene.cycles.device = 'CPU'
    scene.cycles.samples = args.samples
    scene.cycles.use_denoising = True
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_min_samples = min(6, args.samples)
    scene.cycles.adaptive_threshold = .043
    scene.cycles.max_bounces = 6
    scene.cycles.glossy_bounces = 3
    scene.cycles.diffuse_bounces = 2
    settings.image_settings.file_format = 'PNG'
    settings.image_settings.color_mode = 'RGBA'
    settings.image_settings.color_depth = '8'
    settings.image_settings.compression = 43
    settings.film_transparent = True
    pending = dest.with_name('.' + key + '.' + str(os.getpid()) + '.png')
    settings.filepath = str(pending)
    bpy.ops.render.render(write_still=True, scene=scene.name)
    if not pending.exists() or pending.stat().st_size < 256:
        raise RuntimeError(key)
    pending.replace(dest)
    count += 1
    print(key, row['title'], str(dest), round(time.time() - start, 1), 's', flush=True)
if choices:
    print('完成', count, '张。')

