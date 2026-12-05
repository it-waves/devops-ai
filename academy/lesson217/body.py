SCENES = [
 ('hook', [
  c('h1', "Your Terraform code works for one environment. Now you need dev, and test, and prod. Same code, different values."),
  c('h2', "And the database password. It must never sit in a file in Git."),
  c('h3', "And what happens when someone changes a resource by hand, in the console? This lesson answers all three, and then puts the checks in a pipeline."),
 ]),
 ('plan', [
  c('p1', "Lesson two seventeen, the fourth lesson of the Terraform domain."),
  c('p2', "First, environments, with variable files and with workspaces. Then sensitive values, and a surprise about the state file."),
  c('p3', "Then drift and import, on real A W S. And last, the checks that run in a pipeline."),
  c('p4', "Everything you see is real Terraform. The drift and import demos run on a real A W S account, and I delete everything afterward."),
 ]),
 ('envs', [
  c('e1', "One configuration, many environments. The simplest way is a variable file for each environment. Dev dot T F vars sets the environment to dev, with one replica. Prod dot T F vars sets prod, with three."),
  c('e2', "You choose the file when you run. Apply with dash var dash file equals dev dot T F vars, and Terraform creates app dash dev dot conf, with env equals dev and replicas equals one."),
  c('e3', "The code stays the same. Only the values change. That is what makes environments comparable."),
 ]),
 ('workspaces', [
  c('w1', "A workspace is a separate state for the same code. Terraform workspace new dev creates one. New prod creates another."),
  c('w2', "Each workspace keeps its own state, in a folder called terraform dot T F state dot d. Dev and prod are kept apart, even though the code is identical."),
  c('w3', "Workspaces suit small, similar environments. For large environments with different accounts and credentials, many teams use separate folders with separate state. Know both."),
 ]),
 ('secrets', [
  c('s1', "Now secrets. Mark a variable as sensitive, and Terraform hides its value in the plan and in the output."),
  c('s2', "In the plan, the input shows sensitive value. After apply, terraform output shows sensitive, not the password."),
  c('s3', "But here is the surprise. I search the state file for the password, and it is there, three times, in plain text."),
  c('s4', "Sensitive hides a value from the screen, not from the state. So protect the state: a private, encrypted bucket, with limited access. Never put a secret in a T F vars file in Git. Pass it with an environment variable, or fetch it from a secrets manager."),
 ]),
 ('drift', [
  c('d1', "Now drift. That is when the real world no longer matches your code. This is a real bucket on A W S, created by Terraform, with the tag environment equals dev."),
  c('d2', "Now someone changes the tag by hand, to prod. Terraform knows nothing about it yet."),
  c('d3', "I run plan. Terraform refreshes, compares, and shows it. The tag is prod, and the code says dev. One to change."),
  c('d4', "I run apply, and the tag goes back to dev. Plan again says, no changes. That is how plan finds drift, and how apply fixes it."),
  c('d5', "In a team, run plan on a schedule. A plan that is not empty means something changed outside Terraform."),
 ]),
 ('import', [
  c('i1', "Import is the opposite problem. A resource already exists, made by hand, and Terraform does not manage it. Here it is a bucket called lab two seventeen legacy."),
  c('i2', "You write the resource block, and an import block, with the address and the real I D. Plan says, one to import."),
  c('i3', "Apply says, import complete, and state list now shows both buckets. Terraform manages it, with no downtime, and no re-creation."),
  c('i4', "Always run plan after an import. If your code differs from the real resource, the plan shows the changes, so fix the code until the plan is clean."),
 ]),
 ('console', [
  c('k1', "Back in the A W S console, the tag on the app bucket is environment dev again. Terraform put it back."),
  c('k2', "And here are both buckets. One was created by Terraform, one was imported. When the demo ended, I destroyed both and checked that they are gone."),
 ]),
 ('ci', [
  c('x1', "Last, checks in a pipeline. Two commands catch most mistakes before anyone applies. Terraform fmt dash check fails when the code is not formatted. Here it lists main dot T F, and the exit code is three."),
  c('x2', "Terraform validate catches a real error. A reference to a variable that does not exist, and it even suggests the name I meant."),
  c('x3', "A pipeline job runs fmt check, validate, and then plan, on every pull request. Add a linter like T F lint for more rules. Apply only after review."),
 ]),
 ('mist', [
  c('t1', "Five mistakes to avoid."),
  c('t2', "A secret in a T F vars file in Git."),
  c('t3', "Thinking sensitive means encrypted in the state."),
  c('t4', "Using workspaces to separate prod from dev with the same credentials."),
  c('t5', "Fixing drift by hand again, instead of in code."),
  c('t6', "Importing without running plan afterward."),
 ]),
 ('recap', [
  c('y1', "Summary. Use variable files or workspaces for environments. Sensitive hides values from the screen, not from the state. Plan finds drift, and apply fixes it. Import brings existing resources under Terraform. Run fmt, validate and plan in the pipeline."),
  c('y2', "Quick check."), c('y3', "Is a sensitive variable encrypted in the state?"), c('y4', "Which command shows drift?"), c('y5', "What two checks fail a bad pull request early?"),
  c('y6', "Objectives six, seven and eight of M C twenty nine covered."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next, the mastery lab. You build and safely destroy a Cloud Cart environment."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 's3 s4 d3 i3 x1 x2 e2'.split(): EXTRA[_k] = 1.5
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "envs": "Environments: variable files", "workspaces": "Environments: workspaces", "secrets": "Sensitive values and state", "drift": "Drift on real AWS", "import": "Import an existing resource", "console": "The AWS console", "ci": "Checks in a pipeline", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
