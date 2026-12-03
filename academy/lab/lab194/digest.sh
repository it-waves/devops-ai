#!/bin/sh
# Print the digest of a tag. Usage: sh digest.sh dev 1.0.0
docker buildx imagetools inspect localhost:5000/shop/$1:$2 --format '{{.Manifest.Digest}}'
echo
