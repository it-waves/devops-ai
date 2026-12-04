# Lab 208: diagnose and fix a broken Azure app (MC27 mastery)

Status: UNVERIFIED. The commands are standard Azure CLI, but this lab has not been run against a real Azure subscription yet. If a command differs in your Cloud Shell, tell us in the comments.

Free to run in your own Azure subscription. Use Azure Cloud Shell (the `>_` icon in the portal, choose Bash), where the Azure CLI is already signed in. No virtual machine is created.

## Get the files
    curl -sO https://raw.githubusercontent.com/it-waves/devops-ai/work/academy/lab/lab208/{setup.sh,check.sh,clean.sh}
    chmod +x setup.sh check.sh clean.sh

## The scenario
A teammate deployed a small app in a hurry and it is broken in five ways: one identity fault, one network fault, one compute fault, one deployment fault and one monitoring fault. Everything lives in one resource group, `lab208-rg`.

1. `./setup.sh` builds the broken app. 2. `./check.sh` scores it: it starts at 0 of 5.
3. For each FAIL, follow the method from the lesson: read the error, find the layer, check the evidence, fix one thing, test again.
4. Fix everything until `./check.sh` says 5 of 5.
5. Write three lines of notes per fault: what was wrong, how you found it, how you fixed it.
6. `./clean.sh`, wait a few minutes, then `./check.sh --clean` must say nothing is left.

## Hints (look only if stuck)
- 1 Identity: managed identity lab208-id has the Reader role, which cannot read blob data. Add Storage Blob Data Reader on the storage account (Access control (IAM), Add role assignment).
- 2 Network: in NSG lab208-nsg delete the rules for port 22 and port 8080, then add an inbound rule that allows 443 from the Internet.
- 3 Compute: the web app setting WEBSITES_PORT is 9999. Change it to 8080 (web app, Settings, Environment variables).
- 4 Deployment: turn on blob versioning for the storage account (Data protection), so a bad release can be rolled back.
- 5 Monitoring: add a diagnostic setting on the web app that sends AppServiceHTTPLogs to the lab208-law workspace.

Everything is free or free tier. Always run clean.sh when you finish.
