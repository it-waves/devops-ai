#!/bin/sh
# Clean teardown: containers, network, volumes, orphans. Then prove nothing is left.
docker compose down --volumes --remove-orphans
LEFT=$(docker ps -aq --filter name=cloudcart; docker volume ls -q --filter name=cloudcart)
[ -z "$LEFT" ] && echo "CLEAN: nothing from this lab is left"
