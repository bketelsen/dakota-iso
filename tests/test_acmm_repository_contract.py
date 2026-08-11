"""Regression tests for the repository's ACMM collaboration surfaces."""

import json
import unittest
from pathlib import Path

REPO = Path(__file__).parent.parent


class TestAcmmRepositoryContract(unittest.TestCase):
    """Keep agent-facing files useful, not merely present for detection."""

    def test_e2e_catalog_points_to_real_installed_system_gates(self):
        catalog = (REPO / "test/e2e/README.md").read_text()
        for path in (
            ".github/workflows/test-plain-install.yml",
            ".github/workflows/test-luks-install.yml",
            "scripts/plain-install-qemu.sh",
            "scripts/luks-install-qemu.sh",
        ):
            self.assertTrue((REPO / path).is_file(), f"missing E2E implementation: {path}")
            self.assertIn(path, catalog, f"E2E catalog must reference {path}")
        self.assertIn("installed system", catalog.lower())

    def test_issue_templates_collect_reproduction_and_verification(self):
        templates = REPO / ".github/ISSUE_TEMPLATE"
        self.assertTrue((templates / "config.yml").is_file())
        bug = (templates / "bug_report.md").read_text()
        feature = (templates / "feature_request.md").read_text()
        for field in ("Steps to reproduce", "Expected behavior", "Verification evidence"):
            self.assertIn(field, bug)
        self.assertIn("Problem", feature)
        self.assertIn("Acceptance criteria", feature)

    def test_style_and_coverage_policies_are_explicit(self):
        editorconfig = (REPO / ".editorconfig").read_text()
        ruff = (REPO / "ruff.toml").read_text()
        codecov = (REPO / "codecov.yml").read_text()
        self.assertIn("root = true", editorconfig)
        self.assertIn('target-version = "py311"', ruff)
        self.assertIn("project:", codecov)
        self.assertIn("patch:", codecov)

    def test_agent_surfaces_route_to_authoritative_repo_guidance(self):
        cursor = (REPO / ".cursorrules").read_text()
        prompt = (REPO / ".github/prompts/implement-issue.prompt.md").read_text()
        skill = (REPO / ".claude/skills/qualify-change/SKILL.md").read_text()
        for content in (cursor, prompt, skill):
            self.assertIn("AGENTS.md", content)
            self.assertIn("docs/SKILL.md", content)
        self.assertIn("docs/skills/qa-policy.md", prompt)
        self.assertIn("installed-system", prompt)

    def test_correction_capture_explains_the_learning_workflow(self):
        correction_capture = (REPO / ".claude/memory/README.md").read_text()
        self.assertIn("correction", correction_capture.lower())
        self.assertIn("docs/skills/", correction_capture)

    def test_acmm_manifest_maps_all_requested_criteria(self):
        manifest = json.loads((REPO / ".acmm-repository-contract.json").read_text())
        expected = {f"acmm:{number}" for number in range(34, 42)}
        expected.add("acmm:correction-capture")
        self.assertEqual(set(manifest), expected)
        for criterion, path in manifest.items():
            self.assertTrue((REPO / path).exists(), f"{criterion} maps to missing {path}")


if __name__ == "__main__":
    unittest.main()
