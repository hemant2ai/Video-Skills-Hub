"""Update Repos.csv, data/video_radar.json, and README.md leaderboards."""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from sync_video_radar import sync_video_repos

ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "Repos.csv"
JSON_PATH = ROOT / "data" / "video_radar.json"
FORMATS_PATH = ROOT / "formats.json"
FEATURED_PATH = ROOT / "featured_repos.json"
README_PATH = ROOT / "README.md"

CSV_FIELDS = ["Rank", "Repository", "Format", "Language", "Stars", "Forks", "Velocity", "Score", "Tier", "Updated", "URL", "Description"]
STATS_START = "<!-- VIDEO_STATS:START -->"
STATS_END = "<!-- VIDEO_STATS:END -->"
TABLE_START = "<!-- VIDEO_TABLE:START -->"
TABLE_END = "<!-- VIDEO_TABLE:END -->"


def _replace_block(text: str, start: str, end: str, body: str) -> str:
    pattern = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.DOTALL)
    return pattern.sub(f"{start}\n{body}\n{end}", text, count=1) if pattern.search(text) else text


def _esc(val: str) -> str:
    return val.replace("|", "\\|").replace("\n", " ").strip()


def write_csv(repos: list[dict[str, object]], csv_path: Path = CSV_PATH) -> None:
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for r in repos:
            writer.writerow(
                {
                    "Rank": r["rank"],
                    "Repository": r["full_name"],
                    "Format": r["format"],
                    "Language": r["language"],
                    "Stars": r["stars"],
                    "Forks": r["forks"],
                    "Velocity": r["velocity"],
                    "Score": r["score"],
                    "Tier": r["tier"],
                    "Updated": r["pushed_at"],
                    "URL": r["url"],
                    "Description": r["description"],
                }
            )


def update_readme(repos: list[dict[str, object]], readme_path: Path = README_PATH) -> None:
    if not readme_path.exists():
        return
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    by_fmt = Counter(str(r["format"]) for r in repos)
    stats_md = (
        f"- **Last Synced:** {today} (UTC)\n"
        f"- **Tracked Video Repos & Skills:** {len(repos)}\n"
        f"- **Formats:** " + ", ".join(f"{k} (`{v}`)" for k, v in by_fmt.most_common())
    )

    lines = [
        "| # | Repository | Format | Language | Stars | Velocity | Score | Tier |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in repos[:20]:
        lines.append(
            f"| {r['rank']} | [{_esc(str(r['full_name']))}]({r['url']}) | {_esc(str(r['format']))} | "
            f"{_esc(str(r['language']))} | {int(r['stars']):,} | {r['velocity']}/day | **{r['score']}** | `{r['tier']}` |"
        )

    content = readme_path.read_text(encoding="utf-8")
    content = _replace_block(content, STATS_START, STATS_END, stats_md)
    content = _replace_block(content, TABLE_START, TABLE_END, "\n".join(lines))
    readme_path.write_text(content, encoding="utf-8")


def run_update(*, sleep_sec: float = 0.6) -> dict[str, object]:
    repos, warnings = sync_video_repos(FEATURED_PATH, sleep_sec=sleep_sec)
    if not repos and JSON_PATH.exists():
        repos = json.loads(JSON_PATH.read_text(encoding="utf-8")).get("repos", [])

    formats = json.loads(FORMATS_PATH.read_text(encoding="utf-8")) if FORMATS_PATH.exists() else []
    write_csv(repos, CSV_PATH)
    JSON_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "as_of_date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "total": len(repos),
        "formats": formats,
        "repos": repos,
    }
    JSON_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    update_readme(repos, README_PATH)
    return {"total": len(repos), "warnings": warnings, "by_tier": dict(Counter(str(r["tier"]) for r in repos))}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sync top video repos and update Video-Skills-Hub.")
    parser.add_argument("--fast", action="store_true")
    args = parser.parse_args(argv)
    summary = run_update(sleep_sec=0.2 if args.fast else 0.6)
    print(f"Synced {summary['total']} video repos: {summary['by_tier']}")
    for w in summary["warnings"]:  # type: ignore[attr-defined]
        print(f"Warning: {w}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
