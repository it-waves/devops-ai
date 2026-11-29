# Lesson 183 short names. Load them with:  source shortcuts183.sh   (keep lab183.sh in the same folder)
# Run everything inside your CloudCart practice repository. Needs gh (signed in) and jq.
LAB183_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
wf=.github/workflows/ship.yml
lab() { sh "$LAB183_DIR/lab183.sh" "$@"; }
latest() { gh run list -L 1 --json databaseId -q '.[0].databaseId'; }
logs() { gh run view "${1:-$(latest)}" --log 2>/dev/null | sed -E 's/^[^\t]*\t[^\t]*\t[^ ]+ //' | sed -E 's/\x1b\[[0-9;]*m//g'; }
rv() { gh run view "$(latest)" | sed -n '1,7p'; }
