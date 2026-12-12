#!/usr/bin/env bash
# Symlink every skills/<name>/ in this repo into an agent's global skills dir.
# Idempotent; never overwrites real directories or foreign symlinks.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TARGET_DIR="${HOME}/.gemini/config/skills"
UNINSTALL=false

usage() {
  cat <<EOF
Usage: $0 [--target <dir>] [--uninstall]

  --target <dir>  Skills directory to link into (default: ~/.gemini/config/skills)
  --uninstall     Remove only the symlinks that point to this repository
  -h, --help      Show this help
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      [[ $# -ge 2 && -n "$2" ]] || { echo "Missing value for --target" >&2; exit 1; }
      TARGET_DIR="$2"; shift 2 ;;
    --uninstall) UNINSTALL=true; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 1 ;;
  esac
done

TARGET_DIR="${TARGET_DIR%/}"
if [[ "$UNINSTALL" == true ]]; then
  [[ -d "$TARGET_DIR" ]] || exit 0
else
  mkdir -p "$TARGET_DIR"
fi

for skill_dir in "$REPO_ROOT"/skills/*/; do
  [[ -f "${skill_dir}SKILL.md" ]] || continue
  name="$(basename "$skill_dir")"
  src="${skill_dir%/}"
  link_path="${TARGET_DIR}/${name}"

  if [[ "$UNINSTALL" == true ]]; then
    if [[ -L "$link_path" && "$(readlink "$link_path")" == "$src" ]]; then
      rm "$link_path"
      echo "Removed: $link_path"
    fi
  else
    if [[ -e "$link_path" && ! -L "$link_path" ]]; then
      echo "Skipped (non-symlink already exists): $link_path" >&2
      continue
    fi
    if [[ -L "$link_path" && "$(readlink "$link_path")" != "$src" ]]; then
      echo "Skipped (symlink points elsewhere): $link_path -> $(readlink "$link_path")" >&2
      continue
    fi
    ln -sfn "$src" "$link_path"
    echo "Linked: $link_path -> $src"
  fi
done
