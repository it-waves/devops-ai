SCENES = [
 ('hook', [
  c('h1', "It is Monday. Your team needs a server by Friday. Ten years ago, that meant buying hardware, waiting weeks, and hoping you guessed the size right."),
  c('h2', "Today it takes a few minutes, a few clicks, and a bill counted by the second. That is cloud computing."),
  c('h3', "But the cloud is not magic. It is a small set of building blocks. Each one has a name, a price, and a way to break."),
  c('h4', "In this lesson you learn the vocabulary. Then you see every idea in a real cloud account: a real bucket, a real server screen, a real database screen. And everything we create, we delete."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. This is the first lesson of the cloud fundamentals domain. Objectives one, two, and three."),
  c('p2', "One: the service models. I A A S, P A A S, managed services, and who is responsible for what."),
  c('p3', "Two: where your things live. Regions, availability zones, and what happens when one of them fails."),
  c('p4', "Three: the core building blocks. Compute, storage, networking, and databases, shown live in a real account."),
  c('p5', "One promise. Everything you see is free to try, and every resource we create is deleted before we finish. Please do the same."),
 ]),
 ('domain', [
  c('d1', "The cloud fundamentals domain. Where we are."),
  c('d2', "Lesson 196, today: the models, regions, and building blocks."),
  c('d3', "Lesson 197: who may do what, with identity and access. And how cloud networks are built."),
  c('d4', "Lesson 198: what it costs, how to tag and clean up, how to choose a service, and the mastery lab."),
 ]),
 ('models', [
  c('m1', "Start with one question. How much of the work do you want to do yourself?"),
  c('m2', "On premises: you own everything. The building, the power, the network, the machines, the software. All of it is your job."),
  c('m3', "I A A S, infrastructure as a service. The provider runs the buildings and the hardware. You rent a virtual machine, and you manage the operating system and everything above it. An example is an E C two instance."),
  c('m4', "P A A S, platform as a service. The provider also runs the operating system and the runtime. You bring only your code. Examples are Elastic Beanstalk, or Azure App Service."),
  c('m5', "S A A S, software as a service. A finished product, used in a browser. Email is the everyday example. You manage only your own use of it."),
  c('m6', "Managed services sit in between. A database where the provider handles patches, backups, and failover, but you still design the data. R D S is the example."),
  c('m7', "As you move up this table, you manage less, and you control less. Neither end is better. It is a trade."),
  c('m8', "That trade has a name: the shared responsibility model. The provider is responsible for the cloud itself. The buildings, the hardware, the software that runs the hosts."),
  c('m9', "You are responsible for what you put in the cloud. Your data, your access rules, and your configuration."),
  c('m10', "The line moves with the model. On a virtual machine, you patch the operating system. On a managed database, the provider does. But your data, and who can reach it, is always yours. Most cloud breaches are a customer's mistake, not the provider's."),
 ]),
 ('regions', [
  c('r1', "Now, where does it all live? Not in some cloud. In buildings."),
  c('r2', "A region is a geographic area with several data centers. Virginia, Ohio, Ireland, Tokyo. You choose a region for three reasons: distance to your users, laws about where data may be stored, and price."),
  c('r3', "Inside a region are availability zones. A zone is one or more separate data centers, with its own power, cooling, and network. Close enough to talk fast, far enough apart not to fail together."),
  c('r4', "Resilience comes from using more than one zone. If one zone fails, from a power cut or a network fault, the copy in the other zone keeps serving. One server in one zone is a single point of failure."),
  c('r5', "A rule of thumb. For anything that must stay up, use at least two zones. For anything that must survive a whole region failing, you need a second region, and that costs more. Availability is a decision, and a price."),
 ]),
 ('zones', [
  c('a1', "Now a real account. This is the A W S console, the web front door to the cloud. Account details are hidden in this recording."),
  c('a2', "Top right: the region selector. We are in North Virginia. Click it."),
  c('a3', "A list of regions, grouped by continent. Each has a name and a code. Ohio is U S east two. Frankfurt is E U central one. Tokyo is A P northeast one."),
  c('a4', "Everything you create lives in one region. Change the region, and your resources seem to vanish. They are not gone. You are looking at a different place."),
  c('a5', "Now zones. In the V P C console, under subnets, every subnet lives in exactly one availability zone. Scroll to the availability zone column."),
  c('a6', "Six zones in this region. U S east one A, B, C, D, E, and F. Notice the second name, use one dash A Z one. That is the zone I D. The letters are mapped differently for each account, so the I D is the stable name."),
 ]),
 ('blocks', [
  c('b1', "Every cloud has the same few building blocks, under different names. Learn the idea once, and you can read any of them."),
  c('b2', "Compute: the machines that run your code. Virtual machines, containers, and functions."),
  c('b3', "Storage, in two kinds. Object storage holds whole files, reached by a web address. Block storage is a disk, attached to one server."),
  c('b4', "Networking: the private network your resources live in, and the rules about who may talk to whom."),
  c('b5', "Databases: a place for structured data. A managed database is run by the provider, so you do not patch it or back it up yourself."),
  c('b6', "Let us meet three of them in a real account. Object storage first, then a server, then a database."),
 ]),
 ('store', [
  c('s1', "Object storage is Amazon S three. Think of a bottomless folder of files, reached by a web address. These are the buckets in this account. Two exist already, hidden here, and we will not touch them."),
  c('s2', "We create a new one. Create bucket. A bucket name must be unique in the whole world, so we add random letters at the end."),
  c('s3', "Look at the defaults. Block all public access is ticked. That is the safe default, and keeping it is your side of the shared responsibility. Leave it on."),
  c('s4', "Create. The bucket exists, and it is empty."),
  c('s5', "Upload. We add one small text file, and press upload."),
  c('s6', "Upload succeeded. Here it is in the bucket. An object, with a size, and a storage class: Standard."),
  c('s7', "Object storage is for whole files. Images, backups, logs, web pages. You write the whole object, and you read the whole object. You cannot edit a few bytes in the middle."),
  c('s8', "Now the cleanup. Every lab ends with one. First the object. To delete, type permanently delete, to confirm."),
  c('s9', "Then the bucket, by typing its name. Bucket names are unique worldwide. Once deleted, anyone could take the name."),
  c('s10', "The list is back to what it was before we started. Nothing is left to bill."),
 ]),
 ('compute', [
  c('e1', "Next, compute. A virtual server in A W S is called an E C two instance. We open the launch wizard. We will walk through it, and we will not launch."),
  c('e2', "A name for the server. Then the image, called an A M I. It is the operating system your server starts from. Amazon Linux here. Ubuntu, Windows, and Red Hat are choices too."),
  c('e3', "The instance type is the size. T three micro: two virtual C P U s and one gigabyte of memory. The price per hour is a fraction of a cent. And the label: free tier eligible, for the first year of an account."),
  c('e4', "Network settings. Which virtual network, which subnet, and whether the server gets a public address. Below that, the firewall, a security group. The next lesson goes deep on all of this."),
  c('e5', "Storage. The server's disk. One volume, eight gigabytes, type g p three. This is block storage, an E B S volume. The server can read and write any block of it, so it can hold an operating system or a database."),
  c('e6', "Block storage, or object storage? Block is a disk for one server, small fast edits. Object is whole files, huge and cheap, reached over the web. We cancel here. Nothing was created, so nothing is billed."),
 ]),
 ('dbase', [
  c('g1', "The last block: a database, in the R D S console. R D S is a managed service. First, pick an engine. Aurora, My S Q L, Postgres Q L, Maria D B, Oracle, S Q L Server."),
  c('g2', "Compare with running Postgres yourself on a virtual machine. You would install it, patch it, back it up, and build the failover. With R D S, the provider does those jobs. You choose the engine, the size, and how resilient it is. We pick Postgres, and look at the templates."),
  c('g3', "Production, Dev slash Test, and Free tier. Production defaults to a standby copy in a second availability zone. That is resilience, and it doubles the cost. The free tier template is for learning. We leave without creating anything."),
 ]),
 ('mist', [
  c('x1', "Five mistakes beginners make."),
  c('x2', "Choosing a region by habit. Check distance, law, and price first."),
  c('x3', "One server in one zone, for something important. That is a single point of failure."),
  c('x4', "Leaving things running. A forgotten server or disk is a bill. Delete what you do not need."),
  c('x5', "Making a bucket public by clicking through. Keep block public access on, unless you can explain why not."),
  c('x6', "Believing the provider secures everything. Your data, your access, and your configuration are yours."),
 ]),
 ('recap', [
  c('f11', "Summary. Service models: I A A S, P A A S, managed, S A A S, and the shared responsibility line between you and the provider. Regions and zones. And the building blocks: compute, object and block storage, networking, databases."),
  c('f12', "Quick check."), c('f13', "Name the service models, and one example of each."), c('f14', "What is the difference between a region and an availability zone?"), c('f15', "Which is the disk of a server: object storage, or block storage?"),
  c('f16', "Objectives covered: M C twenty five, objectives one, two, and three."),
  c('f17', "Pause the video, and answer out loud."), c('f18', "Next: lesson 197. Who may do what, and how a cloud network is built."), c('f19', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'f17': 10.0}
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "domain": "The cloud domain", "models": "Service models", "regions": "Regions and zones", "zones": "Live: regions and zones", "blocks": "Building blocks", "store": "Live: object storage", "compute": "Live: compute and block storage", "dbase": "Live: a managed database", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
