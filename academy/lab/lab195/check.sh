# Lab check: prints PASS or FAIL for five things, then N of 5
n=0
t() { if sh -c "$2" >/dev/null 2>&1; then echo "PASS  $1"; n=$((n+1)); else echo "FAIL  $1"; fi; }
t "logged in to the registry" "grep -q localhost:5000 ~/.docker/config.json"
t "release image pulled" "docker image inspect localhost:5000/shop/release:1.0.1"
t "container deploy runs the release image" "test \"\$(docker inspect -f '{{.Config.Image}}' deploy)\" = localhost:5000/shop/release:1.0.1"
t "health answers UP" "curl -s -m 3 localhost:8082/health | grep -q UP"
t "notes.txt has your evidence" "test -s notes.txt"
echo "$n of 5 checks passed"
