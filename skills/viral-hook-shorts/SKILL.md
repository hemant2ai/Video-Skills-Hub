---
name: viral-hook-shorts
description: Produce high-retention vertical Shorts/Reels/TikToks using a 3-second hook, pattern interrupts every 3–5 seconds, burned-in dynamic captions, and FFmpeg assembly.
---

# Viral Hook Shorts Skill

## Target Configuration
- **Niche:** {{NICHE}}
- **Target Platform:** {{PLATFORM}}
- **Target Duration:** {{DURATION}} seconds
- **Hook Style:** {{HOOK_STYLE}}

## Production Workflow

1. **0–3s Hook (Stop the Scroll):**
   - Start mid-action or with a bold visual contrast. Never open with "Hey guys" or channel intros.
   - Pair a short spoken hook (<= 12 words) with large 3-word on-screen text.
2. **3–{{DURATION}}s Retention Beats:**
   - Insert a visual change (zoom punch, B-roll cut, UI highlight, or sound riser) every **3–5 seconds**.
   - Keep sentences tight (max 1.5s–2.5s per beat) and strip dead air (`silenceremove` in FFmpeg).
3. **Captions & Audio Polish:**
   - Burn high-contrast 2–3 word subtitles in the upper-middle safe zone (`y = 65%` for 9:16 so UI buttons never cover text).
   - Normalize voiceover to `-14 LUFS` and duck background music `-18 dB` under speech.
4. **Loop Ending / CTA:**
   - End on an open curiosity question or a clean loop back to frame 1, with a single clear CTA.
