# End-to-end test catalog

The executable E2E harnesses predate this catalog and remain behind the
canonical `justfile` interface:

| User path | Workflow | Harness | Proof required |
|---|---|---|---|
| Default unencrypted install | `.github/workflows/test-plain-install.yml` | `scripts/plain-install-qemu.sh` | Installation completes and the installed system boots |
| Encrypted install | `.github/workflows/test-luks-install.yml` | `scripts/luks-install-qemu.sh` | LUKS installation completes, unlock succeeds, and the installed system boots |

This directory exists so repository-maturity tooling can discover the real E2E
coverage without moving or duplicating the production harnesses. It is not a
replacement test suite and must not contain weaker mock substitutes.

Read `docs/skills/qa-policy.md` before running either path. E2E requires a fresh
ISO built with `debug=1`, fresh install disks, and no stale QEMU processes. A
live ISO reaching its desktop is not proof that installation works.
