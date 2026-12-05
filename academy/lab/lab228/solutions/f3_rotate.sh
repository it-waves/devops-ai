#!/usr/bin/env bash
# rotates the lab secret (lab228 fault 3, fixed): add the new one, keep the old one during the grace window
mkdir -p out/store
[ -f out/store/v1 ] || printf 'old-secret-1' > out/store/v1
printf 'new-secret-2' > out/store/v2
