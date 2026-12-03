SCENES = [
 ('hook', [
  c('h1', "A server you can start in a minute. A disk you can copy in seconds. A bucket that never runs out of room. This is the cloud's three basic building blocks."),
  c('h2', "And each one has a trap. A server left running. A disk that was never backed up. A bucket that is open to the world."),
  c('h3', "In this lesson we launch and manage servers, and we look after the storage underneath them, so that nothing is lost, and nothing is left open."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. Objectives three and four of the A W S domain."),
  c('p2', "Three: servers. E C two, the launch wizard, and what every choice means."),
  c('p3', "Four: storage and backup. E B S disks, S three buckets, versioning, encryption, and a backup plan."),
  c('p4', "We use the real console. We open the launch wizard and read every choice, but we do not press launch. So nothing is created, and nothing costs money."),
 ]),
 ('ec2', [
  c('e1', "First, the server. In A W S, a virtual server is called an E C two instance."),
  c('e2', "You choose four things. One, the image. It is called an A M I, an Amazon Machine Image. It is the operating system and the starting software."),
  c('e3', "Two, the instance type. This is the size. How many C P U cores, and how much memory."),
  c('e4', "Three, the key pair. It is how you log in over S S H, without a password."),
  c('e5', "Four, the network. Which V P C, which subnet, and which security group. That is the layer design from the last lesson, put to work."),
 ]),
 ('wizard', [
  c('w1', "Now the real launch wizard. In the E C two console, press Launch instance."),
  c('w2', "At the top, a name for the server. Then the image. Amazon Linux is the default, and it is a good, safe choice for learning."),
  c('w3', "On the right, the summary. It follows every choice you make."),
  c('w4', "Scroll down. The instance type. A t three micro. Two C P U cores and one gigabyte of memory, and the console tells you it is free tier eligible."),
  c('w5', "Next, the key pair. This is required. Without it, you cannot log in. If you lose the private key, you cannot get it back."),
  c('w6', "Then the network settings. The V P C, the subnet, and whether the server gets a public address."),
  c('w7', "Scroll again. The firewall. This is a security group. By default it allows S S H from anywhere, and the console warns you. Better to allow only your own address."),
  c('w8', "And the storage. An eight gigabyte root disk, type g p three. Note the words: Not encrypted. We will fix that in a moment."),
 ]),
 ('life', [
  c('l1', "After launch, a server moves through states."),
  c('l2', "Pending, while it starts. Running, while it works, and billing you by the second."),
  c('l3', "Stopped, when you stop it. You pay nothing for the computer, but the disk is kept, so the disk still costs a little."),
  c('l4', "Terminated, when you terminate it. The server is gone, and by default the root disk is deleted with it."),
  c('l5', "So stop means pause. Terminate means delete. Know the difference before you press the button."),
 ]),
 ('ebs', [
  c('v1', "Now the storage. A server needs a disk. In A W S that disk is E B S, Elastic Block Store."),
  c('v2', "Think of it as a network drive that behaves like a normal disk. It lives in one availability zone, and it outlives a stopped server."),
  c('v3', "Choose the type by the job. G p three is the sensible default for almost everything. I O one and I O two are for very fast databases. And the cold types are for rarely used data."),
  c('v4', "The most useful feature is the snapshot. A snapshot is a point in time copy of the disk, kept safely, and it can rebuild the disk, even in another zone."),
 ]),
 ('volumes', [
  c('o1', "Let us see it live. This is the Volumes page. In this account there are none, so nothing is costing money."),
  c('o2', "Below it, a fault tolerance panel. The snapshot summary tells you how many volumes were backed up in the last twenty four hours."),
  c('o3', "And on the left, Snapshots, right under Volumes. That is where your copies live."),
 ]),
 ('s3', [
  c('t1', "Next, S three. It is not a disk. It is object storage. You put in a file, called an object, into a bucket, and you get it back by its name."),
  c('t2', "It scales without limit, and it is designed to keep your data safe across several zones."),
  c('t3', "Three settings matter most. One, block public access, kept on. Two, versioning, which keeps every older copy of an object. Three, default encryption, so data is encrypted at rest."),
  c('t4', "Versioning also protects you from your own mistakes. Delete or overwrite a file, and the old version is still there."),
 ]),
 ('s3live', [
  c('u1', "Here is the real create bucket page. First, Block all public access. It is ticked by default. Leave it that way, unless you are certain."),
  c('u2', "Just below, bucket versioning. It starts disabled. Choose Enable to keep every version."),
  c('u3', "Scroll to default encryption. Server side encryption with S three managed keys is already on. The other choice uses K M S, which adds control and an audit trail."),
  c('u4', "We stop here and do not create the bucket."),
 ]),
 ('backup', [
  c('k1', "Now, backups. A backup that you have not tested is only a hope."),
  c('k2', "A simple rule: three copies, on two kinds of storage, with one copy in another place. The A W S way is snapshots, versioning, and copies in a second region."),
  c('k3', "You do not do this by hand. A W S Backup is a service that takes backups on a schedule, keeps them for as long as you say, and removes old ones automatically."),
  c('k4', "A backup plan has three parts. A rule, which says when. A retention period, which says how long. And a target, which says what."),
 ]),
 ('bkplan', [
  c('q1', "Here is the real Create backup plan page."),
  c('q2', "Three ways to start. From a template, from scratch, or from J S O N."),
  c('q3', "Templates are the quickest. Daily, weekly, or monthly, with sensible retention already set."),
  c('q4', "Give the plan a name, and then assign resources by tag, so every new disk is covered automatically. We do not create the plan today."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes, in this lesson."),
  c('x2', "Leaving a server running. Stop or terminate what you no longer use."),
  c('x3', "Opening S S H to the whole internet. Allow only your own address."),
  c('x4', "Losing the key pair. It cannot be downloaded again."),
  c('x5', "Making a bucket public by accident. Keep block public access on."),
  c('x6', "Never testing a restore. A backup is only real once you have restored from it."),
 ]),
 ('recap', [
  c('r1', "Summary. An instance needs an image, a type, a key pair, and a network. Stop pauses, terminate deletes. E B S is the disk, and snapshots protect it. S three holds objects, with public access blocked, versioning on, and encryption on. And A W S Backup runs the schedule for you."),
  c('r2', "Quick check."), c('r3', "What is the difference between stop and terminate?"), c('r4', "Why turn on S three versioning?"), c('r5', "What are the three parts of a backup plan?"),
  c('r6', "Objectives covered: M C twenty six, objectives three and four."),
  c('r7', "Pause the video, and answer out loud."), c('r8', "Next: lesson 201. Load balancers, D N S, certificates, and containers."), c('r9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'r7': 10.0, 'w2': 1.2, 'w3': 1.2, 'w4': 1.2, 'w5': 1.2, 'w6': 1.2, 'w7': 1.2, 'w8': 1.2, 'o1': 1.2, 'o2': 1.2, 'o3': 1.2, 'u1': 1.2, 'u2': 1.2, 'u3': 1.2, 'q2': 1.2, 'q3': 1.2, 'q4': 1.2}
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "ec2": "The server: four choices", "wizard": "Live: the launch wizard", "life": "Server states", "ebs": "EBS disks and snapshots", "volumes": "Live: volumes", "s3": "S3 buckets", "s3live": "Live: create bucket", "backup": "Backup strategy", "bkplan": "Live: backup plan", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
