#!/usr/bin/env bash
# creates the secret file the app reads (lab228 fault 2, fixed): owner only
mkdir -p out
umask 077
printf 'lab-file-secret-9302' > out/db_password.txt
chmod 600 out/db_password.txt
