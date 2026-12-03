#!/usr/bin/env bash
# Lab 198 setup. Creates three FREE resources with deliberate mistakes:
#   an untagged S3 bucket, a security group with SSH open to the world,
#   and an IAM user with far too much access. Nothing here costs money.
set -euo pipefail
export AWS_PAGER=""
REGION="${AWS_REGION:-${AWS_DEFAULT_REGION:-us-east-1}}"
export AWS_DEFAULT_REGION="$REGION"
echo "Region: $REGION"

BUCKET="lab198-${RANDOM}${RANDOM}"
if [ "$REGION" = "us-east-1" ]; then
  aws s3api create-bucket --bucket "$BUCKET" >/dev/null
else
  aws s3api create-bucket --bucket "$BUCKET" --create-bucket-configuration "LocationConstraint=$REGION" >/dev/null
fi
aws s3api put-public-access-block --bucket "$BUCKET" --public-access-block-configuration \
  BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true
echo "created bucket:          $BUCKET"

VPC=$(aws ec2 describe-vpcs --filters Name=isDefault,Values=true --query 'Vpcs[0].VpcId' --output text)
SG=$(aws ec2 create-security-group --group-name lab198-web --description "Lab 198 web" --vpc-id "$VPC" --query GroupId --output text)
aws ec2 authorize-security-group-ingress --group-id "$SG" --protocol tcp --port 443 --cidr 0.0.0.0/0 >/dev/null
aws ec2 authorize-security-group-ingress --group-id "$SG" --protocol tcp --port 22 --cidr 0.0.0.0/0 >/dev/null
echo "created security group:  $SG (lab198-web)"

aws iam create-user --user-name lab198-reader >/dev/null
aws iam attach-user-policy --user-name lab198-reader --policy-arn arn:aws:iam::aws:policy/AmazonS3FullAccess
echo "created IAM user:        lab198-reader"
echo
echo "Setup done. Now run: ./check.sh"
