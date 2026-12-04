#!/usr/bin/env bash
# Lab 208 setup. Builds a small "broken app" in ONE resource group with FIVE deliberate faults.
#   identity: the managed identity has the wrong role on the storage account
#   network:  the network security group has the wrong rules
#   compute:  the web app listens on the wrong port setting
#   deployment: blob versioning is off, so a bad release cannot be rolled back
#   monitoring: the web app sends its logs nowhere
# Uses only free or free-tier resources: a resource group, a managed identity, a network security group,
# a storage account (a few cents only if you upload data), an F1 free web app plan, and a Log Analytics workspace.
set -euo pipefail
LOC="${LAB208_LOCATION:-eastus}"
RG=lab208-rg
az account show >/dev/null 2>&1 || { echo "Azure CLI is not signed in. Open Azure Cloud Shell (the >_ icon in the portal)."; exit 2; }
SUF="${RANDOM}${RANDOM}"
echo "Location: $LOC"
az group create --name "$RG" --location "$LOC" --output none
echo "created resource group:    $RG"

ST="lab208${SUF}"
az storage account create --name "$ST" --resource-group "$RG" --location "$LOC" --sku Standard_LRS --kind StorageV2 \
  --min-tls-version TLS1_2 --allow-blob-public-access false --output none
echo "created storage account:   $ST (blob versioning is OFF)"

az identity create --name lab208-id --resource-group "$RG" --location "$LOC" --output none
PID=$(az identity show --name lab208-id --resource-group "$RG" --query principalId --output tsv)
SCOPE=$(az storage account show --name "$ST" --resource-group "$RG" --query id --output tsv)
sleep 20   # let the new identity replicate before the role assignment
az role assignment create --assignee-object-id "$PID" --assignee-principal-type ServicePrincipal \
  --role "Reader" --scope "$SCOPE" --output none
echo "created identity:          lab208-id (it has Reader, which cannot read blob data)"

az network nsg create --name lab208-nsg --resource-group "$RG" --location "$LOC" --output none
az network nsg rule create --nsg-name lab208-nsg --resource-group "$RG" --name allow-ssh-any --priority 100 \
  --direction Inbound --access Allow --protocol Tcp --source-address-prefixes '*' --destination-port-ranges 22 --output none
az network nsg rule create --nsg-name lab208-nsg --resource-group "$RG" --name allow-8080 --priority 110 \
  --direction Inbound --access Allow --protocol Tcp --source-address-prefixes '*' --destination-port-ranges 8080 --output none
echo "created NSG:               lab208-nsg (SSH and 8080 open to everyone, no HTTPS rule)"

az appservice plan create --name lab208-plan --resource-group "$RG" --location "$LOC" --sku F1 --is-linux --output none
APP="lab208app${SUF}"
az webapp create --name "$APP" --resource-group "$RG" --plan lab208-plan --runtime "NODE:20-lts" --output none
az webapp config appsettings set --name "$APP" --resource-group "$RG" --settings WEBSITES_PORT=9999 --output none
echo "created web app:           $APP (free F1 plan, port setting is wrong)"

az monitor log-analytics workspace create --workspace-name lab208-law --resource-group "$RG" --location "$LOC" --output none
echo "created workspace:         lab208-law (the web app does not send logs to it)"
echo
echo "Setup done. The app is broken on purpose. Run: ./check.sh"
