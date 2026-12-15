#!/usr/bin/env bash
set -euo pipefail
source_root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
scratch=$(mktemp -d)
trap 'rm -r -- "$scratch"' EXIT
export HOME="$scratch/home" XDG_STATE_HOME="$scratch/state" SKIP_ARCHIFY=1
export POST_GITHUB_AGENTS_SKILLS_DIR="$scratch/agent skills"
export POST_GITHUB_CLAUDE_SKILLS_DIR="$scratch/claude skills"
export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null GIT_ALLOW_PROTOCOL=
root=$scratch/post-github
mkdir -- "$root"
cp -R -- "$source_root/"{install.sh,uninstall.sh,scripts,skills,templates} "$root/"
stack=$root/vendor/stack-diagram
stack_pin=7165b892bfabc6541da626d64e2821d6e007f971
archify_pin=d6b0f71f25a3337ed2fcd09c973cacf67be7baba
stack_message="Sparse checkout caru-ini/stack-diagram@$stack_pin (skills/stack-diagram/) into $stack"

output=$(SKIP_STACK_DIAGRAM=0 bash "$root/install.sh" --dry-run --with-tools 2>"$scratch/stderr")
# Tool actions depend on what's already available; the checkout line does not.
[[ $output == *'Dry run: no files will be written.'* && $output == *'github-post'* && ! -s $scratch/stderr ]]
[[ $output == *"$stack_message"$'\n'* ]] || {
  printf 'FAIL: dry-run does not plan the pinned stack-diagram checkout\n' >&2
  exit 1
}
for path in "$root/vendor" "$HOME" "$XDG_STATE_HOME" "$POST_GITHUB_AGENTS_SKILLS_DIR" "$POST_GITHUB_CLAUDE_SKILLS_DIR"; do
  [[ ! -e $path && ! -L $path ]]
done
printf 'PASS: dry-run plans the pinned stack-diagram checkout without writing files\n'

# Refuse even a dangling symlink, then verify the escape hatch leaves it untouched.
mkdir -- "$root/vendor"
ln -s -- "$scratch/missing" "$stack"
status=0
output=$(SKIP_STACK_DIAGRAM=0 bash "$root/install.sh" 2>"$scratch/stderr") || status=$?
[[ $status == 1 && -z $output && $(<"$scratch/stderr") == "Refusing to replace the existing checkout at $stack" ]]
[[ $(readlink -- "$stack") == "$scratch/missing" && ! -e $scratch/missing ]]
for path in "$XDG_STATE_HOME" "$POST_GITHUB_AGENTS_SKILLS_DIR" "$POST_GITHUB_CLAUDE_SKILLS_DIR"; do
  [[ ! -e $path && ! -L $path ]]
done
printf 'PASS: install refuses to replace a stack-diagram symlink before writing files\n'
export SKIP_STACK_DIAGRAM=1
output=$(bash "$root/install.sh" --dry-run 2>"$scratch/stderr")
[[ $output != *Sparse\ checkout* && ! -s $scratch/stderr ]]

mkdir -p -- "$POST_GITHUB_AGENTS_SKILLS_DIR/unrelated" "$POST_GITHUB_CLAUDE_SKILLS_DIR/github-post-header"
printf 'unrelated\n' > "$POST_GITHUB_AGENTS_SKILLS_DIR/unrelated/SKILL.md"
printf 'pre-existing\n' > "$POST_GITHUB_CLAUDE_SKILLS_DIR/github-post-header/SKILL.md"
bash "$root/install.sh"
for dest in "$POST_GITHUB_AGENTS_SKILLS_DIR" "$POST_GITHUB_CLAUDE_SKILLS_DIR"; do
  installed=$dest/github-post
  for script in readme_lint render diagram; do
    help=$(cd "$scratch" && python3 -B "$installed/scripts/$script.py" --help 2>"$scratch/stderr") || {
      printf 'FAIL: installed %s.py --help\n' "$script" >&2
      tail -n 5 -- "$scratch/stderr" >&2
      exit 1
    }
    [[ $help == "usage: $script.py "* && ! -s $scratch/stderr ]]
  done
  for register in craft calvodev; do
    cmp -- "$root/templates/README.$register.md" "$installed/assets/templates/README.$register.md"
  done
  [[ ! -e $installed/assets/templates/README.ramonsdev.md && ! -L $installed/assets/templates/README.ramonsdev.md ]]
