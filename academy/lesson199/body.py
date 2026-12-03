SCENES = [
 ('hook', [
  c('h1', "Two things decide whether a cloud account is safe. Who can get in. And what can reach what, once they are in."),
  c('h2', "A stolen password with no second step. A database sitting on a network that the whole internet can see. Both are common, and both are avoidable."),
  c('h3', "This is the first lesson of the A W S cloud engineering domain. We secure the account, and then we design the network the way engineers do."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. Objectives one and two of the domain."),
  c('p2', "One: account security. The root user, M F A, an admin role instead of daily root use, and cost safeguards."),
  c('p3', "Two: the engineered network. Public and private subnets, route tables, the internet gateway, the nat gateway, and security groups that talk to each other."),
  c('p4', "We use the real console. We only look, so nothing is created, and nothing costs money."),
 ]),
 ('secure', [
  c('s1', "Start with the account itself. The very first identity, the root user, can do everything, including closing the account. So the rules are strict."),
  c('s2', "Rule one. Turn on M F A for the root user. A password alone is not enough."),
  c('s3', "Rule two. Never use root for daily work. Create an admin identity for yourself, and use that."),
  c('s4', "Rule three. No long-term access keys if you can avoid them. Roles and temporary credentials cannot sit forgotten in a file."),
  c('s5', "Rule four. Cost safeguards. A budget, and a habit of cleanup, from the last lesson."),
 ]),
 ('dash', [
  c('d1', "Here is the I A M dashboard, the place to check all of this."),
  c('d2', "At the top, security recommendations. Root user has M F A. Green, good."),
  c('d3', "Next, this user has M F A too. Green."),
  c('d4', "And one warning. Access keys unused for more than a year. Unused keys are risk with no benefit. Deactivate or delete them."),
  c('d5', "Below, a count of your resources. Users, roles, policies. Fewer users with long-term credentials, more roles, is the direction to move."),
 ]),
 ('net', [
  c('n1', "Now the network. In the last lesson we saw what a V P C is. Today we design one."),
  c('n2', "The idea is layers. A public subnet holds only what must face the internet, like a load balancer."),
  c('n3', "A private subnet holds what must not, like your application servers and databases. There is no route from the internet to them."),
  c('n4', "Two things make the difference. The route table. A public subnet has a route to the internet gateway. A private subnet does not."),
  c('n5', "And the nat gateway. It sits in a public subnet, and lets private servers reach out, for updates for example, while nothing can reach in."),
 ]),
 ('subnets', [
  c('b1', "Let us look at a real account. This is the subnets page."),
  c('b2', "Six subnets, all in the default V P C. The default network gives every subnet a path to the internet. That is convenient to learn with."),
  c('b3', "But for a real application, you build your own, with public and private layers."),
 ]),
 ('wizard', [
  c('w1', "And here is how. In the V P C console, press Create V P C, and choose V P C and more."),
  c('w2', "The preview draws the design for you. A V P C, two public subnets, two private subnets, spread over two availability zones, and route tables to match."),
  c('w3', "Scroll down. Here is the nat gateway choice. None, regional, or zonal. And it says it plainly: additional charges apply."),
  c('w4', "A nat gateway is billed for every hour it exists, plus the data that passes through it. It is the classic surprise on a learner's bill. So create it only when you need it, and delete it when you are done."),
  c('w5', "Just below, V P C endpoints. An endpoint lets private servers reach S three directly, without the nat gateway, so it can cut cost and keep traffic private. We do not create anything here. We only look."),
 ]),
 ('sg', [
  c('g1', "One more piece. Security groups. In a real design they refer to each other."),
  c('g2', "The load balancer group accepts web traffic from the internet."),
  c('g3', "The application group accepts traffic only from the load balancer group. Not from the internet."),
  c('g4', "And the database group accepts traffic only from the application group. Each layer trusts only the layer above it."),
  c('g5', "That is how a breach in one place stays small."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes, in this lesson."),
  c('x2', "Using the root user for daily work. Use an admin identity, with M F A."),
  c('x3', "Leaving old access keys. Delete what is unused."),
  c('x4', "Putting a database in a public subnet. Keep it private."),
  c('x5', "Leaving a nat gateway running. It bills by the hour."),
  c('x6', "Opening a security group to everyone. Allow the layer above, nothing more."),
 ]),
 ('recap', [
  c('r1', "Summary. Protect root with M F A, and do not use it daily. Use roles and an admin identity, and delete unused keys. Build public and private subnets. Route tables decide public or private. The nat gateway gives private servers a way out, and it costs. And security groups chain from layer to layer."),
  c('r2', "Quick check."), c('r3', "Why not use the root user for daily work?"), c('r4', "What makes a subnet private?"), c('r5', "Why is a nat gateway a cost risk?"),
  c('r6', "Objectives covered: M C twenty six, objectives one and two."),
  c('r7', "Pause the video, and answer out loud."), c('r8', "Next: lesson 200. Launching and managing servers, and storage."), c('r9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'r7': 10.0}
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "secure": "Account security", "dash": "Live: the IAM dashboard", "net": "Designing the network", "subnets": "Live: subnets", "wizard": "Live: the VPC wizard and NAT cost", "sg": "Security groups that chain", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
