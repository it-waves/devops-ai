#!/usr/bin/env bash
# Lab 213 setup (MC28 mastery). Builds a small "exposed network" with FIVE deliberate faults. All FREE, no server is launched.
#   1 route:    the public route table has no route to the internet gateway
#   2 firewall: the security group allows SSH from the world and has no HTTPS rule
#   3 exposure: the bucket has no Block Public Access
#   4 IAM:      the app role allows s3:* on everything
#   5 private:  the VPC has no S3 gateway endpoint
set -euo pipefail
export AWS_PAGER=""
REGION="${AWS_REGION:-${AWS_DEFAULT_REGION:-us-east-1}}"
export AWS_DEFAULT_REGION="$REGION"
echo "Region: $REGION"
aws sts get-caller-identity >/dev/null

VPC=$(aws ec2 create-vpc --cidr-block 10.213.0.0/16 --tag-specifications 'ResourceType=vpc,Tags=[{Key=Name,Value=vpc-lab213}]' --query Vpc.VpcId --output text)
SUB=$(aws ec2 create-subnet --vpc-id "$VPC" --cidr-block 10.213.1.0/24 --tag-specifications 'ResourceType=subnet,Tags=[{Key=Name,Value=subnet-lab213-public}]' --query Subnet.SubnetId --output text)
IGW=$(aws ec2 create-internet-gateway --tag-specifications 'ResourceType=internet-gateway,Tags=[{Key=Name,Value=igw-lab213}]' --query InternetGateway.InternetGatewayId --output text)
aws ec2 attach-internet-gateway --internet-gateway-id "$IGW" --vpc-id "$VPC"
RT=$(aws ec2 create-route-table --vpc-id "$VPC" --tag-specifications 'ResourceType=route-table,Tags=[{Key=Name,Value=rt-lab213-public}]' --query RouteTable.RouteTableId --output text)
aws ec2 associate-route-table --route-table-id "$RT" --subnet-id "$SUB" >/dev/null
echo "created VPC $VPC, subnet, internet gateway $IGW (attached), route table $RT (no internet route)"

SG=$(aws ec2 create-security-group --group-name lab213-web-sg --description "Lab 213 web" --vpc-id "$VPC" --query GroupId --output text)
aws ec2 authorize-security-group-ingress --group-id "$SG" --protocol tcp --port 22 --cidr 0.0.0.0/0 >/dev/null
echo "created security group $SG (lab213-web-sg): SSH open to the world"

BUCKET="lab213-${RANDOM}${RANDOM}"
if [ "$REGION" = "us-east-1" ]; then aws s3api create-bucket --bucket "$BUCKET" >/dev/null
else aws s3api create-bucket --bucket "$BUCKET" --create-bucket-configuration "LocationConstraint=$REGION" >/dev/null; fi
aws s3api put-public-access-block --bucket "$BUCKET" --public-access-block-configuration \
  BlockPublicAcls=false,IgnorePublicAcls=false,BlockPublicPolicy=false,RestrictPublicBuckets=false
echo "created bucket $BUCKET (Block Public Access is OFF)"

aws iam create-role --role-name lab213-app --assume-role-policy-document \
  '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Principal":{"Service":"ec2.amazonaws.com"},"Action":"sts:AssumeRole"}]}' >/dev/null
aws iam put-role-policy --role-name lab213-app --policy-name app-access --policy-document \
  '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":"s3:*","Resource":"*"}]}'
echo "created IAM role lab213-app (policy allows s3:* on *)"
echo
echo "Setup done. The network is exposed on purpose. Run: ./check.sh"
