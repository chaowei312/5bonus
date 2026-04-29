# Script — *The Lighthouse Keeper's Calculus*

**Length:** 25 seconds
**Tone:** Warm, contemplative, gently educational
**Aesthetic:** Hand-cut papercraft on textured navy paper, accented with thin
glass-line cosmic motifs (like an etched constellation chart). Original style
— not derivative of any known IP.

---

## Logline

A lighthouse keeper teaches a curious child what a *derivative* is by watching
the speed of an arriving boat — bringing calculus to life with a single,
intuitive image.

---

## Narration (final voiceover, ~62 words at ~150 wpm = ~25 s)

> "Watch the boat as it nears the harbor.
> A position is just *where it is* —
> a derivative is *how fast that position changes*.
> If you zoom in close enough, every curve looks like a straight line —
> and the slope of that line is the derivative.
> So calculus, in a single sentence, is the mathematics of *the slope of a
> moment*."

> Optional sign-off (cuts if running long): *"Now go find one of your own."*

---

## Beat sheet (six shots, ~25 s total)

| # | Time      | Visual                                                                                                         | On-screen text       | Narration cue                                                  |
|---|-----------|----------------------------------------------------------------------------------------------------------------|----------------------|----------------------------------------------------------------|
| 1 | 0.0–4.0s  | Wide papercraft seascape: lighthouse on a cliff, paper waves shifting subtly, beam sweeping the horizon.       | —                    | "Watch the boat as it nears the harbor."                       |
| 2 | 4.0–8.0s  | Boat enters frame from the right. A glowing dot tracks its tip. Faint dotted line shows its **path** (position)| `position = x(t)`    | "A position is just *where it is* —"                           |
| 3 | 8.0–13.0s | A second dot leaves a *slope tangent line* in glass-thin gold; the tangent rotates as the boat curves.         | `derivative = dx/dt` | "a derivative is how fast that position changes."              |
| 4 | 13.0–17.5s| Camera dollies into the curve until it appears as a **single straight segment** between two close points.      | `Δx / Δt`            | "If you zoom in close enough, every curve looks like a line —" |
| 5 | 17.5–21.5s| Slope label morphs: numerator Δx and denominator Δt visibly shrink toward zero (manual mask animation).        | `lim Δt→0  Δx/Δt`    | "and the slope of that line is the derivative."                |
| 6 | 21.5–25.0s| Pull back to wide; the lighthouse keeper (silhouette) and child watching the boat dock. Soft fade.             | `the slope of a moment` | "So calculus, in a single sentence, is the mathematics of the slope of a moment." |

> Optional 7th beat for a 28-30 s cut: lighthouse beam sweeps across the title
> card "find one of your own."

---

## Visual style guide

* **Color palette:** deep navy `#0E1B2C`, warm paper `#F1E2C7`, ember orange
  `#E58D44`, brass gold `#C8A45A`, cool moon white `#E8EDF2`.
* **Texture:** rough paper grain, subtle deckled edges, very faint stippled
  stars.
* **Typography (on-screen math):** a sans-serif math font in brass gold, kerned
  loosely, lightly debossed shadow.
* **Motion language:** very small, unhurried camera moves; everything else is
  paper layers parallaxing 1–4 pixels per frame.

---

## Audio bed

* Narration: warm female mid-range voice OR cloned voice of presenter
  (depending on tool choice — see PRODUCTION_GUIDE.md §5).
* Music: 25 s of public-domain ambient piano (Kevin MacLeod's
  "Inspirational Cinematic Logo" royalty-free, or generate a
  copyright-safe bed in Suno / Udio).
* SFX:
  * 0:00 distant gull cry, low surf wash
  * 0:04 soft bell chime as the boat enters
  * 0:13 a barely-audible "click" at the moment of zoom
  * 0:23 lighthouse foghorn pulse on the final word

---

## Originality statement

This concept is original to the assignment. It does **not** reproduce any
character, score, font, or visual treatment from a known intellectual
property. The papercraft style references the broad tradition of cut-paper
illustration (which is in the public domain) and is rendered through prompt
engineering rather than imitation of a specific artist's style. The
lighthouse-keeper figure is a generic silhouette with no personality cues.

---

## Manual-control notes (rubric requirement #5)

Two specific places where you must use **non-generative manual control**, then
demonstrate them in the technical walkthrough:

1. **Beat 3 — slope tangent line.** Use Runway / Luma's *Motion Brush* (or
   Krea's path tool) to **manually paint** the trajectory of the gold tangent
   line so it stays attached to the boat across frames. AI alone will drift.
2. **Beat 5 — Δ-shrinking math overlay.** Add the `Δx / Δt` text on its own
   layer in After Effects / DaVinci Resolve / Kdenlive and **manually
   keyframe** the scale, opacity, and the masked baseline so the numerator and
   denominator visibly shrink toward zero. The math overlay is *not*
   generative — it is hand-animated.
