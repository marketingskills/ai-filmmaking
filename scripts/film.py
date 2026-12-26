"""Small frame-accurate edit helper for AI filmmaking. Python 3 + FFmpeg."""
import argparse
import json
from pathlib import Path
import re
import subprocess
from fractions import Fraction


def read_cut(path):
    doc = json.loads(path.read_text())
    def natural(n):
        return type(n) is int and n > 0
    if not natural(doc['fps']) or not 1 <= doc['fps'] <= 120:
        raise ValueError('Use an integer rate from 1 to 120 fps')
    if len(doc['size']) != 2 or not all(natural(x) and x % 2 == 0 for x in doc['size']):
        raise ValueError('Expected even positive width and height')
    if type(doc['handles']) is not int or doc['handles'] < 0:
        raise ValueError('Handles must be a nonnegative frame count per side')
    shots, ids, start = [], set(), 1
    for sh in doc['shots']:
        key = sh['id']
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]*', key) or key.lower() in ids:
            raise ValueError(f'Unsafe or repeated shot ID {key}')
        ids.add(key.lower())
        if not natural(sh['frames']) or sh['route'] not in ('ai','blender','capture','hybrid','graphics'):
            raise ValueError(f'Invalid frames or route for {key}')
        for field in ('camera','action','beat','entry','exit','sound','test','fallback'):
            if not isinstance(sh.get(field), str) or not sh[field].strip():
                raise ValueError(f'{key} needs {field}')
        if sh['route'] in ('hybrid','ai') and not sh.get('ai','').strip():
            raise ValueError(f'{key} needs an AI direction')
        end = start + sh['frames'] - 1
        shots.append(dict(sh, start=start, end=end))
        start = end + 1
    if not shots or not doc['continuity'].strip() or not doc['title'].strip():
        raise ValueError('Missing shots, title or continuity')
    return doc, shots


def packet(doc, shots, out, frames):
    import csv
    import shutil
    out.mkdir(parents=True, exist_ok=False)
    with (out / 'schedule.csv').open('w', newline='') as fp:
        rows = csv.writer(fp)
        rows.writerow(['id','start_1','end_1','frames','with_handles','camera','route','beat','sound'])
        for sh in shots:
            key, lo, hi = sh['id'], sh['start'], sh['end']
            duration = sh['frames'] + 2 * doc['handles']
            rows.writerow([key,lo,hi,sh['frames'],duration,sh['camera'],sh['route'],sh['beat'],sh['sound']])
            dest = out / key
            dest.mkdir()
            labels = {'first':lo,'middle':(lo+hi)//2,'last':hi}
            data = {k:v for k,v in doc.items() if k != 'shots'}
            data.update(shot=sh, request_frames=duration, board_frames=labels)
            (dest/'brief.json').write_text(json.dumps(data, indent=2, ensure_ascii=False)+'\n')
            if frames:
                for name, f in labels.items():
                    shutil.copyfile(frames / f'{f:06d}.png', dest / (name+'.png'))


def inspect(path, doc):
    data = json.loads(subprocess.check_output([
        'ffprobe','-v','error','-select_streams','v:0','-show_entries',
        'stream=width,height,time_base,avg_frame_rate,sample_aspect_ratio:frame=best_effort_timestamp',
        '-of','json',str(path)]))
    stream = data['streams'][0]
    pts = [int(f['best_effort_timestamp']) for f in data['frames']]
    fps = doc['fps']
    if ([stream['width'],stream['height']] != doc['size']
            or stream.get('sample_aspect_ratio','1:1') not in ('1:1','N/A')
            or Fraction(stream['avg_frame_rate']) != fps or not pts):
        raise ValueError(f'{path} needs square pixels, {doc["size"]} at {fps} fps')
    unit = Fraction(stream['time_base'])
    if any((t-pts[0])*unit*fps != i for i,t in enumerate(pts)):
        raise ValueError(f'{path} has irregular timestamps. Conform it first.')
    return len(pts)


def assemble(doc, shots, out, frames, takes):
    if out.suffix.lower() != '.mp4' or out.exists():
        raise ValueError('Choose a new .mp4 output')
    if takes and not takes.is_dir():
        raise ValueError(f'Missing selects folder {takes}')
    if takes:
        extra = {p.name for p in takes.glob('*.mp4')} - {s['id']+'.mp4' for s in shots}
        if extra:
            raise ValueError(f'Unknown takes {extra}')
    cmd = ['ffmpeg','-nostdin','-v','error','-xerror','-n']
    filters = []
    rate = str(doc['fps'])
    for i,sh in enumerate(shots):
        key, count = sh['id'], sh['frames']
        take = takes / (key+'.mp4') if takes else None
        offset = 0
        if take and take.is_file():
            n = inspect(take, doc)
            if n == count + 2 * doc['handles']:
                offset = doc['handles']
            elif n != count:
                raise ValueError(f'{key} has {n} frames. Need {count} or {count+2*doc["handles"]}.')
            cmd += ['-i',str(take)]
            print(key, take, 'skip', offset)
        elif frames:
            import struct
            for f in range(sh['start'], sh['end']+1):
                file = frames / f'{f:06d}.png'
                with file.open('rb') as fp:
                    head = fp.read(24)
                if head[:8] != b'\x89PNG\r\n\x1a\n' or len(head) != 24:
                    raise ValueError(f'Bad PNG {file}')
                wh = list(struct.unpack('>II', head[16:24]))
                if wh != doc['size']:
                    raise ValueError(f'{file} is {wh}, expected {doc["size"]}')
            cmd += ['-framerate',rate,'-start_number',str(sh['start']),'-start_number_range','1',
                    '-i',str(frames/'%06d.png')]
            print(key, 'PNG fallback', sh['start'], sh['end'])
        else:
            raise ValueError(f'No select for {key} and no fallback reel supplied')
        filters.append(f'[{i}:v:0]trim=start_frame={offset}:end_frame={offset+count},'
                       f'setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v{i}]')
    labels = ''.join(f'[v{i}]' for i in range(len(shots)))
    filters.append(f'{labels}concat=n={len(shots)}:v=1:a=0[cut]')
    out.parent.mkdir(parents=True,exist_ok=True)
    subprocess.run(cmd+['-filter_complex',';'.join(filters),'-map','[cut]','-an',
                         '-r',rate,'-c:v','libx264','-crf','15','-movflags','+faststart',str(out)], check=True)
    if inspect(out,doc) != shots[-1]['end']:
        raise ValueError('Review export failed frame count check')
    print('Verified silent review',out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['plan','review'])
    parser.add_argument('cut',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--frames',type=Path,help='global Blender PNG sequence')
    parser.add_argument('--takes',type=Path,help='folder of selected ID.mp4 clips')
    a = parser.parse_args()
    doc, shots = read_cut(a.cut)
    print(doc['title'], shots[-1]['end'], 'frames at', doc['fps'], 'fps')
    if a.mode == 'plan':
        if a.takes:
            parser.error('--takes is for review')
        packet(doc, shots, a.output, a.frames)
    else:
        assemble(doc, shots, a.output, a.frames, a.takes)


if __name__ == '__main__':
    main()
