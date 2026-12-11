import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "publish-digest.yml"


def _step_block(name: str) -> str:
    text = WORKFLOW.read_text()
    pattern = rf"(?ms)^      - name: {re.escape(name)}\n(?P<body>.*?)(?=^      - name: |\Z)"
    match = re.search(pattern, text)
    if not match:
        raise AssertionError(f"missing workflow step: {name}")
    return match.group("body")


class PublishWorkflowTests(unittest.TestCase):
    def test_static_deploys_do_not_apply_incoming_digest(self):
        block = _step_block("Apply incoming digest (archive + repair + splice)")
        self.assertIn("if: needs.plan.outputs.static != 'true'", block)
        self.assertIn("python3 scripts/publish_digest.py", block)


if __name__ == "__main__":
    unittest.main()
