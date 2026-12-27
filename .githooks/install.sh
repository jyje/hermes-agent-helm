#!/bin/sh
# Copy the commit-msg hook into the clone that this runs in, for all its
# branches and worktrees. It does not change any git config.
set -eu

source_root="$(cd "$(dirname "$0")/.." && pwd)"
hooks="$(git rev-parse --git-common-dir)/hooks"
hook="$hooks/commit-msg"

if [ -n "$(git config --get core.hooksPath || true)" ]; then
  echo "error: core.hooksPath is set, so git would ignore $hook" >&2
  exit 1
fi
if [ -e "$hook" ] && ! grep -q 'hermes-agent-helm commit-msg hook' "$hook"; then
  echo "error: $hook already exists and is not this hook; merge them by hand" >&2
  exit 1
fi

mkdir -p "$hooks/commit-check"
cp "$source_root/.github/scripts/check-title.py" "$hooks/commit-check/check-title.py"
cp "$source_root/.claude/skills/git-commit-helper/SKILL.md" "$hooks/commit-check/SKILL.md"
cp "$source_root/.githooks/commit-msg" "$hook"
chmod +x "$hook"
echo "installed $hook"
