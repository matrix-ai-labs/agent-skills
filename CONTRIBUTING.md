# Contributing

Thanks for helping improve agent-skills! This guide keeps every skill small,
correct, and safe to publish.

## Adding or changing a skill

1. Create `skills/<skill-name>/SKILL.md`. The directory name must equal the
   `name` field.
2. Start the file with YAML frontmatter that follows the
   [Agent Skills specification](https://agentskills.io/specification):

   ```yaml
   ---
   name: my-skill          # lowercase letters, digits, single hyphens; <= 64 chars
   description: >-         # required, <= 1024 chars (aim for <= 256)
     What the skill does and when the agent should use it.
   license: MIT
   metadata:
     version: "1.0.0"
   ---
   ```

   Allowed top-level keys: `name`, `description`, `license`, `compatibility`,
   `metadata`, `allowed-tools`.
3. Keep `SKILL.md` focused (well under 500 lines). Move long reference material
   into `references/`, `scripts/`, or `assets/` inside the skill directory and
   link it with relative paths.
4. Write instructions that are concrete and verifiable. Avoid vague prompts.
5. Add a row to the skills table in both `README.md` and `README.zh-CN.md`, and an
   entry under `[Unreleased]` in `CHANGELOG.md`.

## Pull request checklist

- [ ] `python3 scripts/validate_skills.py` passes.
- [ ] If `scripts/install.sh` changed: `bash -n scripts/install.sh` and
      `shellcheck scripts/install.sh` pass.
- [ ] I reviewed `git diff` line by line.
- [ ] No personal or device information, machine-local absolute paths,
      credentials, tokens, private keys, or content from other projects.
- [ ] READMEs and `CHANGELOG.md` are updated.

## Commit messages

Use [Conventional Commits](https://www.conventionalcommits.org/), e.g.
`feat(doc-driven-iterate): ...`, `fix(install): ...`, `docs: ...`.

By contributing you agree that your contributions are licensed under the
[MIT License](LICENSE) and that you will follow the
[Code of Conduct](CODE_OF_CONDUCT.md).
