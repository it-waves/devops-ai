#!/usr/bin/env bash
# creates the secret file the app reads (lab228 fault 2)
mkdir -p out
printf 'lab-file-secret-9302' > out/db_password.txt
chmod 644 out/db_password.txt
