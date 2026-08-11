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

    def test_quality_surfaces_define_auditable_review_signals(self):
        metrics = (REPO / "docs/metrics.md").read_text()
        rubric = (REPO / "docs/review-rubric.md").read_text()
        quality = (REPO / "docs/quality.md").read_text()
        self.assertIn("Acceptance rate", metrics)
        self.assertIn("denominator", metrics)
        self.assertIn("Installed-system", rubric)
        self.assertIn("request changes", rubric.lower())
        for workflow in ("test.yml", "test-luks-install.yml", "test-plain-install.yml"):
            self.assertIn(workflow, quality)

    def test_agent_settings_enforce_repository_safety_boundaries(self):
        settings = json.loads((REPO / ".claude/settings.json").read_text())
        permissions = settings["permissions"]
        self.assertEqual(permissions["disableBypassPermissionsMode"], "disable")
        denied = "\n".join(permissions["deny"])
        for command in ("git push --force", "git reset --hard", "rclone copyto"):
            self.assertIn(command, denied)
        self.assertIn("Bash(git push *)", permissions["ask"])

    def test_session_summary_is_a_safe_handoff_template(self):
        summary = (REPO / ".claude/session-summary.md").read_text()
        for heading in ("## Objective", "## Current state", "## Verification", "## Remaining work"):
            self.assertIn(heading, summary)
        self.assertIn("secrets", summary.lower())

    def test_auto_qa_tuning_cannot_relax_safety_gates(self):
        policy = json.loads((REPO / ".github/auto-qa-tuning.json").read_text())
        self.assertEqual(policy["guardrails"]["required_checks"], "never_relax")
        self.assertEqual(policy["guardrails"]["security_checks"], "never_relax")
        self.assertEqual(policy["guardrails"]["installed_system_gates"], "never_relax")
        for workflow in ("test.yml", "test-plain-install.yml", "test-luks-install.yml"):
            self.assertIn(workflow, "\n".join(policy["signals"].values()))

    def test_l4_workflows_are_fail_closed_and_least_privileged(self):
        nightly = (REPO / ".github/workflows/nightly-compliance.yml").read_text()
        ai_fix = (REPO / ".github/workflows/ai-fix.yml").read_text()
        triage = (REPO / ".github/workflows/triage.yml").read_text()
        self.assertIn("python -m unittest tests.test_acmm_repository_contract", nightly)
        self.assertIn("permissions: {}", nightly)
        self.assertIn("COPILOT_ASSIGNMENT_TOKEN", ai_fix)
        self.assertIn('missing the ai-fix-requested label', ai_fix)
        self.assertIn("permissions: {}", ai_fix)
        self.assertIn("issues: write", triage)
        self.assertIn("permissions: {}", triage)
        self.assertNotIn("pull_request_target", ai_fix + triage)

    def test_risk_and_ai_security_policies_preserve_human_gates(self):
        risk = (REPO / "docs/risk-tiers.md").read_text()
        security = (REPO / "docs/security/SECURITY-AI.md").read_text()
        template = (REPO / ".github/pull_request_template.md").read_text()
        for tier in range(1, 5):
            self.assertIn(f"**{tier} ", risk)
        self.assertIn("Risk tier:", template)
        for boundary in ("Secure Boot", "LUKS", "R2", "installed-system boot"):
            self.assertIn(boundary, security)
        self.assertIn("cannot authorize its own exception", security)

    def test_cross_session_knowledge_routes_to_canonical_skills(self):
        reflection = (REPO / "docs/reflections/README.md").read_text()
        self.assertIn("docs/skills/", reflection)
        self.assertIn(".claude/session-summary.md", reflection)
        self.assertIn("Never include credentials", reflection)

    def test_acmm_manifest_maps_all_requested_criteria(self):
        manifest = json.loads((REPO / ".acmm-repository-contract.json").read_text())
        expected = {f"acmm:{number}" for number in range(34, 42)}
        expected.update(f"acmm:{number}" for number in range(45, 52))
        expected.update(f"acmm:{number}" for number in range(53, 62))
        expected.add("acmm:correction-capture")
        self.assertEqual(set(manifest), expected)
        for criterion, path in manifest.items():
            self.assertTrue((REPO / path).exists(), f"{criterion} maps to missing {path}")


if __name__ == "__main__":
    unittest.main()
