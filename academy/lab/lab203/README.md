# Lab 203: diagnose and fix a broken AWS app (MC26 mastery)

Free to run in your own AWS account. Use AWS CloudShell (the terminal icon in the console), where the AWS CLI is already signed in. No server is launched.

## Get the files
    curl -sO https://raw.githubusercontent.com/it-waves/devops-ai/work/academy/lab/lab203/{setup.sh,check.sh,clean.sh}
    chmod +x setup.sh check.sh clean.sh

## The scenario
A teammate deployed a small app in a hurry and it is broken in five ways: one IAM fault, one network fault, one compute fault, one deployment fault and one monitoring fault.

1. `./setup.sh` builds the broken app. 2. `./check.sh` scores it: it starts at 0 of 5.
3. For each FAIL, follow the method from the lesson: read the error, find the layer, check the evidence, fix one thing, test again.
4. Fix everything until `./check.sh` says 5 of 5.
5. Write three lines of notes per fault: what was wrong, how you found it, how you fixed it.
6. `./clean.sh`, then `./check.sh --clean` must say nothing is left.

## Hints (look only if stuck)
- 1 IAM: role lab203-app. Its policy allows s3:GetObject, but on the wrong bucket. Point it at your lab203- bucket (`arn:aws:s3:::BUCKET/*`). Test in the IAM policy simulator.
- 2 Network: security group lab203-web. Revoke port 22 from 0.0.0.0/0 and port 8080, then allow 443 from 0.0.0.0/0.
- 3 Compute: launch template lab203-web uses an oversized type. Create a new version with t3.micro and make it the default.
- 4 Deployment: turn on versioning for the lab203- bucket, so a bad release can be rolled back.
- 5 Monitoring: alarm lab203-cpu-high has no action. Add the lab203-alerts SNS topic as its alarm action.

Everything costs nothing. Always run clean.sh when you finish.
