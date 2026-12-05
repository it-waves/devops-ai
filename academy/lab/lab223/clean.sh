#!/usr/bin/env bash
# lab223 clean: removes everything the lab created and proves it is gone.
cd "$(dirname "$0")" || exit 1
if [ -d out ]; then rm -r -- out; fi
if [ -e out ]; then echo "NOT CLEAN: the out folder is still there"; exit 1; else echo "CLEAN: the out folder is gone"; fi
