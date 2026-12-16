---
name: comfyui-ltx-wan-pipeline
description: Local GPU 9:16 video pipeline using ComfyUI with Wan 2.2 or LTX-2.5, Whisper timestamps, and FFmpeg vertical cropping.
---

# ComfyUI + LTX-2.5 / Wan 2.2 Local Video Pipeline

## Target Configuration
- **Niche:** {{NICHE}}
- **Target Platform:** {{PLATFORM}}
- **Target Duration:** {{DURATION}} seconds
- **Hook Style:** {{HOOK_STYLE}}
- **Creator Style Blueprint:** {{CREATOR_STYLE}}

## Hardware & Model Selection
1. **12–16 GB VRAM:** Use distilled 5B Wan / LTX checkpoints with CPU offloading.
2. **24 GB+ VRAM (RTX 3090/4090+):** Full Wan 2.2 (Apache-2.0 commercial B-roll) or LTX-2.5 (native synchronized audio + video).

## Workflow Steps
1. **Generate Raw Clips:** Run prompt/keyframe sequence through `ComfyUI-LTXVideo` or Wan 2.2 nodes (5s–8s clips).
2. **Upscale & Stitch:** Route latents through 720p/1080p upscaler and concatenate with `ComfyUI-FFMPEGA` or FFmpeg.
3. **9:16 Crop & Dynamic Captions:** Transcribe audio with `faster-whisper`, crop to `1080x1920`, and burn high-contrast captions in the upper-middle safe zone (`y = 65%`).
