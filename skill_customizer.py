"""Customize any SKILL.md video template with your niche, platform, hook style, and duration."""

from __future__ import annotations

import argparse
from pathlib import Path

SKILLS_DIR = Path(__file__).resolve().parent / "skills"


def list_skills(skills_dir: Path = SKILLS_DIR) -> list[str]:
    if not skills_dir.exists():
        return []
    return sorted(p.name for p in skills_dir.iterdir() if p.is_dir() and (p / "SKILL.md").exists())


def customize_skill(
    skill_name: str,
    *,
    niche: str = "AI Tools & Coding",
    platform: str = "YouTube Shorts (9:16)",
    duration: int = 45,
    hook_style: str = "Contrarian / Curiosity Gap",
    skills_dir: Path = SKILLS_DIR,
) -> str:
    skill_path = skills_dir / skill_name / "SKILL.md"
    if not skill_path.exists():
        available = ", ".join(list_skills(skills_dir))
        raise FileNotFoundError(f"Unknown skill '{skill_name}'. Available: {available}")

    template = skill_path.read_text(encoding="utf-8")
    header = (
        f"<!-- Customized via Video-Skills-Hub -->\n"
        f"<!-- Niche: {niche} | Platform: {platform} | Target Duration: {duration}s | Hook: {hook_style} -->\n\n"
    )
    customized = (
        template.replace("{{NICHE}}", niche)
        .replace("{{PLATFORM}}", platform)
        .replace("{{DURATION}}", str(duration))
        .replace("{{HOOK_STYLE}}", hook_style)
    )
    return header + customized


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Customize a viral video SKILL.md template.")
    parser.add_argument("--list", action="store_true", help="List available video skills.")
    parser.add_argument("-s", "--skill", default="viral-hook-shorts", help="Skill folder name.")
    parser.add_argument("-n", "--niche", default="AI Tools & Coding")
    parser.add_argument("-p", "--platform", default="YouTube Shorts (9:16)")
    parser.add_argument("-d", "--duration", type=int, default=45)
    parser.add_argument("--hook", default="Contrarian / Curiosity Gap")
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
