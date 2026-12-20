#!/usr/bin/env bash
# Stop hook: runs `make check` when Claude finishes a task.
# If the check fails, stopping is blocked (exit code 2) and Claude receives
# the output so it can fix the errors. If Claude is already continuing
# because of this hook, it is not blocked again to avoid an endless loop.
# The check runs in the repository of Claude's current working directory,
# so it also checks a worktree Claude switched into during the session.
# If jq or make is missing, or there is no Makefile with a check target,
# the check is skipped and the user sees a notice instead.

if ! command -v jq >/dev/null; then
  echo '{"systemMessage": "Stop hook skipped make check: jq is not installed."}'
  exit 0
fi

skip() {
  jq -n --arg msg "Stop hook skipped make check: $1" '{systemMessage: $msg}'
  exit 0
}

input=$(cat)

if [ "$(jq -r '.stop_hook_active // false' <<<"$input")" = "true" ]; then
  exit 0
fi

command -v make >/dev/null || skip "make is not installed."

cwd=$(jq -r '.cwd // empty' <<<"$input")
dir=$(git -C "${cwd:-$CLAUDE_PROJECT_DIR}" rev-parse --show-toplevel 2>/dev/null || echo "$CLAUDE_PROJECT_DIR")

make -C "$dir" -n check >/dev/null 2>&1 || skip "no Makefile with a check target in $dir."

if ! out=$(make -C "$dir" check 2>&1); then
  echo "make check failed in $dir:" >&2
  echo "$out" >&2
  exit 2
fi
