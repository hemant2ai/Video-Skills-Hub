"""Unit tests for Video-Skills-Hub sync, format scoring, installer, and 30 SKILL.md templates."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from install_skills import install_skills
from skill_customizer import customize_skill, list_skills, resolve_creator_style
from sync_video_radar import compute_video_score, infer_video_format, sync_video_repos
from updater import load_skills_catalog

ROOT = Path(__file__).resolve().parents[1]


class TestVideoSkillsHub(unittest.TestCase):
    def test_30_skills_exist_and_customize_with_creator_style(self) -> None:
        skills = list_skills()
        self.assertGreaterEqual(len(skills), 30)
        catalog = load_skills_catalog()
        self.assertEqual(len(catalog), len(skills))

        for entry in catalog:
            self.assertTrue(entry["description"], f"Missing description for {entry['id']}")
            rendered = customize_skill(
                entry["id"],
                niche="AI Coding",
                platform="YouTube Shorts",
                duration=30,
                creator="mrbeast",
            )
            self.assertIn("AI Coding", rendered)
            self.assertIn("YouTube Shorts", rendered)
            self.assertIn("MrBeast-Style", rendered)
            self.assertNotIn("{{NICHE}}", rendered)
            self.assertNotIn("{{CREATOR_STYLE}}", rendered)

        self.assertIn("@veritasium", resolve_creator_style("@veritasium"))

    def test_install_skills_into_custom_directory(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "agent-skills"
            installed = install_skills(target="custom", custom_dest=dest, skill_names=["viral-hook-shorts"])
            self.assertEqual(len(installed), 1)
            self.assertTrue((dest / "viral-hook-shorts" / "SKILL.md").exists())

    def test_preview_svgs_exist_for_all_formats(self) -> None:
        formats = json.loads((ROOT / "formats.json").read_text(encoding="utf-8"))
        self.assertEqual(len(formats), 6)
        for fmt in formats:
            self.assertTrue((ROOT / fmt["preview"]).exists(), f"Missing preview SVG: {fmt['preview']}")

    def test_format_inference_and_scoring(self) -> None:
        self.assertEqual(infer_video_format("remotion-dev/remotion", "Create videos in React", ["remotion"]), "React Code-to-Video (Remotion)")
        self.assertEqual(infer_video_format("3b1b/manim", "Math animation engine", []), "Explainer Animation (Manim)")
        self.assertEqual(infer_video_format("mutonby/openshorts", "FFmpeg shorts clipper", ["ffmpeg"]), "Shorts & Automation (FFmpeg)")
        score, vel, tier = compute_video_score(
            stars=50000,
            forks=4000,
            created_at="2024-01-01T00:00:00Z",
            pushed_at="2026-11-27T00:00:00Z",
        )
        self.assertGreater(score, 70.0)
        self.assertGreater(vel, 0.0)
        self.assertIn(tier, {"Trending Rocket", "Industry Standard", "Rising Skill / Gem", "Top Video Tool"})

    def test_sync_video_repos_mocked(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            feat = Path(tmp) / "featured.json"
            feat.write_text(json.dumps([{"repo": "remotion-dev/remotion", "format": "React Code-to-Video (Remotion)"}]), encoding="utf-8")

            def fake_fetch(url: str) -> dict[str, object]:
                if "search/repositories" in url:
                    return {
                        "items": [
                            {
                                "full_name": "heygen-com/hyperframes",
                                "description": "HTML to video studio",
                                "topics": ["video-generation"],
                                "language": "TypeScript",
                                "stargazers_count": 90000,
                                "forks_count": 4000,
                                "created_at": "2026-02-01T00:00:00Z",
                                "pushed_at": "2026-11-26T00:00:00Z",
                            }
                        ]
                    }
                return {
                    "full_name": "remotion-dev/remotion",
                    "description": "Make videos programmatically with React",
                    "topics": ["remotion"],
                    "language": "TypeScript",
                    "stargazers_count": 25000,
                    "forks_count": 1500,
                    "created_at": "2021-01-01T00:00:00Z",
                    "pushed_at": "2026-11-27T00:00:00Z",
                }

            repos, warnings = sync_video_repos(feat, fetch_fn=fake_fetch, sleep_sec=0.0)
            self.assertEqual(warnings, [])
            self.assertEqual(len(repos), 2)
            self.assertEqual(repos[0]["rank"], 1)


if __name__ == "__main__":
    unittest.main()
