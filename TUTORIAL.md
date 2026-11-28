# 📖 Tutorial: How to Use Video Skills Hub

Welcome to **Video Skills Hub**! Here is the complete step-by-step guide to picking the right video format, customizing one of our **30 ready-made `SKILL.md` skills**, and using them inside **Antigravity** or **Claude Code** to create high-retention videos.

---

## Step 1: Choose Your Video Format (Which One Works Best?)

Open the **[Interactive Studio](https://hemant2ai.github.io/Video-Skills-Hub/)** → **📊 Visual Format Comparison**:

- **Faceless Shorts / Reels / TikToks at $0 cost:** Use **FFmpeg + TTS + Captions** (`viral-hook-shorts`, `faceless-facts-top5`, `reddit-story-gameplay-bg`).
- **SaaS Product Launches & UI Motion:** Use **Web / HTML-to-Video (`Hyperframes`)** or **React (`Remotion`)** (`saas-demo-remotion`, `github-repo-showcase`).
- **Coding, Math & AI Architecture Explainers:** Use **Manim** (`tech-explainer-manim`, `finance-compound-visualizer`).
- **Cinematic B-Roll & Storytelling:** Use **Generative AI Video (`Omni Flash` / `Open-Sora`)** (`generative-broll-director`, `motivational-cinematic-edit`).
- **Global Multilingual Reach:** Use **AI Avatar & Lip-Sync** (`multilingual-avatar-dub`).

---

## Step 2: Customize a Skill (No Coding Required)

1. Go to the **🎬 30-Skill Viral Studio** tab on `https://hemant2ai.github.io/Video-Skills-Hub/`.
2. Filter by **Category** (`Tech & Tutorials`, `Education & Explainers`, `Business & Career`, `E-Commerce & UGC`, `Gaming & Lifestyle`, `Faceless & Viral Shorts`).
3. Choose a **Creator Style Blueprint** (`Fireship`, `MrBeast`, `3Blue1Brown`, `Ali Abdaal`, `Hormozi`) **or enter any custom `@username`**.
4. Enter your **Topic/Niche**, **Platform**, **Duration**, and **Hook Style**, then click **Download `SKILL.md`** or **Copy `SKILL.md`**.

Or customize from the command line:

```bash
python skill_customizer.py --skill career-resume-roast-fix --creator hormozi --niche "Tech Resumes" --duration 45 -o my-skill/SKILL.md
```

---

## Step 3: Install Skills Directly into Antigravity or Claude Code

Clone the repository once and run `install_skills.py`:

```bash
git clone https://github.com/hemant2ai/Video-Skills-Hub.git
cd Video-Skills-Hub

# Install all 30 skills into Antigravity (~/.gemini/antigravity/skills)
python install_skills.py --target antigravity

# Install all 30 skills into Claude Code (~/.claude/skills)
python install_skills.py --target claude

# Or install into both at the same time
python install_skills.py --target all
```

To install a single skill only:

```bash
python install_skills.py --target antigravity --skill github-repo-showcase
```

---

## Step 4: Generate Your First Video With an AI Agent

Once installed, prompt Antigravity or Claude Code like this:

- **Launch Video for Your GitHub Repo:**
  > *"Use the `github-repo-showcase` skill to turn `README.md` into a 45-second launch video script, shot list, and Remotion/FFmpeg render plan."*
- **Daily Viral Shorts:**
  > *"Use the `viral-hook-shorts` skill with a Fireship-style pace to create a 30-second YouTube Short explaining how RAG works, including caption timestamps and an FFmpeg burn-in command."*
- **E-Commerce UGC Ad:**
  > *"Use the `ecommerce-product-ugc-ad` skill to write a 30-second problem-agitate-solve script and shot breakdown for our ergonomic laptop stand."*

---

## Step 5: Keep the Top Repos Leaderboard Fresh

```bash
python updater.py
```

Or enable GitHub Actions (**Settings → Actions → General → Read and write permissions**) so `.github/workflows/auto-radar.yml` syncs top video repositories automatically every 6 hours.
