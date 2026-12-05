# lab218: Terraform CloudCart environment (five faults)

A teammate wrote main.tf for a CloudCart environment in a hurry. It has five faults. Fix them, apply, and score 5 of 5.

Needs: Terraform, the AWS CLI, and a signed-in AWS account (an S3 bucket is free).

Steps
1. Copy main.tf, check.sh and clean.sh into an empty folder. Run `terraform init`.
2. Run `./check.sh`. Your start score is 0 of 5. Each FAIL line tells you the goal, not the fix.
3. Fix one fault at a time. After each change run `terraform apply`, then `./check.sh`.
4. When you reach 5 of 5, save the output. That is your result.
5. Run `./clean.sh`. It destroys the bucket and prints CLEAN when the bucket is gone. Save that too.

Hints
- Formatting: `terraform fmt`
- Validate: the error message names the line
- Versioning is a separate resource in the AWS provider (aws_s3_bucket_versioning)
- Tags are a map on the bucket resource
- A sensitive variable has `sensitive = true` and no default. After this fix, Terraform asks for a value, so run `export TF_VAR_db_password=anything-for-the-lab` first

Mastery evidence: your 5 of 5 output, a short note of what you fixed and how, and the CLEAN output.
