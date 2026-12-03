#!/bin/sh
# CI gate: three checks on an image. Usage: sh gate.sh dev 1.0.0
REF=localhost:5000/shop/$1:$2
docker buildx imagetools inspect $REF --format '{{json .SBOM.SPDX.packages}}' | jq -r '.[].name' > /tmp/pkgs.txt
BAD=$(grep -xFf denylist.txt /tmp/pkgs.txt | head -1)
if [ -z "$BAD" ]; then echo "PASS  no denylisted package"; else echo "FAIL  denylisted package: $BAD"; FAIL=1; fi
USR=$(docker buildx imagetools inspect $REF --format '{{json .Image}}' | jq -r '.config.User // ""')
if [ -n "$USR" ] && [ "$USR" != "root" ] && [ "$USR" != "0" ]; then echo "PASS  runs as user $USR"; else echo "FAIL  image runs as root"; FAIL=1; fi
if grep -q '^FROM .*@sha256:' Dockerfile; then echo "PASS  base image pinned by digest"; else echo "FAIL  base image not pinned"; FAIL=1; fi
if [ -n "$FAIL" ]; then echo "GATE: BLOCKED"; exit 1; fi
echo "GATE: PASSED"
