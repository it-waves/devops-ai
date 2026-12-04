#!/usr/bin/env bash
# Lab 208 cleanup. Deletes everything the lab created. Safe to run twice.
RG=lab208-rg
if [ "$(az group exists --name "$RG" 2>/dev/null)" != "true" ]; then echo "Nothing to delete."; echo "Now run: ./check.sh --clean"; exit 0; fi
# a workspace is soft deleted by default, so purge it to free the name
az monitor log-analytics workspace delete --workspace-name lab208-law --resource-group "$RG" --force true --yes >/dev/null 2>&1 && echo "deleted workspace lab208-law"
az group delete --name "$RG" --yes --no-wait && echo "deleting resource group $RG (takes a few minutes)"
echo "Wait a few minutes, then run: ./check.sh --clean"
