# Technical Walkthrough — Recording Outline

A 10–15 minute screen + camera recording. Camera **must be on** per the
assignment. Do this *after* the video is finalized — never narrate the
walkthrough while you're still iterating.

---

## Setup

* Screen recorder: OBS Studio (free). Layout:
  * Display capture (full screen, 1920×1080).
  * Webcam in the bottom-right corner (~360×240 frame).
* Mic: USB headset is fine. Test for plosives.
* Have these tabs/windows open before you start:
  1. The final video file in your media player (loop-able).
  2. `SCRIPT.md` and `STORYBOARD.md` (in your editor).
  3. The Runway / Luma project showing your motion-brush sessions.
  4. DaVinci Resolve project with the Fusion compositions visible.
  5. A terminal at the repo root (to demo the helper scripts).

---

## Beat sheet (target: 12 minutes)

| Time      | What you're showing                                                                                              | What you say (key points)                                                                                     |
|-----------|------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| 0:00–0:30 | Yourself on camera, full-frame                                                                                   | Name, course, what we'll watch in 60s.                                                                        |
| 0:30–1:30 | Play the final video twice                                                                                       | Don't talk over it the first time. Second pass: name the educational concept and the visual style.           |
| 1:30–2:30 | `SCRIPT.md` open                                                                                                 | Walk through the beat sheet. Highlight the "62 words → 25 s" math.                                            |
| 2:30–3:30 | `STORYBOARD.md` open                                                                                             | Show the per-shot prompts. Emphasize the **shared style preamble** that gives consistency across shots.       |
| 3:30–5:30 | Image generation tool (Midjourney/SDXL)                                                                          | Live or pre-recorded: regenerate shot 1, show variants, pick the winner. Mention `--sref` for cross-shot consistency.|
| 5:30–7:30 | Runway Gen-4 with Motion Brush on **shot 2**                                                                     | This is the *manual control* showcase. Paint the boat path. Paint the wave-drift. Render. Show before/after.  |
| 7:30–9:00 | DaVinci Resolve Fusion: math-overlay composition for **shot 5**                                                  | Hand-animated `Δx/Δt → lim_(Δt→0) Δx/Δt`. Show the keyframes in the spline editor — this is the second manual-control deliverable. |
| 9:00–10:00| Run `python scripts/tts_narration.py` in the terminal                                                            | Show the WAV + SRT outputs. Open the WAV, scrub it. Talk about why edge-tts vs ElevenLabs.                    |
| 10:00–11:00| Resolve timeline overview                                                                                       | Show all tracks: video, narration, bed (with sidechain ducking), SFX, math overlay, color LUT.                |
| 11:00–12:00| You back on camera                                                                                              | Recap: the rubric checklist, what was generative, what was manual, what was traditional graphic design.      |

---

## Things you must explicitly call out

Graders will look for these — say each one out loud:

1. **"Here is the manual, non-generative control"** when showing motion-brush.
2. **"Here is the hand-animated graphical layer"** when showing the Fusion
   math overlay.
3. **"This is the hybrid pipeline"** — concept → script → still gen → motion
   gen → editor compositing → audio mix → final render.
4. **"This concept is original; it does not copy any existing IP"** — and
   mention the originality statement in `SCRIPT.md`.

---

## Recording tips

* Speak at a slightly slower-than-normal pace — screen-capture audio always
  feels rushed on playback.
* Cut yourself room: hit **record**, take a 3-second silent breath, then
  start. You can trim the head and tail in any editor.
* If you flub a sentence, snap your fingers and pause for 2 seconds — that's
  a clean editing marker.
* Do **one full take first** before getting fancy. A complete decent take
  beats half of a perfect take every time.

---

## Output

* File: `assets/final/walkthrough.mp4`
* 1080p, 30 fps, ≤ 1.5 GB so it uploads to Canvas reliably.
* If Canvas rejects the size, upload to YouTube **unlisted** and submit the
  link.
