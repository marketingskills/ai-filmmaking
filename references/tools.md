# Local tools

Use the host edit project for existing edits, fractional rates, dissolves, audio, multiple layers and finishing. These small helpers handle a new straight-cut picture reel at an integer rate. They never call a generator. Run in a versioned work directory. Set `K` to this skill folder. Requires Python 3, FFmpeg with libx264, FFprobe, and Blender for staging. Tested with Blender 5.2.

## The cut

Copy `$K/assets/cut.json` into the project and replace the example. `size` is even width and height in square pixels. `frames` is the visible duration. `handles` is the extra frame count **per side** requested from production. IDs are unique, case insensitive for collision checks. Camera names match Blender objects exactly. Routes are `ai`, `blender`, `capture`, `hybrid` or `graphics`. The ai and hybrid routes need an `ai` direction. Additional shot fields such as references, take version, colour space or cue offsets carry through into the briefs.

The running sum sets global Blender frames, starting at 1 inclusive. The first shot of 19 frames spans 1–19. The next starts at 20, or time 19/fps. For a cue at offset 5, use Blender frame start + 5. Change durations in the cut and regenerate dependent timings. Markers do not retime keyframes automatically.

```bash
K="${CODEX_HOME:-$HOME/.codex}/skills/ai-filmmaking"
python3 "$K/scripts/film.py" plan cut.json plan-v01
```

Read schedule.csv and the per-shot brief.json. For new blocking, use the generated global ranges to place keys. A graphics or capture shot can use a camera facing a temporary stand-in screen. For repeated locations reuse the set and multiple cameras.

## Blender

Open a trusted authored scene in a fresh background session, set the intended active 3D scene, and give every run a new output directory. Alternatively replace `-b layout.blend` with `-b --factory-startup -P layout.py` for a script creating the set, animation, lighting and cameras. Check shaders, fonts, linked media and any compositor output paths first. Blender may write File Output nodes to their own paths.

```bash
blender -b layout.blend --python-exit-code 1 -P "$K/scripts/stage.py" -- cut.json boards-v01 --render boards --scale 50
python3 "$K/scripts/film.py" plan cut.json handoff-v01 --frames boards-v01/frames
blender -b layout.blend --python-exit-code 1 -P "$K/scripts/stage.py" -- cut.json reel-v01 --render movie
python3 "$K/scripts/film.py" review cut.json preview-v01.mp4 --frames reel-v01/frames
```

`stage.py` replaces camera markers in the new stage.blend, preserves non-camera markers, disables sequencer and border rendering, sets timing and PNG RGB output, and keeps the existing render engine and view transform. `--render none` saves just the stage. `boards` samples first, lower middle and last visible frames. `movie` renders all visible frames as global six-digit PNGs. `--shot D020` restricts rendered images. `--samples 4` optionally overrides Cycles samples. Scaled boards are for planning. Render at 100% of the declared size for review. The board frames sit inside the cut. For handled AI generation, author additional poses outside the cut if needed. The script does not extrapolate motion, bake simulations or produce EXR passes.

## Swap and verify

Keep only the chosen versions in a new selects directory, named exactly `ID.mp4`. Use unrotated square-pixel CFR at the cut rate and size. Provide the exact visible length or that length plus both handles. Longer takes must be consciously slipped and trimmed first. For the sample cut, D010 accepts 19 or 31 frames. The latter uses source frames 7–25 inclusive.

```bash
python3 "$K/scripts/film.py" review cut.json mixed-v02.mp4 --frames reel-v01/frames --takes selects-v02
python3 "$K/scripts/film.py" review cut.json selects-v03.mp4 --takes selects-v03
```

Selects take priority. With `--frames` missing selects use the corresponding PNG range and are logged. Omit `--frames` to fail on missing selects. Check the log for unintended fallbacks. Each command requires fresh output. Save the cut and take list with the review. The preview is silent 8-bit H.264. Mixed transfer functions, HDR conversion, audio sync and final colour decisions belong in the finishing timeline. Use the high-quality source plates there.
