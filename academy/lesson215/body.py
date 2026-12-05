SCENES = [
 ('hook', [
  c('h1', "You can write Terraform code all day. But nothing exists until you run it, and the way you run it matters."),
  c('h2', "Run it carelessly, and you can delete a database. Run it the right way, and you know exactly what will happen before it happens."),
  c('h3', "In this lesson you learn the whole workflow, init, plan, apply, and destroy. And the file that makes it work, the state."),
 ]),
 ('plan', [
  c('p1', "Lesson two fifteen, the second lesson of the Terraform domain."),
  c('p2', "We walk the workflow in order, with real commands. Then we open the state file, and look inside."),
  c('p3', "Then we change something, and read what the plan says. And we delete a file behind Terraform's back, to see what it does."),
  c('p4', "As before, every demo is real Terraform with local providers. Nothing here touches a cloud account."),
 ]),
 ('workflow', [
  c('w1', "The Terraform workflow has five steps. Write, init, plan, apply, destroy."),
  c('w2', "Write the code. Init prepares the folder, and downloads the providers. Plan shows what would change. Apply makes the change. Destroy removes everything."),
  c('w3', "Notice the pattern. Plan is the safety step. You read it, you understand it, and only then you apply."),
  c('w4', "In a team, this is exactly what a reviewer reads. The plan is the proof of what a change will do."),
 ]),
 ('init', [
  c('i1', "Step one, init. Run it once in a new folder, and again whenever you add a provider or a module."),
  c('i2', "Init downloads the providers into a hidden folder named dot terraform. It also writes a lock file, so everyone on the team uses the same provider versions."),
  c('i3', "Init changes nothing in your infrastructure. It is always safe to run."),
 ]),
 ('apply', [
  c('a1', "Step two and three, plan and apply. We can save the plan to a file, with the out option."),
  c('a2', "Plan says, two to add, nothing to change, nothing to destroy. Then we apply that exact saved plan. No surprises, because Terraform builds precisely what you reviewed."),
  c('a3', "Without a saved plan, apply makes a fresh plan, and asks you to type yes. Never use auto approve on something you have not reviewed."),
  c('a4', "Now the important test. Run apply again. No changes. Your infrastructure matches the configuration. That is idempotent. Safe to repeat."),
 ]),
 ('state', [
  c('s1', "How did Terraform know that nothing needed to change? It remembers. The memory is the state file, named terraform dot T F state."),
  c('s2', "Terraform state list shows every resource it manages. Terraform state show prints one resource, with every value it recorded."),
  c('s3', "Inside, the file is plain J S O N. A format version, a serial number that goes up with every change, a lineage that identifies this state, and the list of resources."),
  c('s4', "Three rules. Never edit it by hand. Never commit it to Git, because it can hold secrets in plain text. And never lose it, because without it, Terraform forgets what it built."),
  c('s5', "In a team, the state is stored remotely, with locking. That is the next lesson."),
 ]),
 ('changes', [
  c('c1', "Now change something. We run plan with a different shop name."),
  c('c2', "Read the symbols. A plus means create. A minus means destroy. A tilde means change in place. And when a change cannot be done in place, Terraform replaces the resource."),
  c('c3', "Here the file name changes, so the file must be replaced. One to add, one to destroy. Replacement means the old one is deleted, so on a database, that is data loss. This is why you read the plan."),
 ]),
 ('drift', [
  c('d1', "One more scenario. Someone deletes the file by hand, outside Terraform."),
  c('d2', "Run plan. Terraform compares three things, the code, the state, and the real world. It sees the file is gone, and plans to create it again. One to add."),
  c('d3', "Apply, and the file is back. That is Terraform pulling reality back to what the code says. Changes made outside the code are called drift, and we deal with them properly in a later lesson."),
 ]),
 ('destroy', [
  c('z1', "The last step. Terraform destroy plans the deletion of everything in the state, and asks you to confirm."),
  c('z2', "It removes the file first, then the random pet. Destroy complete, two destroyed. And the state is now empty."),
  c('z3', "In a lab, always finish with destroy. In production, destroy is a very serious command, so treat it that way."),
 ]),
 ('mist', [
  c('t1', "Five beginner mistakes."),
  c('t2', "Running apply without reading the plan."),
  c('t3', "Committing the state file to Git."),
  c('t4', "Editing the state by hand."),
  c('t5', "Changing things in the console, then being surprised by the plan."),
  c('t6', "Using auto approve on a command you have not reviewed."),
 ]),
 ('recap', [
  c('y1', "Summary. Write, init, plan, apply, destroy. Save the plan, and apply the saved plan. Apply twice, and the second time changes nothing. The state is Terraform's memory. Plan symbols are plus, minus, tilde, and replace."),
  c('y2', "Quick check."), c('y3', "Why save a plan before applying it?"), c('y4', "What does the state file contain, and why never commit it?"), c('y5', "What does a replace in a plan mean for your data?"),
  c('y6', "Objective three of M C twenty nine covered."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next, modules, and remote state with locking, for working in a team."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 'a2 a4 s2 s3 c3 d2 z2 w2'.split(): EXTRA[_k] = 1.5
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "workflow": "The five-step workflow", "init": "terraform init", "apply": "Plan, apply, apply again", "state": "The state file", "changes": "Reading a plan: replace", "drift": "Deleted outside Terraform", "destroy": "terraform destroy", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
