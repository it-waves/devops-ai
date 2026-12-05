#!/usr/bin/env bash
# CloudCart start script (lab228 fault 1)
mkdir -p out
DB_PASSWORD="lab-hardcoded-pw-4821"
echo "connecting to db.lab.local as cloudcart" > out/f1.txt
echo "password length: ${#DB_PASSWORD}" >> out/f1.txt
