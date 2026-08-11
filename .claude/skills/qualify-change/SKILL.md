---
name: qualify-change
description: Route a dakota-iso change to its required repository guidance and verification gates.
---

# Qualify a dakota-iso change

1. Read `AGENTS.md`; it is the authoritative repository contract.
2. Use `docs/SKILL.md` to select and read the task-specific skill.
3. Decide whether the change touches the installer pipeline, boot parameters,
   filesystem formatting, CI, releases, variants, or another sensitive path.
4. For any test or verification statement, first read
   `docs/skills/qa-policy.md` and distinguish static unit evidence from a fresh
   installed-system E2E result.
5. Check `docs/skills/human-gates.md` before user-visible, architectural,
   security, breaking, release, or merge decisions.
6. Before completion, update the relevant file under `docs/` with any reusable
   lesson discovered and include it in the same pull request.
