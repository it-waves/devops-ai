#!/usr/bin/env bash
# lab218 check: scores your Terraform CloudCart environment out of 5.
cd "$(dirname "$0")" || exit 1
pass=0
ok() { echo "  PASS  $1"; pass=$((pass + 1)); }
no() { echo "  FAIL  $1"; echo "        goal: $2"; }
echo "lab218 check"
terraform fmt -check -recursive >/dev/null 2>&1 && ok "1 formatting" || no "1 formatting" "terraform fmt -check passes"
terraform validate >/dev/null 2>&1 && ok "2 validate" || no "2 validate" "terraform validate passes"
B=$(terraform output -raw bucket_name 2>/dev/null)
if [ -n "$B" ] && aws s3api get-bucket-versioning --bucket "$B" --query Status --output text 2>/dev/null | grep -q Enabled; then
  ok "3 bucket versioning"; else no "3 bucket versioning" "the CloudCart bucket keeps old versions of its objects"; fi
if [ -n "$B" ] && aws s3api get-bucket-tagging --bucket "$B" --query 'TagSet[].Key' --output text 2>/dev/null | grep -qw Owner; then
  ok "4 owner tag"; else no "4 owner tag" "the bucket has an Owner tag, so the cost can be charged to someone"; fi
if awk '/variable "db_password"/{f=1} f&&/sensitive *= *true/{s=1} f&&/default/{d=1} f&&/^}/{exit} END{exit !(s&&!d)}' main.tf; then
  ok "5 secret handled"; else no "5 secret handled" "db_password is sensitive and has no default value"; fi
echo "Score: $pass of 5"
[ "$pass" = 5 ]
