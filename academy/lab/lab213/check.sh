#!/usr/bin/env bash
# Lab 213 check. PASS or FAIL for five things and a score, N of 5.
#   ./check.sh          check the five goals
#   ./check.sh --clean  count lab resources that are still left
export AWS_PAGER=""
export AWS_DEFAULT_REGION="${AWS_REGION:-${AWS_DEFAULT_REGION:-us-east-1}}"
aws sts get-caller-identity >/dev/null 2>&1 || { echo "AWS CLI is not signed in."; exit 2; }
q() { local r; r=$("$@" 2>/dev/null); [ "$r" = "None" ] && r=""; echo "$r"; }
VPC=$(q aws ec2 describe-vpcs --filters Name=tag:Name,Values=vpc-lab213 --query 'Vpcs[0].VpcId' --output text)
RT=$(q aws ec2 describe-route-tables --filters Name=tag:Name,Values=rt-lab213-public --query 'RouteTables[0].RouteTableId' --output text)
SG=$(q aws ec2 describe-security-groups --filters Name=group-name,Values=lab213-web-sg --query 'SecurityGroups[0].GroupId' --output text)
B=$(q aws s3api list-buckets --query "Buckets[?starts_with(Name,'lab213-')].Name | [0]" --output text)
ROLE=$(q aws iam get-role --role-name lab213-app --query 'Role.RoleName' --output text)
if [ "$1" = "--clean" ]; then
  left=0
  for x in "$VPC" "$RT" "$SG" "$B" "$ROLE"; do [ -n "$x" ] && left=$((left+1)); done
  echo "Lab resources left over: $left"
  [ "$left" -eq 0 ] && echo "CLEAN: nothing left." || echo "Run ./clean.sh"
  exit "$left"
fi
pass=0
ok()  { echo "  [PASS] $1"; pass=$((pass+1)); }
bad() { echo "  [FAIL] $1"; }
echo "Lab 213 check"
# 1 routing: default route to an internet gateway
r=$([ -n "$RT" ] && aws ec2 describe-route-tables --route-table-ids "$RT" --query 'RouteTables[0].Routes[?DestinationCidrBlock==`0.0.0.0/0`].GatewayId' --output text 2>/dev/null)
case "$r" in igw-*) ok "1 route table sends 0.0.0.0/0 to the internet gateway";; *) bad "1 route table rt-lab213-public needs 0.0.0.0/0 to the internet gateway";; esac
# 2 firewall: no SSH from the world, HTTPS open
ssh=$([ -n "$SG" ] && aws ec2 describe-security-groups --group-ids "$SG" --query 'SecurityGroups[0].IpPermissions[?FromPort==`22`].IpRanges[].CidrIp' --output text 2>/dev/null)
https=$([ -n "$SG" ] && aws ec2 describe-security-groups --group-ids "$SG" --query 'SecurityGroups[0].IpPermissions[?FromPort==`443`].IpRanges[].CidrIp' --output text 2>/dev/null)
if [ -n "$SG" ] && ! echo "$ssh" | grep -q '0.0.0.0/0' && echo "$https" | grep -q '0.0.0.0/0'; then ok "2 security group: HTTPS open, SSH not open to the world"; else bad "2 lab213-web-sg must allow 443 and must not allow 22 from 0.0.0.0/0"; fi
# 3 exposure: all four Block Public Access settings on
bpa=$([ -n "$B" ] && aws s3api get-public-access-block --bucket "$B" --query 'PublicAccessBlockConfiguration.[BlockPublicAcls,IgnorePublicAcls,BlockPublicPolicy,RestrictPublicBuckets]' --output text 2>/dev/null)
if [ "$bpa" = "True	True	True	True" ]; then ok "3 bucket has Block Public Access fully on"; else bad "3 turn on all four Block Public Access settings for the lab213- bucket"; fi
# 4 least privilege: s3:GetObject on this bucket only
pol=$([ -n "$ROLE" ] && aws iam get-role-policy --role-name lab213-app --policy-name app-access --query 'PolicyDocument' --output json 2>/dev/null)
if [ -n "$B" ] && echo "$pol" | grep -q "arn:aws:s3:::$B/\*" && echo "$pol" | grep -q 's3:GetObject' && ! echo "$pol" | grep -Eq '"s3:\*"|"\*"'; then ok "4 role lab213-app: s3:GetObject on its own bucket only"; else bad "4 role lab213-app must allow only s3:GetObject on arn:aws:s3:::BUCKET/*"; fi
# 5 private access: S3 gateway endpoint on the VPC route table
ep=$([ -n "$VPC" ] && aws ec2 describe-vpc-endpoints --filters Name=vpc-id,Values="$VPC" --query 'VpcEndpoints[?ends_with(ServiceName,`.s3`) && length(RouteTableIds)>`0`].VpcEndpointId | [0]' --output text 2>/dev/null)
if [ -n "$ep" ] && [ "$ep" != "None" ]; then ok "5 S3 gateway endpoint exists in vpc-lab213"; else bad "5 vpc-lab213 needs an S3 gateway endpoint on its route table"; fi
echo
echo "RESULT: $pass of 5"
[ "$pass" -eq 5 ]
