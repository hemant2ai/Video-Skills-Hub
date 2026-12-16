---
name: mcp-video-editor
description: Control FFmpeg, Remotion, or ComfyUI programmatically from Antigravity or Claude Code via Model Context Protocol (MCP) tools.
---

# MCP-Driven Programmatic Video Editor Skill

## Target Configuration
- **Niche:** {{NICHE}}
- **Target Platform:** {{PLATFORM}}
- **Target Duration:** {{DURATION}} seconds
- **Hook Style:** {{HOOK_STYLE}}
- **Creator Style Blueprint:** {{CREATOR_STYLE}}

## Agentic Editing Loop
1. **Inspect Source Media:** Query clip duration, FPS, resolution, and audio LUFS via `ffprobe` / MCP media inspection before cutting.
2. **Plan Deterministic Cuts:** Output an explicit edit decision list (`start`, `end`, `crop`, `caption_srt`) rather than ad-hoc shell guesses.
3. **Execute & Verify:** Render via MCP tool (`ComfyUI-FFMPEGA` / Remotion / Hyperframes), inspect keyframe PNGs at `0s`, `3s`, and `{{DURATION}}s`, and normalize audio to `-14 LUFS`.
