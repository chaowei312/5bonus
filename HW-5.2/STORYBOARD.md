# Storyboard — *The Lighthouse Keeper's Calculus*

Six shots. Each shot has a **base-image prompt** (for Midjourney / SDXL /
Flux), a **video-motion prompt** (for Runway Gen-4, Luma Ray 2, Kling, etc.),
and a **manual-control note** describing what you do *outside* the model.

> A consistent style preamble goes at the start of every prompt:
>
> > *Hand-cut papercraft seascape on textured navy paper, deep paper layers
> > with warm-paper tan and ember-orange accents, faint glass-thin etched
> > constellations in brass gold, subtle paper grain, soft directional moonlight,
> > cinematic 16:9, rich shadows, no text.*

---

## Shot 1 · 0.0 – 4.0 s · Wide seascape establishing shot

* **Base-image prompt:**
  *…wide cinematic shot of a paper-craft lighthouse on a cliff, layered paper
  ocean waves, distant paper horizon, a thin gold beam sweeping out into the
  night, two-thirds composition, lighthouse on right third, low key lighting,
  no characters, no text.*
* **Video-motion prompt:** very slow rightward camera dolly, lighthouse beam
  rotates 30° clockwise, paper waves drift left to right at 2px/frame.
* **Manual control:** paint a *static mask* over the lighthouse silhouette so
  it doesn't morph; let only the beam and waves move.

## Shot 2 · 4.0 – 8.0 s · Boat enters

* **Base-image prompt:**
  *…same scene as shot 1; a small paper-craft sailboat enters from the right
  with a glowing ember-orange paper sail, cutting through layered waves,
  cinematic 16:9, low key.*
* **Video-motion prompt:** boat travels right-to-left along a gentle arc, sail
  flutters subtly, water ripples behind.
* **Manual control:**
  * **Motion-brush** the boat's hull along your hand-drawn arc.
  * In post (After Effects / Resolve), keyframe a small glowing dot
    that follows the boat's bow — this is the "position" indicator.

## Shot 3 · 8.0 – 13.0 s · Tangent slope appears

* **Base-image prompt:** same scene; a single fine gold "etched glass" line
  attaches to the boat's bow at a tangent, stretching forward. *(Generate
  this without the line — you will composite it in post.)*
* **Video-motion prompt:** boat continues its arc; foreground waves remain
  gentle.
* **Manual control:** in your editor, draw a 1-pt brass-gold line and
  parent it to the position dot's transform; rotate it frame-by-frame to
  stay tangent to the path. *This is your second motion-brush moment.*
  Add the math overlay `derivative = dx/dt` on a separate layer.

## Shot 4 · 13.0 – 17.5 s · Zoom-in to a straight segment

* **Base-image prompt:**
  *…extreme close-up of paper-craft ocean surface, two paper waves with a
  thin gold tangent line stretching between two glowing dots labeled
  conceptually "x(t)" and "x(t+Δt)", warm paper grain, no text.*
* **Video-motion prompt:** continuous zoom-in (~150 % over 4.5 s), the curve
  flattens into a straight segment, dots stay anchored to the line ends.
* **Manual control:** keyframe the zoom yourself in the editor (don't rely
  on the model's "camera move" prompt — it drifts). Mask the two dots
  manually so they don't smear.

## Shot 5 · 17.5 – 21.5 s · Δ shrinks toward zero

* **Base-image prompt:** same close-up as shot 4 — generate as a still.
* **Video-motion prompt:** **none — this shot is editor-driven.** Use the
  shot-4 still as the plate.
* **Manual control:** Δx and Δt labels are typed in the editor. Animate:
  * the two dots sliding toward each other,
  * the gold tangent line rotating to match,
  * the labels' numerators/denominators scaling 1.0 → 0.4 over 3.5 s,
  * a final morph of the formula into `lim_(Δt→0) Δx/Δt`.

## Shot 6 · 21.5 – 25.0 s · Pull back, keeper and child

* **Base-image prompt:**
  *…wide papercraft shot from inside the lighthouse window: silhouettes of
  a tall keeper and a small child watching a sailboat dock, soft warm orange
  glow from a lantern, paper waves below, cinematic 16:9, no text, no faces
  visible.*
* **Video-motion prompt:** very slow pull-back, lantern flame flickers, paper
  curtains gently sway.
* **Manual control:** crossfade the math overlay out to 0 over the last 1.0 s;
  composite the line "the slope of a moment" centered on the lantern, then
  fade to black.

---

## Asset list (what to render before editing)

| File                      | Source              | Length | Notes                                       |
|---------------------------|---------------------|--------|---------------------------------------------|
| `shot_1.mp4`              | image-to-video      | 4.0 s  | static mask on lighthouse                   |
| `shot_2.mp4`              | image-to-video      | 4.0 s  | motion-brush boat path                      |
| `shot_3.mp4`              | image-to-video      | 5.0 s  | identical motion to shot 2 (a bit longer)   |
| `shot_4.mp4`              | image-to-video      | 4.5 s  | manual zoom in editor                       |
| `shot_5_plate.png`        | image only          | n/a    | hand-animated in editor                     |
| `shot_6.mp4`              | image-to-video      | 3.5 s  | slow pull back                              |
| `narration.wav`           | TTS / voice clone   | ~25 s  | matches script timing                       |
| `bed_music.wav`           | royalty-free / Suno | 28 s   | -18 LUFS, ducked under narration            |
| `sfx_*.wav`               | Freesound (CC0)     | varies | gull, bell, click, foghorn                  |
