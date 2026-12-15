#!/usr/bin/env bash
set -euo pipefail
source "$(dirname -- "${BASH_SOURCE[0]}")/scripts/install-common.sh"

for arg in "$@"; do
  case $arg in
    --dry-run) dry=1 ;;
    --help|-h)
      printf '%s\n' 'Usage: bash uninstall.sh [--dry-run]' \
        'Use the same destination and state overrides as install.sh.' \
        'Remove owned, unmodified skills, Archify and stack-diagram checkouts, and owned optional tools.' \
        'Keep pre-existing skills and those with edited files, including scripts and templates.'
      exit 0 ;;
    *) printf 'Unknown option: %s\n' "$arg" >&2; exit 2 ;;
  esac
done

for destination in "$agent_dir" "$claude_dir"; do
  for skill in "$root"/skills/*; do
    [[ -f $skill/SKILL.md ]] || continue
    target=$destination/${skill##*/}
    if owned_skill "$target"; then
      if same_skill "$skill" "$target"; then
        run rm -r -- "$target"
      else
        printf 'Keeping modified skill: %s\n' "$target" >&2
      fi
    fi
  done
  target=$destination/archify
  receipt=archify-link-agents
  if [[ $destination != "$agent_dir" ]]; then receipt=archify-link-claude; fi
  if [[ -f $state/$receipt && ! -L $state/$receipt && $(<"$state/$receipt") == "$root"$'\n'"$destination" ]]; then
    if [[ -L $target && $(readlink -- "$target") == "$vendor/archify" ]]; then run rm -- "$target"; fi
    run rm -- "$state/$receipt"
  fi
done

if clean_owned_checkout "$vendor" "$pin" archify-checkout && [[ ! -L $agent_dir/archify && ! -L $claude_dir/archify ]]; then
  run rm -r -- "$vendor"
  run rm -- "$state/archify-checkout"
fi
if clean_owned_checkout "$stack_vendor" "$stack_pin" stack-diagram-checkout; then
  run rm -r -- "$stack_vendor"
  run rm -- "$state/stack-diagram-checkout"
fi

for tool in mmdc markdownlint-cli2 shot-scraper lychee oxipng freeze; do
  if [[ $tool == freeze ]]; then
    path=$HOME/.local/bin/freeze
    if [[ -f $state/freeze && ! -L $state/freeze && -f $path && ! -L $path ]]; then
      digest=$(sha256sum < "$path")
      if [[ $(<"$state/freeze") == "$root"$'\n'"$path"$'\n'"${digest%% *}" ]]; then
        run rm -- "$path" "$state/freeze"
      fi
    fi
    continue
  fi
  owns "$tool" || continue
  case $tool in
    mmdc) run npm uninstall -g --prefix "$HOME/.local" @mermaid-js/mermaid-cli ;;
    markdownlint-cli2) run npm uninstall -g --prefix "$HOME/.local" markdownlint-cli2 ;;
    shot-scraper) run env UV_TOOL_DIR="$HOME/.local/share/uv/tools" UV_TOOL_BIN_DIR="$HOME/.local/bin" uv tool uninstall shot-scraper ;;
    lychee|oxipng) run cargo uninstall --root "$HOME/.cargo" "$tool" ;;
  esac
  run rm -- "$state/$tool"
done
