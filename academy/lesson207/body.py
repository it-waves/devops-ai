SCENES = [
 ('hook', [
  c('h1', "Your app is running in the cloud. Is it healthy? Who is allowed to read its database password? And how do you build the same setup again tomorrow, without clicking through the portal?"),
  c('h2', "Today you learn four skills that every Azure engineer needs. Azure Monitor, Key Vault, managed identities, and templates as code."),
  c('h3', "And we do it in the real Azure portal. We create the resources, look at every setting, and then delete them."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. This is lesson four of the Azure Engineering domain. Objectives seven and eight."),
  c('p2', "Part one. Watching your app. Azure Monitor, metrics, logs, and alerts."),
  c('p3', "Part two. Keeping secrets safe. Key Vault, and managed identities."),
  c('p4', "Part three. Building it again and again. Templates as code, A R M and Bicep."),
  c('p5', "We create real, free resources, and we only look at the pages that cost money. Everything is deleted at the end."),
 ]),
 ('monitor', [
  c('a1', "Start with Azure Monitor. It is the place where Azure collects information about your resources. Two kinds of data matter most."),
  c('a2', "Metrics are numbers over time. Like C P U percent, or the number of requests per minute. They are light and fast, and Azure collects them for you automatically."),
  c('a3', "Logs are detailed records of events. Who did what, and when. They are stored in a Log Analytics workspace, and you search them with a query language called K Q L."),
  c('a4', "An alert rule watches a metric or a log, and fires when a condition is true. An action group says who gets told, by email, text message, or a webhook."),
  c('a5', "And a diagnostic setting tells a resource to send its logs to a place, like a workspace. Metrics come free. Logs only flow when you switch them on."),
 ]),
 ('mondemo', [
  c('b1', "Here is the real Azure Monitor page. In the left menu you can see the main tools. Alerts, Metrics, and Logs. Below, curated views for applications, containers, and virtual machines."),
  c('b2', "We will use it on a real resource that we create in a moment. First, the key vault. Then we come back, and look at its metrics."),
 ]),
 ('kv', [
  c('c1', "Now the second skill. Where does a database password go? Not in your code. Not in a text file. It goes in a key vault."),
  c('c2', "Azure Key Vault stores three kinds of things. Secrets, like passwords and tokens. Keys, used for encryption. And certificates."),
  c('c3', "Who can read them? Key Vault has two permission models. The vault access policy is the old one. Azure role based access control, R B A C, is the new one, and it is the recommended choice. Roles are the same on every Azure service, and you can see them in one place."),
  c('c4', "There is a safety net, too. Soft delete keeps a deleted vault, and its secrets, for ninety days, so a mistake can be undone. Purge protection goes further, and blocks even a permanent delete during that time."),
 ]),
 ('kvdemo', [
  c('d1', "Now we create one, for real. This is the Create a key vault page. The vault name becomes part of its address, so it must be unique in the world. We use kv, lab two oh seven, demo, seven q four. Region, East U S. The pricing tier is Standard, which is the right choice for learning."),
  c('d2', "Scroll down to the recovery options. Soft delete is enabled, and it cannot be turned off. Days to retain deleted vaults, ninety. Purge protection is optional. We leave it off, so that we can clean up fully at the end of the lab."),
  c('d3', "On the Access configuration tab is the choice we just talked about. Azure role based access control is selected, and it says recommended. The other choice is the vault access policy."),
  c('d4', "The review page lists every choice. Soft delete enabled, purge protection disabled, ninety days. We click Create."),
  c('d5', "This is the vault. The vault U R L, on the right, is its address. And soft delete is enabled, purge protection is disabled, exactly as we chose."),
  c('d6', "Now a surprise, for beginners. Even though we created this vault, we cannot read its secrets yet. With R B A C, creating is a different permission from reading data. Open Access control, I A M."),
  c('d7', "Choose Add role assignment, and search for Key Vault Administrator. It can do every data operation on the vault. We give it to ourselves, for this lab. In real life you give the smallest role that works."),
  c('d8', "Now Secrets, under Objects. There are no secrets yet. We choose Generate, Import."),
  c('d9', "The name is db password. And the secret value is a protected box. We type a fake value, and we never use a real password in a demo. Then Create."),
  c('d10', "The secret exists. Open it, and you see a version. Every time you change a secret, a new version is kept, and your app can ask for the newest one."),
  c('d11', "Click the version. Here is the secret identifier. This address is what an application uses to read the value. And there is a button, Show secret value. This is allowed, because we hold the role."),
  c('d12', "The value appears. Our fake value, not real. In production, many people never click this button, and let only applications read the secret."),
 ]),
 ('ident', [
  c('e1', "That raises a question. How does your app prove who it is, when it asks the vault for a secret? With a password? Then where do you keep that password? It is a loop."),
  c('e2', "The answer is a managed identity. It is an identity for your app, created and handled by Azure. There is no password to store, no password to rotate, and no password to leak."),
  c('e3', "There are two types. A system assigned identity is tied to one resource, and is deleted with it. A user assigned identity is a separate resource, and can be shared by many apps."),
  c('e4', "The recipe has three steps. Create the identity. Give it a role on the vault. And let the app use the identity, to read the secret."),
 ]),
 ('iddemo', [
  c('f1', "Let us do the first two steps. This is Create user assigned managed identity. The resource group, and the name, i d, lab two oh seven, app. Region, East U S."),
  c('f2', "Here is the identity. It has a client I D, and an object I D, also called the principal I D. These are not passwords. They are names, that Azure uses to recognise the identity. In the left menu, Azure role assignments, shows what it is allowed to do. Nothing yet."),
  c('f3', "Back in the vault, Access control, Add role assignment. This time we search for Key Vault Secrets User. Look at the description. Read secret contents. Nothing more. That is the least privilege we want for an app."),
  c('f4', "On the Members tab, we choose, assign access to, managed identity. We select the identity that we created."),
  c('f5', "The review page. Role, Key Vault Secrets User. Scope, this one vault. Member, our identity, of type managed identity. We click Review and assign."),
  c('f6', "And in the vault's role assignments, you can now see it. Our app can read secrets, and cannot change them, or delete them. The third step happens in your app's settings, where you attach the identity, and you will do that in later lessons."),
 ]),
 ('logs', [
  c('g1', "Back to monitoring. Metrics are free, but logs need a home. That home is a Log Analytics workspace."),
  c('g2', "You create a workspace once, and send the logs of many resources to it. You pay for the data that is stored in it, so you keep only what you need."),
  c('g3', "Then, on each resource, you add a diagnostic setting. It has three parts. A name. The categories of logs to send, and a destination."),
  c('g4', "Once the logs arrive, you search them with K Q L. K Q L reads like a pipeline. You name a table, and then you filter, and count, and sort, step by step."),
 ]),
 ('logdemo', [
  c('i1', "Here is the real Create Log Analytics workspace page. The name, law, lab two oh seven, demo. And the region, West U S two."),
  c('i2', "The review page says Validation passed. The pricing tier is pay as you go. This is based on data, so an empty workspace costs almost nothing. We click Create."),
  c('i3', "Now the vault's Diagnostic settings page. No settings yet. We click, Add diagnostic setting."),
  c('i4', "We name it, audit to workspace. Under categories we tick Audit logs. And the destination is Send to Log Analytics workspace. Always check which workspace is selected. We choose the one that we just created. Then Save."),
  c('i5', "Now open the workspace, and choose Logs. This is the query editor. You pick a table, a time range, and run a query. The Queries hub on top, has ready made queries that you can run, and learn from."),
  c('i6', "Here is the Queries hub. Ready made queries are grouped by category on the left. Audit, Azure Monitor, containers, and more. A great way to learn K Q L."),
  c('i7', "Now back to the vault, and its Metrics page. This chart shows the total service A P I hits, the requests that our vault received. The chart shows six hits, and our secret work is part of them. This is a metric, and Azure collected it for free, without any setting."),
  c('i8', "The row above the chart is the heart of the tool. The scope, the namespace, the metric, and the aggregation, like count, or average. Change the metric, and the chart changes."),
  c('i9', "From here, we choose New alert rule. This page asks for the signal, and a threshold. Look at the preview, on the right. About ten cents a month. So we only look, and do not create it."),
  c('i10', "The next tab, Actions, asks for an action group. That is the list of who to tell. We have none yet, and creating one is where the email address goes. So we stop here."),
 ]),
 ('iac', [
  c('j1', "The last skill. Everything we clicked today, you can write down as code. That is infrastructure as code. The same files, deployed twice, give the same result."),
  c('j2', "Azure has its own format, an A R M template. A R M is Azure Resource Manager, the service behind every click. A template is a Jason file. It has parameters for inputs, and a list of resources."),
  c('j3', "Jason is hard to read, so Microsoft made Bicep. Bicep says the same thing, in fewer lines, and it is converted to an A R M template when you deploy."),
  c('j4', "And Terraform, which you learned earlier in this bootcamp, is another choice, and it works on every cloud."),
  c('j5', "Where do you start? The portal helps. Before you click Create, almost every page can show you the template of what you are about to build."),
 ]),
 ('iacdemo', [
  c('k1', "Remember the managed identity page? Before creating it, we chose Download a template for automation. This is that template. On the left, one parameter set, and one resource."),
  c('k2', "And the Parameters tab holds the values that we typed. Learn from these, they are always correct."),
  c('k3', "Now we deploy a template for real. This is Custom deployment. Choose, Build your own template in the editor."),
  c('k4', "We write a tiny template. One parameter, the storage name. One resource, a storage account, with the Standard L R S plan, in the same location as the resource group. That is all you need."),
 ]),
 ('bicep', [
  c('k5', "Here is the same idea in Bicep. This is shown as code only, we do not deploy it in this lab. It has the same parameter, the same resource, and the same plan, in half the lines."),
 ]),
 ('deploy', [
  c('k6', "We save the template. The form asks for the resource group, and the one parameter. The storage name."),
  c('k7', "On the review page, Azure says, one resource. We click Create."),
  c('k8', "Open the resource group, and its Deployments page. Every deployment is kept here. The key vault, the managed identity, the workspace, and our template, all succeeded. This is the history of what you built."),
  c('k9', "And the resource group now holds four resources. A managed identity, a key vault, a workspace, and our storage account. All created from the portal, and the last one from our own template."),
 ]),
 ('cleanup', [
  c('m1', "Now the most important step. Cleanup. We created real resources, so we delete them."),
  c('m2', "All four are in one resource group, so one delete removes them. But a key vault has one extra step. Because of soft delete, a deleted vault is only hidden. It keeps its name for ninety days."),
  c('m3', "In a lab, that is a problem, because the name stays reserved. So after the delete, we purge the vault. Never purge a real vault, unless you are sure."),
 ]),
 ('cleandemo', [
  c('n1', "Choose Delete resource group. Azure lists the four resources that will be deleted. Read this list before you confirm."),
  c('n2', "We type the name of the group to confirm. Then a second confirmation. This is permanent. We click Delete."),
  c('n3', "After a minute, the group is gone. The only group left is one that was already in the subscription, not ours."),
  c('n4', "Now the key vault list is empty. But look, Manage deleted vaults. We choose our subscription, and here it is. The vault is only soft deleted, with a scheduled purge date, three months away."),
  c('n5', "We select it, and choose Purge. The warning says that you cannot recover it afterwards. We confirm, because this is our own lab vault."),
  c('n6', "Always check after a lab. A resource group that you forgot, can quietly keep costing money."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes, in this lesson."),
  c('x2', "Putting a password in code, instead of in a key vault."),
  c('x3', "Giving an app a powerful role. Give Secrets User, not Administrator."),
  c('x4', "Using a password for an app, when a managed identity does the job."),
  c('x5', "Forgetting to switch on diagnostic settings, and wondering why the logs are empty."),
  c('x6', "And leaving a vault soft deleted, or an alert rule running, after the lab."),
 ]),
 ('recap', [
  c('y1', "Summary. Azure Monitor collects metrics, which are numbers over time, and logs, which are events. A diagnostic setting sends logs to a Log Analytics workspace, where you search them with K Q L. Alerts watch a signal and tell an action group. Key Vault keeps secrets, keys, and certificates, and R B A C decides who can read them. Soft delete is your safety net. A managed identity lets an app prove who it is, with no password, and you give it the smallest role. And an A R M template, or Bicep, builds the same resources again, from code. Then delete the resource group when the lab is over."),
  c('y2', "Quick check."), c('y3', "Which Key Vault role lets an app read a secret, and nothing more?"), c('y4', "What does a diagnostic setting do?"), c('y5', "Why does a managed identity beat a password?"),
  c('y6', "Objectives covered: M C twenty seven, objectives seven and eight."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next: lesson 208. The Azure Engineering mastery lab."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0, **{k: 1.2 for k in 'b1 b2 d1 d2 d3 d4 d5 d6 d7 d8 d9 d10 d11 d12 f1 f2 f3 f4 f5 f6 i1 i2 i3 i4 i5 i6 i7 i8 i9 i10 k1 k2 k3 k4 k5 k6 k7 k8 k9 n1 n2 n3 n4 n5 n6'.split()}}
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "monitor": "Azure Monitor", "mondemo": "Demo: the Monitor page", "kv": "Key Vault", "kvdemo": "Demo: create a key vault and a secret", "ident": "Managed identities", "iddemo": "Demo: identity and role", "logs": "Logs and KQL", "logdemo": "Demo: workspace, diagnostics, metrics", "iac": "ARM and Bicep", "iacdemo": "Demo: the template", "bicep": "Bicep", "deploy": "Demo: deploy a template", "cleanup": "Cleanup", "cleandemo": "Demo: delete and purge", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
