---
name: generative-broll-director
description: Direct multi-shot generative AI videos (Gemini Omni Flash, Open-Sora, Wan) with cohesive lighting, camera movement, and first/last frame continuity.
---

# Generative AI Video Director Skill

## Target Configuration
- **Story / Niche:** {{NICHE}}
- **Target Platform:** {{PLATFORM}}
- **Target Duration:** {{DURATION}} seconds
- **Hook Style:** {{HOOK_STYLE}}

## Shot-Design Rules

1. **Structured Prompt Formula (Per 5–10s Clip):**
   - `[Subject + Action] + [Environment & Lighting] + [Camera Motion: dolly/pan/macro] + [Audio/SFX Cue] + [Aspect Ratio]`.
2. **Continuity Across Cuts:**
   - Reuse 1–3 reference character/product images or pass first-and-last keyframe anchors so colors, outfits, and lighting stay consistent across shots.
   - Avoid packing 4 actions into a single clip — keep 1 clear camera beat per shot and stitch in FFmpeg.
3. **Hybrid Polish:**
   - Never rely on generative video for crisp small UI text; overlay titles, captions, and charts cleanly in post (FFmpeg / Remotion).
