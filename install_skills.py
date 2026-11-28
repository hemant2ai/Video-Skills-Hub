"""Install Video-Skills-Hub SKILL.md templates directly into Antigravity or Claude Code."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILLS_SRC = ROOT / "skills"


def target_directories(target: str, custom_dest: Path | None = None) -> list[Path]:
    home = Path.home()
    if target == "custom":
        if not custom_dest:
            raise ValueError("--dest is required when --target is custom")
        return [custom_dest]
    mapping = {
        "antigravity": [home / ".gemini" / "antigravity" / "skills"],
        "claude": [home / ".claude" / "skills"],
        "project-claude": [Path.cwd() / ".claude" / "skills"],
        "all": [
            home / ".gemini" / "antigravity" / "skills",
            home / ".claude" / "skills",
        ],
    }
    if target not in mapping:
        raise ValueError(f"Unsupported target: {target}")
    return mapping[target]


def install_skills(
    *,
    target: str = "antigravity",
    skill_names: list[str] | None = None,
    custom_dest: Path | None = None,
    src_dir: Path = SKILLS_SRC,
    dry_run: bool = False,
) -> list[Path]:
    available = sorted(p.name for p in src_dir.iterdir() if p.is_dir() and (p / "SKILL.md").exists())
    chosen = skill_names or available
    for name in chosen:
        if name not in available:
            raise FileNotFoundError(f"Skill '{name}' not found. Available: {', '.join(available)}")

    dest_roots = target_directories(target, custom_dest=custom_dest)
    installed_paths: list[Path] = []
    for dest_root in dest_roots:
        for name in chosen:
            src_skill = src_dir / name
            dst_skill = dest_root / name
            if not dry_run:
                dst_skill.parent.mkdir(parents=True, exist_ok=True)
                shutil.copytree(src_skill, dst_skill, dirs_exist_ok=True)
            installed_paths.append(dst_skill)
    return installed_paths


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Install Video-Skills-Hub skills into Antigravity or Claude Code.")
    parser.add_argument(
        "-t",
        "--target",
        choices=["antigravity", "claude", "project-claude", "all", "custom"],
        default="antigravity",
        help="Destination agent skills directory (default: antigravity).",
    )
    parser.add_argument("-s", "--skill", action="append", help="Specific skill name(s) to install (default: all).")
    parser.add_argument("--dest", type=Path, help="Custom directory when --target custom is used.")
    parser.add_argument("--dry-run", action="store_true", help="Preview installation paths without copying files.")
    args = parser.parse_args(argv)

    paths = install_skills(
        target=args.target,
        skill_names=args.skill,
        custom_dest=args.dest,
        dry_run=args.dry_run,
    )
    prefix = "[DRY RUN] Would install" if args.dry_run else "Installed"
    print(f"{prefix} {len(paths)} skill folder(s):")
    for p in paths:
        print(f"  - {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
