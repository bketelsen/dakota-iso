# Quality dashboard

This page is the audit entry point for Dakota ISO quality. Live workflow runs
are authoritative for current status; this page explains what each signal does
and does not prove.

## Live signals

| Signal | What it proves | Source |
|---|---|---|
| Unit tests | Source invariants and mocked Python behavior | [`test.yml`](https://github.com/frostyard/dakota-iso/actions/workflows/test.yml) |
| LUKS install E2E | Encrypted install completes and the installed system boots for the tested recipe | [`test-luks-install.yml`](https://github.com/frostyard/dakota-iso/actions/workflows/test-luks-install.yml) |
| Plain install E2E | Unencrypted install completes and the installed system boots for the tested recipe | [`test-plain-install.yml`](https://github.com/frostyard/dakota-iso/actions/workflows/test-plain-install.yml) |
| ISO builds | Assembly, smoke boot, size checks, and gated artifact publication | [Actions](https://github.com/frostyard/dakota-iso/actions) |
| Open review state | Human findings, required checks, and merge readiness | [Pull requests](https://github.com/frostyard/dakota-iso/pulls) |
| Acceptance trend | Accepted and closed PR counts for an auditable 90-day cohort | [`metrics.md`](metrics.md) |

## Interpretation

Run `just test` for the fast local gate and apply
[`review-rubric.md`](review-rubric.md) to every pull request. A green `test.yml`
run is necessary but cannot prove that an ISO builds, an installation completes,
or an installed system boots. Review the exact recipe, filesystem, image
channel, bootloader, and flags exercised by each E2E before treating it as
evidence for a change.

A candidate is not ready while a required signal is failing, missing, stale, or
unrelated to the changed path. Investigate recurring E2E failures, escaped
defects, reverts, or a material acceptance-trend change by linking the affected
runs and pull requests in an issue. Never improve a dashboard by weakening a
gate or relabeling required evidence without a documented maintainer decision.
