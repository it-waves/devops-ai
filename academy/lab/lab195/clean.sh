# Cleanup: container, image, login, registry and its data
docker rm -f deploy >/dev/null 2>&1
docker rmi localhost:5000/shop/release:1.0.1 >/dev/null 2>&1
docker logout localhost:5000 >/dev/null 2>&1
docker compose down --volumes >/dev/null 2>&1
rm -f notes.txt
test -z "$(docker ps -aq)" && echo clean || echo "something is left"
