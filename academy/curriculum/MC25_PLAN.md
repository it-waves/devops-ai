# MC25 Cloud Computing Fundamentals: plan (3 lessons, L196-L198; domain restructured per owner rule)

Environment: no real cloud account in the sandbox. Live demos run against a local AWS-compatible cloud (moto server on localhost:5001, real boto3/AWS CLI API calls, fake credentials), labelled honestly on screen as a local practice cloud that speaks the real AWS API. Real console tour (IAM, VPC, Billing) is covered in MC26 with the owner's signed-in Chrome.

| Lesson | Objectives | Topic |
|---|---|---|
| L196 | MC25-O01, O02, O03 | IaaS/PaaS/managed/SaaS, shared responsibility; regions, zones, resilience; compute, object vs block storage, networking, databases (live: create bucket, upload, instance, volume, list) |
| L197 | MC25-O04, O05 | IAM principals, roles, policies, least privilege (live: user, policy, allowed vs denied); VPC, subnets, route tables, security groups (live: build a small network) |
| L198 | MC25-O06, O07, O08 + mastery | Cost estimate, chargeable resources, tags, budgets, cleanup; choose a service for a scenario; mastery lab lab198 with check.sh N of N |

Next domain: MC26 AWS Cloud Engineering.
