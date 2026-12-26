# Project memory

Read this file first in every new session. If work conflicts with it, stop and ask before continuing.

Last updated: 2026-12-26

**Plan status: LOCKED on 2026-12-26.** New ideas go to Optional extras and do not change V1 to V4.

## Goal

**Draw your character once, then use it in comics, 2D games and short cartoons. It always looks like your character.**

SketchVerse AI turns hand-drawn characters into comic strips, 2D game assets and short 2D animations. VisionForge AI checks that every character keeps its design.

This is an upskilling and portfolio project. Learning depth matters more than finishing fast. It does not try to compete with commercial tools.

## Definition of done

The project is finished when V4 works and all four are true. V3 alone is already enough to show to others.

- [ ] **Working demo:** anyone can try it, and it includes real comic strips made with it.
- [ ] **Real numbers:** measured results, including how often characters keep their design before and after correction.
- [ ] **Honest write-up:** what worked, what failed and why.
- [ ] **Full understanding:** I can explain every core part without notes.

## Locked decisions

Do not change these without explicit approval.

1. **Character design never changes:** shapes, proportions, clothes, accessories and object counts match the original drawing. Colors and style may change. **Expression and pose may change only when the user asks.**
2. **Scope:** V1 to V4. The last step is a short 2D animation. No 3D and no movies.
3. **Budget:** $50 total, excluding the book. No paid resource without approval. See `BUDGET.md`.
4. **Learning and building together:** follow the book in order, with one build per chapter.
5. **Honest results:** label mockups as mockups. Never claim results, training or features that do not exist.
6. **Original characters only** in anything public.

## Versions

The target experience is shown in two hand-made previews, "Monsoon from sketch to cartoon" and "Bo from sketch to cartoon". They are concepts with no AI inside: draw, poses, comic, game, cartoon.

| Version | Goal |
|---|---|
| V1 | One sketch becomes finished art with the same design |
| V2 | One drawing becomes a character sheet: expressions and poses in one style |
| V3 | A finished comic strip, checked by VisionForge |
| V4 | The same character as a 2D game asset and in a short 2D animation |

### V1: sketch to art

- Clean up a photo of a drawing.
- Add color and style with Stable Diffusion and ControlNet.
- Put the original outlines back on top.

### V2: character sheet

The user uploads one drawing. The app suggests about four expressions and two poses. The user keeps, fixes or redraws each one, then reuses them in every strip.

| Change | Method | Difficulty |
|---|---|---|
| Expressions | Swap eye, eyebrow and mouth layers | Fairly easy |
| Small movements | Rotate arm or head layers; AI fills the gaps | Medium |
| New poses | AI suggests a pose and it is checked against the design, or the user draws an extra sketch | Hard |

### V3: comic strip

- **What did the AI see?** The app lists what it recognizes, and the user corrects it.
- **Design contract:** the user marks what must never change.
- **Strip builder:** panels, captions and speech bubbles made by code, not by the image model. AI makes the backgrounds.
- **VisionForge:** compares every panel with the character sheet, flags changes and tries to fix only the wrong area, with a limited number of retries. Candidate method: a small model we train ourselves on our own drawings to answer "is this still the same character?". Compare it with simple code checks and keep what works better.
- **Story helper:** one small assistant agent suggests scenes and dialogue. The user approves everything.

### V4: game asset and short 2D animation (the last step)

- **2D game asset:** export every pose with a transparent background, plus one image sheet that a game engine can read. Prove it with one tiny playable game.
- **Short animation:** about 10 seconds. The character blinks, talks, waves and moves slightly. AI separates the layers and fills hidden areas; code moves them.
- **VisionForge** checks frames against the character sheet.
- Not included: AI-generated video, realistic walking or fighting, lip sync, 3D or movies.

## Build phases and target dates

Estimates only, at about 90 minutes a day. Recalculate after Chapter 2.

