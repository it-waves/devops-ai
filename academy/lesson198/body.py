SCENES = [
 ('hook', [
  c('h1', "A student builds a small test server in the cloud, and forgets about it. A month later, a bill arrives. Nothing was hacked. Nobody did anything wrong. A resource simply kept running."),
  c('h2', "That is the most common cloud surprise, and it is completely preventable."),
  c('h3', "Today we learn to see the cost before we build, to label what we build, to set an alarm on spending, and to clean up. Then we choose the right service for a real scenario."),
  c('h4', "And at the end, a mastery lab you can run yourself, and check, with a score."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. The last lesson of the cloud fundamentals domain. Objectives six, seven, and eight."),
  c('p2', "Six: estimate, track, and control cost. The pricing calculator, the free tier, tags, budgets, and cleanup."),
  c('p3', "Seven and eight: choose a service for a scenario, and then prove it all in the mastery lab."),
  c('p4', "As always, we use real A W S pages, and the lab resources are deleted at the end."),
 ]),
 ('cost', [
  c('c1', "First, where does the money actually go? Almost every cloud bill is made of four meters."),
  c('c2', "Compute. A server is charged for every hour it is running. Running, not working. An idle server still costs."),
  c('c3', "Storage. Data you keep is charged by the gigabyte, every month, even if nobody reads it."),
  c('c4', "Data transfer. Data coming in is usually free. Data going out to the internet is charged."),
  c('c5', "And requests. Some services charge per call, a few millionths of a dollar each. Tiny alone, large at scale."),
  c('c6', "So the habit is simple. Before you build, ask four questions. How long will it run? How much will it store? How much will leave? How many requests?"),
 ]),
 ('calc', [
  c('a1', "You do not have to guess. A W S gives you a free tool, the pricing calculator. It needs no account, and it creates nothing. It only calculates."),
  c('a2', "Here is the home page. You press Create estimate. The public calculator works without signing in."),
  c('a3', "Then you add a service. Let us price one small server, an E C two instance. You choose a region, the operating system, and how many instances."),
  c('a4', "Look at the bottom. The total monthly cost already shows. One small Linux server, running all month, costs about one dollar fifty three."),
  c('a5', "Now the list of instance types. Each row shows the hourly price. The smallest, the t four g nano, costs a fraction of a cent per hour. A bigger type costs more, every hour."),
  c('a6', "This is the power of the calculator. Change one choice, and watch the price move. Estimate first. Then build."),
 ]),
 ('free', [
  c('f1', "Now, what is free? A W S has a free tier. Some services include a free amount every month, and some are free for a limited time on new accounts."),
  c('f2', "And you can see your own usage. In the billing console, open Free Tier."),
  c('f3', "At the top, how many free offers are in use, and whether any is at or above its limit. Here, none is."),
  c('f4', "Below, each service shows its free limit, your current usage, and a forecast for the month. The forecast is the useful part. It warns you before you cross the line."),
 ]),
 ('tags', [
  c('t1', "Next, tags. A tag is a label, a key and a value, that you attach to a resource."),
  c('t2', "For example, project equals shop. Owner equals sam. Environment equals dev."),
  c('t3', "Why? Because later, the bill says storage cost this much, and you ask, whose is it? With tags, you can group cost by project, by owner, or by environment."),
  c('t4', "Tags also find cleanup. Every resource tagged environment equals dev, you can list, review, and delete together."),
  c('t5', "One rule. Agree on the keys first, and spell them the same way every time. Owner and owner are two different tags."),
 ]),
 ('budgets', [
  c('b1', "Now an alarm. A budget watches your spending, and tells you before it becomes a surprise."),
  c('b2', "In the billing console, open Budgets. This account already has one, a zero spend budget. It tells you the moment spending goes above the free tier."),
  c('b3', "To make your own, press Create budget."),
  c('b4', "You choose a template. The zero spend budget alerts on any spending. The monthly cost budget alerts when you pass, or are forecast to pass, an amount you set."),
  c('b5', "A budget does not stop anything. It only warns. So read the alert, and act."),
 ]),
 ('clean', [
  c('u1', "Now cleanup, the habit that saves the most money. Know what keeps charging."),
  c('u2', "Running servers. Stop or terminate them. Storage volumes left behind after a server is gone. Snapshots and old images."),
  c('u3', "Public addresses that are reserved but not attached. Load balancers. Nat gateways, which are charged by the hour. Databases."),
  c('u4', "And things that are free to create, but not to forget, like open firewall rules or a demo user."),
  c('u5', "The routine. List what you created, using your tags. Delete it. Then check again, and confirm that nothing is left."),
 ]),
 ('choose', [
  c('s1', "Objective seven. Choosing a service for a scenario. You do not need to memorise every service. You need to match the need to the category."),
  c('s2', "Scenario one. You need a place to run your own code, with full control. That is a virtual server, E C two."),
  c('s3', "Scenario two. You need to store files, images, or backups, cheaply, without limit. That is object storage, S three."),
  c('s4', "Scenario three. You need a database with tables, and you do not want to patch it. That is a managed database."),
  c('s5', "Scenario four. You have a small function that runs only when something happens, and you want to pay only while it runs. That is serverless."),
  c('s6', "Scenario five. You need to control who can do what. That is I A M, from the last lesson."),
 ]),
 ('lab', [
  c('l1', "Now objective eight, the mastery lab. Everything in this domain, in one scenario you can verify yourself."),
  c('l2', "The lab files are public. The repository is it dash waves, slash devops dash a i. Open the folder academy, lab, lab one ninety eight."),
  c('l3', "Four files. Setup creates the starting mess. Check scores it. Clean removes everything. And the readme explains the steps."),
  c('l4', "Open the A W S cloud shell, run setup, and then run check. A fresh setup scores one of five. Only the bucket's public access block is correct."),
  c('l5', "Your job: tag the bucket, close the open S S H rule, give the user read only access, and create a budget named lab one ninety eight dash budget in the console."),
  c('l6', "Run check again. Each fix turns a line to pass. When all five pass, you score five of five."),
  c('l7', "Finally, run clean, then check with the clean flag. It must say zero resources left over."),
  c('l8', "That is your evidence. A score, a cleanup, and nothing left to bill. Note, the screens here show the real script output."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes, in this lesson."),
  c('x2', "Not checking the price first. Use the calculator before you build."),
  c('x3', "Leaving things running. Stop or delete when you are done."),
  c('x4', "No tags. You cannot sort a bill you cannot label."),
  c('x5', "No budget. Set the alarm before you need it."),
  c('x6', "Believing the free tier is unlimited. It has limits, so check the Free Tier page."),
 ]),
 ('recap', [
  c('r1', "Summary. Four meters: compute, storage, transfer, and requests. Estimate with the calculator. Watch the free tier. Tag everything. Set a budget. And clean up."),
  c('r2', "Quick check."), c('r3', "Name two things that keep charging when you forget them."), c('r4', "Why use tags?"), c('r5', "Does a budget stop spending?"),
  c('r6', "Objectives covered: M C twenty five, objectives six, seven, and eight. The cloud fundamentals domain is complete."),
  c('r7', "Pause the video, and answer out loud."), c('r8', "Next: the A W S cloud engineering domain."), c('r9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'r7': 10.0}
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "cost": "Where the money goes", "calc": "Live: the pricing calculator", "free": "Live: the free tier", "tags": "Tags", "budgets": "Live: budgets", "clean": "Cleanup", "choose": "Choosing a service", "lab": "Mastery lab", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
