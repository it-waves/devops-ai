#!/usr/bin/env bash
# renews the lab certificate (lab228 fault 4)
mkdir -p out
openssl req -x509 -newkey rsa:2048 -nodes -keyout out/app.key -out out/app.crt -days 3 -subj "/CN=shop.lab.local" 2>/dev/null
