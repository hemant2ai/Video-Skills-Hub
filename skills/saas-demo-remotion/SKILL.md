---
name: saas-demo-remotion
description: Generate crisp programmatic SaaS product demos, kinetic typography, and UI launch videos using React/Remotion or HTML-to-Video motion components.
---

# SaaS Demo (Code-to-Video / Remotion) Skill

## Target Configuration
- **Product / Niche:** {{NICHE}}
- **Target Platform:** {{PLATFORM}}
- **Target Duration:** {{DURATION}} seconds
- **Hook Style:** {{HOOK_STYLE}}

## Production Workflow

1. **Scene Architecture (30fps / 60fps):**
   - **Scene 1 (0–4s):** Kinetic headline + 1-line pain point.
   - **Scene 2 (4–18s):** Smooth 3D-tilted UI mockup with animated cursor click and zoomed-in feature reveal using `spring()` physics (avoid linear easing).
   - **Scene 3 (18–32s):** Before vs After comparison or live metric counter (`interpolate`).
   - **Scene 4 (Final 5s):** Logo reveal + URL + GitHub star / waitlist CTA.
2. **Design Rules:**
   - Limit each scene to 1 focal element and >= 25% negative space.
   - Match typography scale (`>= 48px` headlines for 1080p) and subtle dark-glass glow cards.
3. **Render Output:**
   - Export `1080x1920` for Shorts/Reels or `1920x1080` for X/LinkedIn/Product Hunt (`H.264`, `crf 18`).
