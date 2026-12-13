import re
import unittest
from pathlib import Path


WORKFLOW = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "publish-digest.yml"


def step_block(name: str) -> str:
    text = WORKFLOW.read_text()
    pattern = rf"(?ms)^      - name: {re.escape(name)}\n.*?(?=^      - name: |\Z)"
    match = re.search(pattern, text)
    if not match:
        raise AssertionError(f"Workflow step not found: {name}")
    return match.group(0)


class PublishWorkflowTests(unittest.TestCase):
    def test_static_deploys_do_not_apply_incoming_digest(self):
        block = step_block("Apply incoming digest (archive + repair + splice)")

        self.assertIn("run: python3 scripts/publish_digest.py", block)
        self.assertRegex(block, r"(?m)^        if: needs\.plan\.outputs\.static != 'true'$")


if __name__ == "__main__":
    unittest.main()
