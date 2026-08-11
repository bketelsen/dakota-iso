# Change Risk Tiers

Classify every pull request by the highest applicable tier. When a change spans
multiple areas or its impact is uncertain, use the higher tier. Classification
sets the minimum review and validation depth; it does not replace the gates in
the [review rubric](review-rubric.md) or `AGENTS.md`.

| Tier | Typical changes | Minimum evidence |
| --- | --- | --- |
| **1 — Low** | Documentation, comments, and metadata with no runtime or policy effect | Review the rendered or generated result and explain why runtime behavior is unchanged. |
| **2 — Moderate** | Tests, developer tooling, and non-security CI changes | Run targeted tests for the affected component and document failure and rollback behavior. |
| **3 — High** | Live image composition, installer behavior, boot parameters, privileged services, workflow permissions, or publication logic | Run applicable contract or integration tests, document the trust boundary and rollback, and obtain maintainer approval. |
| **4 — Critical** | Signing or trust roots, credentials, Secure Boot, LUKS/TPM policy, destructive disk operations, or R2 promotion controls | Test success and rejection paths, document the threat and recovery model, and obtain explicit security-aware maintainer approval. |

## Classification process

1. Add `Risk tier: <1-4> — <reason>` to the pull request summary.
2. Identify the highest-risk behavior touched, including workflow permissions,
   generated artifacts, and transitive effects.
3. List the validation evidence required by that tier in the pull request.
4. Reclassify the pull request if its scope changes during review.

A documentation-only change is not Tier 1 when it changes a security, release,
or operational contract. A small diff can be high-risk when it changes a trust
boundary. Human decision gates in `AGENTS.md` always take precedence.

Security vulnerabilities must be reported privately according to
[`SECURITY.md`](../SECURITY.md); risk classification does not make public
disclosure appropriate.
