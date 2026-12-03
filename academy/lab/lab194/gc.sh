#!/bin/sh
# Garbage-collect our registry: remove blobs that no manifest uses any more.
docker compose exec -T registry registry garbage-collect /etc/docker/registry/config.yml 2>&1 | grep marked