done
printf 'PASS: both installed toolkits run outside the checkout and include both README templates\n'

reinstall=$(bash "$root/install.sh" 2>"$scratch/stderr")
[[ $reinstall == *'node:'* ]]
[[ $(<"$scratch/stderr") == "Keeping existing path: $POST_GITHUB_CLAUDE_SKILLS_DIR/github-post-header" ]]
for dest in "$POST_GITHUB_AGENTS_SKILLS_DIR" "$POST_GITHUB_CLAUDE_SKILLS_DIR"; do
  cmp -- "$source_root/skills/github-post-stack/scripts/fallback_icon.py" "$dest/github-post-stack/scripts/fallback_icon.py"
  for name in github-post github-post-header github-post-visuals github-post-diagrams github-post-lint github-post-stack; do
    if [[ $dest == "$POST_GITHUB_CLAUDE_SKILLS_DIR" && $name == github-post-header ]]; then
      [[ $(<"$dest/$name/SKILL.md") == pre-existing ]]
    elif [[ $name == github-post ]]; then
      diff -r -x .post-github-owned -x assets -x scripts -- "$root/skills/$name" "$dest/$name"
    else
      diff -r -x .post-github-owned -- "$root/skills/$name" "$dest/$name"
    fi
  done
  [[ ! -e $dest/archify && ! -L $dest/archify && ! -e $dest/stack-diagram && ! -L $dest/stack-diagram ]]
done
[[ $(readlink -- "$stack") == "$scratch/missing" ]]
printf 'PASS: both destinations, including the fallback icon script, and checkout skips are idempotent\n'

bash "$root/uninstall.sh" --dry-run
[[ -f $POST_GITHUB_AGENTS_SKILLS_DIR/github-post/SKILL.md ]]
printf '# local edit\n' >> "$POST_GITHUB_AGENTS_SKILLS_DIR/github-post/scripts/readme_lint.py"
bash "$root/uninstall.sh"
bash "$root/uninstall.sh"
[[ $(<"$POST_GITHUB_AGENTS_SKILLS_DIR/unrelated/SKILL.md") == unrelated ]]
[[ $(<"$POST_GITHUB_CLAUDE_SKILLS_DIR/github-post-header/SKILL.md") == pre-existing ]]
[[ $(tail -n 1 -- "$POST_GITHUB_AGENTS_SKILLS_DIR/github-post/scripts/readme_lint.py") == '# local edit' ]]
for name in github-post-header github-post-visuals github-post-diagrams github-post-lint github-post-stack; do
  [[ ! -e $POST_GITHUB_AGENTS_SKILLS_DIR/$name ]]
done
for name in github-post github-post-visuals github-post-diagrams github-post-lint github-post-stack; do
  [[ ! -e $POST_GITHUB_CLAUDE_SKILLS_DIR/$name ]]
done
[[ $(readlink -- "$stack") == "$scratch/missing" ]]
printf 'PASS: uninstall removes the stack wrapper and preserves unowned or modified files\n'

# Use real Git for init, remotes and sparse patterns. Simulate the pinned fetch
# and its files so neither upstream nor an existing checkout is needed.
mv -- "$stack" "$scratch/pre-existing-stack-link"
mkdir -- "$scratch/bin"
export INSTALL_TEST_GIT
INSTALL_TEST_GIT=$(command -v git)
export INSTALL_TEST_STACK_PIN=$stack_pin INSTALL_TEST_ARCHIFY_PIN=$archify_pin
export PATH="$scratch/bin:$PATH"
cat > "$scratch/bin/git" <<'GIT'
#!/usr/bin/env bash
set -euo pipefail
[[ $1 == -C ]]
case ${2##*/} in
  stack-diagram) slug=caru-ini/stack-diagram; subtree=skills/stack-diagram; pin=$INSTALL_TEST_STACK_PIN ;;
  archify) slug=tt-a1i/archify; subtree=archify; pin=$INSTALL_TEST_ARCHIFY_PIN ;;
  *) exit 99 ;;
