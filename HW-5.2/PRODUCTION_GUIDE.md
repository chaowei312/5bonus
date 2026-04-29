# Production Guide — *The Lighthouse Keeper's Calculus*

This is the operator manual that turns the script and storyboard into the final
deliverable. Each section names a recommended tool **and** at least one free
alternative.

---

## 0. Project skeleton

```
HW-5.2/
├── SCRIPT.md
├── STORYBOARD.md
├── PRODUCTION_GUIDE.md          (this file)
├── WALKTHROUGH_OUTLINE.md
├── README.md
├── scripts/
│   ├── tts_narration.py         (edge-tts — free, broadcast quality)
│   └── assemble_video.sh        (ffmpeg → final mp4)
└── assets/                      (you create these as you go)
    ├── stills/                  (shot_*_v*.png from Midjourney/SDXL/Flux)
    ├── clips/                   (shot_*.mp4 from Runway/Luma/Kling)
    ├── audio/                   (narration.wav, bed.wav, sfx_*.wav)
    └── final/                   (final.mp4 — your submission)
```

`assets/` is intentionally empty in the repo — generated content is large
and may be subject to the source platform's terms. Generate locally.

---

## 1. Toolchain (recommended)

| Stage              | Recommended         | Free alternative                  | Notes                                                         |
|--------------------|---------------------|-----------------------------------|---------------------------------------------------------------|
| Concept stills     | Midjourney v7       | SDXL Lightning / Flux.1-dev local | Generate 4 variants per shot; pick the strongest.             |
| Image-to-video     | Runway Gen-4 Turbo  | Luma Ray 2 (free credits)         | Both support image conditioning; Runway has the better brush. |
| Motion brush       | Runway Motion Brush | Kling Brush, Krea Realtime path   | This is your manual-control deliverable.                      |
| Voice-over         | ElevenLabs (clone)  | `edge-tts` (Microsoft TTS, free)  | Helper script provided.                                       |
| Music bed          | Suno v4             | YouTube Audio Library (CC0)       | Stay royalty-safe.                                            |
| SFX                | Freesound (CC0)     | Freesound (CC0)                   | Filter to "Creative Commons 0".                               |
| Editor / compositor| DaVinci Resolve 19  | Kdenlive / OpenShot               | Resolve is free for the version you need.                     |
| Final render       | DaVinci Resolve     | `ffmpeg` (script provided)        | Provided as fallback.                                         |

