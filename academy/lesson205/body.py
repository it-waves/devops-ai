SCENES = [
 ('hook', [
  c('h1', "A virtual machine that you forget to stop. A website that goes down because nobody planned for it. Data that disappears with one datacenter."),
  c('h2', "Today you learn where your workloads run on Azure, where their data is stored, and how to protect both."),
  c('h3', "Virtual machines, App Service, disks, storage accounts, and backup. And we build real ones, in the real Azure portal, and then delete them."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. This is lesson two of the Azure Engineering domain. Objectives three and four."),
  c('p2', "Part one. Compute. Virtual machines, and App Service."),
  c('p3', "Part two. Data. Managed disks, storage accounts, and backup."),
  c('p4', "We create three real resources, all free to run. A storage account, a web app on the free plan, and a Recovery Services vault. All inside one resource group, which we delete at the end. The virtual machine we only look at, because a running one costs money."),
 ]),
 ('vmmodel', [
  c('a1', "Start with the virtual machine, a V M. This is infrastructure as a service. Azure gives you the hardware, and you manage everything from the operating system up."),
  c('a2', "When you create one, you make four main choices. The image, which is the operating system. The size, which is the C P U and memory. The disks. And the network."),
  c('a3', "Use a Linux image, like Ubuntu, if you can. It is cheaper, and it is what most servers run."),
  c('a4', "You choose how to sign in. For Linux, use an S S H key, not a password."),
  c('a5', "And here is the cost rule that surprises beginners. If you shut down from inside the operating system, the V M is stopped, but Azure still charges for the compute. Only the state called Stopped, deallocated, stops compute charges."),
 ]),
 ('vmlive', [
  c('b1', "Here is the real Create a virtual machine page."),
  c('b2', "First, the project details. The subscription, and the resource group, the folder that will hold everything."),
  c('b3', "These tabs are the whole journey. Basics, Disks, Networking, Management, Monitoring, Advanced, and Tags."),
  c('b4', "Scrolling down. The image. Ubuntu Server twenty four oh four, a long term support release."),
  c('b5', "The V M architecture. x sixty four is the usual choice. Arm sixty four is cheaper, but not every software supports it."),
  c('b6', "And the size. It shows the C P U count, the memory, and a monthly price."),
  c('b7', "Notice this red message. Not available for this subscription in this region. That happens. The fix is to pick another size, or another region."),
  c('b8', "We stop here and we do not create this one, because a running V M costs money. The next demos are free, and they are real."),
 ]),
 ('disks', [
  c('d1', "Now disks. Azure uses managed disks, which means Azure takes care of the storage behind them."),
  c('d2', "Every V M has an operating system disk. It can also have a temporary disk, which is fast but not safe. Its data can be lost when the V M moves. Never keep anything important there."),
  c('d3', "For your important data, attach data disks. They survive restarts, and you can detach and reattach them."),
  c('d4', "Disk types. Standard H D D is the cheapest, for backups and rarely used data. Standard S S D is a good default. Premium S S D is for production and databases that need speed."),
  c('d5', "And encryption. Managed disks are encrypted at rest by default."),
 ]),
 ('disklive', [
  c('e1', "Here is the real Disks tab."),
  c('e2', "It says it plainly. A V M has one operating system disk, and a temporary disk, and you can add data disks."),
  c('e3', "The size of the V M decides which storage types you can use, and how many data disks you can attach."),
  c('e4', "And a reminder, there is a charge for the underlying storage. A stopped V M still pays for its disks."),
  c('e5', "Disk encryption. By default, your data is encrypted at rest on managed disks. Encryption at host is an extra option, and it is not registered in this subscription."),
 ]),
 ('storage', [
  c('s1', "Next, storage accounts. A storage account is a container for your data services, with one unique name."),
  c('s2', "Inside it you get blobs, for files and objects. File shares, for a shared drive. Queues, for messages. And tables."),
  c('s3', "The storage account name must be globally unique. Three to twenty four characters, lowercase letters and numbers only."),
  c('s4', "Blobs have access tiers. Hot, for data you use often. Cool, for data you rarely touch. And archive, the cheapest, for data you keep for years, but it takes hours to bring back."),
  c('s5', "And the most important choice, redundancy. L R S keeps three copies in one datacenter. Z R S spreads them across zones in one region. G R S also copies the data to a second region, hundreds of miles away. And G Z R S combines zones and a second region."),
 ]),
 ('stordemo', [
  c('t1', "Now we build one, for real. This is the Create a storage account page, and we are in the demo resource group."),
  c('t2', "The redundancy list. L R S, the lowest cost. G R S, the default here, with a copy in a second region. Z R S, protection across zones. And G Z R S, both."),
  c('t3', "For a lab, we choose L R S. We do not need extra copies, and we do not want to pay for them."),
  c('t4', "The review page. The resource group, the location East U S, the performance Standard, and the replication, locally redundant storage. Then we click Create."),
  c('t5', "A few seconds later. Your deployment is complete."),
  c('t6', "The storage account overview. Replication, L R S. Account kind, Storage V two, the general purpose type. And provisioning state, Succeeded."),
  c('t7', "Your subscription I D is hidden in this video. In your own portal, you will see it here."),
 ]),
 ('contdemo', [
  c('u1', "Blobs are stored in containers, like folders. In the left menu, under Data storage, choose Containers, then Add container."),
  c('u2', "Give it a name, and notice the access level. It is private, because anonymous access is disabled on this account. That is the safe default."),
  c('u3', "Our container is created. Here it is, demo dash files, private. And the dollar logs container was added by Azure."),
  c('u4', "To add a file, you choose Upload. This pane is where you drop files, and where you choose the container."),
  c('u5', "We do not upload a file in this video, because the file picker is outside the portal page. In your own portal, you simply browse and upload."),
  c('u6', "And here is the access tier. Hot is the default. For data you rarely touch, choose Cool. For data you keep for years, choose Archive."),
 ]),
 ('appsvc', [
  c('f1', "Now a different model. App Service is platform as a service. You bring your code, and Azure runs the servers, the patching, and the scaling."),
  c('f2', "Two things to know. The web app is your application. The App Service plan is the compute behind it. The plan sets the region, the size, and the price, and several apps can share one plan."),
  c('f3', "You pick a runtime stack, like dot net, Node, Python, or Java. Or you publish a container."),
  c('f4', "Higher tiers add scaling, and deployment slots, so you can test a new version, and then swap it into production."),
  c('f5', "When do you choose a V M, and when App Service? If you just need to run a web app or an A P I, App Service saves you a lot of work. If you need full control of the machine, choose a V M."),
 ]),
 ('appdemo', [
  c('g1', "Now we create a web app, for real. This is the runtime stack list. Dot net, Java, and more below. We choose Node, on Linux."),
  c('g2', "Further down, the pricing plans. This is where the App Service plan is chosen. Free F one costs zero dollars. Basic B one is about twelve dollars a month. The Premium plans cost much more."),
  c('g3', "For learning, we choose the Free F one plan. Look at the review page. Free sku. Estimated price, free."),
  c('g4', "The resource group, and the web app name. And Publish, Code. We click Create."),
  c('g5', "And the web app is created. Status, running. The location, West U S three. The operating system, Linux."),
  c('g6', "On the right, the default domain, which is your web address. And the App Service plan, F one. That is the compute behind the app."),
 ]),
 ('backup', [
  c('k1', "Redundancy protects you from hardware failure. It does not protect you from deleting something by mistake. For that, you need backup."),
  c('k2', "In Azure, backups are stored in a Recovery Services vault. It is a protected place that holds your backups."),
  c('k3', "A backup policy decides how often you back up, and how long you keep each backup."),
  c('k4', "Then, a restore. A backup you have never tested is only a hope. So test a restore."),
  c('k5', "And remember the rule. One copy is no backup. Keep copies in more than one place."),
 ]),
 ('backupdemo', [
  c('l1', "We create a vault, for real. A vault with no backups costs nothing. This is the create form."),
  c('l2', "The resource group is our demo group. The vault name, and the region. Put a vault in the same region as the V Ms that it protects."),
  c('l3', "On the review page, notice the backup storage redundancy. Geo redundant is the default. That is the safest choice for real data."),
  c('l4', "We click Create, and the vault is ready in seconds."),
 ]),
 ('cleanup', [
  c('m1', "Now the most important step. Cleanup. We created real resources, so we delete them."),
  c('m2', "Because we put everything in one resource group, one delete removes all of it."),
  c('m3', "And in your own labs, if you keep a V M but want to stop paying for compute, deallocate it. Do not just shut it down inside the operating system."),
 ]),
 ('cleandemo', [
  c('n1', "Here is the demo resource group. Four resources inside. The web app, its App Service plan, the vault, and the storage account."),
  c('n2', "We choose Delete resource group. Azure lists everything that will be deleted. Read this list before you confirm."),
  c('n3', "To confirm, you must type the name of the group. This protects you from deleting the wrong one."),
  c('n4', "Then a second confirmation. This is permanent, and it cannot be undone. We click Delete."),
  c('n5', "After a minute or two, the group is gone. The only group left is one that was already in the subscription."),
  c('n6', "Always check after a lab. A resource group that you forgot can quietly keep costing money."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes, in this lesson."),
  c('x2', "Shutting down inside the operating system, and believing the billing stopped."),
  c('x3', "Storing important files on the temporary disk."),
  c('x4', "Using a password for S S H, instead of a key."),
  c('x5', "Picking geo redundant storage for a lab, and paying for copies that you do not need."),
  c('x6', "And never testing a restore."),
 ]),
 ('recap', [
  c('y1', "Summary. A V M is infrastructure as a service. You choose the image, the size, the disks, and the network, and you deallocate it to stop compute charges. App Service is platform as a service, with an App Service plan behind your web app. Managed disks come as H D D, S S D, and Premium S S D. A storage account gives you blobs, files, queues, and tables, and you choose the redundancy. A Recovery Services vault holds your backups. And you delete the resource group when the lab is over."),
  c('y2', "Quick check."), c('y3', "Which state stops the compute charges of a V M?"), c('y4', "What does the App Service plan decide?"), c('y5', "Which redundancy copies your data to a second region?"),
  c('y6', "Objectives covered: M C twenty seven, objectives three and four."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next: lesson 206. Ingress, D N S, T L S, and container registries on Azure."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0, **{k: 1.2 for k in 'b2 b3 b4 b5 b6 b7 b8 e2 e3 e4 e5 t2 t3 t4 t5 t6 t7 u2 u3 u4 u5 u6 g1 g2 g3 g4 g5 g6 l2 l3 l4 n2 n3 n4 n5 n6'.split()}}
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "vmmodel": "Virtual machines", "vmlive": "Demo: the VM create page", "disks": "Managed disks", "disklive": "Demo: the Disks tab", "storage": "Storage accounts", "stordemo": "Demo: create a storage account", "contdemo": "Demo: containers and tiers", "appsvc": "App Service", "appdemo": "Demo: create a web app", "backup": "Backup", "backupdemo": "Demo: Recovery Services vault", "cleanup": "Cleanup", "cleandemo": "Demo: delete the resource group", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
