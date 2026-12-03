#!/bin/sh
# List every package inside an image, read from its SBOM. Usage: sh sbom.sh 1.0.0
docker buildx imagetools inspect localhost:5000/shop/web:$1 --format '{{json .SBOM.SPDX.packages}}' | jq -r '.[] | .name + " " + .versionInfo'
