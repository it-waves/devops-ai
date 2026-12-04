# MC29 Terraform: plan (5 lessons, L214-L218; 9 objectives restructured per owner rule)

Environment: REAL Terraform v1.17.3 (official HashiCorp binary, SHA256 verified, approved by owner) run in the workspace with the local, random, null providers. Terminal output shown on screen is real, labelled "REAL TERRAFORM, local providers". The AWS provider cannot reach AWS from the workspace, so AWS resource blocks are shown as code and plan-style explanations only, never claimed as applied. AWS console look-only where it helps (S3 bucket for remote state, DynamoDB/S3 lockfile). Lab labels VERIFIED / PARTIALLY VERIFIED / UNVERIFIED: the local-provider lab can be VERIFIED with real Terraform, AWS parts are not.

| Lesson | Objectives | Topic |
|---|---|---|
| L214 | MC29-O01, O02 | Declarative IaC, providers, resources, dependency graph; HCL: variables, outputs, locals; fmt and validate (real errors) |
| L215 | MC29-O03 | init, plan, apply, destroy; reading a plan; state list/show; safe habits (-target caution, plan files) |
| L216 | MC29-O04, O05 | Reusable modules with clear interfaces; remote state and locking (local lock demo real, S3 backend look-only) |
| L217 | MC29-O06, O07, O08 | Environments (tfvars, workspaces), sensitive values; drift detection, import blocks; fmt/validate/tflint-style checks in CI (workflow file shown) |
| L218 | MC29-O09 + mastery | CloudCart lab environment: provision and safely destroy (local providers), mastery lab lab218 (check.sh N of 5, clean.sh), lab info on screen, Mastery evidence |

Next domain: MC30 Ansible.

**Mastery evidence:** Complete an independently verifiable scenario applying the objectives above; document results, troubleshooting, and cleanup.
