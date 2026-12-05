#!/usr/bin/env bash
# lab223 check: scores your five Ansible playbooks out of 5.
cd "$(dirname "$0")" || exit 1
export ANSIBLE_NOCOLOR=1 ANSIBLE_DEPRECATION_WARNINGS=False PATH="$PATH:$HOME/.local/bin"
pass=0
ok() { echo "  PASS  $1"; pass=$((pass + 1)); }
no() { echo "  FAIL  $1"; echo "        goal: $2"; }
echo "lab223 check"
mkdir -p out
rm -f out/p1.txt
ansible-playbook p1_yaml.yml >/dev/null 2>&1 && grep -q "CloudCart" out/p1.txt 2>/dev/null \
  && ok "1 YAML structure" || no "1 YAML structure" "p1_yaml.yml runs and writes out/p1.txt"
rm -f out/p2.txt
ansible-playbook p2_vars.yml >/dev/null 2>&1 && grep -q "port=8080" out/p2.txt 2>/dev/null \
  && ok "2 variable name" || no "2 variable name" "p2_vars.yml writes port=8080 to out/p2.txt"
rm -f out/p3.txt
ansible-playbook p3_module.yml >/dev/null 2>&1 && grep -q "env=lab" out/p3.txt 2>/dev/null \
  && ok "3 module name" || no "3 module name" "p3_module.yml writes env=lab to out/p3.txt"
rm -f out/p4.conf
ansible-playbook p4_idempotent.yml >/dev/null 2>&1
second=$(ansible-playbook p4_idempotent.yml 2>&1 | grep -E "^localhost +:" )
if echo "$second" | grep -q "changed=0" && [ "$(wc -l < out/p4.conf 2>/dev/null)" = 1 ]; then
  ok "4 idempotent"; else no "4 idempotent" "run p4_idempotent.yml twice: the second run says changed=0 and out/p4.conf has exactly one line"; fi
rm -f out/p5.conf out/p5.reloaded
ansible-playbook p5_handler.yml >/dev/null 2>&1 && [ -f out/p5.reloaded ] \
  && ok "5 handler runs" || no "5 handler runs" "p5_handler.yml succeeds and the handler writes out/p5.reloaded"
echo "Score: $pass of 5"
[ "$pass" = 5 ]
