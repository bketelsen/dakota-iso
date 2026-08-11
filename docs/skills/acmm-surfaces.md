---
name: acmm-surfaces
description: "Repository surfaces recognized by Hive ACMM and how to add them without creating empty compliance placeholders."
metadata:
  type: procedure
---

# ACMM repository surfaces

Use this skill when an ACMM evaluation reports that a collaboration, quality,
or feedback-loop artifact is missing.

### Map detector paths to real repository behavior (2026-08-10)

**What failed:** Hive reported missing E2E coverage even though dakota-iso has
plain and LUKS installed-system workflows and QEMU harnesses.

**Why:** ACMM detects conventional paths such as `test/e2e/`; the existing
harnesses live in `.github/workflows/` and `scripts/` and were therefore not
discoverable. Other ACMM criteria likewise recognize specific conventional
filenames.

**Fix:** Add a recognized surface that documents or configures the real
repository behavior. Do not move working harnesses or add empty placeholders.
Keep `.acmm-repository-contract.json` as the issue-to-path map and protect the
mapping with `tests/test_acmm_repository_contract.py`.

For E2E discovery, `test/e2e/README.md` catalogs the existing workflows and
harnesses. Runtime claims still require the gates in `docs/skills/qa-policy.md`;
directory detection is not evidence that an ISO installed successfully.

Re-derive the current mapping with:

```bash
python3 -m json.tool .acmm-repository-contract.json
pytest tests/test_acmm_repository_contract.py -v
```

### Consolidate overlapping ACMM paths into real controls (2026-08-10)

Several ACMM criteria may recognize the same conventional path. Layered
safety, mechanical enforcement, and structural gates all recognize
`.claude/settings.json`; use one repository-specific permission policy instead
of three placeholder artifacts. Likewise, metrics, review, and quality pages
must define auditable signals and evidence boundaries rather than merely exist.

Map every issue separately in `.acmm-repository-contract.json`, even when
multiple criteria share one implementation path. Extend
`tests/test_acmm_repository_contract.py` to verify useful content and safety
rules as well as file existence.
