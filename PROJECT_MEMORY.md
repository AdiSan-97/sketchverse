# Project memory

Read this file first in every new session. If work conflicts with it, stop and ask before continuing.

Last updated: 2026-12-24

## Purpose

An upskilling and portfolio project. Learning depth matters more than finishing fast. It is not a commercial product.

## Locked decisions

Do not change these without explicit approval.

1. **Design preservation:** shape, object counts, positions, proportions and pose match the original sketch. Colors, materials, shading and textures may change.
2. **Scope:** V1 to V3 only. Animation (V4) and storytelling (V5) are future ideas.
3. **Budget:** $50 total, excluding the book. No paid resource without approval. See `BUDGET.md`.
4. **Learning and building in parallel:** follow the book in order, with one build per chapter.
5. **Honest results:** label mockups as mockups. Never claim results, training or features that do not exist.

## Versions

| Version | Goal |
|---|---|
| V1 | Sketch to image with the same geometry |
| V2 | Reusable 2D assets, plus multiple styles of the same sketch |
| V3 | VisionForge: defect detection, bounded correction, basic text assistant |

Voice control is a possible V3 addition, only if it proves feasible.

## Build phases

| Phase | Chapters | Build |
|---|---|---|
| 1 | 1-4 | PyTorch basics, transformer, image classifier, captioner, VisionForge mini |
| 2 | 5-7 | Small diffusion models, tested with VisionForge |
| 3 | 8-10 | CLIP, latent diffusion, Stable Diffusion, ControlNet, V1 and V2 |
| 4 | 11-13 | Finish the book, then V3 |

ControlNet is not in the book's contents, so it is taught separately.

## Still open

Models, datasets, metrics, interface and final architecture. Gradio is the likely first interface.

## Not used

AWS is not needed. Heavy training uses free Colab or Kaggle GPUs first.

## How to work with me

- Explain what we are building and why before writing code.
- Explain the code line by line. I am new to PyTorch.
- Core parts (attention, diffusion training loop, VisionForge checks) are written together, not generated for me.
- Setup files, documentation, interface code and test scaffolding can be written in full.
- Be direct. Point out mistakes and weak ideas.

## Progress

| Item | Status |
|---|---|
| Book | Chapter 1, pp. 3-7 read. Next: Section 1.2, p. 7 |
| Review topics | Latent vs pixel-space diffusion; CLIP vs image captioning |
| Repository | Created 2026-12-24 |
| Code | None yet |
| Hardware | MacBook Pro, Apple M4, 16 GB memory |

## Decision log

| Date | Decision |
|---|---|
| 2026-12-24 | Focus is upskilling, so follow the book in order with one build per chapter |
| 2026-12-24 | Start a small VisionForge checker early, during Phase 1 |
| 2026-12-24 | No AWS for V1 to V3 |