> Georgetown students: check the
> [GU Software page](https://uis.georgetown.edu/ordering/software/) for any
> licensed access to the above before paying.

---

## 2. Build order (recommended)

1. **Lock the script** (already done — `SCRIPT.md`). Do not change wording
   after recording narration.
2. **Generate narration first** (script `scripts/tts_narration.py`). You can't
   pace visuals without it.
3. **Generate all 6 stills** to lock the visual style. Aim for visual
   consistency across shots — re-roll until shot-1 and shot-6 look like the
   same world.
4. **Image-to-video each shot.** Keep clips ~0.5 s longer than the beat sheet
   says (gives you trim room).
5. **Apply motion brush** on shots 2 and 3 (rubric requirement).
6. **Open the editor**, lay the narration on the timeline, drop clips under
   it, and trim each clip to the beat-sheet times.
7. **Hand-animate the math overlays** in the editor (not in the model).
8. **Mix audio** (narration -3 dB, bed -18 LUFS ducked -10 dB under narration,
   SFX as taste dictates).
9. **Render** at 1920×1080, 30 fps, H.264, ~10 Mbps.
10. **Watch it twice end-to-end.** Fix any drift, color jumps, or breathing
    pauses that bother you.
11. **Record the walkthrough** (`WALKTHROUGH_OUTLINE.md`).

---

## 3. Generating the visual stills

Use the prompts in `STORYBOARD.md` verbatim. Add `--ar 16:9 --style raw --s
50` for Midjourney, or `width=1920, height=1080, guidance=6, steps=30` for
SDXL/Flux.

**Tip for cross-shot consistency:** once you have a strong shot-1, run a
**character-reference / style-reference** generation for shots 2–6 using
shot-1 as the reference. In Midjourney use `--sref <url> --sw 200`. In SDXL
use IP-Adapter weight 0.6 against the shot-1 PNG.

---

## 4. Motion-brush technique (manual control evidence)

This is where you earn requirement #5 and where the walkthrough video has its
single most compelling moment.

In Runway Gen-4 with Motion Brush:

1. Upload your `shot_2_v2.png`.
2. Select the **boat** with the lasso.
3. Paint a **right-to-left arc** with a slight downward dip so the boat is
   moving toward the harbor — *do not let the model invent the path*.
4. Paint a smaller, opposite vector for the **paper waves** so they drift
   subtly the other way.
5. Render at 4 s.

Repeat for shot 3 (re-using the shot 2 path so the boat continues).

> **Capture screen-recordings of these brush sessions** — you'll need them in
> the walkthrough.

---

## 5. Narration

Two paths:

### 5a. Free, high quality — `edge-tts`

```bash
pip install edge-tts
python scripts/tts_narration.py
# writes assets/audio/narration.wav and assets/audio/narration.srt
```

The script uses Microsoft's neural voice `en-US-JennyMultilingualNeural` with
`--rate "-5%"` for a slower, contemplative pace that matches the script
timing.

### 5b. Voice-cloned (more impressive in walkthrough)

* Record yourself reading the script in a quiet room (3 takes).
* Upload to ElevenLabs Voice Lab → Instant Voice Clone (free tier).
* Generate from the cleaned-up script.
* Use the same target file path so the assembly script is unchanged.

---

## 6. Music + SFX licensing

* Music must be royalty-free. Recommended sources: YouTube Audio Library,
  FreePD, Pixabay Music, or your own Suno generation (read Suno's TOS:
  paid plans give commercial rights; free plans are usually OK for academic
  submission but verify).
* SFX from [freesound.org](https://freesound.org) — filter by **"Creative
  Commons 0"**. Save the source URL of each sound — you'll cite them in
  the credits text card and walkthrough.

---

## 7. Editor passes (DaVinci Resolve)

1. **Cut page** — drop narration, lay clips under it, trim to beat-sheet.
2. **Edit page** — replace each cut with a 6-frame cross-dissolve.
3. **Fusion page** — math overlays (`position = x(t)`, `dx/dt`, `Δx/Δt`,
   `lim_(Δt→0) Δx/Δt`). Use a brass-gold color (`#C8A45A`) and a 0.6 px
   stroke. Animate scale 0 → 100 % over 12 frames on entrance.
4. **Color page** — apply a single LUT (e.g. *Kodachrome 64*) at 25 % strength
   so all 6 clips read as one world.
5. **Fairlight (audio)** — narration on track 1, music on track 2 with `-10
   dB` ducking via the narration sidechain, SFX scattered on tracks 3–5.
6. **Deliver** — H.264, 1920×1080, 30 fps, 10 Mbps, AAC 256 kbps,
   `assets/final/lighthouse_calculus.mp4`.

If you skip Resolve, the included `scripts/assemble_video.sh` does a basic
linear assembly with `ffmpeg`.

---

## 8. Pre-submission checklist

- [ ] Final video is 10–30 s (target: 25 s).
- [ ] Narration is clearly audible and matches the script.
- [ ] At least one motion-brush manipulation visible on screen.
- [ ] At least one hand-animated math overlay visible on screen.
- [ ] No copyrighted characters, logos, music, or fonts.
- [ ] Credits card or text overlay listing music + SFX sources.
- [ ] Walkthrough video recorded (10–15 min, camera on).
- [ ] Final video, script, and walkthrough uploaded per instructor's
      submission instructions.
