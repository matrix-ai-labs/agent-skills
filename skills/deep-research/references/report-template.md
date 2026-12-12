# Report template

Copy this structure into the report. Remove any section that has no content
rather than leaving placeholders.

```markdown
# <Title: the question, phrased as a statement>

> **Date:** YYYY-MM-DD · **Status:** Draft | Converged (k/N)
> **Versions:** <code commit / dependency and tool versions consulted>

## Answer

<Two to four sentences that directly answer the research questions.>

## Scope

- **Questions:** <1–3 answerable research questions>
- **Acceptance criteria:** <user's quality bars, verbatim>
- **Out of scope:** <what this report deliberately does not cover>

## Findings

| # | Finding | Impact | Confidence | Evidence |
| --- | --- | --- | --- | --- |
| 1 | <one-line claim> | High / Medium / Low | Verified / Likely / Unverified | `path:line`, [S1] |

### 1. <Finding title>

- **Claim:** <precise statement>
- **Evidence:** <`path:line`, command and redacted output, or [S#]>
- **Impact:** <what breaks or improves, for whom>
- **Recommendation:** <smallest reliable change>
- **Verify with:** <command or check that proves the fix>

## Recommendations

1. <Ordered, minimal, executable steps, each with how to verify it>

## Open questions and assumptions

- <Anything unverified, and the decision the user needs to make>

## Sources

- [S1] <Title>, <URL>, accessed YYYY-MM-DD

## Iteration log

- 1/N · Correctness · <what was verified> · <what changed, or "no material change">
```
