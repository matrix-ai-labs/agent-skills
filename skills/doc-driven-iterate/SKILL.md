---
name: doc-driven-iterate
description: >-
  Implements code changes specified by a plan or spec document, verifies them
  with the project's full check suite, then reviews the diff and keeps code and
  doc in sync through a bounded iterative loop. Use when the user asks to change
  code according to a doc and refine it iteratively. For research or audits
  without code changes, use deep-research.
license: MIT
metadata:
  version: "2.1.0"
---

# Doc-Driven Implementation

Turn a plan or spec document into a verified code change, then re-review the
diff in a bounded loop until code and doc agree and nothing material is left to
fix.

## When to use

- "Implement `plan.md`", "change the code according to this doc", or "apply
  these recommendations".
- Any request to modify code from a document and keep refining the change and
  the doc N times.

Do **not** use it for research, audits, or reports that should not touch code;
use `deep-research` for those. A typical flow is `deep-research` to produce the
plan, then this skill to implement it.

## Inputs

Resolve these before starting. Ask only if a missing input blocks the work;
otherwise apply the default and state it.

| Input | Default |
| --- | --- |
| Target doc | Required. The plan, spec, or report that defines the change |
| Verification suite | Discovered from CI config first, then README, Makefile, or package scripts |
| Iterations `N` and cadence | `N = 10`, 1 second between passes (default: early stop after `≥ 3` passes; fixed `N` if specified) |

## Rules

1. **Code and doc must agree.** The doc is the contract. If an item is wrong,
   outdated, or unsafe, fix the doc first with evidence, then the code. Never
   silently diverge.
2. **Evidence over memory.** Confirm APIs, versions, and defaults against the
   installed dependencies, official docs, or command output before relying on
   them.
3. **Smallest correct change.** Implement only what the doc requires. No drive-by
   refactors, renames, or new dependencies unless the doc calls for them.
4. **Verify, don't assume.** A change is done only when the project's checks
   pass. Restore unrelated files that tools modify as a side effect.
5. **Information security.** Never commit or log personal or device
   information, machine-local absolute paths, credentials, tokens, signing team
   IDs, private keys, or content from unrelated projects. Review `git status`
   and `git diff` line by line after every edit.
6. **Approval gate.** Never commit, push, tag, or publish without the user's
   explicit approval.
7. **Never skip the review loop.** Do not jump to Deliver, declare the task
   done, or propose commit commands until Step 5 has completed `N` passes or
   met its early-stop condition — regardless of how small the diff is (only an
   explicit user waiver overrides this).

## Workflow

### 1. Plan

Read the whole doc and turn it into a checklist of actionable items. Check each
item against the current code: mark it `todo`, `already done`, or `needs doc
fix`, with evidence.

### 2. Discover the verification suite

Find the exact commands the project uses (formatter, linter or analyzer, tests,
build, and any sensitive-data scan). CI configuration is the source of truth.
Run them once before editing to record the baseline.

### 3. Implement

Work item by item. After each item, run the checks relevant to it and fix
failures before moving on.

### 4. Verify and record

Run the full suite, restore unintended side-effect changes, and update the doc:
each item's status and the evidence that it works.

### 5. Iterative review loop

**Execution:**
- If the host provides a timer or scheduler tool, you **must** use it to
  enforce a separate turn per pass — do not substitute a single collapsed pass:
  - **Default (1-second) or sub-minute cadence:** schedule a one-shot timer
    (e.g., `DurationSeconds: 1`) for the next pass and end the turn. At the end
    of pass `k`, if stopping criteria are not yet met, schedule pass `k + 1`
    the same way.
  - **Minute-level cadence (or cron-only hosts):** schedule a non-daemon
    recurring cron job with `MaxIterations: N`, end the turn, and run one pass
    per trigger.
- Only if no timer or scheduler tool is available in the host, run distinct
  sequential passes in the current session, with fresh tool calls and a
  separate log line for each pass `1/N` … `N/N` (never merge multiple passes
  into one).

Each pass `k` of `N`:

1. **Pick one lens**, rotating in this order; the closing pass is always lens 6:
   1. *Spec conformance*: compare the diff with every doc item; nothing missing,
      nothing extra.
   2. *Edge cases*: error handling, concurrency, empty and boundary inputs,
      platform differences.
   3. *Simplicity*: can the diff be smaller or clearer without losing
      reliability?
   4. *Regression*: run the full suite and any affected builds.
   5. *Security and hygiene*: line-by-line diff review, `git status`, and the
      sensitive-data scan.
   6. *End-to-end*: doc and code agree, every check is green, and the doc is
      concise.
2. **Verify with fresh tool calls.** Re-reading your own summary is not
   evidence.
3. **Change code or doc only for material improvements**, then re-run the
   affected checks. If nothing material is found, log "no material change".
   Never invent edits to show progress.
4. **Log one line** in the doc's iteration log:
   `k/N · lens · what was verified · what changed`. For permanent docs such as
   a README or a formal spec, keep this log in chat unless asked otherwise.
5. **Update the user** in at most three bullets.

**Stopping:**
- **Default (no fixed count given, or "until confirmed"):** stop at `N` passes,
  or stop early once at least `min(3, N)` passes have run, two consecutive
  passes make no material change, and the final pass is *End-to-end* (if the
  triggering pass was not *End-to-end*, run *End-to-end* next and stop if it
  also makes no material change, still capped at `N`). If using a recurring
  job, cancel any remaining triggers when stopping early.
- **Explicit fixed count (e.g., "10 iterations", without "until confirmed"):**
  run all `N` passes without early stopping; pass `N` is always *End-to-end*.

### 6. Deliver

Only after Step 5 finishes: report what changed (files and a one-line summary
each), the verification results, any doc corrections, and open decisions. Then
wait for approval before committing.

## Anti-patterns

- Skipping Step 5 or collapsing multiple passes into one because the diff looks
  small.
- Implementing what the doc should have said instead of what it says, without
  fixing the doc.
- Declaring success without running the project's own checks.
- Passes that say "looks good" without new tool calls.
- Leaving tool-generated changes in unrelated files.
- Growing the diff beyond the doc's scope.
