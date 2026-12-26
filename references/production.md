# Blender previz and shot production

## Block the question

Make an editable 3D scene. Reuse an existing scene and camera rig when available. Put environment, cast, props, lights and cameras in named collections. Establish units and scale with something known, such as a door opening. Keep world coordinates stable. Give each interacting prop a pivot at its hinge, grip or axle. Animate contact, weight transfer, hold and release. A proxy hand can be simple but its contact point must be accurate. Bake or cache simulations before testing discontinuous frames.

Start with inexpensive geometry and reveal one uncertainty at a time.

| Question | Cheap comparison | Evidence |
|---|---|---|
| Can we see who acts first? | Hold blocking fixed, shift the camera sideways | Occlusion order and gaze targets at contact |
| Does the perspective feel intimate? | Compare two camera distances, matching subject size by adjusting lens | Relative size of near hand, face and background |
| Is the move motivated? | Locked camera against a push starting on a decision | The move reveals information or changes proximity at the right moment |
| Will an object match across a cut? | Side-by-side outgoing and incoming frames plus a short loop | Screen position, apparent velocity, phase, scale and orientation |
| Does it read without the caption? | Muted animatic without editorial labels | Visible cause, action, result and a beat to register each |
| Does the lighting describe form? | Change source size at comparable exposure, then position | Shadow edge, shape of reflection, subject separation |

Record sensor fit and size, lens, transform, focus target, aperture where relevant, shutter, aspect and gate crop. A lens change at a fixed camera changes framing. Moving the camera changes perspective. For motion keep the axis, easing, start and stop frames and an object of attention. Inspect the move at speed and in the delivery crop. For dialogue, rough in the voice and block listening as carefully as speech.

Save the low-cost cut, judge it, and version changes. Lock the decisions that worked, such as contact timing or silhouette. Keep other properties free, such as fabric texture. Mark which frames are reference only. Blockout geometry passed directly to an image-to-video model can preserve the blockout look.

## Choose a method for each layer

| Need | First test | If it fails |
|---|---|---|
| Exact mechanism, repeated camera, type on a dial or controlled parallax | Render the important geometry in Blender | Isolate the moving element, simplify the lighting or capture a practical insert |
| Specific expression or organic environmental movement | Short AI performance with one clear action and an approved look frame | Change staging, capture the performance, or split the interaction |
| Product state, legible UI, real event | Cleared screen recording, source art or verified capture | Label as illustrative until independently verified |
| Exact silhouette and atmospheric texture | Blender foreground, generated or captured environment | Use a locked view, separate matte or replace the background in 3D |
| Text, diagram or logo | Authored graphics, tracked onto the plane if needed | Keep a separate clean plate for re-layout |

## AI take procedure

1. Inspect available tools and check support for reference images, start or end frames, motion input, duration, crop, data handling and output rate. Do not promise control signals a model cannot use. Work locally on the rest if the chosen provider is unavailable.
2. Separate spatial guidance from appearance. Render a clean unlabelled composition, a motion preview and any essential pose frames. Create or obtain a finished-looking reference for identity and material. Align it to the camera before animation. Only send inputs relevant to the specific control. Keep the shot ID and burn-ins off the clean inputs.
3. For image-to-video, describe the movement, direction, camera behaviour, timing and settling pose. For text-only add subject, setting, composition and light. For video-guided work define what is allowed to change and compare the result against the proxy at the same frames. For paired endpoint generation inspect the path between them for transformations and impossible contacts.
4. Specify visible frames and handles. If the tool offers fixed lengths, choose sufficient duration for the action plus trim room and record the actual usable source range. A desired frame number in the prompt is a target to verify. Align contact in editorial.
5. Produce a small comparison, changing one variable at a time. Log ID, take, tool/model version if known, inputs, exact prompt, settings, seed if exposed, native format, cost, usable range, defects and decision. Seeds alone cannot carry identity. Check the first, event and last frames against the previous and next shot. Inspect intervening frames for swimming edges, identity drift, extra movement, anatomy, contact and text.
6. If the same critical failure survives a targeted revision, compare a different method before more rerolls. Preserve an expressive performance with a local repair if its movement and identity hold. Replace an impossible action at source.

**Example motion direction for a locked portrait**
“Her eyes move left towards the sound. She holds her breath, then lets the corners of her mouth rise as she recognises it. Her head stays almost still. The camera holds. Leave a quiet beat at the end.”

The shot works if recognition follows the cue. A technically beautiful take that smiles first changes the scene. Slip it, change the cue if the story allows, or reject it.

## When Blender supplies final pixels

Promote the working camera and animation into a fresh version. Replace proxies with assets of the right silhouette and surface scale. Check edges in grazing light, contact shadows, reflections, deformation, intersections and the background at the intended resolution. Place the key for form and motivated direction, use fill to decide what stays visible, and add separation only where needed. View specular paths through the whole move.

Choose a renderer by a representative moving test. Check noise, temporal stability, motion blur, focus and time per frame in both a quiet and a difficult section. Save frame sequences for restart. When compositing, agree on colour management and premultiplication first. Use scene-linear EXR where the pipeline supports it. Request only useful outputs, for example RGBA beauty, a clean plate, object mattes, shadow catcher and depth. Inspect actual pass data. Depth discontinuities and defocused edges may need separate mattes. Reapply lens distortion, defocus and grain coherently after integration. Check the final result over light and dark backgrounds.

For AI plus Blender, compare landmarks and silhouettes against the 3D frame before relying on its mattes. If generation changed perspective or timing, track or rotoscope the returned shot, constrain the generation to a smaller region, or restore the exact Blender layer. A proxy matte rarely fits a freely regenerated subject pixel for pixel.
