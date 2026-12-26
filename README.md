# AI Filmmaking

An agent skill for directing a short film or commercial from a brief through the final edit. Build the first cut in Blender, then decide which shots to generate, render, capture or composite.

```bash
npx skills add marketingskills/ai-filmmaking
```

Try this prompt with a skills-compatible agent.

> Use $ai-filmmaking to develop three ways to reveal a product in 15 seconds. Choose the most legible idea, block the hardest transition in Blender and make a timed preview. Give me the shot list, the risks and a fallback for every AI shot.

## Try the included example

[First Light](assets/cut.json) cuts from a moving needle to the full tachometer. Both cameras share the same 3D animation. The example uses Blender for both shots. It runs locally with Python 3, Blender, FFmpeg with libx264 and FFprobe. The scene was tested with Blender 5.2.

Run these commands from a fresh clone of this repository, with the tools on your PATH.

```bash
blender -b --factory-startup --python-exit-code 1 -P assets/dial.py -P scripts/stage.py -- assets/cut.json reel --render movie --samples 5
python3 scripts/film.py plan assets/cut.json handoff --frames reel/frames
python3 scripts/film.py review assets/cut.json preview.mp4 --frames reel/frames
```

Open `preview.mp4` for the silent three-second cut or `reel/stage.blend` for the editable scene. Scrub frames 19 and 20 to check the needle through the cut. The handoff folder contains a schedule, shot briefs and reference frames. Choose new output names for subsequent versions.

## Workflow

- [Development](references/direction.md) covers the premise, treatment, script and shot breakdown.
- [Production](references/production.md) covers camera tests, continuity, AI take direction and Blender finishing.
- [Local tools](references/tools.md) describes the cut format, render options and frame-accurate shot replacement.
- [Post-production](references/post.md) covers editorial, sound, grading and delivery checks.
- [Film school exercises](references/study.md) pair craft decisions with readings and practical tests.

The scripts make a silent, straight-cut review at an integer frame rate. AI video generation requires your chosen provider. Use your editing software for sound, layered effects and delivery masters.
