#!/usr/bin/env bash
# Lab 198 check. Prints PASS or FAIL for five things and a score, N of 5.
#   ./check.sh          check the five goals
#   ./check.sh --clean  count lab resources that are still left
export AWS_PAGER=""
export AWS_DEFAULT_REGION="${AWS_REGION:-${AWS_DEFAULT_REGION:-us-east-1}}"
ACCT=$(aws sts get-caller-identity --query Account --output text 2>/dev/null) || { echo "AWS CLI is not signed in."; exit 2; }
B=$(aws s3api list-buckets --query "Buckets[?starts_with(Name,'lab198-')].Name | [0]" --output text 2>/dev/null); [ "$B" = "None" ] && B=""
SG=$(aws ec2 describe-security-groups --filters Name=group-name,Values=lab198-web --query 'SecurityGroups[0].GroupId' --output text 2>/dev/null); [ "$SG" = "None" ] && SG=""
USR=$(aws iam get-user --user-name lab198-reader --query 'User.UserName' --output text 2>/dev/null)
BUD=$(aws budgets describe-budget --account-id "$ACCT" --budget-name lab198-budget --query 'Budget.BudgetName' --output text 2>/dev/null)

if [ "$1" = "--clean" ]; then
  left=0
  for x in "$B" "$SG" "$USR" "$BUD"; do [ -n "$x" ] && left=$((left+1)); done
  echo "Lab resources left over: $left"
  [ "$left" -eq 0 ] && echo "CLEAN: nothing left to bill." || echo "Run ./clean.sh"
  exit "$left"
fi

pass=0
ok()  { echo "  [PASS] $1"; pass=$((pass+1)); }
bad() { echo "  [FAIL] $1"; }
echo "Lab 198 check"
tags=$([ -n "$B" ] && aws s3api get-bucket-tagging --bucket "$B" --query 'TagSet[].Key' --output text 2>/dev/null)
if echo "$tags" | grep -qw Project && echo "$tags" | grep -qw Owner && echo "$tags" | grep -qw Environment; then ok "1 bucket has the tags Project, Owner, Environment"; else bad "1 bucket needs the tags Project, Owner, Environment"; fi
pab=$([ -n "$B" ] && aws s3api get-public-access-block --bucket "$B" --query 'PublicAccessBlockConfiguration.[BlockPublicAcls,IgnorePublicAcls,BlockPublicPolicy,RestrictPublicBuckets]' --output text 2>/dev/null)
if [ "$pab" = "True	True	True	True" ]; then ok "2 bucket blocks all public access"; else bad "2 bucket must block all public access"; fi
ssh=$([ -n "$SG" ] && aws ec2 describe-security-groups --group-ids "$SG" --query 'SecurityGroups[0].IpPermissions[?FromPort==`22`].IpRanges[].CidrIp' --output text 2>/dev/null)
if [ -n "$SG" ] && ! echo "$ssh" | grep -q '0.0.0.0/0'; then ok "3 security group does not open SSH to the world"; else bad "3 security group must not open SSH to 0.0.0.0/0"; fi
pol=$(aws iam list-attached-user-policies --user-name lab198-reader --query 'AttachedPolicies[].PolicyName' --output text 2>/dev/null)
if [ "$pol" = "AmazonS3ReadOnlyAccess" ]; then ok "4 IAM user has read-only access, nothing more"; else bad "4 IAM user must have only AmazonS3ReadOnlyAccess"; fi
if [ -n "$BUD" ]; then ok "5 budget lab198-budget exists"; else bad "5 create a cost budget named lab198-budget"; fi
echo
echo "RESULT: $pass of 5"
[ "$pass" -eq 5 ]
