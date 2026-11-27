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

owns() {
  [[ -f $state/$1 && ! -L $state/$1 && $(<"$state/$1") == "$root" ]]
}

record() {
  mkdir -p -- "$state"
  printf '%s\n' "$root" "${@:2}" > "$state/$1"
}
