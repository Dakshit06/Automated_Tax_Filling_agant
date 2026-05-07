#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

mapfile -t markdown_files < <(find . -path ./node_modules -prune -o -path ./.git -prune -o -name "*.md" -print | sort)

if [[ ${#markdown_files[@]} -eq 1 && "${markdown_files[0]}" == "./README.md" ]]; then
  echo "PASS: Markdown policy satisfied (only ./README.md exists)."
  exit 0
fi

echo "FAIL: Markdown policy violated. Allowed markdown file: ./README.md"
echo "Found:"
printf '  %s\n' "${markdown_files[@]}"
exit 1
