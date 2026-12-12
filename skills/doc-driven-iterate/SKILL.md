---
name: doc-driven-iterate
description: >-
  Audit code against latest docs or implement doc-driven code changes with a
  scheduled iterative verification loop. Use when the user asks to verify code
  and docs step by step and refine changes/docs periodically until converged.
license: MIT
metadata:
  version: "1.0.0"
---

# Doc-Driven Implementation & Iterative Verification

Use this skill to carry out high-rigor, doc-driven audits or code modifications
followed by a time-boxed iterative verification loop.

## Core Principles

1. **Correctness first**: Verify every claim, API signature, file path, line
   number, error code, and command against the real codebase and latest official
   documentation (or installed SDK headers / specs). Never guess.
2. **Keep it simple and reliable**: Prefer minimal, readable, reversible
   changes. Remove redundancy and avoid over-engineering.
3. **Information security (mandatory for open-source / shared repos)**:
   - Never commit or log personal info, device identifiers, machine-local
     absolute paths (such as `/Users/<username>`), credentials, tokens, signing
     team IDs, private keys, or content from unrelated projects.
   - Review `git status` and `git diff` line by line after every edit (or
     inspect all modified files directly if working outside a git repo).
4. **Explicit release/commit gate**: Never run `git commit`, `git push`, tag, or
   package publish unless the user explicitly approves.

## Step 1: Determine Scope & Document Location

Identify three inputs from the user's request (use sensible defaults if omitted):

- **Mode**:
  - `audit-doc`: Audit the codebase against official docs and write/update the
    target doc without editing project code.
  - `implement-and-verify`: Modify code according to the target doc, run full
    verification, and iteratively inspect `git diff` while keeping the doc
    synchronized.
- **Target document location (generalized)**:
  - If the user references an existing file inside the git repository (e.g.
    `docs/plan.md`), update that file in place and include it in line-by-line
    `git diff` security checks.
  - If the user asks for a standalone local/private doc (not tracked in git) or
    references an external/artifact path, keep it outside the git working tree
    so `git status` stays clean.
- **Iteration schedule**: Default to `1 minute` interval (`* * * * *`), `10`
  iterations (`MaxIterations: 10`), unless the user specifies another cadence.

## Step 2: Execute Primary Pass

### In `audit-doc` mode

1. Read the relevant codebase files line by line.
2. Cross-check APIs, error codes, deprecation notes, and constraints against
   installed dependency headers/specs and latest public official documentation.
3. Write or update the target doc with concrete findings, exact file/line
   references, and minimal, reliable remediation steps.

### In `implement-and-verify` mode

1. Read the target doc completely and confirm each actionable item against the
   latest repository state.
2. Implement only the scoped, minimal changes required by the doc.
3. Run the project's verification suite (formatter, static analyzer/linter, unit
   tests, build check, and sensitive-pattern scan).
4. Restore any unintended tool-generated mutations to unrelated files.
5. Update the target doc with implementation status and verified results.

## Step 3: Schedule Iterative Check-and-Refine Loop

If the host agent provides a bounded recurring scheduler tool (for example,
Antigravity's `schedule` with `IsDaemon: false`, `MaxIterations: <N>`,
`CronExpression: "* * * * *"` or user-specified cadence), use it to drive the
loop. Otherwise, execute `<N>` focused sequential verification passes so the
skill works reliably across any agent runtime.

Each iteration must:

1. **Pick a concrete verification slice** (do not rubber-stamp):
   - Cross-check specific sections of the doc against the actual code and
     `git diff` (paths, line numbers, API names, edge cases, concurrency, error
     handling, redaction/privacy).
   - Verify whether any part of the code or doc can be simplified without losing
     reliability.
2. **Fix and re-verify immediately**:
   - In `implement-and-verify` mode, if a bug, edge case, or doc-code drift is
     found, fix the code and/or update the doc immediately and re-run the
     relevant test/build command.
   - In `audit-doc` mode, refine the doc directly whenever a factual correction
     or simplification is found.
3. **Run safety & cleanliness check**:
   - Confirm `git status` contains only expected files and no sensitive patterns
     were introduced in code or docs.
4. **Record progress concisely**:
   - For working plans or audit docs, append a single-line entry under the doc's
     iteration log (`Iteration k/N`) summarizing what was verified or refined;
     for permanent project docs (e.g., `README.md` or formal specs), keep
     temporary iteration logs in chat unless the user asks to record them in-file.
   - Keep each user update brief (2–4 bullet points).
5. **Final iteration (`N/N`)**:
   - Perform an end-to-end consistency check (all referenced paths exist, zero
     sensitive matches, tests/lint green, doc concise and bloat-free).
   - Summarize the final state and wait for user approval before any commit,
     push, or release.
