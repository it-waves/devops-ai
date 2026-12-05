SCENES = [
 ('hook', [
  c('h1', "You have learned Terraform from the first command to the pipeline. Now comes the part that matters most."),
  c('h2', "Someone hands you a Cloud Cart environment, and says, it does not even validate, it is missing things, and it keeps a secret in the wrong place. Fix it, create it on real A W S, and then delete it."),
  c('h3', "That is the mastery lab for this domain. Five faults, one score, and a clean finish."),
  c('h4', "By the end, you will have evidence that you can do this, not just watch it."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. Lesson two eighteen, the last lesson of the Terraform domain."),
  c('p2', "I show you where to find the lab, what it builds, and how it scores you."),
  c('p3', "Then each of the five faults, how to find it, and the fix. Then the evidence you keep, and the cleanup."),
  c('p4', "And one honest note. This lab ran for real, on a real A W S account, with real Terraform. Its status is verified, and I explain what that means."),
 ]),
 ('scenario', [
  c('s1', "The scenario. A teammate wrote a small Terraform configuration for a Cloud Cart storage bucket, in a hurry. It has five faults, and each one comes from a lesson in this domain."),
  c('s2', "Fault one is formatting. The code is not formatted, so terraform fmt dash check fails."),
  c('s3', "Fault two is a bad reference. The code uses a variable named env underscore name, and that variable does not exist, so validate fails."),
  c('s4', "Fault three is missing versioning. The bucket does not keep old versions of its files."),
  c('s5', "Fault four is a missing tag. The bucket has no owner, so nobody can be charged for it."),
  c('s6', "Fault five is a secret. The database password has a default value in the code, and it is not marked sensitive."),
 ]),
 ('getlab', [
  c('g1', "Where is the lab? Everything is kept in one folder of our public repository, so you never have to hunt for files."),
  c('g2', "The repository is called devops dash A I, under the account it dash waves. Open the branch named work, then academy, then lab, then lab two eighteen."),
  c('g3', "Inside are four files. A readme with the steps and hints. The main dot T F, with the five faults. A check script that scores you. And a clean script that destroys everything."),
  c('g4', "You need Terraform, the A W S command line, and a sandbox account that you may use. Download the files with one curl command, and make the scripts executable."),
  c('g5', "Everything the lab creates is free. One S three bucket, and one random I D. Every name starts with lab two eighteen, so nothing can be confused with your own work."),
 ]),
 ('runsetup', [
  c('u1', "Let us run it. This is real Terraform, and a real A W S account. First, terraform init, to download the providers."),
  c('u2', "Now the check script. Five lines, five fails. The result is zero of five. This is your starting point, and every line tells you the goal."),
  c('u3', "Notice the style. The check does not tell you how to fix it. It tells you what must be true. Finding the way is your job."),
 ]),
 ('fix1', [
  c('a1', "Fault one, formatting. Symptom, the check says fail on line one."),
  c('a2', "How to find it. Run terraform fmt dash check. It lists the file that is not formatted."),
  c('a3', "The fix is one command. Terraform fmt rewrites the file in the standard style, and prints its name. It fixed the indentation of one line."),
  c('a4', "Run the check. One of five. Change one thing, then test, always."),
 ]),
 ('fix2', [
  c('b1', "Fault two, the bad reference. Symptom, line two fails, validate."),
  c('b2', "How to find it. Run terraform validate. The error names the line, and the variable. Reference to undeclared input variable, env underscore name."),
  c('b3', "The declared variable is called env. So change var dot env underscore name to var dot env. Validate now says, success, the configuration is valid."),
  c('b4', "Two of five. Now we can create something. Terraform apply, and the bucket is created on real A W S, together with a random suffix. Two added."),
  c('b5', "Notice the score is still two of five. Creating the bucket was not a fix, it only gave the next checks something to look at."),
 ]),
 ('fix3', [
  c('c1', "Fault three, versioning. The bucket does not keep old versions. If someone overwrites or deletes a file, it is gone."),
  c('c2', "How to find it. In the A W S provider, versioning is not a setting on the bucket. It is a separate resource, A W S S three bucket versioning."),
  c('c3', "Add it. The bucket argument points at the bucket I D. The status is Enabled. Apply, and one is added."),
  c('c4', "Check. Three of five. The check asks A W S itself, so it is a real result."),
 ]),
 ('fix4', [
  c('d1', "Fault four, the owner tag. Tags are a map on the bucket resource."),
  c('d2', "Add owner equals platform, next to environment and app. Fmt keeps the alignment tidy."),
  c('d3', "Apply says, one changed, and no resource is replaced. Tags change in place. Four of five."),
 ]),
 ('fix5', [
  c('f1', "Fault five, the secret. The database password has a default, changeme, in the code. That ends up in Git, and in every plan."),
  c('f2', "Two changes. Add sensitive equals true. And remove the default. Now Terraform asks for the value, so you give it with an environment variable, T F underscore var underscore db underscore password. Never in a file."),
  c('f3', "Check. Five of five. That is the goal. Now let us see the result, where it matters, in the real console."),
 ]),
 ('console', [
  c('k1', "Here is the bucket in the real A W S console, on the properties tab. Bucket versioning is Enabled. That was fault three."),
  c('k2', "And here are the tags. App, Environment, and Owner. That was fault four. The code and the console agree."),
 ]),
 ('evidence', [
  c('e1', "A score is a start. Mastery evidence is something another person can check."),
  c('e2', "So write three short lines for each fault. What was wrong. How you found it. How you fixed it."),
  c('e3', "Keep the final check result, with the line, five of five. That is your results."),
  c('e4', "Keep a note of anything that confused you, and what cleared it up. That is your troubleshooting record."),
  c('e5', "And keep the cleanup proof, which comes next. Results, troubleshooting, and cleanup. Those three together are your Mastery evidence for this domain."),
 ]),
 ('clean', [
  c('z1', "Now cleanup. Run the clean script. It runs terraform destroy, and destroys three things. The versioning, the bucket, and the random I D."),
  c('z2', "Then it asks A W S, directly, whether the bucket still exists. It prints clean, and the bucket is gone. Not Terraform's word, A W S's word."),
  c('z3', "Make this a habit. Whatever you create in a lab, you delete, and you prove that you deleted it."),
 ]),
 ('status', [
  c('t1', "An honest status report, because you deserve one. This lab is marked verified."),
  c('t2', "I ran the whole flow, from zero to five, and to clean, with real Terraform, on a real A W S account, using a temporary user that could only touch lab buckets."),
  c('t3', "I also checked the result in the real console, and checked that the bucket was gone afterward."),
  c('t4', "Your results may differ a little, by region, or by provider version. If a check line disagrees with the console, trust the console, and tell us in the comments."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes in this lab."),
  c('x2', "Changing several things at once, then not knowing which one worked."),
  c('x3', "Editing the check script, instead of the Terraform code."),
  c('x4', "Putting the password in a T F vars file, to make the prompt go away."),
  c('x5', "Using a production account for a lab."),
  c('x6', "Skipping the clean script, and leaving a bucket behind."),
 ]),
 ('recap', [
  c('y1', "Domain summary. Terraform. Describe infrastructure as code. Plan before you apply. Keep state safe and shared. Use modules and variables. Hide secrets, find drift, and import what exists. Check the code in a pipeline. And finish with proof."),
  c('y2', "Quick check."), c('y3', "Which command fixes formatting for you?"), c('y4', "Why is the versioning a separate resource?"), c('y5', "What three things make up your Mastery evidence?"),
  c('y6', "Objectives covered, all of M C twenty nine, through the mastery lab."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next domain, Ansible. You will configure the machines that Terraform creates."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 'u2 a3 b2 b4 c3 d3 f2 z1 z2'.split(): EXTRA[_k] = 1.2
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "scenario": "The five faults", "getlab": "Where to find the lab", "runsetup": "Run it: init and score", "fix1": "Fix 1: formatting", "fix2": "Fix 2: validate and apply", "fix3": "Fix 3: versioning", "fix4": "Fix 4: owner tag", "fix5": "Fix 5: the secret", "console": "The real AWS console", "evidence": "Mastery evidence", "clean": "Cleanup", "status": "Lab status: verified", "mist": "Beginner mistakes", "recap": "Domain summary"}
UIFULL = {}
