#!/usr/bin/env bash
# lab228 check: scores your five Secrets and Configuration fixes out of 5.
cd "$(dirname "$0")" || exit 1
pass=0
ok() { echo "  PASS  $1"; pass=$((pass + 1)); }
no() { echo "  FAIL  $1"; echo "        goal: $2"; }
echo "lab228 check"
rm -rf out; mkdir -p out
DB_PASSWORD=lab-env-pw-1111 bash f1_leak.sh >/dev/null 2>&1
if ! grep -Eq 'lab-hardcoded|DB_PASSWORD="[^$]' f1_leak.sh && grep -q "password length: 15" out/f1.txt 2>/dev/null; then
  ok "1 no hardcoded secret"; else no "1 no hardcoded secret" "f1_leak.sh reads DB_PASSWORD from the environment and has no password written in it"; fi
bash f2_perms.sh >/dev/null 2>&1
if [ "$(stat -c %a out/db_password.txt 2>/dev/null)" = 600 ]; then ok "2 file permissions"; else no "2 file permissions" "f2_perms.sh leaves out/db_password.txt readable by its owner only (mode 600)"; fi
rm -rf out/store; bash f3_rotate.sh >/dev/null 2>&1
if [ -f out/store/v1 ] && [ -f out/store/v2 ]; then ok "3 rotation order"; else no "3 rotation order" "after f3_rotate.sh both out/store/v1 (old) and out/store/v2 (new) exist: add the new secret first, retire the old one later"; fi
bash f4_cert.sh >/dev/null 2>&1
if openssl x509 -in out/app.crt -noout -checkend 2592000 >/dev/null 2>&1; then ok "4 certificate lifetime"; else no "4 certificate lifetime" "the certificate in out/app.crt must not expire within 30 days"; fi
if nginx -t -p . -c f5_nginx.conf >/dev/null 2>&1; then ok "5 safe config"; else no "5 safe config" "nginx -t -p . -c f5_nginx.conf says the test is successful"; fi
echo "Score: $pass of 5"
[ "$pass" = 5 ]
