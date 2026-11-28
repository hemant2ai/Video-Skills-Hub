"""Customize any SKILL.md video template with niche, platform, hook style, and creator blueprint."""

from __future__ import annotations

import argparse
from pathlib import Path

SKILLS_DIR = Path(__file__).resolve().parent / "skills"

CREATOR_BLUEPRINTS: dict[str, dict[str, str]] = {
    "fireship": {
        "label": "Fireship-Style (100-Second Fast Tech Breakdown)",
        "pacing": "Ultra-fast cuts every 1.5–2.5s, dry developer humor, crisp terminal + meme B-roll.",
        "default_hook": "Bold 1-line tech claim + rapid architecture overview.",
    },
    "3blue1brown": {
        "label": "3Blue1Brown-Style (Visual Intuition First)",
        "pacing": "Calm narration, progressive geometric diagrams, zero clutter, 0.6s visual pauses.",
        "default_hook": "Surprising visual puzzle before showing any formula or code.",
    },
    "mrbeast": {
        "label": "MrBeast-Style (High-Stakes Fast-Cut Retention)",
        "pacing": "Immediate 0–3s stakes, escalating checkpoints, high-energy payoff with zero outro fluff.",
        "default_hook": "State the challenge & stakes in frame 1.",
    },
    "ali_abdaal": {
        "label": "Ali Abdaal-Style (Clean Productivity + B-Roll)",
        "pacing": "Warm conversational tone, subtle overhead desk/UI B-roll, clean chapter cards.",
        "default_hook": "Relatable personal problem + 3 structured takeaways.",
    },
    "hormozi": {
        "label": "Hormozi-Style (Bold Captions + Direct Value)",
        "pacing": "Direct punchy sentences, high-contrast centered kinetic captions, zero filler words.",
        "default_hook": "Contrarian insight + exact step-by-step playbook.",
    },
}


def list_skills(skills_dir: Path = SKILLS_DIR) -> list[str]:
    if not skills_dir.exists():
        return []
    return sorted(p.name for p in skills_dir.iterdir() if p.is_dir() and (p / "SKILL.md").exists())


def resolve_creator_style(creator: str) -> str:
    cleaned = creator.strip()
    if not cleaned:
        return "Balanced High-Retention Creator Style"
    key = cleaned.lstrip("@").lower().replace("-", "_")
    if key in CREATOR_BLUEPRINTS:
        bp = CREATOR_BLUEPRINTS[key]
        return f"{bp['label']} — {bp['pacing']}"
    return f"Inspired by {cleaned} (replicate their hook rhythm, pacing, and visual clarity)"


def customize_skill(
    skill_name: str,
    *,
    niche: str = "AI Tools & Coding",
    platform: str = "YouTube Shorts (9:16)",
    duration: int = 45,
    hook_style: str = "Contrarian / Curiosity Gap",
    creator: str = "fireship",
    skills_dir: Path = SKILLS_DIR,
) -> str:
    skill_path = skills_dir / skill_name / "SKILL.md"
    if not skill_path.exists():
        available = ", ".join(list_skills(skills_dir))
        raise FileNotFoundError(f"Unknown skill '{skill_name}'. Available: {available}")

    creator_style = resolve_creator_style(creator)
    template = skill_path.read_text(encoding="utf-8")
    header = (
        f"<!-- Customized via Video-Skills-Hub -->\n"
        f"<!-- Niche: {niche} | Platform: {platform} | Duration: {duration}s | Creator Style: {creator_style} -->\n\n"
    )
    customized = (
        template.replace("{{NICHE}}", niche)
        .replace("{{PLATFORM}}", platform)
        .replace("{{DURATION}}", str(duration))
        .replace("{{HOOK_STYLE}}", hook_style)
        .replace("{{CREATOR_STYLE}}", creator_style)
    )
    if "{{CREATOR_STYLE}}" not in template:
        customized += f"\n## Creator Style Blueprint\n- **Reference Style:** {creator_style}\n"
    return header + customized


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Customize a viral video SKILL.md template.")
    parser.add_argument("--list", action="store_true", help="List available video skills.")
    parser.add_argument("-s", "--skill", default="viral-hook-shorts", help="Skill folder name.")
    parser.add_argument("-n", "--niche", default="AI Tools & Coding")
    parser.add_argument("-p", "--platform", default="YouTube Shorts (9:16)")
    parser.add_argument("-d", "--duration", type=int, default=45)
    parser.add_argument("--hook", default="Contrarian / Curiosity Gap")
    parser.add_argument("--creator", default="fireship", help="Preset (fireship, 3blue1brown, mrbeast, ali_abdaal, hormozi) or @username.")
    parser.add_argument("-o", "--output", type=Path, help="Optional file path to save customized SKILL.md")
    args = parser.parse_args(argv)

    if args.list:
        print("Available skills:", ", ".join(list_skills()))
        return 0

    rendered = customize_skill(
        args.skill,
        niche=args.niche,
        platform=args.platform,
        duration=args.duration,
        hook_style=args.hook,
        creator=args.creator,
    )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
        print(f"Saved customized SKILL.md to {args.output}")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
