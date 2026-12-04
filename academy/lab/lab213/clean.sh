#!/usr/bin/env bash
# Lab 213 cleanup. Deletes everything the lab created. Safe to run twice.
export AWS_PAGER=""
export AWS_DEFAULT_REGION="${AWS_REGION:-${AWS_DEFAULT_REGION:-us-east-1}}"
for B in $(aws s3api list-buckets --query "Buckets[?starts_with(Name,'lab213-')].Name" --output text); do
  aws s3 rb "s3://$B" --force >/dev/null && echo "deleted bucket $B"
done
aws iam delete-role-policy --role-name lab213-app --policy-name app-access 2>/dev/null
aws iam delete-role --role-name lab213-app 2>/dev/null && echo "deleted IAM role lab213-app"
for VPC in $(aws ec2 describe-vpcs --filters Name=tag:Name,Values=vpc-lab213 --query 'Vpcs[].VpcId' --output text); do
  for EP in $(aws ec2 describe-vpc-endpoints --filters Name=vpc-id,Values="$VPC" --query 'VpcEndpoints[].VpcEndpointId' --output text); do
    aws ec2 delete-vpc-endpoints --vpc-endpoint-ids "$EP" >/dev/null && echo "deleted endpoint $EP"; done
  for SG in $(aws ec2 describe-security-groups --filters Name=vpc-id,Values="$VPC" Name=group-name,Values=lab213-web-sg --query 'SecurityGroups[].GroupId' --output text); do
    aws ec2 delete-security-group --group-id "$SG" && echo "deleted security group $SG"; done
  for IGW in $(aws ec2 describe-internet-gateways --filters Name=attachment.vpc-id,Values="$VPC" --query 'InternetGateways[].InternetGatewayId' --output text); do
    aws ec2 detach-internet-gateway --internet-gateway-id "$IGW" --vpc-id "$VPC"; aws ec2 delete-internet-gateway --internet-gateway-id "$IGW" && echo "deleted internet gateway $IGW"; done
  for A in $(aws ec2 describe-route-tables --filters Name=vpc-id,Values="$VPC" Name=tag:Name,Values=rt-lab213-public --query 'RouteTables[].Associations[?!Main].RouteTableAssociationId' --output text); do aws ec2 disassociate-route-table --association-id "$A"; done
  for RT in $(aws ec2 describe-route-tables --filters Name=vpc-id,Values="$VPC" Name=tag:Name,Values=rt-lab213-public --query 'RouteTables[].RouteTableId' --output text); do aws ec2 delete-route-table --route-table-id "$RT" && echo "deleted route table $RT"; done
  for S in $(aws ec2 describe-subnets --filters Name=vpc-id,Values="$VPC" --query 'Subnets[].SubnetId' --output text); do aws ec2 delete-subnet --subnet-id "$S" && echo "deleted subnet $S"; done
  aws ec2 delete-vpc --vpc-id "$VPC" && echo "deleted VPC $VPC"
done
echo "Now run: ./check.sh --clean"
