---
description: Implement a dakota-iso issue with proportionate verification
---

Implement `<issue URL or number>` in dakota-iso.

1. Read `AGENTS.md`, `docs/SKILL.md`, and the complete issue before editing.
2. Inspect the current branch, worktree, related implementation, tests, and
   existing production patterns in sibling organization repositories.
3. Derive explicit acceptance criteria and identify authoritative evidence for
   every criterion. Add a test first when changing the installer pipeline.
4. Load `docs/skills/qa-policy.md` before running tests or making verification
   claims. Use the `justfile` as the canonical command interface.
5. Stop at the human gates documented in `docs/skills/human-gates.md`; do not
   guess through design, security, breakage, release, or merge decisions.
6. Keep static unit-test evidence distinct from live-boot and installed-system
   E2E evidence. For install-path changes, verify a fresh debug ISO through the
   required full install and installed-system boot.
7. Review the final diff for scope, secrets, generated artifacts, unrelated
   changes, and a same-PR skill update.
8. Use a Conventional Commit with the required attribution trailers, then open
   a pull request against the repository's documented base branch. Link every
   resolved issue and include the operator-accountability checkbox.
