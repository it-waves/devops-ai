# Lab 198: tag it, lock it down, cap it, clean it up (MC25 mastery)

Free to run in your own AWS account. Use AWS CloudShell (the terminal icon in the console), where the AWS CLI is already signed in.

## Get the files
    curl -sO https://raw.githubusercontent.com/it-waves/devops-ai/work/academy/lab/lab198/{setup.sh,check.sh,clean.sh}
    chmod +x setup.sh check.sh clean.sh

## The scenario
A teammate built a small environment in a hurry. It works, but it breaks four rules from lessons 196 to 198.

1. `./setup.sh` builds it. 2. `./check.sh` scores it: it starts at 1 of 5.
3. Fix each failing item until `./check.sh` says 5 of 5.
4. Write three lines of notes: what was wrong, how you found it, how you fixed it.
5. `./clean.sh`, then `./check.sh --clean` must say nothing is left.

## Hints (look only if stuck)
- Bucket tags: the bucket name starts with lab198-. Add Project=lab198, Owner, Environment (S3 console: Properties, Tags; or `aws s3api put-bucket-tagging`).
- Security group lab198-web: remove the inbound rule for port 22 from 0.0.0.0/0 (`aws ec2 revoke-security-group-ingress`).
- IAM user lab198-reader: detach AmazonS3FullAccess, attach AmazonS3ReadOnlyAccess (test it in the policy simulator).
- Budget: Billing, Budgets, Create budget, Cost budget, name it lab198-budget, 5 USD per month, no alerts needed.

Everything costs nothing. Always run clean.sh when you finish.
