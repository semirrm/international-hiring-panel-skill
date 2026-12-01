import unittest
from pathlib import Path
import hashlib

ROOT = Path(__file__).resolve().parents[1] / "skills/hiring-panel"

class InternationalTests(unittest.TestCase):
    def test_legacy_exact_blob(self):
        data = (ROOT / "references/legacy.md").read_bytes()
        blob = b"blob " + str(len(data)).encode() + b"\0" + data
        self.assertEqual(hashlib.sha1(blob).hexdigest(), "b8642f808ff7ed7af9db64a33530925ea5fb8ac4")

    def test_original_panel_retained(self):
        skill = (ROOT / "SKILL.md").read_text()
        legacy = (ROOT / "references/legacy.md").read_text()
        for heading in ("## 2. The automated screen", "## 3. The hiring manager", "## 4. Five readers, alone", "## 5. What is wrong", "## 6. Rebuild it", "## 7. Write the result"):
            self.assertIn(heading, skill)
        for section in legacy.split("## ")[2:]:
            self.assertIn(section, skill)

    def test_references(self):
        for country in ("PL", "DE", "US", "UK", "international"):
            self.assertTrue((ROOT / "references/countries" / (country + ".md")).is_file())
        for agent in ("local-recruiter", "industry-expert", "language-reviewer", "final-arbiter"):
            self.assertTrue((ROOT / "agents" / (agent + ".md")).is_file())

if __name__ == "__main__":
    unittest.main()
