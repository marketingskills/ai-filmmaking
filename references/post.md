# Edit, sound, finish and learn

## Cut against the dramatic question

Build the first assembly with stable shot IDs. Keep a dated version before any structural change. In a Blender Video Sequence Editor or external NLE, keep a muted source or previz track, selected shots, graphics, dialogue, effects, ambience and any score independently replaceable. Preserve source timecode and native files. Mark temp material in the timeline and review notes. Keep a clean export separate from any labelled review.

Do three viewings when possible.

1. Picture only. Write down what the viewer can infer, where their eye lands and the first frame that supplies each fact. Remove a redundant shot or caption. Compare how an earlier or later cut changes agency or suspense.
2. Sound only. Locate changes of place, foreground action, competing information and intentional silence. Check intelligibility on small speakers. Does an offscreen sound introduce information too early?
3. Combined at normal speed. Judge cause and effect, emotional rhythm and breathing room. Watch the uncertain join with at least the adjacent beats. Check the first and last frame of every replacement, plus event frames. If full playback or listening is unavailable, state the sampled coverage and residual risk.

Use a roll to move a cut without moving the sequence end. Use a slip to find a stronger performance inside a fixed duration. Ripple only when downstream timings can move, then update cues and deliverables. For overlapping transitions keep enough source handles. Avoid covering a geography problem with a dissolve. Try holding on the listener, re-establishing the room or showing a directional change within a shot.

## Sound as story

Make a cue sheet early. For each event note global frame, diegetic source, perspective, onset, peak, tail, intended meaning, temporary or final status and asset origin. Put the start of a recognisable sound before the picture to motivate looking, or let its tail carry over the next image to sustain memory. Pin percussive contact to the physical event and judge the result at speed. A repeated sound can link years even when the location changes.

Build around dialogue or the most important story sound. Fill unintended gaps with matching room tone, carry perspective through cuts and fade clip boundaries. Remove competing layers before increasing level. Keep any music, effects and voice separate. Check mono compatibility, intelligibility, peaks and integrated loudness against the actual delivery spec. Keep a full mix and appropriate stems. No delivery spec means report measurements and assumptions.

## Conform and grade

- Reconnect high-resolution plates by ID, version, source in and out, rate and frame count. Verify handles, first content frame and sync. Normalize variable-rate footage intentionally before exact frame replacements. Check rotation, pixel aspect and crop.
- Identify input transforms for each source. A Blender display-referred PNG and scene-linear EXR require different treatment. Apply one working-to-display transform. Check alpha edges and colour under the actual delivery transform. Match exposure, neutrals, skin or hero prop and contrast before adding a look. Use waveform for luminance, parade for channel balance and vectorscope for chroma. Review cuts in sequence and inspect dark gradients, flicker and compression.
- Confirm claims, consent, asset rights and released brand art in context. Replace illustrative UI or qualify it. Review captions and safe areas in each crop. For a vertical version move attention deliberately and reframe from 3D where the original crop loses an action.

## Deliver and diagnose

Use the requested mastering spec. Retain the edit, source map, plates and master separately from the shareable encode. For a web review with no further constraints, H.264 MP4 with AAC when sound exists is a practical option. Run on the actual exported file.

```bash
ffprobe -v error -count_frames -show_entries stream=codec_type,codec_name,width,height,avg_frame_rate,nb_read_frames,sample_rate,channels,color_space,color_transfer:format=duration -of json export.mp4
ffmpeg -v error -xerror -i export.mp4 -map 0:v:0 -map '0:a?' -f null -
# For a file with sound
ffmpeg -hide_banner -i export.mp4 -vn -af ebur128=peak=true -f null -
```

Compare decoded count and expected running time. Check for frozen tails, black or duplicate frames, missing audio and sync drift at both ends. Distinguish intentional holds from broken animation. Look at transitions, titles and final frame at delivery resolution. Provide a clear list of unfinished shots and outstanding checks.

For critique use the exact shot or time, observed fault, effect on comprehension, smallest useful change and a way to verify it. Ask a fresh viewer “Who made the decision?” or “What happened to the key?” before explaining the intended meaning. Record actual responses separately from predictions.
