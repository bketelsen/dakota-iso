# Pull request review rubric

Apply this rubric with `AGENTS.md` and the task-specific guidance selected by
`docs/SKILL.md`. Findings come before summaries and cite the affected behavior.

## Required review

| Area | Approval standard |
|---|---|
| Scope and traceability | The PR links its issue, implements every acceptance criterion, and contains no unrelated changes or artifacts. |
| Installer and disk safety | Target selection, partitioning, formatting, encryption, mounts, and cleanup remain explicit and fail safely. No change can silently target the wrong disk. |
| Boot and image integrity | UEFI layout, boot parameters, composefs/VFS storage, image references, and offline install behavior preserve documented invariants. |
| Supply chain | Actions remain pinned as required, image names use `projectbluefin`, secrets are not exposed, and signing or third-party source changes stop at the human security gate. |
| Tests | A regression test would fail if the change were wrong and exercises the same filesystem, recipe, flags, and code path users receive. |
| Evidence | Unit/static checks are named accurately. Installer-path changes include a fresh ISO build, completed install, and successful installed-system boot. |
| Operations | CI/R2 changes preserve promotion gates, backup behavior, concurrency, and the prohibition on manually replacing the production `latest` artifact. |
| Learning | Reusable discoveries update the relevant skill in the same PR, and generated skill surfaces remain consistent. |

## Decision

Request changes for any unresolved correctness, safety, security, compatibility,
or required-verification finding. Optional cleanup may be non-blocking only when
the reviewer explains why it cannot affect the requested outcome. Approval
means no blocking finding remains and the evidence matches the change's risk;
it never substitutes green unit tests for Installed-system boot evidence.

The merge remains a human gate. The operator must explicitly accept
responsibility for agent-generated work using the PR checklist.
