#!/usr/bin/env bash
# CloudCart start script (lab228 fault 1, fixed): the secret comes from the environment
mkdir -p out
: "${DB_PASSWORD:?DB_PASSWORD is not set}"
echo "connecting to db.lab.local as cloudcart" > out/f1.txt
echo "password length: ${#DB_PASSWORD}" >> out/f1.txt
