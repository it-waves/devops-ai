#!/usr/bin/env bash
# Lab 198 cleanup. Deletes everything the lab created. Safe to run twice.
export AWS_PAGER=""
export AWS_DEFAULT_REGION="${AWS_REGION:-${AWS_DEFAULT_REGION:-us-east-1}}"
ACCT=$(aws sts get-caller-identity --query Account --output text)
for B in $(aws s3api list-buckets --query "Buckets[?starts_with(Name,'lab198-')].Name" --output text); do
  aws s3 rb "s3://$B" --force >/dev/null && echo "deleted bucket $B"
done
for SG in $(aws ec2 describe-security-groups --filters Name=group-name,Values=lab198-web --query 'SecurityGroups[].GroupId' --output text); do
  aws ec2 delete-security-group --group-id "$SG" && echo "deleted security group $SG"
done
for P in $(aws iam list-attached-user-policies --user-name lab198-reader --query 'AttachedPolicies[].PolicyArn' --output text 2>/dev/null); do
  aws iam detach-user-policy --user-name lab198-reader --policy-arn "$P"
done
aws iam delete-user --user-name lab198-reader 2>/dev/null && echo "deleted IAM user lab198-reader"
aws budgets delete-budget --account-id "$ACCT" --budget-name lab198-budget 2>/dev/null && echo "deleted budget lab198-budget"
echo "Now run: ./check.sh --clean"
