# MC26 AWS Cloud Engineering: plan (5 lessons, L199-L203; 9 objectives restructured per owner rule)

Environment: the owner's REAL AWS account in signed-in Chrome. Free resources only, everything created is deleted on camera, account name and number never shown (iframe-aware mask + OCR scan on every capture and frame). Constraint found in L198: the account is "verification in progress" (CloudShell refused). Before each live step, check the console allows it; where it does not (launch, CloudShell), show the wizard/review page without launching, and validate lab scripts on a local AWS emulator, saying so plainly.

| Lesson | Objectives | Topic |
|---|---|---|
| L199 | MC26-O01, O02 | Account security (root MFA, least-privilege admin role, cost safeguards) and the engineered network: public/private subnets, route tables, internet gateway vs NAT gateway (cost!), security groups |
| L200 | MC26-O03, O04 | EC2 launch, access (SSM/SSH), monitor, terminate safely; EBS volumes and snapshots, S3 buckets/versioning/lifecycle, backup and restore |
| L201 | MC26-O05, O06 | ALB, target groups, DNS (Route 53), TLS (ACM); ECR repository, push an image, run on ECS/Fargate or App Runner |
| L202 | MC26-O07, O08 | CloudWatch metrics/logs/alarms, CloudTrail, Secrets Manager, KMS; reproducible provisioning and teardown (CloudFormation, then Terraform link) |
| L203 | MC26-O09 + mastery | Diagnose IAM, network, compute and deployment failures; mastery lab lab203 (check.sh N of N, clean.sh), lab info on screen |

Next domain: MC27 Microsoft Azure Engineering.
