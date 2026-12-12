# agent-skills

English | [简体中文](README.zh-CN.md)

[![CI](https://github.com/matrix-ai-labs/agent-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/matrix-ai-labs/agent-skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A curated, engineering-focused collection of open-source Agent Skills. Every skill
follows the [Agent Skills open specification](https://agentskills.io)
(`skills/<name>/SKILL.md`, YAML frontmatter + Markdown workflow) and works with
skill-aware coding agents such as Antigravity, Claude Code, and Cursor.

- **Maintain once, sync everywhere**: `git pull` updates every installed skill.
- **High signal only**: each skill solves a real, frequent, verifiable engineering problem.
- **Zero runtime dependencies**: Bash, Git, and the Python 3 standard library.

## Skills

| Skill | Description |
| --- | --- |
| [`deep-research`](skills/deep-research/SKILL.md) | Research a technical question against primary sources (code, specs, official docs, public web), write a cited report with confidence labels, and re-verify it in a bounded loop until it converges. Research only; never edits code. |
| [`doc-driven-iterate`](skills/doc-driven-iterate/SKILL.md) | Implement code changes from a plan or spec, pass the project's full check suite, and re-review the diff in a bounded loop while keeping code and doc in sync. Pairs with `deep-research`, which produces the plan. |

## Installation

### Option A: One-line install ([skills.sh](https://skills.sh) ecosystem)

```bash
npx skills add matrix-ai-labs/agent-skills
# Install a single skill
npx skills add matrix-ai-labs/agent-skills --skill doc-driven-iterate
```

### Option B: Git clone + symlinks (recommended for multi-machine sync)

```bash
git clone https://github.com/matrix-ai-labs/agent-skills.git
cd agent-skills
./scripts/install.sh            # links into ~/.gemini/config/skills (Antigravity) by default
```

Use `--target` for other agents:

| Agent | Command |
| --- | --- |
| Antigravity (default) | `./scripts/install.sh` |
| Claude Code | `./scripts/install.sh --target ~/.claude/skills` |
| Cursor | `./scripts/install.sh --target ~/.cursor/skills` |
| Project-level | `./scripts/install.sh --target <your-repo>/.agents/skills` |

`install.sh` is idempotent: existing real directories and same-name symlinks that
point elsewhere are skipped, so your data is never overwritten.

**Update**: `git pull` (symlinks always point at the latest content).
**Uninstall**: `./scripts/install.sh --uninstall [--target <dir>]` (removes only symlinks pointing into this repo).

## Usage examples

After installing, describe the task in natural language and the agent loads the skill on demand:

- **Deep research**: "Research whether our third-party SDKs need upgrading, compare the code with the official docs, write a local report, and re-verify it every minute for 10 iterations."
- **Implement from a doc**: "Implement `@plan.md`, make all tests pass, review `git diff` line by line every minute while keeping the doc in sync, keep the design simple and reliable, and stop after 10 iterations."

## Contributing

Issues and pull requests are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and run this before submitting:

```bash
python3 scripts/validate_skills.py
```

## Security

This is a public project: never commit personal information, device information,
machine-local absolute paths, credentials, or content from other projects. See
[SECURITY.md](SECURITY.md) to report a vulnerability.

## License

[MIT](LICENSE)
