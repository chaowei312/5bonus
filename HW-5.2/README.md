# HW-5.2 — Generative AI Video

A complete production package for a 25-second educational video,
*"The Lighthouse Keeper's Calculus"* — an original papercraft-style explainer
of what a derivative is.

> **Important:** the actual video, narration audio, and on-camera technical
> walkthrough must be produced by you using paid/free generative tools and a
> screen + camera recorder. This repo gives you everything else: the script,
> storyboard, prompts, helper scripts, and a step-by-step build plan.

---

## Why this concept

Hits all five rubric requirements cleanly:

| # | Requirement      | How this concept satisfies it                                                                                            |
|---|------------------|--------------------------------------------------------------------------------------------------------------------------|
| 1 | Professionalism  | Educational explainer; no questionable subject matter; warm, family-safe tone.                                           |
| 2 | Originality      | Custom papercraft + glass-line aesthetic; not derivative of any existing IP. Generic silhouette characters, no IP assets.|
| 3 | Narration        | 62-word, 25-second voice-over; can be edge-tts (free) or voice-cloned (more impressive in walkthrough).                  |
| 4 | Hybrid pipeline  | Concept → script → image gen → image-to-video → motion brush → editor compositing (Fusion) → audio mix → render.         |
| 5 | Manual control   | Two on-screen demonstrations: motion-brushed boat path (Runway), and hand-keyframed math overlay (DaVinci Fusion).       |

---

## Files in this folder

```
HW-5.2/
├── SCRIPT.md                 ← narration + beat sheet + originality statement
├── STORYBOARD.md             ← per-shot generation prompts and motion notes
├── PRODUCTION_GUIDE.md       ← step-by-step build instructions and tool choices
├── WALKTHROUGH_OUTLINE.md    ← 12-minute outline for the on-camera tech video
├── README.md                 ← this file
├── scripts/
│   ├── tts_narration.py      ← free narration via Microsoft edge-tts
│   └── assemble_video.sh     ← ffmpeg-based final assembly (fallback)
└── assets/                   ← you create these as you produce the video
    ├── stills/   clips/   audio/   final/
```

---

## Quickstart

```bash
# 1. Read the script and storyboard.
cat SCRIPT.md
cat STORYBOARD.md

# 2. Generate narration (free, ~5 seconds):
pip install -r requirements.txt
python scripts/tts_narration.py
# → assets/audio/narration.mp3 (+ .srt timing if edge-tts succeeds)
#
# The script tries Microsoft Edge neural TTS first (best quality, free).
# If your network blocks it, it automatically falls back to Google's gTTS.
# A pre-rendered sample narration.mp3 is already in assets/audio/ so you can
# verify the rest of the pipeline immediately.

# 3. Open PRODUCTION_GUIDE.md and follow it, section by section, to:
#    - generate the 6 stills
#    - generate the 6 image-to-video clips (motion-brush shots 2 & 3)
#    - composite the math overlays in DaVinci Resolve
#    - mix audio and render the final 25-second video
#    - save it to assets/final/lighthouse_calculus.mp4

# 4. Record the technical walkthrough using WALKTHROUGH_OUTLINE.md
#    → assets/final/walkthrough.mp4
```

---

## Submission checklist

| Deliverable                      | File                                       |
|----------------------------------|--------------------------------------------|
| Final 10–30 s video              | `assets/final/lighthouse_calculus.mp4`     |
| Written script                   | `SCRIPT.md` (in this repo, also export PDF)|
| 10–15 min on-camera walkthrough  | `assets/final/walkthrough.mp4`             |

When you submit on Canvas, attach all three (or include unlisted YouTube
links if file size limits get in the way).

---

## Time estimate

| Stage                         | Realistic time |
|-------------------------------|----------------|
| Read script + storyboard      | 10 min         |
| Generate stills (6 shots)     | 30 min         |
| Generate clips + motion brush | 45 min         |
| Narration (edge-tts route)    | 5 min          |
| Editor compositing + math     | 60 min         |
| Audio mix + render            | 20 min         |
| Walkthrough recording         | 30 min         |
| **Total**                     | **~3.5 hours** |

---

## What's intentionally NOT in this repo

* No generated video clips, no audio, no stills — those would be large,
  potentially platform-restricted artifacts. Generate them locally.
* No paid-tool API keys. Use the tools' web UIs (faster for this kind of
  iterative creative work) and the helper scripts only for the steps where
  scripting actually saves time (TTS, ffmpeg assembly).
