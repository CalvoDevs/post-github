#!/usr/bin/env bash
set -euo pipefail
source "$(dirname -- "${BASH_SOURCE[0]}")/scripts/install-common.sh"

with_tools=0
for arg in "$@"; do
  case $arg in
    --dry-run) dry=1 ;;
    --with-tools) with_tools=1 ;;
    --help|-h)
      printf '%s\n' 'Usage: bash install.sh [--dry-run] [--with-tools]' \
        'Copy Post-GitHub skills, authoring scripts and templates. Override destinations with POST_GITHUB_AGENTS_SKILLS_DIR' \
        'and POST_GITHUB_CLAUDE_SKILLS_DIR. Set SKIP_ARCHIFY=1 to skip the pinned checkout.' \
        '--with-tools installs missing optional CLI tools in user-level locations.'
      exit 0 ;;
    *) printf 'Unknown option: %s\n' "$arg" >&2; exit 2 ;;
  esac
done

if ((dry)); then printf 'Dry run: no files will be written.\n'; fi

if [[ ${SKIP_ARCHIFY:-0} != 1 ]]; then
  if exists "$vendor"; then
    if [[ -L $vendor || ! -d $vendor/.git || $(git -C "$vendor" rev-parse HEAD) != "$pin" || ! -f $vendor/archify/SKILL.md ]]; then
      printf 'Refusing to replace the existing checkout at %s\n' "$vendor" >&2
      exit 1
    fi
  elif ((dry)); then
    printf 'Sparse checkout tt-a1i/archify@%s (archify/) into %s\n' "$pin" "$vendor"
  else
    mkdir -p -- "$vendor"
    git -C "$vendor" init -q
    git -C "$vendor" remote add origin https://github.com/tt-a1i/archify.git
    git -C "$vendor" sparse-checkout set archify
    git -C "$vendor" fetch --depth=1 --filter=blob:none origin "$pin"
    git -C "$vendor" checkout --detach FETCH_HEAD
    record archify-checkout
  fi
fi

for destination in "$agent_dir" "$claude_dir"; do
  run mkdir -p -- "$destination"
  for skill in "$root"/skills/*; do
    [[ -f $skill/SKILL.md ]] || continue
    target=$destination/${skill##*/}
    if owned_skill "$target"; then
      if ! same_skill "$skill" "$target"; then
        printf 'Keeping modified skill: %s\n' "$target" >&2
      fi
    elif exists "$target"; then
      printf 'Keeping existing path: %s\n' "$target" >&2
    else
      run mkdir -- "$target"
      run cp -R -- "$skill/." "$target/"
      if [[ ${skill##*/} == github-post ]]; then
        run mkdir -p -- "$target/assets" "$target/scripts"
        run cp -R -- "$root/templates" "$target/assets/"
        for script in "${toolkit_scripts[@]}"; do
          run cp -- "$root/scripts/$script" "$target/scripts/"
        done
      fi
      if ((!dry)); then printf '%s\n' "$root" > "$target/$marker"; fi
    fi
  done
  if [[ ${SKIP_ARCHIFY:-0} != 1 ]]; then
    target=$destination/archify
    if ! exists "$target"; then
      run ln -s -- "$vendor/archify" "$target"
      if ((!dry)); then
        # Receipts distinguish links we made from identical links that already existed.
        receipt=archify-link-agents
        if [[ $destination != "$agent_dir" ]]; then receipt=archify-link-claude; fi
        record "$receipt" "$destination"
      fi
    fi
  fi
done

freeze_install() (
  case $(uname -s):$(uname -m) in
    Linux:x86_64) arch=x86_64 ;;
    Linux:aarch64|Linux:arm64) arch=arm64 ;;
    *) printf 'Install freeze manually on this platform.\n' >&2; return 1 ;;
  esac
  archive=freeze_${freeze_version}_Linux_${arch}.tar.gz
  sums=checksums.txt
  base=https://github.com/charmbracelet/freeze/releases/download/v$freeze_version
  if ((dry)); then
    printf 'Download %s/%s and %s; verify SHA-256 before installing freeze to %s\n' "$base" "$archive" "$sums" "$HOME/.local/bin"
    return
  fi
  scratch=$(mktemp -d)
  trap 'rm -r -- "$scratch"' EXIT
  cd -- "$scratch"
  curl -fLsS -O "$base/$archive"
  curl -fLsS "$base/$sums" -o "$sums" ||
    curl -fLsS "$base/freeze_${freeze_version}_checksums.txt" -o "$sums"
  awk -v archive="$archive" '$2 == archive || $2 == "*" archive {print; n++} END {exit n != 1}' "$sums" > "$archive.sha256"
  sha256sum --check --strict "$archive.sha256"
  member=$(tar -tzf "$archive" | awk '$0 == "freeze" || $0 == "./freeze" || $0 == prefix "/freeze" {print; n++} END {exit n != 1}' prefix="${archive%.tar.gz}")
  tar -xOzf "$archive" -- "$member" > freeze
  if exists "$HOME/.local/bin/freeze"; then
    printf 'Keeping existing path: %s\n' "$HOME/.local/bin/freeze" >&2
    return 1
  fi
  install -Dm755 -- freeze "$HOME/.local/bin/freeze"
  digest=$(sha256sum < "$HOME/.local/bin/freeze")
  record freeze "$HOME/.local/bin/freeze" "${digest%% *}"
)

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
if ((with_tools)); then
  if ! command -v mmdc >/dev/null && [[ ! -e $HOME/.local/lib/node_modules/@mermaid-js/mermaid-cli ]]; then
    run npm install -g --prefix "$HOME/.local" @mermaid-js/mermaid-cli
    if ((!dry)); then record mmdc; fi
  fi
  if ! command -v markdownlint-cli2 >/dev/null && [[ ! -e $HOME/.local/lib/node_modules/markdownlint-cli2 ]]; then
    run npm install -g --prefix "$HOME/.local" markdownlint-cli2
    if ((!dry)); then record markdownlint-cli2; fi
  fi
  if ! command -v shot-scraper >/dev/null && [[ ! -e $HOME/.local/share/uv/tools/shot-scraper ]]; then
    run env UV_TOOL_DIR="$HOME/.local/share/uv/tools" UV_TOOL_BIN_DIR="$HOME/.local/bin" uv tool install shot-scraper
    if ((!dry)); then record shot-scraper; fi
  fi
  missing=()
  for tool in lychee oxipng; do
    if ! command -v "$tool" >/dev/null; then missing+=("$tool"); fi
  done
  if ((${#missing[@]})); then
    for tool in "${missing[@]}"; do
      run cargo install --locked --root "$HOME/.cargo" "$tool"
      if ((!dry)); then record "$tool"; fi
    done
  fi
  if ! command -v freeze >/dev/null; then freeze_install; fi
fi

for tool in node chromium google-chrome mmdc markdownlint-cli2 shot-scraper lychee oxipng freeze; do
  if location=$(command -v "$tool"); then printf '%s: %s\n' "$tool" "$location"
  else printf '%s: not found on PATH\n' "$tool"; fi
done