esac
case $3 in
  fetch)
    [[ $# == 7 && $4 == --depth=1 && $5 == --filter=blob:none && $6 == origin && $7 == "$pin" ]]
    [[ $("$INSTALL_TEST_GIT" -C "$2" remote get-url origin) == "https://github.com/$slug.git" ]]
    [[ $("$INSTALL_TEST_GIT" -C "$2" sparse-checkout list) == "$subtree" ]]
    printf '%s\n' "$pin" > "$2/.git/FETCH_HEAD" ;;
  checkout)
    [[ $# == 5 && $4 == --detach && $5 == FETCH_HEAD && $(<"$2/.git/FETCH_HEAD") == "$pin" ]]
    mkdir -p -- "$2/$subtree"
    printf 'fixture\n' > "$2/$subtree/SKILL.md" ;;
  rev-parse)
    [[ $# == 4 && $4 == HEAD ]]
    printf '%s\n' "$(<"$2/.git/FETCH_HEAD")" ;;
  status)
    [[ $# == 5 && $4 == --porcelain && $5 == --ignored ]]
    if [[ -f $2/local-edit ]]; then printf '?? local-edit\n'; fi ;;
  *) exec "$INSTALL_TEST_GIT" "$@" ;;
esac
GIT
chmod +x -- "$scratch/bin/git"

export POST_GITHUB_AGENTS_SKILLS_DIR="$scratch/pinned agents" POST_GITHUB_CLAUDE_SKILLS_DIR="$scratch/pinned claude"
export SKIP_ARCHIFY=0 SKIP_STACK_DIAGRAM=0
output=$(bash "$root/install.sh" 2>"$scratch/stderr")
[[ $output == node:* && ! -s $scratch/stderr ]]
for dest in "$POST_GITHUB_AGENTS_SKILLS_DIR" "$POST_GITHUB_CLAUDE_SKILLS_DIR"; do
  [[ $(readlink -- "$dest/archify") == "$root/vendor/archify/archify" ]]
  [[ ! -e $dest/stack-diagram && ! -L $dest/stack-diagram ]]
  IFS= read -r installed_root < "$dest/github-post-stack/.post-github-owned"
  [[ $(<"$installed_root/vendor/stack-diagram/skills/stack-diagram/SKILL.md") == fixture ]]
done
reinstall=$(bash "$root/install.sh" 2>"$scratch/stderr")
[[ $reinstall == "$output" && ! -s $scratch/stderr ]]
printf 'PASS: both pinned checkouts are reused, with Archify linked and stack-diagram resolved by the wrapper\n'

printf 'keep\n' > "$stack/local-edit"
output=$(bash "$root/uninstall.sh" 2>"$scratch/stderr")
[[ -z $output && ! -s $scratch/stderr && $(<"$stack/local-edit") == keep ]]
[[ ! -e $root/vendor/archify ]]
for dest in "$POST_GITHUB_AGENTS_SKILLS_DIR" "$POST_GITHUB_CLAUDE_SKILLS_DIR"; do
  [[ ! -L $dest/archify && ! -e $dest/github-post-stack ]]
done
mv -- "$stack/local-edit" "$scratch/saved-edit"
output=$(bash "$root/uninstall.sh" --dry-run 2>"$scratch/stderr")
[[ $output == *"rm -r -- $stack "* && ! -s $scratch/stderr && -d $stack ]]
output=$(bash "$root/uninstall.sh" 2>"$scratch/stderr")
[[ -z $output && ! -s $scratch/stderr && ! -e $stack ]]
printf 'PASS: uninstall keeps a modified checkout and removes an owned clean checkout\n'
