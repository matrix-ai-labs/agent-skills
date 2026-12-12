---
name: deep-research
description: >-
  Investigates a technical question, codebase, or document against primary
  sources (code, specs, official docs, public web) and writes a cited, verified
  report, then refines it in a bounded iterative review loop. Use for audits,
  upgrade research, design reviews, or any request to research, verify, and
  document findings. Does not modify project code.
license: MIT
metadata:
  version: "1.0.0"
---

# Deep Research

Produce a report the user can act on without re-checking it: every important
claim is backed by evidence, uncertainty is stated, and the document is
re-verified in a bounded loop until it converges.

## When to use

- Audit code or a document against the latest official docs or specs.
- Research an upgrade, migration, dependency, or technical decision.
- Review a plan or blueprint for correctness, completeness, and usability.
- Any request shaped like "research / check / verify X, write it up, and keep
  refining it N times".

Do **not** use it to implement code changes (hand off to an implementation
workflow such as `doc-driven-iterate` if installed), or for quick factual
questions that one lookup can answer.

## Inputs

Resolve these before starting. Ask only if a missing input blocks the work;
otherwise apply the default and state it.

| Input | Default |
| --- | --- |
| Research question and scope | Restate the request as 1–3 answerable questions |
| Acceptance criteria | Quality bars the user names (e.g. "simple and reliable", "highest open-source standard"), copied verbatim |
| Report location | A standalone file outside the project's version control; edit in place if the user names an existing path |
| Iterations `N` and cadence | `N = 10`, every 1 minute |

## Rules

1. **Evidence over memory.** Every non-trivial claim cites evidence: a
   `path:line`, a command and its output, or a URL. Model memory is never
   evidence for versions, APIs, defaults, dates, limits, or prices.
2. **Source hierarchy.** Prefer, in order: (1) the actual code, installed
   artifacts, and command output; (2) official docs, specs, changelogs, release
   notes, and package registries; (3) maintainer issues and discussions;
   (4) reputable secondary sources. When sources conflict, follow the higher
   tier and record the conflict.
3. **Calibrated confidence.** Label each finding `Verified`, `Likely`, or
   `Unverified`. Raise a label only with new evidence. Write "unknown" instead
   of guessing.
4. **Read-only.** Do not edit project code, commit, push, tag, or publish. The
   report may recommend changes; the user decides.
5. **Simplest reliable answer.** Recommend the smallest change that fully
   solves the problem. Delete content that would not change a decision.
6. **Information security.** Never put personal or device information,
   machine-local absolute paths, credentials, tokens, or content from unrelated
   projects into the report. Redact command output before quoting it.

## Workflow

### 1. Scope

Write the research questions, acceptance criteria, and explicit out-of-scope
items at the top of the report. Everything later is judged against them.

### 2. Gather evidence

- Map before reading: list and search to find every relevant file, then read
  those files line by line.
- Pin versions: record the exact versions of the code, dependencies, tools,
  and docs you consulted.
- On the web, prefer official domains, check the published or updated date, and
  confirm "latest version" claims against the package registry or release page,
  not blog posts.
- Keep a claim ledger as you go: claim → evidence → confidence.

### 3. Write the report

Follow [references/report-template.md](references/report-template.md). Lead
with the answer, rank findings by impact, and give each finding its evidence,
confidence, and a concrete recommendation with a way to verify it.

### 4. Iterative verification loop

Drive the loop with the host's bounded recurring scheduler when available
(for example, a non-daemon cron job every minute with `MaxIterations: N`).
Otherwise, run `N` sequential passes in the current session.

Each pass `k` of `N`:

1. **Pick one lens**, rotating in this order; the last pass is always lens 7:
   1. *Correctness*: re-verify the highest-impact, lowest-confidence claims
      against primary sources.
   2. *Completeness*: find in-scope areas, edge cases, or failure modes not yet
      covered.
   3. *Adversarial*: try to falsify the main conclusion; look for
      counter-evidence.
   4. *Freshness*: re-check every "latest", version, and date claim.
   5. *Simplicity and actionability*: cut, merge, and make every
      recommendation executable and verifiable.
   6. *Safety*: check redaction, and that suggested commands are safe to run.
   7. *End-to-end*: every reference resolves, every acceptance criterion is
      met, and there are no contradictions.
2. **Verify with fresh tool calls.** Re-reading the report is not evidence.
3. **Change the report only for material improvements.** If nothing material
   is found, log "no material change". Never invent edits to show progress.
4. **Log one line** under the report's iteration log:
   `k/N · lens · what was verified · what changed`.
5. **Update the user** in at most three bullets.

Stop after `N` passes. If the user asked to continue "until confirmed", stop
early once two consecutive passes make no material change, still capped at `N`.

### 5. Deliver

Reply with the answer in two to four sentences, the top findings, any decisions
the user must make, and a link to the report. Do not restate the whole report.

## Anti-patterns

- Passes that say "verified, all good" without new tool calls.
- Citing memory, or citing blogs for API behavior.
- A report that grows every pass, or an iteration log longer than the findings.
- Drifting from research into editing code.
- Hiding uncertainty to sound confident.
