#!/bin/sh
# Show what an image tag points to in our registry. Usage: sh index.sh 1.0.0
docker buildx imagetools inspect localhost:5000/shop/web:$1 --raw | jq -r '.manifests[] | (.platform.os + "/" + .platform.architecture) + "  " + (.annotations["vnd.docker.reference.type"] // "image") + "  " + .digest[0:19]'
