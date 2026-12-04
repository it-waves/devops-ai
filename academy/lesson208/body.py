SCENES = [
 ('hook', [
  c('h1', "The app was working yesterday. Today it is down, a message says access denied, and everyone is looking at you."),
  c('h2', "Beginners panic, and change five things at once. Professionals follow a method."),
  c('h3', "Today you learn that method, and you use it on four kinds of Azure failure. Identity, network, compute, and deployment."),
  c('h4', "Then comes the mastery lab, with a score, so you can prove you can do it."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. The last lesson of the Microsoft Azure Engineering domain. Objective nine."),
  c('p2', "First, a five step method for any failure. Then four real checks, on real Azure pages, with a real broken app that I built for this lesson."),
  c('p3', "Then your mastery lab. Where to find it, what is inside, and how to prove your result."),
  c('p4', "Everything we create is free, it sits in one resource group, and we delete it at the end."),
 ]),
 ('method', [
  c('m1', "Every failure, in every cloud, yields to the same five steps."),
  c('m2', "One. Read the error. Not skim it, read it. It usually names the exact action and the exact thing that was refused."),
  c('m3', "Two. Find the layer. Is it identity, network, compute, or the deployment itself?"),
  c('m4', "Three. Check the evidence for that layer. Do not guess. Look at the role, the rule, the setting, or the log."),
  c('m5', "Four. Change one thing, and only one."),
  c('m6', "Five. Test again, and write down what you found. If it is still broken, you know exactly which change to blame."),
 ]),
 ('setup', [
  c('s1', "To practice, I built a small broken app. One resource group, with a storage account, a managed identity, a network security group, a free web app, and a log workspace."),
  c('s2', "It is broken in five ways, one for each layer, plus monitoring. Your lab builds the same thing for you, with a script."),
  ]),
 ('setuplive', [
  c('s3', "Here is the real resource group. Six resources, all free, all deployed from one template, like you learned in the last lesson. The seventh item in the template is a role assignment, which is not a resource of its own."),
 ]),
 ('ident', [
  c('i1', "Layer one, identity. The classic sign is the words authorization failed, or this identity does not have permission to perform this action."),
  c('i2', "The error names the action, and the identity that asked. Your job is to ask, does that identity have a role that allows exactly that, on exactly that scope?"),
  c('i3', "The most common cause is a role that is close, but wrong. Reader lets you see a storage account. It does not let you read the data inside."),
  c('i4', "And remember, a deny assignment, or a missing scope, beats any role you added somewhere else."),
 ]),
 ('identlive', [
  c('a1', "Here is the real storage account. Open Access control, I A M, then the role assignments tab. This is the evidence for the identity layer."),
  c('a2', "Look at the managed identity, lab two oh eight, I D. Its role is Reader. That is the fault. Reader cannot read blob data."),
  c('a3', "Now add role assignment. Search for the role by name, and choose Storage Blob Data Reader. Notice the word, data."),
  c('a4', "Then pick the identity, review, and assign."),
  c('a5', "Refresh the role assignments. The identity now has the data role, at the right scope. One change, and one test."),
 ]),
 ('net', [
  c('n1', "Layer two, network. The sign is different. Not access denied, but a timeout. The request simply never answers."),
  c('n2', "Walk the path from the outside in. Is there a public address? Does the network security group allow this port, from this source?"),
  c('n3', "An N S G has default rules. Everything inbound from the internet is denied, until you allow it, with a rule that has a priority number."),
  c('n4', "Two classic mistakes. The right port is missing. Or the wrong port is open to everyone, like S S H from anywhere. Both are findable on one screen."),
 ]),
 ('netlive', [
  c('b1', "Here is the real network security group, with its inbound security rules."),
  c('b2', "Our broken one has two custom rules. Allow S S H from any source, and allow port eighty eighty from any source. There is no rule for H T T P S, port four four three."),
  c('b3', "Open the S S H rule. Source, any. Destination port, twenty two. That is the whole internet, able to try your server."),
  c('b4', "We fix one thing at a time. Delete the S S H rule, then the port eighty eighty rule. The list now holds only the default rules."),
  c('b5', "Then add an inbound rule that allows port four four three, from the internet. Give it a clear name, and a priority."),
  c('b6', "Back on the list, the dangerous rules are gone, and H T T P S is allowed. Test again, and write it down."),
 ]),
 ('compute', [
  c('c1', "Layer three, compute. Is the app running? Is it the right size? Is it listening on the port the platform expects?"),
  c('c2', "On App Service for containers, one setting decides the port. Web sites port. If your app listens on eighty eighty and this says nine thousand nine hundred ninety nine, every request fails."),
  c('c3', "Notice this fault does not say denied, and it is not a timeout in the network. The app starts, but the platform cannot reach it. Different layer, different evidence."),
  c('c4', "And App Service gives you a tool for this. Diagnose and solve problems."),
 ]),
 ('computelive', [
  c('d1', "Here is the real web app, on the free F one plan, and it is running. So the platform is fine. The fault is in a setting. Open Environment variables."),
  c('d2', "Here is the setting, web sites port, with the wrong value. Nine thousand nine hundred ninety nine."),
  c('d3', "Edit the value, change it to eighty eighty, and press apply."),
  c('d4', "Azure warns that the app may restart. That is expected. Confirm."),
  c('d5', "Back on the list, the setting now reads eighty eighty, and apply is grey. Nothing is left to save. One change, and one test."),
 ]),
 ('deploy', [
  c('e1', "Layer four, the deployment itself. A release goes out, and something breaks. Two questions. Why did it fail, and how fast can you go back?"),
  c('e2', "For the first question, read the error. Deployments fail in two places. Before they start, in validation, and while they run, in the deployment operations."),
  c('e3', "For the second question, version everything. Templates in Git, images with tags, and blob versioning turned on for the storage account."),
  c('e4', "With versioning, an overwritten or deleted file is not lost. You restore the previous version in seconds."),
 ]),
 ('deploylive', [
  c('f1', "Here is a real failed validation. I changed the storage account name on purpose, and pressed review and create. The create button stays grey, and a red banner says validation failed."),
  c('f2', "Open the error details. The first message is clear. The name is not a valid storage account name. Between three and twenty four characters, numbers and lower case letters only."),
  c('f3', "A good habit. Read every message, not only the first. The same panel holds a second error. Not enough quota for the free F one plan, in this region."),
  c('f7', "I fixed the name, and the quota error stayed. Read the suggested next steps. One of them is to try a different region."),
  c('f4', "Same method. Read the error, find the layer, and change one thing. I chose a region where the free plan had quota, and the deployment worked."),
  c('f5', "Now the safety net. In the storage account, open Data protection. Blob versioning is off by default."),
  c('f6', "Tick enable versioning for blobs, and save."),
  c('f8', "The portal confirms it saved. From now on, every overwrite keeps the old version."),
 ]),
 ('watch', [
  c('w1', "One more habit. Do not wait to be told. Send the logs somewhere you can search them."),
  c('w2', "A web app that logs nowhere is a mystery when it fails. A diagnostic setting sends its logs to a Log Analytics workspace, where you can query them with K Q L."),
 ]),
 ('watchlive', [
  c('g1', "Here is the real web app, Diagnostic settings. It says no diagnostic settings are defined. That is our fifth fault."),
  c('g2', "Add diagnostic setting. Give it a name, and choose the log categories. H T T P logs are a good start."),
  c('g3', "Choose, send to Log Analytics workspace, and pick our lab workspace. Check this carefully, because the list also shows other workspaces. Then save."),
  c('g4', "The portal says it updated the diagnostics. Now the app's logs flow into the workspace, ready for a K Q L query when something breaks."),
 ]),
 ('lab', [
  c('l1', "Now, your mastery lab. It is called lab two oh eight, and it is free."),
  c('l2', "Everything is stored in the channel's public repository, under academy, lab, lab two oh eight. The link is in the description."),
  c('l3', "Open Cloud Shell, the terminal icon at the top of the portal. Choose bash. The Azure command line is already signed in."),
  c('l4', "Download three files. setup dot s h builds a broken app on purpose. check dot s h scores you. clean dot s h deletes everything."),
  c('l5', "The app has five faults. One in identity, one in the network, one in compute, one in the deployment, and one in monitoring."),
  c('l6', "Run setup, then check. You start at zero of five. Fix one fault at a time, using the method, and run check after each fix, until it says five of five."),
  c('l7', "One honest note. I have not been able to run these scripts against a real subscription yet. I tested their logic with a stand in, and checked every command carefully, so please treat the lab as unverified. If anything differs in your Cloud Shell, tell me in the comments."),
 ]),
 ('evidence', [
  c('v1', "Mastery means evidence. Four things to produce."),
  c('v2', "One. An independently verifiable result. Your check output, five of five, is that. Anyone can run check and see the same score."),
  c('v3', "Two. Document it. For each fault, three lines. What was wrong, how you found it, and how you fixed it."),
  c('v4', "Three. Troubleshooting. If a fix did not work, note what you tried, and what the evidence said. This is the skill employers look for."),
  c('v5', "Four. Clean up. Run clean dot s h, wait a few minutes, then check with the clean option. It must say nothing is left to bill."),
 ]),
 ('cleanup', [
  c('k1', "I cleaned up my own demo the same way. I deleted the resource group, which deletes everything inside it. Here is how."),
 ]),
 ('cleanlive', [
  c('k2', "Open the resource group. It lists every resource, and delete resource group is on the toolbar."),
  c('k3', "The panel lists everything that will go. Six resources. Check that the name is the group you created, and no other."),
  c('k4', "Type the group name to confirm. This step exists so you never delete the wrong group by accident."),
  c('k5', "Azure asks one last time. This is permanent."),
  c('k6', "A minute later, the portal reports the group deleted, and the list shows only a group that was already there. Nothing from the lab is left to bill."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes, in this lesson."),
  c('x2', "Changing many things at once, so you never learn which one fixed it."),
  c('x3', "Guessing, instead of checking the evidence for the layer."),
  c('x4', "Opening a port to the whole world, just to make it work."),
  c('x5', "Giving an identity a broad role, instead of the one permission it needs."),
  c('x6', "And leaving the lab running. Always clean up."),
 ]),
 ('recap', [
  c('y1', "Summary. Read the error. Find the layer. Check the evidence. Change one thing. Test, and write it down. That method solves identity, network, compute, and deployment failures."),
  c('y2', "Quick check."), c('y3', "Why is Reader the wrong role for reading blob data?"), c('y4', "Why change only one thing at a time?"), c('y5', "What does the clean option of check tell you?"),
  c('y6', "Objectives covered: M C twenty seven, objective nine, and the domain mastery evidence."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Congratulations, you finished the Microsoft Azure Engineering domain. Next, the following domain of the bootcamp. Cloud Networking and Security."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0, 'a2': 1.2, 'a3': 1.2, 'a5': 1.2, 'b2': 1.2, 'b3': 1.2, 'b5': 1.2, 'b6': 1.2, 'd2': 1.2, 'd3': 1.2, 'd4': 1.2, 'd5': 1.2, 'f2': 1.2, 'f3': 1.2, 'f7': 1.2, 'f6': 1.2, 'f8': 1.2, 'g1': 1.2, 'g2': 1.2, 'g3': 1.2, 'g4': 1.2, 'k2': 1.2, 'k3': 1.2, 'k4': 1.2, 'k5': 1.2, 'k6': 1.2, 's3': 1.2}
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "method": "The five step method", "setup": "The broken app", "ident": "Layer 1: identity", "identlive": "Demo: fix the role", "net": "Layer 2: network", "netlive": "Demo: fix the NSG", "compute": "Layer 3: compute", "computelive": "Demo: web app port", "deploy": "Layer 4: deployment", "deploylive": "Demo: read the error", "watch": "Monitoring", "watchlive": "Demo: diagnostic setting", "lab": "Your mastery lab", "evidence": "Mastery evidence", "cleanup": "Cleanup", "cleanlive": "Demo: delete the group", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
