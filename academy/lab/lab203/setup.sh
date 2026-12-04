#!/usr/bin/env bash
# Lab 203 setup. Builds a small "broken app" with FIVE deliberate faults, all FREE:
#   IAM role that cannot read its bucket, a security group with the wrong rules,
#   an oversized launch template, an unversioned bucket, and an alarm that tells nobody.
# Nothing here launches a server. Nothing costs money.
set -euo pipefail
export AWS_PAGER=""
REGION="${AWS_REGION:-${AWS_DEFAULT_REGION:-us-east-1}}"
export AWS_DEFAULT_REGION="$REGION"
echo "Region: $REGION"
ACCT=$(aws sts get-caller-identity --query Account --output text)

BUCKET="lab203-${RANDOM}${RANDOM}"
if [ "$REGION" = "us-east-1" ]; then aws s3api create-bucket --bucket "$BUCKET" >/dev/null
else aws s3api create-bucket --bucket "$BUCKET" --create-bucket-configuration "LocationConstraint=$REGION" >/dev/null; fi
aws s3api put-public-access-block --bucket "$BUCKET" --public-access-block-configuration \
  BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true
echo "created bucket:           $BUCKET (versioning is OFF)"

aws iam create-role --role-name lab203-app --assume-role-policy-document \
  '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Principal":{"Service":"ec2.amazonaws.com"},"Action":"sts:AssumeRole"}]}' >/dev/null
aws iam put-role-policy --role-name lab203-app --policy-name app-access --policy-document \
  '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":["s3:GetObject"],"Resource":"arn:aws:s3:::lab203-wrong-bucket/*"}]}'
echo "created IAM role:         lab203-app"

VPC=$(aws ec2 describe-vpcs --filters Name=isDefault,Values=true --query 'Vpcs[0].VpcId' --output text)
SG=$(aws ec2 create-security-group --group-name lab203-web --description "Lab 203 web" --vpc-id "$VPC" --query GroupId --output text)
aws ec2 authorize-security-group-ingress --group-id "$SG" --protocol tcp --port 22 --cidr 0.0.0.0/0 >/dev/null
aws ec2 authorize-security-group-ingress --group-id "$SG" --protocol tcp --port 8080 --cidr 0.0.0.0/0 >/dev/null
echo "created security group:   $SG (lab203-web)"

aws ec2 create-launch-template --launch-template-name lab203-web \
  --launch-template-data '{"InstanceType":"m5.4xlarge"}' >/dev/null
echo "created launch template: lab203-web (no server is launched)"

aws cloudwatch put-metric-alarm --alarm-name lab203-cpu-high --namespace AWS/EC2 --metric-name CPUUtilization \
  --statistic Average --period 300 --evaluation-periods 1 --threshold 80 --comparison-operator GreaterThanThreshold >/dev/null
echo "created alarm:            lab203-cpu-high (it has no action)"
aws sns create-topic --name lab203-alerts >/dev/null
echo "created SNS topic:        lab203-alerts"
echo
echo "Setup done. The app is broken on purpose. Run: ./check.sh"
