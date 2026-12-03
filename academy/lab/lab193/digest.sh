#!/bin/sh
# Print the digest of a tag in our registry. Usage: sh digest.sh 1.0.0
docker buildx imagetools inspect localhost:5000/shop/web:$1 --format '{{.Manifest.Digest}}'
echo
