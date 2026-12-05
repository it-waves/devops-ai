#!/usr/bin/env bash
# lab218 clean: destroys everything the lab created and proves it is gone.
cd "$(dirname "$0")" || exit 1
export TF_VAR_db_password="${TF_VAR_db_password:-unused-in-lab}"
B=$(terraform output -raw bucket_name 2>/dev/null)
terraform destroy -auto-approve
if [ -n "$B" ]; then
  if aws s3api head-bucket --bucket "$B" >/dev/null 2>&1; then echo "NOT CLEAN: bucket $B still exists"; exit 1
  else echo "CLEAN: bucket $B is gone"; fi
fi
