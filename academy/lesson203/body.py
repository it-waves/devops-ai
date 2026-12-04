SCENES = [
 ('hook', [
  c('h1', "A deployment fails. The app is down, a message says access denied, and everyone is looking at you."),
  c('h2', "Beginners panic, and change five things at once. Professionals do something different. They follow a method."),
  c('h3', "Today you learn that method, and you use it on four kinds of failure, I A M, network, compute, and deployment."),
  c('h4', "Then comes the mastery lab, with a score, so you can prove you can do it."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. The last lesson of the A W S Cloud Engineering domain. Objective nine."),
  c('p2', "First, a five step method for any failure. Then four live checks, on real A W S pages."),
  c('p3', "Then your mastery lab, where to find it, what is inside, and how to prove your result."),
  c('p4', "As always, we only look. Nothing is created in the real account, and the lab is deleted when you finish."),
 ]),
 ('method', [
  c('m1', "Every failure, in every cloud, yields to the same five steps."),
  c('m2', "One. Read the error. Not skim it, read it. It usually names the exact action and the exact thing that was refused."),
  c('m3', "Two. Find the layer. Is it permissions, network, compute, or the deployment itself?"),
  c('m4', "Three. Check the evidence for that layer. Do not guess. Look at the setting, the rule, or the log."),
  c('m5', "Four. Change one thing, and only one."),
  c('m6', "Five. Test again, and write down what you found. If it is still broken, you know exactly which change to blame."),
 ]),
 ('iam', [
  c('i1', "Layer one, I A M. The classic sign is the words access denied, or not authorized."),
  c('i2', "The error names the action, such as S three get object, and who asked. Your job is to ask, does that identity have a policy that allows exactly that, on exactly that resource?"),
  c('i3', "The most common cause is a policy that is right for the wrong thing. The correct action, but a different bucket name, or a typo in the resource."),
  c('i4', "And remember, an explicit deny always wins over any allow."),
 ]),
 ('iamlive', [
  c('a1', "Here is the real I A M policy simulator. It is the safest tool for this layer, because it tests permissions without changing anything."),
  c('a2', "You add an identity, a user or a role."),
  c('a3', "You choose the actions to test, for example S three get object, and the resource, then press Simulate."),
  c('a4', "Each row says allowed or denied, and which policy decided. Fix the policy, simulate again, and you have proof."),
 ]),
 ('net', [
  c('n1', "Layer two, network. The sign is different. Not access denied, but a timeout. The request simply never answers."),
  c('n2', "Walk the path, from the outside in. Is there a route to the internet gateway? Is the subnet public? Does the security group allow this port, from this source?"),
  c('n3', "Security groups are the usual culprit. They only allow, and they start with nothing open inbound."),
  c('n4', "Two classic mistakes. The right port is missing. Or the wrong port is open to the whole world, like S S H from anywhere. Both are findable in one screen."),
 ]),
 ('netlive', [
  c('b1', "Here is the real security group page."),
  c('b2', "These are the inbound rules. Each one has a type, a port range, and a source."),
  c('b3', "The source is the part to inspect. Zero dot zero dot zero dot zero slash zero means the entire internet. For web traffic that is expected. For S S H, it is a mistake."),
  c('b4', "The outbound rules below usually allow everything, so most network faults are inbound."),
 ]),
 ('compute', [
  c('c1', "Layer three, compute. Is the instance running? Did it pass both status checks? Is it the right size for the job?"),
  c('c2', "Wrong size cuts two ways. Too small, and the app is slow or crashes. Too big, and the bill is large, for nothing."),
  c('c3', "For labs and learning, choose a small type, like t three micro, which the free tier covers."),
  c('c4', "And when you launch from a launch template, a template with the wrong size makes every server wrong, the same way."),
 ]),
 ('computelive', [
  c('d1', "Here is the real create launch template page. We stop before creating anything."),
  c('d2', "This is the instance type section, the exact setting that decides size and cost."),
  c('d3', "Compare instance types shows memory, processors, and price side by side, so you choose by evidence."),
  c('d4', "The summary on the right repeats the choice, so you can double check before you create."),
 ]),
 ('deploy', [
  c('e1', "Layer four, the deployment itself. A release goes out, and something breaks. The question is, how fast can you go back?"),
  c('e2', "Version everything. Templates in Git, images with tags, and S three buckets with versioning turned on."),
  c('e3', "With versioning, an overwritten or deleted file is not lost. You restore the previous version in seconds."),
  c('e4', "A rollback plan is not pessimism. It is what lets you release with confidence."),
 ]),
 ('deploylive', [
  c('f1', "Here is the real create bucket page, scrolled to bucket versioning."),
  c('f2', "It is disabled by default. That means an overwrite replaces the file for good."),
  c('f3', "Choose enable, and S three keeps every version. The cost is small, and the protection is large."),
 ]),
 ('watch', [
  c('w1', "One more habit. Do not wait to be told. Put an alarm on the things that break."),
  c('w2', "An alarm that fires and tells nobody is not an alarm. Connect it to a notification topic."),
 ]),
 ('watchlive', [
  c('g1', "Here is the real create alarm page, from the last lesson."),
  c('g2', "You choose the metric, the threshold, and the condition."),
  c('g3', "Then, in the next step, the action, which is the notification. That action is what turns a graph into a warning."),
 ]),
 ('lab', [
  c('l1', "Now, your mastery lab. It is called lab two hundred three, and it is free."),
  c('l2', "Everything lives in the channel's public repository, under academy, lab, lab two hundred three. The link is in the description."),
  c('l3', "Open Cloud Shell, the terminal icon in the console, where the A W S command line is already signed in."),
  c('l4', "Download three files. setup dot s h builds a broken app on purpose. check dot s h scores you. clean dot s h deletes everything."),
  c('l5', "The app has five faults. One in I A M, one in the network, one in compute, one in the deployment, and one in monitoring."),
  c('l6', "Run setup, then check. You start at zero of five. Fix one fault at a time, using the method, and run check after each fix, until it says five of five."),
  c('l7', "One honest note. I tested these scripts on a local A W S emulator, because my own account is still being verified. They are simple A W S commands, and they should run in your Cloud Shell the same way. If anything differs, tell me in the comments."),
 ]),
 ('evidence', [
  c('v1', "Mastery means evidence. Four things to produce."),
  c('v2', "One. An independently verifiable result. Your check output, five of five, is that. Anyone can run check and see the same score."),
  c('v3', "Two. Document it. For each fault, three lines. What was wrong, how you found it, and how you fixed it."),
  c('v4', "Three. Troubleshooting. If a fix did not work, note what you tried, and what the evidence said. This is the skill employers look for."),
  c('v5', "Four. Clean up. Run clean dot s h, then check with the clean option, and it must say nothing is left to bill."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes, in this lesson."),
  c('x2', "Changing many things at once, so you never learn which one fixed it."),
  c('x3', "Guessing, instead of checking the evidence for the layer."),
  c('x4', "Opening a port to the whole world, just to make it work."),
  c('x5', "Giving an identity full access, instead of the one permission it needs."),
  c('x6', "And leaving the lab running. Always clean up."),
 ]),
 ('recap', [
  c('y1', "Summary. Read the error. Find the layer. Check the evidence. Change one thing. Test, and write it down. That method solves I A M, network, compute, and deployment failures."),
  c('y2', "Quick check."), c('y3', "Which layer is a timeout most likely to point at?"), c('y4', "Why change only one thing at a time?"), c('y5', "What does the clean option of check tell you?"),
  c('y6', "Objectives covered: M C twenty six, objective nine, and the domain mastery evidence."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Congratulations, you finished the A W S Cloud Engineering domain. Next, Microsoft Azure."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0, 'a2': 1.2, 'a3': 1.2, 'a4': 1.2, 'b2': 1.2, 'b3': 1.2, 'b4': 1.2, 'd2': 1.2, 'd3': 1.2, 'd4': 1.2, 'f2': 1.2, 'f3': 1.2, 'g2': 1.2, 'g3': 1.2}
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "method": "The five step method", "iam": "Layer 1: IAM", "iamlive": "Live: policy simulator", "net": "Layer 2: network", "netlive": "Live: security group", "compute": "Layer 3: compute", "computelive": "Live: instance type", "deploy": "Layer 4: deployment", "deploylive": "Live: bucket versioning", "watch": "Monitoring", "watchlive": "Live: alarm", "lab": "Your mastery lab", "evidence": "Mastery evidence", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