| Phase | Chapters | Build | Target |
|---|---|---|---|
| 1 | 1-4 | PyTorch basics, transformer, image classifier, captioner | Mid-March 2027 |
| 2 | 5-7 | Small diffusion models | Mid-May 2027 |
| 3 | 8-10 | CLIP, latent diffusion, Stable Diffusion, ControlNet, then V1 | June 2027 |
| 4 | - | V2 character sheet | August 2027 |
| 5 | 11-13 | Finish the book, then V3 comic strip | September 2027 |
| 6 | - | V4 game asset and short animation | November 2027 |

ControlNet is not in the book's contents, so it is taught separately after Chapter 10.

## Built by us and existing tools

- **Built by us:** the small models in Chapters 2-8, sketch clean-up, outline protection, layers, strip builder, design contract, checks, fix loop, story helper rules, tests and screens.
- **Existing tools (candidates, except PyTorch):** PyTorch, OpenCV, Stable Diffusion, ControlNet, inpainting, Segment Anything, CLIP, an object detector, a small open language model and Gradio.

Check each license, and test on the Mac first. Heavy training uses free Colab or Kaggle GPUs. AWS is not needed.

## Optional extras

Not in the plan. Review only after V4 works, and pick at most one or two.

| Idea | Notes |
|---|---|
| Public design test | Run about 100 sketches through several image models and publish which keep the design. Reuses VisionForge |
| One plugin | Use SketchVerse inside Photoshop, Figma, Unity or ComfyUI |
| Animated story | 3 to 5 short scenes with captions and narration |
| Voice commands | Simple commands through a local speech-to-text model |

## How to work with me

- Explain what we are building and why before writing code.
- Explain the code line by line. I am new to PyTorch.
- Core parts (attention, diffusion training loop, VisionForge checks) are written together, not generated for me.
- Setup files, documentation, interface code and test scaffolding can be written in full.
- Be direct. Point out mistakes and weak ideas.
- Do not add features. Put new ideas in Optional extras.
- No plan changes until Chapter 2 is finished.

## Open question to test first

Tools such as Google Antigravity with Nano Banana 3 can already turn a sketch into a character sheet and 2D game sprites. The value of this project is checking and measuring whether the design was kept, not making the pictures.

**Weekend test (2026-12-26):** give one original drawing to Antigravity or Gemini, ask for five poses, use the first five results and count what changed. If nothing changes, rethink how much the checker matters. If details change, that is the problem this project solves. Result: not done yet.

## Progress

| Item | Status |
|---|---|
| Book | Chapter 1, pp. 3-11 read. Section 1.2 checkpoint pending. Next: Section 1.3, p. 11 |
| Review topics | Latent vs pixel-space diffusion; CLIP vs image captioning |
| First build | Next: load and clean a photo of a hand-drawn house |
| Repository | Created 2026-12-24 |
| Environment | conda env in `./venv`, Python 3.12.16, PyTorch 2.16.0, MPS available |
| Hardware | MacBook Pro, Apple M4, 16 GB memory |

## Decision log

| Date | Decision |
|---|---|
| 2026-12-24 | Follow the book in order with one build per chapter |
| 2026-12-24 | SketchVerse first, then VisionForge |
| 2026-12-24 | No AWS |
| 2026-12-25 | Diffusion with ControlNet for the app; VQGAN is for learning only |
| 2026-12-24 | Added the four-point definition of done |
| 2026-12-25 | **Main goal is now a comic strip with original characters.** Replaces the earlier V4, V5, voice and plugin plans, which are now optional extras |
| 2026-12-25 | Expression and pose may change on request; the character design may not |
| 2026-12-25 | No plan changes until Chapter 2 is finished |
| 2026-12-25 | Added V4: 2D game asset and a short 2D animation. This is the last step. 3D and movies are out |
| 2026-12-26 | Plan locked: V1 sketch to art, V2 poses, V3 comic strip with checks, V4 2D game asset and short cartoon |