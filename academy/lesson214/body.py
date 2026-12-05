SCENES = [
 ('hook', [
  c('h1', "Imagine building a production network by clicking through a console. Now imagine doing it again for testing. And again for a second region. Same clicks, same chance of a typo."),
  c('h2', "Terraform lets you write what you want once, in a text file, and then build it, change it, or delete it with a single command."),
  c('h3', "In this lesson you learn how it thinks, what a provider is, what a resource is, how it works out the order, and how variables keep your code flexible. With real commands, not slides."),
 ]),
 ('plan', [
  c('p1', "Lesson two fourteen, the first lesson of the Terraform domain."),
  c('p2', "We start with the idea, declarative infrastructure as code. Then providers and resources."),
  c('p3', "Then a real demo, from init to plan to apply. Then the dependency graph, variables, outputs, and the two checking commands, format and validate."),
  c('p4', "One honest note. Real Terraform runs in every demo, with local providers that write a file. The A W S part runs against a local emulator, and I will label it clearly."),
 ]),
 ('declarative', [
  c('d1', "First, the big idea. There are two ways to give instructions. One is a recipe. Do this step, then this step, then this step."),
  c('d2', "The other is a picture of the result. I want one bucket, with versioning turned on. Declarative means you describe the end state, and the tool works out the steps."),
  c('d3', "That matters, because run a recipe twice, and you may build everything twice. Describe the result twice, and Terraform sees that it already exists, and does nothing."),
  c('d4', "And because it is text, you can keep it in Git, review it, and rebuild the same thing anywhere. That is infrastructure as code."),
 ]),
 ('providers', [
  c('v1', "Terraform itself knows nothing about A W S or Azure. It learns through plugins called providers."),
  c('v2', "A provider is the translator between Terraform and one service. There is one for A W S, one for Azure, one for Kubernetes, and hundreds more."),
  c('v3', "You declare which ones you need, in a terraform block, and Terraform downloads them when you run init. For this lesson we use two small ones, local and random. They need no account, no cost, and no cloud."),
  c('v4', "At work, the A W S provider signs in as you, with single sign on or an access key, and acts on your real account. Never write keys into the code itself."),
 ]),
 ('resources', [
  c('r1', "Now the main building block, the resource. A resource block has a type, a name, and settings between curly braces."),
  c('r2', "Our first resource is a random pet. Its type is random pet, its name is suffix, and one setting, length two. It makes a random two word name."),
  c('r3', "The second is a local file. It has a filename, and some content. Look at the filename. It uses random pet dot suffix dot I D."),
  c('r4', "That is a reference. One resource reads a value from another. And that single line will matter in a moment."),
 ]),
 ('first', [
  c('f1', "Time to run it, for real. Open a terminal in the folder with the file. Step one is terraform init."),
  c('f2', "Init reads the terraform block, and downloads the two providers. Both are signed by HashiCorp. Then it says, successfully initialized."),
  c('f3', "Step two, terraform validate. It checks that the code makes sense, without touching anything. The configuration is valid."),
  c('f4', "Step three, terraform plan. This is a preview. Two resources to add, nothing to change, nothing to destroy. A plan never changes anything."),
  c('f5', "See the words, known after apply. Terraform cannot know the random name, or the file I D, until it creates them."),
 ]),
 ('graph', [
  c('g1', "Now, which one is built first? You did not write an order anywhere. Terraform works it out."),
  c('g2', "Because the file uses the random pet, Terraform draws a dependency. The local file depends on the random pet. This is the dependency graph, and terraform graph prints it."),
  c('g3', "Run terraform apply, and confirm with yes. Look at the order. The random pet is created first, and the local file second."),
  c('g4', "The result, two added. If two resources do not depend on each other, Terraform builds them at the same time. Dependencies come from references, so use references, not guesses."),
 ]),
 ('awsdemo', [
  c('a1', "Same workflow, A W S provider. This is a local demo, on an emulator on my own machine, not real A W S."),
  c('a2', "The code is a bucket, and a versioning setting that points at the bucket. Init downloads the A W S provider. Validate is happy. The graph shows versioning depends on the bucket."),
  c('a3', "Apply creates both, in order. And terraform state list shows what Terraform is tracking. Those names are how it remembers what it built."),
  c('a4', "At work, the only difference is the sign in. Same commands, against your real account, with real cost. That is why plan comes before apply, every time."),
 ]),
 ('vars', [
  c('x1', "Hard coded values make code rigid. Three small tools fix that."),
  c('x2', "A variable is an input. Ours is shop name, a string, with a default. You refer to it as var dot shop name."),
  c('x3', "A local is a named calculation, used inside the code. Ours builds the greeting text from the shop name. An output is a result you want to see, or use elsewhere. Ours prints the file name."),
  c('x4', "Terraform output shows it, any time. Now watch what a different input does. Plan with shop name set to shop X."),
  c('x5', "The file must be replaced, because the name and the content both changed. The plan says it, forces replacement. Reading the plan is the skill that protects you."),
 ]),
 ('fmtval', [
  c('m1', "Two commands you will run all day. Terraform fmt tidies your layout. Terraform validate checks your meaning."),
  c('m2', "Here is a badly laid out variable. Fmt with the check option shows the difference, the equals signs line up, and the indent is fixed. Teams run it so every file looks the same."),
  c('m3', "Now a typo. I wrote shop nam, instead of shop name. Validate stops, and even suggests, did you mean shop name. That is a free proofread, before anything is built."),
 ]),
 ('clean', [
  c('z1', "Cleanup. In a lab, you delete what you create. Terraform destroy does it, in the safe order."),
  c('z2', "It deletes the local file first, then the random pet, the reverse of how it was built. Destroy complete, two destroyed."),
  c('z3', "The habit is the same as with every lab. Build, check, and delete."),
 ]),
 ('mist', [
  c('t1', "Five beginner mistakes."),
  c('t2', "Skipping the plan, and applying blind."),
  c('t3', "Editing a resource in the console, then wondering why Terraform disagrees."),
  c('t4', "Putting keys or passwords inside the code."),
  c('t5', "Forgetting init after adding a provider."),
  c('t6', "Never running destroy on a lab, and paying for it later."),
 ]),
 ('recap', [
  c('y1', "Summary. Terraform is declarative. Providers talk to services. Resources are the building blocks. References create the dependency graph. Variables, locals and outputs make code flexible. Fmt tidies, validate checks, plan previews, apply builds, destroy removes."),
  c('y2', "Quick check."), c('y3', "What does declarative mean?"), c('y4', "How does Terraform know which resource to build first?"), c('y5', "Why do you run plan before apply?"),
  c('y6', "Objectives covered, one and two of M C twenty nine."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next, the full workflow in detail, init, plan, apply, and destroy, and what the state file really is."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 'f2 f4 g3 a3 x5 m2 m3 z2'.split(): EXTRA[_k] = 1.5
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "declarative": "Declarative infrastructure as code", "providers": "Providers", "resources": "Resources and references", "first": "Real demo: init, validate, plan", "graph": "Dependency graph and apply", "awsdemo": "AWS provider (local emulator)", "vars": "Variables, locals, outputs", "fmtval": "Format and validate", "clean": "Destroy and cleanup", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
