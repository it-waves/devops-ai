#!/bin/sh
# Show where an image came from, read from its provenance. Usage: sh prov.sh 1.0.0
P=$(docker buildx imagetools inspect localhost:5000/shop/web:$1 --format '{{json .Provenance.SLSA.buildDefinition}}')
echo "$P" | jq -r '"build file : " + .externalParameters.configSource.path'
echo "$P" | jq -r '.resolvedDependencies[].uri | select(startswith("pkg:docker/docker/") | not) | "built from : " + .'
