# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-12-11

### Added

- `deep-research` skill (v1.0.0): evidence-first research reports with a
  source hierarchy, calibrated confidence labels, a report template, and a
  rotating-lens bounded verification loop.

### Changed

- **Breaking**: `doc-driven-iterate` v2.0.0 now focuses only on implementing
  code from a doc. The `audit-doc` mode was removed; use `deep-research` for
  research and audits. Added explicit rules, a verification-suite discovery
  step, and a rotating-lens review loop.

## [0.1.0] - 2026-12-11

### Added

- `doc-driven-iterate` skill (v1.0.0): doc-driven audit / implementation with a
  bounded iterative verification loop.
- `scripts/install.sh`: idempotent symlink installer with `--target` and
  `--uninstall`, never overwriting real directories or foreign symlinks.
- `scripts/validate_skills.py`: standard-library-only frontmatter validation and
  sensitive-data scan.
- GitHub Actions CI, contributing guide, security policy, and code of conduct.

[Unreleased]: https://github.com/matrix-ai-labs/agent-skills/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/matrix-ai-labs/agent-skills/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/matrix-ai-labs/agent-skills/releases/tag/v0.1.0
