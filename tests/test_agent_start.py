"""An agent can start every skill (0.13.1). It tells the person in one line and carries on; it never waits for a yes."""
import unittest

from scripts.dev.lint_frontmatter import parse_frontmatter
from tests._skills import COURTESY, REPO, flat

ALWAYS = {"check", "humanize", "plain-language", "write", "read-only"}  # started on their own before 0.13.1 too


class AgentStart(unittest.TestCase):
    def test_no_skill_is_manual_only(self):
        for f in sorted(REPO.glob("skills/*/SKILL.md")):
            with self.subTest(skill=f.parent.name):
                fm = parse_frontmatter(f.read_text(encoding="utf-8"))
                self.assertNotIn("disable-model-invocation", fm)
                self.assertNotIn("manual only", fm["description"].lower())

    def test_the_rest_say_so_and_carry_on(self):
        rest = {p.parent.name for p in REPO.glob("skills/*/SKILL.md")} - ALWAYS
        self.assertEqual(len(rest), 9)
        for name in sorted(rest):
            with self.subTest(skill=name):
                self.assertIn(COURTESY, flat((REPO / "skills" / name / "SKILL.md").read_text(encoding="utf-8")))

    def test_nothing_shipped_still_calls_a_skill_manual(self):
        for folder in ("skills", "guides", "hosts"):
            for f in sorted((REPO / folder).rglob("*.md")):
                with self.subTest(file=f.relative_to(REPO).as_posix()):
                    text = flat(f.read_text(encoding="utf-8")).lower()
                    for old in ("manual-only", "manual only", "only when you call", "skills are manual"):
                        self.assertNotIn(old, text)

    def test_setup_says_it_and_goes_on(self):
        text = flat((REPO / "skills/setup/SKILL.md").read_text(encoding="utf-8"))
        self.assertIn("carry on without waiting for an answer", text)
        self.assertIn("Only on their request:", text)
        self.assertIn("If they didn't ask for setup at all, stop after step 1's status", text)
        self.assertIn("never turn on a piece their config sets to off", text)
        self.assertIn("Pass only the pieces you're changing", text)


if __name__ == "__main__":
    unittest.main()
