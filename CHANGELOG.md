# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] - 2026-12-11

### Added

- `doc-driven-iterate` skill (v1.0.0): doc-driven audit / implementation with a
  bounded iterative verification loop.
- `scripts/install.sh`: idempotent symlink installer with `--target` and
  `--uninstall`, never overwriting real directories or foreign symlinks.
- `scripts/validate_skills.py`: standard-library-only frontmatter validation and
  sensitive-data scan.
- GitHub Actions CI, contributing guide, security policy, and code of conduct.

[Unreleased]: https://github.com/matrix-ai-labs/agent-skills/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/matrix-ai-labs/agent-skills/releases/tag/v0.1.0
