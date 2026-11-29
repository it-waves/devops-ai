#!/bin/sh
n=0
ok() { echo "PASS  $1"; n=$((n+1)); }
no() { echo "FAIL  $1"; }
docker image inspect cloudcart:3.1 >/dev/null 2>&1 && ok "1 image cloudcart:3.1 exists" || no "1 image cloudcart:3.1 exists"
[ "$(docker inspect -f '{{.State.Running}}' cc 2>/dev/null)" = true ] && ok "2 container cc is running" || no "2 container cc is running"
curl -sf -m 5 localhost:8081/health 2>/dev/null | grep -q UP && ok "3 health answers on 8081" || no "3 health answers on 8081"
docker volume inspect orders >/dev/null 2>&1 && docker run --rm -v orders:/data alpine grep -q order-1001 /data/orders.txt 2>/dev/null && ok "4 orders survive a new container" || no "4 orders survive a new container"
echo "Lab check: $n of 4 passed"
