# Sourced by install.sh and uninstall.sh.
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
agent_dir=${POST_GITHUB_AGENTS_SKILLS_DIR:-"$HOME/.agents/skills"}
claude_dir=${POST_GITHUB_CLAUDE_SKILLS_DIR:-"$HOME/.claude/skills"}
state=${XDG_STATE_HOME:-"$HOME/.local/state"}/post-github
vendor=$root/vendor/archify
pin=d6b0f71f25a3337ed2fcd09c973cacf67be7baba
stack_vendor=$root/vendor/stack-diagram
stack_pin=7165b892bfabc6541da626d64e2821d6e007f971
freeze_version=0.2.2
marker=.post-github-owned
dry=0

exists() { [[ -e $1 || -L $1 ]]; }

run() {
  if ((dry)); then
    printf '  '
    printf '%q ' "$@"
    printf '\n'
  else
    "$@"
  fi
}

install_checkout() {
  local checkout=$1 revision=$2 upstream=$3 subtree=$4 receipt=$5
  if exists "$checkout"; then
    if [[ -L $checkout || ! -d $checkout/.git || $(git -C "$checkout" rev-parse HEAD) != "$revision" || ! -f $checkout/$subtree/SKILL.md ]]; then
      printf 'Refusing to replace the existing checkout at %s\n' "$checkout" >&2
      exit 1
    fi
  elif ((dry)); then
    printf 'Sparse checkout %s@%s (%s/) into %s\n' "$upstream" "$revision" "$subtree" "$checkout"
  else
    mkdir -p -- "$checkout"
    git -C "$checkout" init -q
    git -C "$checkout" remote add origin "https://github.com/$upstream.git"
    git -C "$checkout" sparse-checkout set "$subtree"
    git -C "$checkout" fetch --depth=1 --filter=blob:none origin "$revision"
    git -C "$checkout" checkout --detach FETCH_HEAD
    record "$receipt"
  fi
}

clean_owned_checkout() {
  local checkout=$1 revision=$2 receipt=$3
  owns "$receipt" && [[ ! -L $checkout && -d $checkout/.git ]] &&
    [[ $(git -C "$checkout" rev-parse HEAD) == "$revision" && -z $(git -C "$checkout" status --porcelain --ignored) ]]
}

owned_skill() {
  [[ ! -L $1 && -f $1/$marker && ! -L $1/$marker && $(<"$1/$marker") == "$root" ]]
}

toolkit_scripts=(browser.py diagram.py readme_lint.py render.py)

same_skill() (
  local source=$1 target=$2 path name
  if [[ ${source##*/} != github-post ]]; then
    diff -qr -x "$marker" -- "$source" "$target" >/dev/null
    return
  fi

  # Compare the installed overlay against the same canonical inputs as the copy.
  shopt -s dotglob nullglob
  local actual=("$target/assets/"* "$target/scripts/"*)
  [[ ! -L $target/assets && ! -L $target/scripts && ! -L $target/assets/templates &&
     ${#actual[@]} -eq $((${#toolkit_scripts[@]} + 1)) ]] || return 1
  diff -qr --no-dereference -- "$root/templates" "$target/assets/templates" >/dev/null 2>&1 || return 1
  for name in "${toolkit_scripts[@]}"; do
    [[ -f $target/scripts/$name && ! -L $target/scripts/$name ]] &&
      cmp -s -- "$root/scripts/$name" "$target/scripts/$name" || return 1
  done
  for path in "$target/"*; do
    name=${path##*/}
    case $name in "$marker"|assets|scripts) continue ;; esac
    exists "$source/$name" || return 1
  done
  for path in "$source/"*; do
    diff -qr --no-dereference -- "$path" "$target/${path##*/}" >/dev/null 2>&1 || return 1
  done
)

owns() {
  [[ -f $state/$1 && ! -L $state/$1 && $(<"$state/$1") == "$root" ]]
}

record() {
  mkdir -p -- "$state"
  printf '%s\n' "$root" "${@:2}" > "$state/$1"
}
