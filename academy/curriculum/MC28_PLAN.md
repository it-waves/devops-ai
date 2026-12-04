# MC28 Cloud Networking & Security: plan (5 lessons, L209-L213; 8 objectives restructured per owner rule)

Environment: the owner's REAL AWS console (and real Azure portal where it adds value) in signed-in Chrome, plus real terminal tools (dig, curl, openssl) against public sites. Free resources only; billable services (NAT gateway, load balancers, KMS keys, Secrets Manager, interface endpoints) are look-only and stated plainly. Anything created is deleted on camera. Account name/number never shown. Lab labels VERIFIED / PARTIALLY VERIFIED / UNVERIFIED.

| Lesson | Objectives | Topic |
|---|---|---|
| L209 | MC28-O01, O02 | Traffic across public/private boundaries; subnets, route tables, NAT, security rules (real VPC console: create VPC, subnets, route table, security group; NAT look-only) |
| L210 | MC28-O03, O04 | Ingress with TLS and load balancing (free ACM certificate view, ALB create page look-only, real openssl TLS inspection); private endpoints and service-to-service access (free S3 gateway endpoint demo) |
| L211 | MC28-O05, O06 | Least-privilege IAM and workload identities (policy, role, trust policy, simulator); secrets and encryption in transit/at rest (S3 default encryption, KMS and Secrets Manager look-only) |
| L212 | MC28-O07, O08 | Diagnose DNS, routing, firewall, TLS (real dig, curl -v, openssl s_client); review a small deployment for exposure and misconfiguration |
| L213 | mastery | Mastery lab lab213 (check.sh N of 5, clean.sh), lab info on screen, Mastery evidence |

Next domain: MC29 Terraform.
