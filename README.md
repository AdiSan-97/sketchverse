# SketchVerse AI + VisionForge AI

**Status:** early development. Nothing described below is finished yet unless it is ticked in the roadmap.

SketchVerse AI aims to turn a hand-drawn sketch into digital artwork without changing the original design. VisionForge AI is the quality checker: it compares the result with the sketch, flags unauthorized changes and attempts targeted corrections.

## Why this project

Image generators can produce attractive results while quietly changing the design: an extra window, a moved chimney, different proportions. This project applies software testing ideas to that problem by treating the sketch as the specification and testing the generated image against it.

## Core rule

Shape, object counts, positions, proportions and pose must match the original sketch. Colors, materials, shading and textures may change. Structural changes need the user's permission.

This is the goal, not a guarantee. Diffusion models cannot promise exact preservation, so results will be measured and failures reported.

## Roadmap

- [ ] **Foundations:** small transformer, vision transformer, image captioner and diffusion models built while learning
- [ ] **VisionForge mini:** simple checks such as object counts and shape comparison on synthetic sketches
- [ ] **V1:** sketch to image with the same geometry
- [ ] **V2:** reusable 2D assets and multiple styles of the same sketch
- [ ] **V3:** defect detection, targeted correction and a basic text assistant

## Results

No results yet. Measured numbers will be added here as experiments are completed.

## Tools

Python and PyTorch. Other choices will be recorded as they are made.

## Learning resource

*Build a Text-to-Image Generator (from Scratch)* by Mark Liu (Manning). Book pages and figures are not included in this repository.