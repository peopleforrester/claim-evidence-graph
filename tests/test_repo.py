# ABOUTME: Checks the repository's stated contract: what the README promises, the license, and the declared test command.
# ABOUTME: Standard library only, so the Test command runs on any machine with python3 and no install step.

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEST_COMMAND = "python3 -m unittest discover -s tests"


class ReadmeTest(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_title_names_the_repo(self):
        first_line = self.text.splitlines()[0]
        self.assertEqual(first_line, "# claim-evidence-graph")

    def test_states_the_four_grades(self):
        for grade in ("Strong", "Moderate", "Contested", "Thin"):
            with self.subTest(grade=grade):
                self.assertRegex(self.text, rf"\b{grade}\b")

    def test_says_claims_link_to_studies(self):
        self.assertIn("claims linked to their studies", self.text)


class LicenseTest(unittest.TestCase):
    def test_is_apache_2(self):
        text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("Apache License", text)
        self.assertIn("Version 2.0, January 2004", text)


class AgentsTest(unittest.TestCase):
    def setUp(self):
        self.lines = (ROOT / "AGENTS.md").read_text(encoding="utf-8").splitlines()

    def test_declares_the_test_command_on_its_own_line(self):
        self.assertIn(f"Test command: `{TEST_COMMAND}`", self.lines)

    def test_declares_no_e2e_command_while_no_e2e_tests_exist(self):
        e2e = [line for line in self.lines if line.startswith("E2E command:")]
        if (ROOT / "e2e").exists():
            self.assertEqual(len(e2e), 1, "e2e/ exists, so AGENTS.md must declare one E2E command")
        else:
            self.assertEqual(e2e, [], "AGENTS.md declares an E2E command but no e2e/ tests exist")


class TestFilesTest(unittest.TestCase):
    def test_every_python_file_starts_with_two_aboutme_lines(self):
        for path in sorted(ROOT.glob("tests/**/*.py")):
            with self.subTest(path=str(path.relative_to(ROOT))):
                head = path.read_text(encoding="utf-8").splitlines()[:2]
                self.assertEqual(len(head), 2)
                for line in head:
                    self.assertTrue(re.match(r"# ABOUTME: \S", line), line)


if __name__ == "__main__":
    unittest.main()
