#!/usr/bin/env bash
# rotates the lab secret (lab228 fault 3). Versions live in out/store/v1, v2 ...
mkdir -p out/store
[ -f out/store/v1 ] || printf 'old-secret-1' > out/store/v1
rm -f out/store/v1                      # remove the old secret first
printf 'new-secret-2' > out/store/v2    # then add the new one
