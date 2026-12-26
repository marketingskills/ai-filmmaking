---
name: ai-filmmaking
description: Develop and direct AI-assisted films, ads and short narrative sequences from ideation through pre-production, Blender previz, AI or Blender shot production, editorial, sound and delivery. Use for treatments, shot design, animatics, generation handoffs, mixed filming methods, replacing shots or critiquing a cut. For a standalone 3D modelling task or a purely technical render issue, use the relevant specialist workflow.
---

# AI filmmaking

Treat the cut as the place to make creative decisions. Blender supplies editable geography, performance timing and cameras. Choose what supplies the finished pixels shot by shot.

Start at the requested stage. Preserve the current script, visual decisions, frame rate, delivery format, locked timings, versions and actual approvals. Inspect the latest cut and relevant project files before revising. Distinguish the editorial timeline from any shorter list of sets or source clips. Keep the existing project buildable. If the task is end to end, keep working through the stages below within the available means. A review point is a test you can run, not an automatic pause for permission.

## 1. Find the film

Use [development and direction](references/direction.md) for ideas, scripts, boards and breakdowns. Determine what the viewer believes at the start, what they witness and what changes. Identify the image or sound that earns the change. For an open brief, try different dramatic mechanisms and choose one by audience clarity, distinctiveness and feasibility. Respect a route the user already chose.

Write a physical treatment, then a short playable script and timed beats. Separate what happens on screen from production notes. For a commercial, identify what the product must visibly do and what evidence exists. For nonfiction, distinguish observation, reconstruction and invention.

## 2. Make a cut before spending on finishes

- Break the script into cast, props, environments, actions, dialogue, sound, captures, effects and dependencies. Establish visual continuity across shots. Use the existing commercial-visual-references skill for a commercial reference pull where available.
- Give each edit event a stable ID. Record the dramatic job, incoming and outgoing state, duration, camera, action, sound cue, method, main failure test and fallback. Keep the project's timeline format if it works. Otherwise adapt [cut.json](assets/cut.json). It is a filled two-shot example.
- Read [Blender and shot production](references/production.md). Block real 3D positions, occlusion and contacts. Compare cameras on the same action. Cut a moving previz at playback speed, including scratch dialogue or cue timings when sound carries meaning. Check the hardest cut before detailing the set. Keep a versioned decision on what to preserve or revise.
- [Local tools](references/tools.md) covers the optional schedule, camera markers, render and replacement scripts. The scripts need a scene with authored cameras. Build or adapt that scene when the user requests previz.

## 3. Produce the shots

Choose Blender, AI, capture, graphics or a composite for each shot. Preserve exact identity, contacts, product geometry, readable information and edit timing where they matter. Run the riskiest representative test first. When a generation tool is available, use only its actual input controls. Compare takes in the cut. Protect the original plates. When generation is unavailable, supply the usable reference frames, prompts, lengths and acceptance tests, and identify the remaining proxies. If Blender can finish the job within scope, use it.

For complex Blender rendering apply the available blender-production skill. Use measured short tests before committing resources. Keep remote services, provider uploads, spend and publication within the user's authorization.

## 4. Finish and review

Use [post-production](references/post.md) for the assembly, sound edit, colour, delivery and critique. Keep shot IDs through replacement. Play into and out of each change. Inspect decoded output, including sound where applicable. When review was limited to samples, say so.

Deliver what the user asked for with paths to the current playable cut, editable sources and handoff where relevant. Identify actual generated, rendered, captured and provisional elements, material assumptions, outstanding defects and the next decision if one remains. Never promote a temp asset by renaming it.

## Learn from the work

Use [film school exercises and sources](references/study.md) for craft questions, alternatives, teaching or diagnosing why a cut fails. For each new discovery, record the observation, change and outcome in the project. Carry a lesson into the next shoot only when it applies.
