import json
import unittest
from pathlib import Path


class ManifestPreservationPolicyTests(unittest.TestCase):
    def test_universal_compatibility_policy_is_not_repeated(self):
        manifest_path = Path(__file__).resolve().parents[1] / "AI-MODULES.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        policy = manifest["preservation_policy"]

        canonical_clause = (
            "Apply universal-response-orchestration.md, universal compatibility, "
            "and response calibration to every request."
        )
        repeated_clause = (
            "Apply universal compatibility and response calibration to every request."
        )

        self.assertEqual(policy.count(canonical_clause), 1)
        self.assertNotIn(repeated_clause, policy)


if __name__ == "__main__":
    unittest.main()
