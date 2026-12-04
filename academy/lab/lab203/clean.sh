#!/usr/bin/env bash
# Lab 203 cleanup. Deletes everything the lab created. Safe to run twice.
export AWS_PAGER=""
export AWS_DEFAULT_REGION="${AWS_REGION:-${AWS_DEFAULT_REGION:-us-east-1}}"
for B in $(aws s3api list-buckets --query "Buckets[?starts_with(Name,'lab203-')].Name" --output text); do
  aws s3api delete-objects --bucket "$B" --delete "$(aws s3api list-object-versions --bucket "$B" --query '{Objects: [Versions,DeleteMarkers][][].{Key:Key,VersionId:VersionId}}' --output json 2>/dev/null | sed 's/"Objects": null/"Objects": []/')" >/dev/null 2>&1
  aws s3 rb "s3://$B" --force >/dev/null && echo "deleted bucket $B"
done
for SG in $(aws ec2 describe-security-groups --filters Name=group-name,Values=lab203-web --query 'SecurityGroups[].GroupId' --output text); do
  aws ec2 delete-security-group --group-id "$SG" && echo "deleted security group $SG"
done
aws ec2 delete-launch-template --launch-template-name lab203-web >/dev/null 2>&1 && echo "deleted launch template lab203-web"
aws cloudwatch delete-alarms --alarm-names lab203-cpu-high 2>/dev/null && echo "deleted alarm lab203-cpu-high"
for T in $(aws sns list-topics --query "Topics[?ends_with(TopicArn,':lab203-alerts')].TopicArn" --output text); do aws sns delete-topic --topic-arn "$T" && echo "deleted SNS topic lab203-alerts"; done
aws iam delete-role-policy --role-name lab203-app --policy-name app-access 2>/dev/null
aws iam delete-role --role-name lab203-app 2>/dev/null && echo "deleted IAM role lab203-app"
echo "Now run: ./check.sh --clean"
