#!/bin/sh
# Lab 191 check. Run it from this folder. It counts what is already true.
n=0
ok() { echo "PASS  $1"; n=$((n+1)); }
no() { echo "FAIL  $1"; }
docker compose config --quiet >/dev/null 2>&1 && ok "1 compose file is valid" || no "1 compose file is valid"
docker compose ps db 2>/dev/null | grep -q "(healthy)" && docker compose ps web 2>/dev/null | grep -q Up && ok "2 db is healthy and web is up" || no "2 db is healthy and web is up"
curl -sf -m 5 localhost:8081/health 2>/dev/null | grep -q '"database":"UP"' && ok "3 health reports database UP" || no "3 health reports database UP"
docker compose exec -T db psql -U postgres cloudcart -tAc "select count(*) from orders" 2>/dev/null | grep -q '^[1-9]' && ok "4 an order is stored in PostgreSQL" || no "4 an order is stored in PostgreSQL"
echo "Lab check: $n of 4 passed"
