"""Run inside Blender on an authored 3D scene. See references/tools.md."""
import argparse
import sys
from pathlib import Path
import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from film import read_cut

p = argparse.ArgumentParser()
p.add_argument('cut', type=Path)
p.add_argument('output', type=Path)
p.add_argument('--render', choices=['boards', 'movie', 'none'], default='boards')
p.add_argument('--shot')
p.add_argument('--scale', type=int, default=100)
p.add_argument('--samples', type=int)
a = p.parse_args(sys.argv[sys.argv.index('--') + 1:])
doc, shots = read_cut(a.cut)
s = bpy.context.scene
cams = {}
for sh in shots:
    obj = s.objects.get(sh['camera'])
    if not obj or obj.type != 'CAMERA':
        p.error('Missing camera ' + sh['camera'])
    cams[sh['id']] = obj
if a.shot and a.shot not in cams:
    p.error('Unknown shot')
if not 1 <= a.scale <= 100 or (a.samples is not None and a.samples < 1):
    p.error('Use scale 1..100 and positive samples')
out = a.output.resolve()
out.mkdir(parents=True, exist_ok=False)
r = s.render
r.resolution_x, r.resolution_y = doc['size']
r.resolution_percentage = a.scale
r.fps, r.fps_base = doc['fps'], 1.0
r.pixel_aspect_x = r.pixel_aspect_y = 1.0
r.use_sequencer = False
r.use_border = False
r.image_settings.file_format = 'PNG'
r.image_settings.color_mode = 'RGB'
r.filepath = '//frames/'
if a.samples:
    if r.engine != 'CYCLES':
        p.error('--samples requires Cycles')
    s.cycles.samples = a.samples
s.frame_start, s.frame_end = 1, shots[-1]['end']
for m in list(s.timeline_markers):
    if m.camera:
        s.timeline_markers.remove(m)
for sh in shots:
    m = s.timeline_markers.new(sh['id'], frame=sh['start'])
    m.camera = cams[sh['id']]
s.frame_set(1)
s.camera = cams[shots[0]['id']]
bpy.ops.wm.save_as_mainfile(filepath=str(out / 'stage.blend'), relative_remap=True)
if a.render != 'none':
    for sh in shots:
        if a.shot and sh['id'] != a.shot:
            continue
        lo, hi = sh['start'], sh['end']
        frames = range(lo, hi+1) if a.render == 'movie' else sorted({lo, (lo+hi)//2, hi})
        for f in frames:
            s.frame_set(f)
            if s.camera != cams[sh['id']]:
                raise RuntimeError(f'Wrong active camera at {f}')
            r.filepath = str(out / 'frames' / f'{f:06d}.png')
            bpy.ops.render.render(write_still=True)
