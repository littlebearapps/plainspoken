"""Per-component description caps, so the always-on budget is controlled offline.

Every skill and agent is listed in every session, so an agent can start any of them. Each task that adds a component adds its row."""
import unittest
from pathlib import Path

from scripts.dev.lint_frontmatter import parse_frontmatter

REPO = Path(__file__).resolve().parents[1]
CAPS = {
    "skills/check/SKILL.md": 280,
    "skills/humanize/SKILL.md": 200,
    "skills/voice/SKILL.md": 160,
    "skills/plain-language/SKILL.md": 240,
    "skills/copy-audit/SKILL.md": 160,
    "skills/register-check/SKILL.md": 160,
    "skills/adapt/SKILL.md": 160,
    "skills/write/SKILL.md": 240,
    "skills/claims/SKILL.md": 160,
    "skills/reader-value/SKILL.md": 160,
    "skills/kaizen/SKILL.md": 160,
    "skills/setup/SKILL.md": 160,
    "skills/doctor/SKILL.md": 160,
    "skills/read-only/SKILL.md": 90,
    # The four reviewing agents are only ever started by name, from a skill, so their listing says which (#245).
    "agents/tells-judge.md": 60,
    "agents/cold-reader.md": 60,
    "agents/claims-checker.md": 60,
    "agents/delivery-checker.md": 60,
    "agents/mining-drafter.md": 30,  # ~10 tokens were left; it's only ever started by name, from kaizen mine
}


class Descriptions(unittest.TestCase):
    def test_caps(self):
        for rel, cap in CAPS.items():
            with self.subTest(rel=rel):
                desc = parse_frontmatter((REPO / rel).read_text(encoding="utf-8"))["description"]
                self.assertLessEqual(len(desc), cap)

    def test_every_skill_and_agent_has_a_cap(self):
        found = {p.relative_to(REPO).as_posix() for p in (*REPO.glob("skills/*/SKILL.md"), *REPO.glob("agents/*.md"))}
        self.assertEqual(found - set(CAPS), set())
