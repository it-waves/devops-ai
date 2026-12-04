# Lab 213: find and fix an exposed network (MC28 mastery)

Free to run in your own AWS account. Use AWS CloudShell (the terminal icon in the console), where the AWS CLI is already signed in. No server is launched. Status: UNVERIFIED on real AWS (scripts logic-tested against a local emulator only). If something differs in your account, trust the console and tell us.

## Get the files
    curl -sO https://raw.githubusercontent.com/it-waves/devops-ai/work/academy/lab/lab213/{setup.sh,check.sh,clean.sh}
    chmod +x setup.sh check.sh clean.sh

## The scenario
A teammate built a small network in a hurry. It is broken or exposed in five ways: routing, firewall, public exposure, IAM and private access.

1. `./setup.sh` builds it. 2. `./check.sh` scores it: it starts at 0 of 5.
3. For each FAIL: read the symptom, find the layer, check the evidence, fix one thing, test again.
4. Fix everything until `./check.sh` says 5 of 5.
5. Write three lines of notes per fault: what was wrong, how you found it, how you fixed it. That is your Mastery evidence.
6. `./clean.sh`, then `./check.sh --clean` must say nothing is left.

## Hints (look only if stuck)
- 1 Routing: route table rt-lab213-public. Add 0.0.0.0/0 to igw-lab213.
- 2 Firewall: security group lab213-web-sg. Revoke 22 from 0.0.0.0/0, allow 443 from 0.0.0.0/0.
- 3 Exposure: turn on all four Block Public Access settings for the lab213- bucket.
- 4 IAM: change the role policy to s3:GetObject on arn:aws:s3:::BUCKET/* only.
- 5 Private access: create an S3 gateway endpoint in vpc-lab213 and attach it to rt-lab213-public.

Everything costs nothing. Always run clean.sh when you finish.
