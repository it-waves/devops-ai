#!/usr/bin/env bash
# Lab 203 check. Prints PASS or FAIL for five things and a score, N of 5.
#   ./check.sh          check the five goals
#   ./check.sh --clean  count lab resources that are still left
export AWS_PAGER=""
export AWS_DEFAULT_REGION="${AWS_REGION:-${AWS_DEFAULT_REGION:-us-east-1}}"
aws sts get-caller-identity >/dev/null 2>&1 || { echo "AWS CLI is not signed in."; exit 2; }
B=$(aws s3api list-buckets --query "Buckets[?starts_with(Name,'lab203-')].Name | [0]" --output text 2>/dev/null); [ "$B" = "None" ] && B=""
SG=$(aws ec2 describe-security-groups --filters Name=group-name,Values=lab203-web --query 'SecurityGroups[0].GroupId' --output text 2>/dev/null); [ "$SG" = "None" ] && SG=""
ROLE=$(aws iam get-role --role-name lab203-app --query 'Role.RoleName' --output text 2>/dev/null)
LT=$(aws ec2 describe-launch-templates --launch-template-names lab203-web --query 'LaunchTemplates[0].LaunchTemplateName' --output text 2>/dev/null); [ "$LT" = "None" ] && LT=""
AL=$(aws cloudwatch describe-alarms --alarm-names lab203-cpu-high --query 'MetricAlarms[0].AlarmName' --output text 2>/dev/null); [ "$AL" = "None" ] && AL=""
TOPIC=$(aws sns list-topics --query "Topics[?ends_with(TopicArn,':lab203-alerts')].TopicArn | [0]" --output text 2>/dev/null); [ "$TOPIC" = "None" ] && TOPIC=""

if [ "$1" = "--clean" ]; then
  left=0
  for x in "$B" "$SG" "$ROLE" "$LT" "$AL" "$TOPIC"; do [ -n "$x" ] && left=$((left+1)); done
  echo "Lab resources left over: $left"
  [ "$left" -eq 0 ] && echo "CLEAN: nothing left to bill." || echo "Run ./clean.sh"
  exit "$left"
fi

pass=0
ok()  { echo "  [PASS] $1"; pass=$((pass+1)); }
bad() { echo "  [FAIL] $1"; }
echo "Lab 203 check"
# 1 IAM: the role may read objects from the lab bucket
pol=$([ -n "$ROLE" ] && aws iam get-role-policy --role-name lab203-app --policy-name app-access --query 'PolicyDocument' --output json 2>/dev/null)
if [ -n "$B" ] && echo "$pol" | grep -q "arn:aws:s3:::$B/\*" && echo "$pol" | grep -q 's3:GetObject'; then ok "1 role lab203-app can read objects in its own bucket"; else bad "1 role lab203-app must allow s3:GetObject on its own bucket (arn:aws:s3:::BUCKET/*)"; fi
# 2 Network: no SSH from the world, HTTPS open
ssh=$([ -n "$SG" ] && aws ec2 describe-security-groups --group-ids "$SG" --query 'SecurityGroups[0].IpPermissions[?FromPort==`22`].IpRanges[].CidrIp' --output text 2>/dev/null)
https=$([ -n "$SG" ] && aws ec2 describe-security-groups --group-ids "$SG" --query 'SecurityGroups[0].IpPermissions[?FromPort==`443`].IpRanges[].CidrIp' --output text 2>/dev/null)
if [ -n "$SG" ] && ! echo "$ssh" | grep -q '0.0.0.0/0' && echo "$https" | grep -q '0.0.0.0/0'; then ok "2 security group: HTTPS open, SSH not open to the world"; else bad "2 security group must allow 443 from anywhere and must not allow 22 from 0.0.0.0/0"; fi
# 3 Compute: a small, free-tier friendly size
it=$([ -n "$LT" ] && aws ec2 describe-launch-template-versions --launch-template-name lab203-web --versions '$Latest' --query 'LaunchTemplateVersions[0].LaunchTemplateData.InstanceType' --output text 2>/dev/null)
case "$it" in t2.micro|t3.micro|t3.small|t2.small|t4g.micro) ok "3 launch template uses a small instance type ($it)";; *) bad "3 launch template must use a small instance type, like t3.micro (now: ${it:-missing})";; esac
# 4 Deployment safety: bucket versioning is on
ver=$([ -n "$B" ] && aws s3api get-bucket-versioning --bucket "$B" --query Status --output text 2>/dev/null)
if [ "$ver" = "Enabled" ]; then ok "4 bucket versioning is enabled"; else bad "4 turn on versioning for the lab bucket"; fi
# 5 Monitoring: the alarm notifies the SNS topic
act=$([ -n "$AL" ] && aws cloudwatch describe-alarms --alarm-names lab203-cpu-high --query 'MetricAlarms[0].AlarmActions' --output text 2>/dev/null)
if [ -n "$TOPIC" ] && echo "$act" | grep -q "lab203-alerts"; then ok "5 alarm lab203-cpu-high notifies the lab203-alerts topic"; else bad "5 alarm lab203-cpu-high must send its alarm action to the lab203-alerts topic"; fi
echo
echo "RESULT: $pass of 5"
[ "$pass" -eq 5 ]
