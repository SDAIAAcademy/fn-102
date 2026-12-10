# Shared by every solution script. Builds the lab workspace once, in SANABEL_WS or a new
# temporary folder, and gives each script the function lab (lab.py of that workspace).
set -eu
SOL="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
KIT="$(cd "$SOL/../kit" && pwd)"
unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV
export SANABEL_WS="${SANABEL_WS:-$(mktemp -d)}"
WS="$SANABEL_WS"
if [ ! -d "$WS/checkpoints" ]; then
  uv run -q "$KIT/setup.py" --to "$WS" > /dev/null
fi
lab() { uv run -q "$WS/lab.py" "$@"; }
ident() {
  git config user.name "Solution run"
  git config user.email "solution@sanabel.example"
  git config core.autocrlf false
}
reference() { git -C "$WS/checkpoints" show "$1"; }
