"""Check validator diagnostics without using the real skill metadata."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().with_name("validate_openai_agent_yaml.py")


class AgentMetadataTests(unittest.TestCase):
    def test_missing_and_invalid_metadata_go_to_stderr(self):
        with tempfile.TemporaryDirectory() as directory:
            for present in (False, True):
                with self.subTest(present=present):
                    if present:
                        path = Path(directory) / "skills/example/agents/openai.yaml"
                        path.parent.mkdir(parents=True)
                        path.write_text("invalid: true", encoding="utf-8")
                    result = subprocess.run(
                        [sys.executable, SCRIPT, directory], text=True, capture_output=True
                    )
                    self.assertEqual(result.returncode, 1)
                    self.assertEqual(result.stdout, "")
                    self.assertIn("openai.yaml", result.stderr)

    def test_checks_this_repository_from_any_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run([sys.executable, SCRIPT], cwd=directory, text=True, capture_output=True)
        self.assertEqual((result.returncode, result.stderr), (0, ""))


if __name__ == "__main__":
    unittest.main()
