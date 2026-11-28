---
name: tech-explainer-manim
description: Create 3Blue1Brown-style technical, AI architecture, and coding concept explainer videos using Manim Python scenes and step-by-step visual intuition.
---

# Tech & AI Explainer (Manim) Skill

## Target Configuration
- **Topic / Niche:** {{NICHE}}
- **Target Platform:** {{PLATFORM}}
- **Target Duration:** {{DURATION}} seconds
- **Hook Style:** {{HOOK_STYLE}}

## Production Workflow

1. **Intuition Before Math:**
   - Never dump a wall of code or equations at second 0. Open with a concrete visual question (`{{HOOK_STYLE}}`).
   - Build complexity in 3 layers: **Analogy -> Visual Flow -> Exact Mechanism**.
2. **Manim Scene Hygiene:**
   - Use consistent color coding across the entire video (e.g. Input = Blue, Model/Transform = Amber, Output = Green).
   - Use `TransformMatchingTex` / `ReplacementTransform` so objects morph smoothly instead of popping in abruptly.
   - Leave clean margins and pause `0.6s` after major visual reveals so viewers can read.
3. **Voice + Sync:**
   - Write narration first, record or synthesize voiceover, then match `run_time=` in Manim to audio timestamps.
