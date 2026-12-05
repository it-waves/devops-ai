SCENES = [
 ('hook', [
  c('h1', "Your Terraform file starts at thirty lines. Then it is three hundred. Then you need the same network again, for testing, and you copy and paste it."),
  c('h2', "Then two people run apply at the same time, and one of them overwrites the other's work."),
  c('h3', "Two tools solve this. Modules, to reuse code. And remote state with locking, to share it safely. That is this lesson."),
 ]),
 ('plan', [
  c('p1', "Lesson two sixteen, the third lesson of the Terraform domain."),
  c('p2', "First, modules. What one is, how you call it, and how you pass values in and get values out. With a real demo, two environments from one module."),
  c('p3', "Then remote state. Why a team needs it, and what locking does, with a real lock in action."),
  c('p4', "Everything here is real. Terraform runs against a real A W S account, and the remote state lives in a real S three bucket."),
 ]),
 ('whymodules', [
  c('w1', "A module is just a folder of Terraform files that you call from another folder. That is all. Every Terraform folder is already a module, called the root module."),
  c('w2', "Why bother? Because copy and paste spreads mistakes. Fix a bug in one copy, and the other five still have it."),
  c('w3', "A module is written once, tested once, and used many times. Like a function in a programming language."),
 ]),
 ('module', [
  c('m1', "Here is our small module. It lives in modules slash shop. Inside, a variable called shop name, a random pet, a local file, and an output with the file name."),
  c('m2', "The variable is the input. The output is the result. Everything else is hidden inside. That is the module's contract."),
  c('m3', "Now the root file calls it twice. A module block, a name, a source that points to the folder, and the inputs. Dev uses the shop name cloud cart dev. Prod uses cloud cart prod."),
  c('m4', "Same code, two environments. Only the inputs differ."),
 ]),
 ('modrun', [
  c('r1', "Let us run it. Terraform init now says, initializing modules, and lists both calls, dev and prod."),
  c('r2', "Plan shows four resources, two per module. Read the names. Module dot dev dot local file dot welcome. The module name is part of the address."),
  c('r3', "Apply, four added. Terraform state list shows the same addresses, so you can tell dev from prod at a glance."),
  c('r4', "And the root outputs read the module outputs. Dev file, and prod file, each with its own random name."),
 ]),
 ('sources', [
  c('s1', "Where can a module come from? A local folder, as we did. A Git repository. Or the public Terraform Registry, which has thousands of ready made modules."),
  c('s2', "At work, teams keep a small set of approved modules, for networks, clusters and databases, and everyone calls those."),
  c('s3', "When you use a registry module, pin its version. Otherwise tomorrow's update can change your plan."),
 ]),
 ('whyremote', [
  c('v1', "Now the second problem. By default, state is a file on your own computer. That works for one person, learning."),
  c('v2', "In a team, it breaks. Your teammate cannot see your state. The pipeline cannot see it. And if your laptop dies, Terraform forgets everything it built."),
  c('v3', "The fix is a remote backend. The state is stored in shared, protected storage. On A W S, that is an S three bucket."),
 ]),
 ('backend', [
  c('b1', "This is the backend block. The bucket name, the key, which is the path of the state file inside the bucket, and the region. Plus the setting use lockfile, true."),
  c('b2', "Init says, successfully configured the backend S three. This is real A W S. The bucket was created with Terraform, with versioning turned on."),
  c('b3', "After apply, there is no state file in the folder. It is in the bucket, at cloud cart slash prod slash terraform dot T F state. Everyone who points at this bucket sees the same state."),
  c('b4', "On real A W S, you create this bucket first, turn on versioning, so you can recover an older state, turn on encryption, block public access, and allow only your team to reach it."),
 ]),
 ('console', [
  c('k1', "Now the same bucket in the A W S console. Inside cloud cart slash prod, there is one object, terraform dot T F state. That is the shared state."),
  c('k2', "Turn on show versions. Because versioning is on, every state write is kept, so you can recover an older state."),
  c('k3', "And this small file, terraform dot T F state dot T F lock, is the lock itself. It exists only while a run holds it."),
 ]),
 ('locking', [
  c('l1', "Remote state solves sharing. Locking solves the collision."),
  c('l2', "While one apply runs, Terraform takes a lock on the state. I start a slow apply, and in a second terminal, I run plan."),
  c('l3', "Error acquiring the state lock. A second run is refused, and it tells us who holds the lock, which operation, and since when. This is real Terraform, with the S three backend."),
  c('l4', "That is the protection. The second person waits, or retries, instead of corrupting the state. With the S three backend, the lock is a small file next to the state, created by the use lockfile setting."),
  c('l5', "Never use the force unlock command, or dash lock equals false, unless you are sure that nobody is running. Wait first."),
 ]),
 ('mist', [
  c('t1', "Five beginner mistakes."),
  c('t2', "Copy and pasting instead of making a module."),
  c('t3', "Modules that do too much, with fifty inputs."),
  c('t4', "Using an unpinned module version."),
  c('t5', "A state bucket with no versioning, or open to the public."),
  c('t6', "Forcing the lock open while someone is still applying."),
 ]),
 ('recap', [
  c('y1', "Summary. A module is a folder you call, with inputs and outputs. Use it to reuse code, and pin its version. Remote state gives a team one shared source of truth. Locking stops two applies from colliding."),
  c('y2', "Quick check."), c('y3', "What are the inputs and outputs of a module?"), c('y4', "Why can a team not use a state file on a laptop?"), c('y5', "What does a state lock prevent?"),
  c('y6', "Objectives four and five of M C twenty nine covered."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next, environments, sensitive values, drift and import, and checks in a pipeline."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'k1': 1.5, 'k2': 1.5, 'k3': 1.2, 'y7': 10.0}
for _k in 'm3 r2 r3 b3 l3 l4 s1 v2 k2'.split(): EXTRA[_k] = 1.5
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "whymodules": "What a module is", "module": "Writing and calling a module", "modrun": "Real demo: two environments", "sources": "Module sources and versions", "whyremote": "Why remote state", "backend": "S3 backend, real AWS", "console": "The bucket in the console", "locking": "State locking, real demo", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
