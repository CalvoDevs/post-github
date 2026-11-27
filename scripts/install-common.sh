# Sourced by install.sh and uninstall.sh.
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
agent_dir=${POST_GITHUB_AGENTS_SKILLS_DIR:-"$HOME/.agents/skills"}
claude_dir=${POST_GITHUB_CLAUDE_SKILLS_DIR:-"$HOME/.claude/skills"}
state=${XDG_STATE_HOME:-"$HOME/.local/state"}/post-github
vendor=$root/vendor/archify
pin=d6b0f71f25a3337ed2fcd09c973cacf67be7baba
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
