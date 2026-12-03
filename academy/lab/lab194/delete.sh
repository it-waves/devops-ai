#!/bin/sh
# Delete a tag's manifest from our registry. Usage: sh delete.sh dev 1.0.0
D=$(docker buildx imagetools inspect localhost:5000/shop/$1:$2 --format '{{.Manifest.Digest}}')
curl -s -o /dev/null -w 'deleted %{http_code}\n' -X DELETE -u learner:learn-pass localhost:5000/v2/shop/$1/manifests/$D
