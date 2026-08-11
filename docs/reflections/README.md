# Cross-session reflections

This directory holds concise, durable lessons learned across agent sessions.
Record only findings that will change how a future contributor works: a verified
failure mode, a non-obvious invariant, or a reusable decision with its evidence.

Use the relevant file in `docs/skills/` as the canonical home for operational
guidance. A reflection should link that durable guidance instead of duplicating
it. `.claude/session-summary.md` is for handing off unfinished work; reflections
are for knowledge that remains useful after the task is complete.

## Entry format

```markdown
### YYYY-MM-DD — short lesson

- **Observed:** the evidence or failure.
- **Cause:** the verified reason.
- **Decision:** the rule future work should preserve.
- **Promoted to:** the canonical `docs/skills/` or architecture path.
```

Never include credentials, signing material, passphrases, recovery keys,
personal data, private vulnerability details, or raw logs that may contain them.
