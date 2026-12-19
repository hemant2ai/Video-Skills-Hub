# 🎬 Video Skills Hub — Top Video Repos, Stack Wizard & 33 Viral SKILL.md Templates

[![CI Validation & Tests](https://github.com/hemant2ai/Video-Skills-Hub/actions/workflows/ci.yml/badge.svg)](https://github.com/hemant2ai/Video-Skills-Hub/actions/workflows/ci.yml)
[![Auto-Sync Video Repos](https://github.com/hemant2ai/Video-Skills-Hub/actions/workflows/auto-radar.yml/badge.svg)](https://github.com/hemant2ai/Video-Skills-Hub/actions/workflows/auto-radar.yml)

**A centralized, auto-updated hub for AI & programmatic video creation — tracking top open-source video repositories every 6 hours, matching your hardware to the right stack, and shipping 33 customizable `SKILL.md` templates + executable FFmpeg recipes.**

- **Interactive Video Skills Studio & Stack Wizard (GitHub Pages):** [`https://hemant2ai.github.io/Video-Skills-Hub/`](https://hemant2ai.github.io/Video-Skills-Hub/)
- **5-Minute Executable Starter Recipes:** [`recipes/README.md`](recipes/README.md) (9:16 crop, `-14 LUFS`, silence removal, burned captions)
- **Step-by-Step Tutorial:** [`TUTORIAL.md`](TUTORIAL.md)
- **33 Customizable Agent Skills:** [`skills/`](skills/)
- **Format Comparison Matrix:** [`formats.json`](formats.json)

### What This Repo Is (and Is Not)
- **Is:** A unified control plane—live 6-hour GitHub radar + hardware-aware Stack Wizard + 33 installable `SKILL.md` agent workflows + copy-paste FFmpeg recipes.
- **Is Not:** A standalone video-rendering binary or GPU inference engine (it routes you to the right engine—FFmpeg, Remotion, Hyperframes, Manim, or ComfyUI/LTX/Wan—and gives your AI agent the exact instructions to drive it).

---

## 📊 Live Video Radar Snapshot

<!-- VIDEO_STATS:START -->
- **Last Synced:** 2026-12-19 (UTC)
- **Tracked Video Repos:** 103 | **Ready-Made Skills:** 33
- **Formats:** Shorts & Automation (FFmpeg) (`32`), Generative AI Video (`24`), Explainer Animation (Manim) (`15`), React Code-to-Video (Remotion) (`14`), Video Tools & Skills (`11`), AI Avatar & Lip-Sync (`4`), Web / HTML-to-Video (`3`)
<!-- VIDEO_STATS:END -->

---

## 🎨 Visual Format Comparison: Which Video Skill Works Best?

| Web / HTML-to-Video (`Hyperframes`) | React Code-to-Video (`Remotion`) | Math & Diagrams (`Manim`) |
| :---: | :---: | :---: |
| ![Hyperframes Preview](assets/previews/hyperframes-web.svg) | ![Remotion Preview](assets/previews/remotion.svg) | ![Manim Preview](assets/previews/manim.svg) |
| **FFmpeg + Viral Captions** | **Generative AI Video (`Omni Flash` / `Sora`)** | **AI Avatar & Lip-Sync** |
| ![FFmpeg Shorts Preview](assets/previews/ffmpeg-shorts.svg) | ![GenAI Video Preview](assets/previews/genai-video.svg) | ![Avatar LipSync Preview](assets/previews/avatar-lipsync.svg) |

---

## ⚡ Quick Tutorial & Direct Integration (Antigravity / Claude Code)

Read the full walkthrough in **[TUTORIAL.md](TUTORIAL.md)** or install all **33 video skills** in one command:

```bash
git clone https://github.com/hemant2ai/Video-Skills-Hub.git
cd Video-Skills-Hub

# Install all 30 skills into Antigravity (~/.gemini/antigravity/skills)
python install_skills.py --target antigravity

# Or into Claude Code (~/.claude/skills)
python install_skills.py --target claude

# Or both at once
python install_skills.py --target all
```

Customize any skill with a **Creator Style Blueprint** (`fireship`, `mrbeast`, `3blue1brown`, `ali_abdaal`, `hormozi`, or any `@username`):

```bash
python skill_customizer.py --skill viral-hook-shorts --creator mrbeast --niche "AI Coding" --platform "YouTube Shorts" --duration 45
```

---

## 🧩 All 33 Ready-Made `SKILL.md` Templates

<!-- SKILLS_LIST:START -->
| Skill Template | Category | Best Use Case |
| --- | --- | --- |
| [`ai-news-60s-brief`](skills/ai-news-60s-brief/SKILL.md) | General & Viral | Turn breaking AI releases, GitHub launches, and tech news into crisp 60-second news briefings with headline cards and live B-roll. |
| [`ai-tool-review-versus`](skills/ai-tool-review-versus/SKILL.md) | Tech & Tutorials | Produce high-search-view "Tool A vs Tool B" comparison videos with side-by-side tests, pricing verdict, and clear winner scorecard. |
| [`before-after-transformation`](skills/before-after-transformation/SKILL.md) | General & Viral | Create high-contrast Before-vs-After split-screen or wipe transition videos for UI redesigns, code refactors, and AI workflows. |
| [`book-summary-visual`](skills/book-summary-visual/SKILL.md) | Education & Explainers | Distill non-fiction books into 60-second animated sketch/card summaries with 3 actionable rules. |
| [`career-resume-roast-fix`](skills/career-resume-roast-fix/SKILL.md) | Business & Career | Create viral resume, portfolio, and LinkedIn profile teardown & fix videos for job-seekers. |
| [`changelog-to-shorts`](skills/changelog-to-shorts/SKILL.md) | General & Viral | Convert any GitHub release, PR diff, or breakout repo into a kinetic-typography 9:16 vertical Short using Remotion or Hyperframes. |
| [`coding-bug-storytime`](skills/coding-bug-storytime/SKILL.md) | Tech & Tutorials | Turn real debugging disasters, outages, and 1-line coding bugs into gripping developer storytime videos. |
| [`comfyui-ltx-wan-pipeline`](skills/comfyui-ltx-wan-pipeline/SKILL.md) | General & Viral | Local GPU 9:16 video pipeline using ComfyUI with Wan 2.2 or LTX-2.5, Whisper timestamps, and FFmpeg vertical cropping. |
| [`cooking-60s-overhead-recipe`](skills/cooking-60s-overhead-recipe/SKILL.md) | Gaming & Lifestyle | Produce snappy ASMR overhead recipe videos with ingredient popups, sizzle audio peaks, and final money-shot reveal. |
| [`ecommerce-product-ugc-ad`](skills/ecommerce-product-ugc-ad/SKILL.md) | E-Commerce & UGC | Script and assemble 30-second UGC problem-agitate-solve product ads optimized for Reels, TikTok, and Meta Ads. |
| [`faceless-facts-top5`](skills/faceless-facts-top5/SKILL.md) | Faceless & Viral Shorts | Generate high-retention "Top 5..." countdown faceless listicle videos with escalating curiosity and fast B-roll swaps. |
| [`finance-compound-visualizer`](skills/finance-compound-visualizer/SKILL.md) | Business & Career | Explain investing, compound math, salaries, and SaaS economics using animated growth curves and dollar counters. |
| [`fitness-form-breakdown`](skills/fitness-form-breakdown/SKILL.md) | Gaming & Lifestyle | Create high-save "Wrong vs Right" exercise form correction videos with joint angle overlays and set/rep badges. |
| [`founder-build-in-public`](skills/founder-build-in-public/SKILL.md) | Business & Career | Document solo-founder "Day X of building..." updates with authentic metrics, setbacks, and ship logs. |
| [`gaming-highlight-montage`](skills/gaming-highlight-montage/SKILL.md) | Gaming & Lifestyle | Build beat-synced gaming clutch montages with velocity speed ramps, kill-feed zoom, and impact SFX. |
| [`generative-broll-director`](skills/generative-broll-director/SKILL.md) | General & Viral | Direct multi-shot generative AI videos (Gemini Omni Flash, Open-Sora, Wan) with cohesive lighting, camera movement, and first/last frame continuity. |
| [`github-repo-showcase`](skills/github-repo-showcase/SKILL.md) | General & Viral | Turn any GitHub repository README and live demo into a 45-second viral launch video for X, LinkedIn, and YouTube Shorts. |
| [`history-timeline-documentary`](skills/history-timeline-documentary/SKILL.md) | Education & Explainers | Build Vox / Johnny Harris-style animated map, newspaper-cutout, and timeline mini-documentary videos. |
| [`mcp-video-editor`](skills/mcp-video-editor/SKILL.md) | General & Viral | Control FFmpeg, Remotion, or ComfyUI programmatically from Antigravity or Claude Code via Model Context Protocol (MCP) tools. |
| [`motivational-cinematic-edit`](skills/motivational-cinematic-edit/SKILL.md) | Faceless & Viral Shorts | Craft high-contrast dark moody motivational reels pairing crisp speech audio, orchestral beat drops, and bold serif typography. |
| [`mrbeast-retention-challenge`](skills/mrbeast-retention-challenge/SKILL.md) | General & Viral | Structure high-stakes challenge or experiment videos with an immediate premise hook, escalating milestones, and zero dead-air pacing. |
| [`multilingual-avatar-dub`](skills/multilingual-avatar-dub/SKILL.md) | General & Viral | Localize tutorials and product updates into multiple languages using avatar lip-sync, translated hooks, and region-adapted captions. |
| [`podcast-clip-extractor`](skills/podcast-clip-extractor/SKILL.md) | General & Viral | Extract high-retention 30–60s vertical highlight clips from long interviews or podcasts with speaker reframing and word-synced captions. |
| [`productivity-system-desk`](skills/productivity-system-desk/SKILL.md) | Business & Career | Film or compose clean desk B-roll + Notion/AI workflow walkthroughs in Ali Abdaal style. |
| [`real-estate-luxury-tour`](skills/real-estate-luxury-tour/SKILL.md) | E-Commerce & UGC | Produce smooth speed-ramped property walkthrough videos with price, sq-ft, and neighborhood spec overlays. |
| [`reddit-story-gameplay-bg`](skills/reddit-story-gameplay-bg/SKILL.md) | Faceless & Viral Shorts | Assemble split-screen narration shorts pairing compelling stories with clean looping background footage and centered captions. |
| [`saas-demo-remotion`](skills/saas-demo-remotion/SKILL.md) | General & Viral | Generate crisp programmatic SaaS product demos, kinetic typography, and UI launch videos using React/Remotion or HTML-to-Video motion components. |
| [`science-curiosity-mythbuster`](skills/science-curiosity-mythbuster/SKILL.md) | Education & Explainers | Create Veritasium-style curiosity-gap science and physics mythbuster videos with visual experiments. |
| [`tech-explainer-manim`](skills/tech-explainer-manim/SKILL.md) | General & Viral | Create 3Blue1Brown-style technical, AI architecture, and coding concept explainer videos using Manim Python scenes and step-by-step visual intuition. |
| [`travel-cinematic-reel`](skills/travel-cinematic-reel/SKILL.md) | Gaming & Lifestyle | Edit beat-matched travel and street reels using whip-pan match cuts, location stamps, and color-graded B-roll. |
| [`tutorial-walkthrough-stepbystep`](skills/tutorial-walkthrough-stepbystep/SKILL.md) | Tech & Tutorials | Create crystal-clear screen-recorded step-by-step tutorials with auto-zoom callouts, chapter markers, and zero rambling. |
| [`unboxing-first-impressions`](skills/unboxing-first-impressions/SKILL.md) | E-Commerce & UGC | Create crisp macro tech unboxing and 45-second "3 Pros / 1 Con" first-impression review videos. |
| [`viral-hook-shorts`](skills/viral-hook-shorts/SKILL.md) | General & Viral | Produce high-retention vertical Shorts/Reels/TikToks using a 3-second hook, pattern interrupts every 3–5 seconds, burned-in dynamic captions, and FFmpeg assembly. |
<!-- SKILLS_LIST:END -->

---

## 🏆 Top 20 Video Repos & Skills (Auto-Updated Every 6 Hours)

<!-- VIDEO_TABLE:START -->
| # | Repository | Format | Language | Stars | Velocity | Score | Tier |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | Shorts & Automation (FFmpeg) | Python | 149,803 | 147.8/day | **98.7** | `Industry Standard` |
| 2 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Web / HTML-to-Video | TypeScript | 110,473 | 388.14/day | **96.8** | `Trending Rocket` |
| 3 | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | Generative AI Video | Python | 89,687 | 338.37/day | **96.3** | `Trending Rocket` |
| 4 | [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | Video Tools & Skills | TypeScript | 33,151 | 231.96/day | **90.9** | `Trending Rocket` |
| 5 | [jub0t/Concat](https://github.com/jub0t/Concat) | Shorts & Automation (FFmpeg) | Rust | 28,541 | 246.2/day | **90.2** | `Trending Rocket` |
| 6 | [storytold/filmcraft](https://github.com/storytold/filmcraft) | Shorts & Automation (FFmpeg) | Rust | 20,107 | 250.93/day | **90.1** | `Trending Rocket` |
| 7 | [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | React Code-to-Video (Remotion) | TypeScript | 80,363 | 33.91/day | **89.8** | `Industry Standard` |
| 8 | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | React Code-to-Video (Remotion) | TypeScript | 27,957 | 182.48/day | **89.6** | `Trending Rocket` |
| 9 | [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video) | Shorts & Automation (FFmpeg) | Python | 20,347 | 398.79/day | **88.6** | `Trending Rocket` |
| 10 | [latent-spaces/brag](https://github.com/latent-spaces/brag) | Web / HTML-to-Video | Python | 24,527 | 131.95/day | **88.1** | `Trending Rocket` |
| 11 | [HBAI-Ltd/Toonflow-app](https://github.com/HBAI-Ltd/Toonflow-app) | Shorts & Automation (FFmpeg) | TypeScript | 24,850 | 76.64/day | **87.6** | `Trending Rocket` |
| 12 | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | Shorts & Automation (FFmpeg) | Python | 17,850 | 166.68/day | **87.0** | `Trending Rocket` |
| 13 | [Anil-matcha/Open-Generative-AI](https://github.com/Anil-matcha/Open-Generative-AI) | Generative AI Video | JavaScript | 39,433 | 29.87/day | **86.9** | `Industry Standard` |
| 14 | [nexu-io/openmotion](https://github.com/nexu-io/openmotion) | Shorts & Automation (FFmpeg) | TypeScript | 20,351 | 91.55/day | **86.3** | `Trending Rocket` |
| 15 | [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | Explainer Animation (Manim) | Python | 44,510 | 18.5/day | **84.6** | `Industry Standard` |
| 16 | [doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director) | Shorts & Automation (FFmpeg) | Python | 12,686 | 91.68/day | **84.6** | `Trending Rocket` |
| 17 | [PopostAI/popost](https://github.com/PopostAI/popost) | Shorts & Automation (FFmpeg) | TypeScript | 5,879 | 193.43/day | **81.3** | `Trending Rocket` |
| 18 | [shinyobjectz/raea](https://github.com/shinyobjectz/raea) | Video Tools & Skills | TypeScript | 6,431 | 103.82/day | **80.3** | `Trending Rocket` |
| 19 | [mutonby/openshorts](https://github.com/mutonby/openshorts) | Shorts & Automation (FFmpeg) | Python | 10,681 | 29.25/day | **80.2** | `Rising Skill / Gem` |
| 20 | [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) | Video Tools & Skills | HTML | 3,858 | 291.87/day | **80.1** | `Trending Rocket` |
<!-- VIDEO_TABLE:END -->

⭐ **Star this repo if these video skills, visual previews, and rankings help your content go viral!**
---

## 🧪 Run Tests Locally
```bash
python -m unittest discover -s tests -v
```

## Mandatory Disclaimers & Open-Source Limitations

- **Open-Source Public Aggregation Only:** Entries, scores, and resource links are compiled automatically from public documentation, open-source repositories, and third-party vendor pages at sync time.
- **No Warranty & Subject to Change:** Free-tier limits, API credits, pricing models, benchmarks, and software licenses change frequently without notice. This project is provided **"as-is"** without guarantees of uptime, accuracy, or fitness for a particular purpose.
- **Verify Terms & Licensing Independently:** Always review each provider's official Terms of Service, privacy policy, and open-source license before production or commercial adoption. Trademarks belong to their respective owners.
