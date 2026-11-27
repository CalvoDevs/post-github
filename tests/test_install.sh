#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
scratch=$(mktemp -d)
trap 'rm -r -- "$scratch"' EXIT
export HOME="$scratch/home" XDG_STATE_HOME="$scratch/state" SKIP_ARCHIFY=1
export POST_GITHUB_AGENTS_SKILLS_DIR="$scratch/agent skills"
export POST_GITHUB_CLAUDE_SKILLS_DIR="$scratch/claude skills"

output=$(bash "$root/install.sh" --dry-run --with-tools)
# Tool actions depend on what's already available; the dry-run banner does not.
[[ $output == *'Dry run:'* && $output == *'github-post'* ]]
[[ -z $(ls -A -- "$scratch") ]]
printf 'PASS: dry-run leaves all paths untouched\n'

mkdir -p -- "$POST_GITHUB_AGENTS_SKILLS_DIR/unrelated" "$POST_GITHUB_CLAUDE_SKILLS_DIR/github-post-header"
printf 'unrelated\n' > "$POST_GITHUB_AGENTS_SKILLS_DIR/unrelated/SKILL.md"
printf 'pre-existing\n' > "$POST_GITHUB_CLAUDE_SKILLS_DIR/github-post-header/SKILL.md"
bash "$root/install.sh"
bash "$root/install.sh"
for dest in "$POST_GITHUB_AGENTS_SKILLS_DIR" "$POST_GITHUB_CLAUDE_SKILLS_DIR"; do
  for name in github-post github-post-header github-post-visuals github-post-diagrams github-post-lint; do
    if [[ $dest == "$POST_GITHUB_CLAUDE_SKILLS_DIR" && $name == github-post-header ]]; then
      [[ $(<"$dest/$name/SKILL.md") == pre-existing ]]
    else
      diff -r -x .post-github-owned -- "$root/skills/$name" "$dest/$name"
    fi
  done
  [[ ! -e $dest/archify && ! -L $dest/archify ]]
done
printf 'PASS: both destinations, collision preserved, and reinstall is idempotent\n'

bash "$root/uninstall.sh" --dry-run
[[ -f $POST_GITHUB_AGENTS_SKILLS_DIR/github-post/SKILL.md ]]
printf 'local edit\n' >> "$POST_GITHUB_AGENTS_SKILLS_DIR/github-post/SKILL.md"
bash "$root/uninstall.sh"
bash "$root/uninstall.sh"
[[ $(<"$POST_GITHUB_AGENTS_SKILLS_DIR/unrelated/SKILL.md") == unrelated ]]
[[ $(<"$POST_GITHUB_CLAUDE_SKILLS_DIR/github-post-header/SKILL.md") == pre-existing ]]
[[ $(tail -n 1 -- "$POST_GITHUB_AGENTS_SKILLS_DIR/github-post/SKILL.md") == 'local edit' ]]
for name in github-post-header github-post-visuals github-post-diagrams github-post-lint; do
  [[ ! -e $POST_GITHUB_AGENTS_SKILLS_DIR/$name ]]
done
for name in github-post github-post-visuals github-post-diagrams github-post-lint; do
  [[ ! -e $POST_GITHUB_CLAUDE_SKILLS_DIR/$name ]]
done
printf 'PASS: uninstall preserves unrelated, pre-existing and modified files\n'
