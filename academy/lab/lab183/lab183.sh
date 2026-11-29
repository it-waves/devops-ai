#!/bin/sh
# Lesson 183 lab: prove your GitHub Actions pipeline. Seven checks. Your own repository only.
# Usage: lab183.sh up | check | stats | down      Run it inside your CloudCart repository folder.
# Needs: git, gh (signed in with gh auth login), jq.  Optional: WF (default ship.yml)  LAB_OUT (default ./results183.txt)
WF=${WF:-ship.yml}; OUT=${LAB_OUT:-./results183.txt}; P=0; N=0; F=.github/workflows/$WF
need() { command -v gh >/dev/null && command -v jq >/dev/null || { echo "Install gh and jq first"; exit 2; }; R=$(git remote get-url origin 2>/dev/null | sed -E 's#.*github.com[:/]##; s#[.]git$##'); [ -n "$R" ] || { echo "Run this inside your repository folder, signed in with gh auth login"; exit 2; }; }
case "$1" in
up) need
 echo "Repository: $R"; echo "Workflow file: $F"; echo "Results go to $OUT"; gh auth status 2>&1 | grep -m1 "Logged in";;
stats) need
 gh api "repos/$R/actions/runs?per_page=30&status=completed" --jq '.workflow_runs[] | [.run_number, .conclusion, ((.updated_at|fromdate) - (.run_started_at|fromdate))] | @tsv' | sort -n | awk -F'\t' '{printf "run %-3s %-10s %3d s\n", $1, $2, $3; n++; if ($2=="success") {ok++; t+=$3}} END {if (n) {printf "SUCCESS RATE: %d of %d runs, %d%%\n", ok, n, 100*ok/n; if (ok) printf "AVERAGE DURATION: %d s\n", t/ok} else print "No finished runs yet"}';;
check) need; : > $OUT
 if [ -t 1 ]; then G='\033[1;92m'; X='\033[1;91m'; W='\033[1;97m'; Z='\033[0m'; else G=; X=; W=; Z=; fi
 t() { N=$((N+1)); if [ "$1" = ok ]; then P=$((P+1)); LN="PASS  $N  $2"; CL=$G; else LN="FAIL  $N  $2  -> $3"; CL=$X; fi; printf '%b%s%b\n' "$CL" "$LN" "$Z"; echo "$LN" >> $OUT; }
 [ -f "$F" ] && git ls-files --error-unmatch "$F" >/dev/null 2>&1 && t ok "The workflow file is committed" || t no "The workflow file is committed" "commit $F"
 RUN=$(gh api "repos/$R/actions/runs?branch=main&event=push&status=completed&per_page=1" --jq '.workflow_runs[0] | "\(.id) \(.conclusion)"' 2>/dev/null)
 RID=${RUN% *}; RC=${RUN#* }
 [ "$RC" = success ] && t ok "The latest run on main is green (run $RID)" || t no "The latest run on main is green" "gh run view --log-failed, read the FIRST error"
 gh api "repos/$R/actions/runs/${RID:-0}/jobs" --jq '.jobs[] | select(.name=="build") | .steps[] | select(.name=="Build and test") | .conclusion' 2>/dev/null | grep -q success && t ok "The build job ran the tests" || t no "The build job ran the tests" "a step named Build and test must pass"
 gh api "repos/$R/actions/runs/${RID:-0}/artifacts" --jq '.artifacts[] | select(.name=="cart-jar" and (.expired|not)) | .name' 2>/dev/null | grep -q cart-jar && t ok "The artifact cart-jar was uploaded" || t no "The artifact cart-jar was uploaded" "upload the jar, and check its path"
 grep -qE '^permissions:' "$F" 2>/dev/null && ! grep -qE '^permissions:[[:space:]]*write-all|^  [a-z-]+: write' "$F" 2>/dev/null && t ok "The token is read-only by default" || t no "The token is read-only by default" "add a top-level permissions block with contents: read"
 gh api "repos/$R/actions/runs?status=queued&per_page=1" --jq '.total_count' 2>/dev/null | grep -qv '^0$' && t no "No run is stuck waiting for a runner" "cancel it, and fix runs-on" || t ok "No run is stuck waiting for a runner"
 if grep -rIqE '(TOKEN|PASSWORD|SECRET|KEY)[A-Z_]*:[[:space:]]*["'"'"']?[A-Za-z0-9_]{8,}' .github/workflows 2>/dev/null; then t no "No secret is written in a workflow" "remove it, and rotate the secret"; else t ok "No secret is written in a workflow"; fi
 printf '%bRESULT: %s of %s checks pass%b\n' "$W" $P $N "$Z"; echo "RESULT: $P of $N checks pass" >> $OUT; [ $P = $N ];;
down) need
 [ -f "$OUT" ] && grep -q "RESULT: 7 of 7" "$OUT" && cp "$OUT" "${OUT%.txt}-evidence.txt" && echo "Evidence kept: ${OUT%.txt}-evidence.txt"
 rm -f "$OUT"; echo "Results file removed. Your repository, workflow and runs stay."; echo "Delete runs you no longer need, and rotate any secret that was ever written in a file.";;
*) echo "usage: lab183.sh up|check|stats|down";;
esac
