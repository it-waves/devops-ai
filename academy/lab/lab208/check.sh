#!/usr/bin/env bash
# Lab 208 check. Prints PASS or FAIL for five things and a score, N of 5.
#   ./check.sh          check the five goals
#   ./check.sh --clean  see whether anything from the lab is left
RG=lab208-rg
az account show >/dev/null 2>&1 || { echo "Azure CLI is not signed in."; exit 2; }
if [ "$1" = "--clean" ]; then
  left=$(az group exists --name "$RG" 2>/dev/null)
  if [ "$left" = "true" ]; then echo "Lab resource group $RG still exists. Run ./clean.sh"; exit 1; fi
  echo "CLEAN: nothing left to bill."; exit 0
fi
[ "$(az group exists --name "$RG")" = "true" ] || { echo "Resource group $RG not found. Run ./setup.sh first."; exit 2; }
q() { az "$@" --output tsv 2>/dev/null; }
ST=$(q storage account list -g "$RG" --query "[?starts_with(name,'lab208')].name | [0]")
SCOPE=$(q storage account list -g "$RG" --query "[?starts_with(name,'lab208')].id | [0]")
APP=$(q webapp list -g "$RG" --query "[?starts_with(name,'lab208app')].name | [0]")
APPID=$(q webapp list -g "$RG" --query "[?starts_with(name,'lab208app')].id | [0]")
PID=$(q identity show -n lab208-id -g "$RG" --query principalId)
LAW=$(q monitor log-analytics workspace show -g "$RG" -n lab208-law --query id)
pass=0
ok()  { echo "  [PASS] $1"; pass=$((pass+1)); }
bad() { echo "  [FAIL] $1"; }
echo "Lab 208 check"
# 1 Identity: the managed identity can read blob data on the storage account
roles=$([ -n "$PID" ] && [ -n "$SCOPE" ] && q role assignment list --assignee "$PID" --scope "$SCOPE" --query "[].roleDefinitionName")
if echo "$roles" | grep -q "Storage Blob Data Reader"; then ok "1 identity lab208-id can read blob data (Storage Blob Data Reader)"; else bad "1 identity lab208-id needs the Storage Blob Data Reader role on its storage account"; fi
# 2 Network: HTTPS allowed, SSH not open to the world
rules=$(q network nsg rule list -g "$RG" --nsg-name lab208-nsg --query "[?access=='Allow' && direction=='Inbound'].[name,destinationPortRange,join(',',destinationPortRanges||\`[]\`),sourceAddressPrefix]")
ssh=$(echo "$rules" | awk -F'\t' '($2=="22" || $3 ~ /(^|,)22(,|$)/) && ($4=="*" || $4=="Internet" || $4=="0.0.0.0/0") {print $1}')
https=$(echo "$rules" | awk -F'\t' '$2=="443" || $3 ~ /(^|,)443(,|$)/ {print $1}')
if [ -z "$ssh" ] && [ -n "$https" ]; then ok "2 NSG: HTTPS allowed, SSH not open to the world"; else bad "2 NSG lab208-nsg must allow 443 and must not allow port 22 from anywhere"; fi
# 3 Compute: the web app listens on the port the container uses (8080)
port=$([ -n "$APP" ] && q webapp config appsettings list -n "$APP" -g "$RG" --query "[?name=='WEBSITES_PORT'].value")
if [ "$port" = "8080" ]; then ok "3 web app port setting is 8080"; else bad "3 web app setting WEBSITES_PORT must be 8080 (now: ${port:-missing})"; fi
# 4 Deployment safety: blob versioning is on
ver=$([ -n "$ST" ] && q storage account blob-service-properties show --account-name "$ST" -g "$RG" --query isVersioningEnabled)
if [ "$ver" = "true" ] || [ "$ver" = "True" ]; then ok "4 blob versioning is enabled"; else bad "4 turn on blob versioning for the storage account"; fi
# 5 Monitoring: the web app sends logs to the workspace
ds=$([ -n "$APPID" ] && q monitor diagnostic-settings list --resource "$APPID" --query "value[?workspaceId=='$LAW'].name")
[ -z "$ds" ] && ds=$([ -n "$APPID" ] && q monitor diagnostic-settings list --resource "$APPID" --query "[?contains(workspaceId,'lab208-law')].name")
if [ -n "$ds" ]; then ok "5 web app sends logs to lab208-law"; else bad "5 create a diagnostic setting that sends the web app logs to lab208-law"; fi
echo
echo "RESULT: $pass of 5"
[ "$pass" -eq 5 ]
