"""Sync live top video generation, programmatic video, and agent video skill repos."""

from __future__ import annotations

import json
import math
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

USER_AGENT = "Video-Skills-Hub/1.0 (+https://github.com/hemant2ai/Video-Skills-Hub)"

VIDEO_QUERIES: tuple[tuple[str, str, int], ...] = (
    ("Generative AI Video", "topic:video-generation stars:>500", 30),
    ("Text-to-Video", "topic:text-to-video stars:>400", 25),
    ("Video Editing & CLI", "topic:video-editing stars:>1000", 25),
    ("Remotion Skills", "topic:remotion stars:>100", 20),
    ("Manim Explainers", "topic:manim stars:>400", 20),
    ("Shorts Automation", "shorts video generator stars:>500", 20),
)


def _headers() -> dict[str, str]:
    headers = {"User-Agent": USER_AGENT, "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def _fetch_json(url: str, timeout: int = 10) -> Any:
    req = urllib.request.Request(url, headers=_headers())
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def infer_video_format(name: str, desc: str, topics: list[str]) -> str:
    hay = " ".join([name, desc, " ".join(topics)]).lower()
    if "remotion" in hay:
        return "React Code-to-Video (Remotion)"
    if "manim" in hay or "3b1b" in hay:
        return "Explainer Animation (Manim)"
    if "hyperframe" in hay or ("html" in hay and "video" in hay):
        return "Web / HTML-to-Video"
    if any(k in hay for k in ("avatar", "lipsync", "lip-sync", "portrait", "sadtalker", "talking")):
        return "AI Avatar & Lip-Sync"
    if any(k in hay for k in ("short", "reel", "tiktok", "ffmpeg", "moviepy", "montage", "concat", "subtitle", "caption", "editing")):
        return "Shorts & Automation (FFmpeg)"
    if any(k in hay for k in ("sora", "wan", "diffusion", "text-to-video", "video-generation", "generative")):
        return "Generative AI Video"
    return "Video Tools & Skills"


def _parse_utc(iso_str: str | None) -> datetime | None:
    if not iso_str:
        return None
    try:
        dt = datetime.fromisoformat(iso_str.strip().replace("Z", "+00:00"))
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def compute_video_score(*, stars: int, forks: int, created_at: str, pushed_at: str, now: datetime | None = None) -> tuple[float, float, str]:
    ref = now or datetime.now(timezone.utc)
    c_dt = _parse_utc(created_at)
    p_dt = _parse_utc(pushed_at)
    age_days = max(1.0, (ref - c_dt).total_seconds() / 86400.0) if c_dt else 365.0
    velocity = round(stars / age_days, 2)

    star_pts = min(45.0, (math.log10(max(stars, 1)) / 5.3) * 45.0)
    vel_pts = min(25.0, (math.log10(max(velocity * 10.0, 1.0)) / 3.2) * 25.0)
    fork_pts = min(15.0, (math.log10(max(forks, 1)) / 4.3) * 15.0)
    days_push = max(0.0, (ref - p_dt).total_seconds() / 86400.0) if p_dt else 999.0
    fresh_pts = 15.0 if days_push <= 7 else (12.0 if days_push <= 30 else (8.0 if days_push <= 90 else (4.0 if days_push <= 180 else 0.0)))
    score = round(min(100.0, star_pts + vel_pts + fork_pts + fresh_pts), 1)

    recent_2026 = bool(c_dt and c_dt.year >= 2026)
    if (recent_2026 and stars >= 500) or (velocity >= 50.0 and stars < 40000):
        tier = "Trending Rocket"
    elif stars >= 25000:
        tier = "Industry Standard"
    elif 500 <= stars < 15000 and days_push <= 60:
        tier = "Rising Skill / Gem"
    else:
        tier = "Top Video Tool"
    return score, velocity, tier


def normalize_video_repo(item: dict[str, Any], *, forced_format: str = "", now: datetime | None = None) -> dict[str, Any]:
    full_name = str(item.get("full_name") or "").strip()
    desc = str(item.get("description") or "").strip()[:220]
    topics = [str(t) for t in (item.get("topics") or [])[:6]]
    stars = int(item.get("stargazers_count") or 0)
    forks = int(item.get("forks_count") or 0)
    created_at = str(item.get("created_at") or "")
    pushed_at = str(item.get("pushed_at") or "")
    score, velocity, tier = compute_video_score(
        stars=stars, forks=forks, created_at=created_at, pushed_at=pushed_at, now=now
    )
    fmt = forced_format or infer_video_format(full_name, desc, topics)
    return {
        "rank": 0,
        "full_name": full_name,
        "url": str(item.get("html_url") or f"https://github.com/{full_name}"),
        "description": desc,
        "format": fmt,
        "language": str(item.get("language") or "Multi").strip(),
        "stars": stars,
        "forks": forks,
        "velocity": velocity,
        "score": score,
        "tier": tier,
        "topics": topics,
        "pushed_at": pushed_at[:10],
    }


def sync_video_repos(
    featured_path: Path,
    *,
    fetch_fn: Any = _fetch_json,
    sleep_sec: float = 0.6,
) -> tuple[list[dict[str, Any]], list[str]]:
    by_name: dict[str, dict[str, Any]] = {}
    warnings: list[str] = []
    now = datetime.now(timezone.utc)

    for label, query, per_page in VIDEO_QUERIES:
        url = f"https://api.github.com/search/repositories?q={urllib.parse.quote(query, safe='')}&sort=stars&order=desc&per_page={per_page}"
        try:
            data = fetch_fn(url)
            for item in data.get("items", []):
                fn = str(item.get("full_name") or "").strip()
                if fn:
                    by_name[fn.lower()] = normalize_video_repo(item, now=now)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError) as exc:
            warnings.append(f"Search ({label}): {exc}")
        if sleep_sec > 0:
            time.sleep(sleep_sec)

    if featured_path.exists():
        featured = json.loads(featured_path.read_text(encoding="utf-8"))
        for idx, entry in enumerate(featured):
            slug = str(entry.get("repo") or "").strip()
            if "/" not in slug:
                continue
            key = slug.lower()
            fmt = str(entry.get("format") or "")
            if key in by_name:
                if fmt:
                    by_name[key]["format"] = fmt
                continue
            if idx >= 4 and not (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")):
                continue
            try:
                item = fetch_fn(f"https://api.github.com/repos/{slug}")
                by_name[key] = normalize_video_repo(item, forced_format=fmt, now=now)
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError) as exc:
                warnings.append(f"Featured ({slug}): {exc}")

    ranked = sorted(by_name.values(), key=lambda r: (r["score"], r["stars"]), reverse=True)
    for pos, repo in enumerate(ranked, start=1):
        repo["rank"] = pos
    return ranked, warnings
