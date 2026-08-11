# Pull request acceptance metrics

Dakota ISO uses pull request outcomes as a feedback signal for whether proposed
changes arrive with enough scope control, review evidence, and test coverage to
be accepted safely. The metric is descriptive, not a performance target.

## Acceptance rate

Use a rolling 90-day cohort of pull requests whose `closedAt` timestamp falls
inside the window:

- **Accepted:** cohort pull requests with a non-null `mergedAt`.
- **Closed:** all cohort pull requests, including accepted pull requests.
- **Acceptance rate:** `accepted / closed * 100`.

Always publish the numerator and denominator with the percentage. Open pull
requests are excluded because their outcome is unknown. If no pull requests
closed, report the rate as unavailable. Report automated dependency pull
requests separately, but do not silently exclude them from the repository-wide
total.

## Reproduce the metric

The following query requires authenticated `gh`, GNU `date`, and `jq`:

```bash
since="$(date -u -d '90 days ago' +%F)"

gh pr list \
  --repo frostyard/dakota-iso \
  --base main \
  --state closed \
  --search "closed:>=$since" \
  --limit 1000 \
  --json number,closedAt,mergedAt,url |
  jq --arg window_start "$since" '
    . as $prs
    | ($prs | length) as $closed
    | ($prs | map(select(.mergedAt != null)) | length) as $accepted
    | {
        window_start: $window_start,
        accepted: $accepted,
        closed: $closed,
        acceptance_percent: (
          if $closed == 0 then null
          else (($accepted * 10000 / $closed) | round / 100)
          end
        )
      }
  '
```

Use paginated API collection if more than 1,000 pull requests close in the
window. Review the trend with reverts, escaped defects, review rounds, required
check failures, and E2E results. A high acceptance rate with weak install
evidence is not a quality improvement.
