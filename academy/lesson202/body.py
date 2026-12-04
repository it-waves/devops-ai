SCENES = [
 ('hook', [
  c('h1', "Your application is live. Then, at three in the morning, it breaks. How would you ever know? And who changed what, before it broke?"),
  c('h2', "This lesson answers both questions. Watching your systems, with Cloud Watch. And recording every action, with Cloud Trail."),
  c('h3', "Then we protect passwords and keys, and learn to rebuild an entire environment from a file. This is lesson two hundred two."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. Objectives seven and eight of the A W S domain."),
  c('p2', "Seven: operating safely. Cloud Watch for metrics, logs and alarms. Cloud Trail for the audit trail. Secrets Manager and K M S, for secrets and encryption keys."),
  c('p3', "Eight: reproducible provisioning. Building and destroying an environment from a template, the same way, every time."),
  c('p4', "As before, we use the real console, and we only look. Nothing is created, and nothing costs money."),
 ]),
 ('cw', [
  c('w1', "First, Cloud Watch. It is the eyes of your A W S account."),
  c('w2', "It collects three kinds of data. Metrics are numbers over time, like C P U use. Logs are the text your applications write. And alarms watch a metric, and act when it crosses a line."),
  c('w3', "A simple example. If C P U stays above eighty percent for five minutes, the alarm changes to the alarm state, and sends you a message."),
  c('w4', "That message usually goes through S N S, the Simple Notification Service, to your email or your chat."),
 ]),
 ('cwlive', [
  c('a1', "Now the real console. This is the Create alarm page, in Cloud Watch."),
  c('a2', "On the left, four steps. Specify the metric, configure actions, add a name, then review."),
  c('a3', "First, the data source. Metrics, logs, or other alarms. Most alarms start from a metric."),
  c('a4', "Then you press Select metric, and browse the services, to pick the one to watch. We stop here, and create nothing."),
 ]),
 ('trail', [
  c('t1', "Cloud Watch tells you what is happening. Cloud Trail tells you who did it."),
  c('t2', "Every action in your account, from the console, the command line, or code, is an A P I call. Cloud Trail records each one."),
  c('t3', "Each record says who made the call, from where, when, and what it was. Delete a bucket, launch a server, change a rule. It is all written down."),
  c('t4', "The last ninety days are kept for free, in the event history. For longer, you create a trail, which saves the records in S three."),
 ]),
 ('traillive', [
  c('r1', "Here is the real event history page."),
  c('r2', "Each row is one action. The event name says what happened, like Run Instances, or Start Environment."),
  c('r3', "The user name says who did it. Here it is hidden in this video, but you would see a person or a role."),
  c('r4', "The event source says which service was called. And the time tells you exactly when. This is how you answer the question: who changed that?"),
 ]),
 ('secrets', [
  c('s1', "Next, secrets. A password written in your code is a leak waiting to happen."),
  c('s2', "Secrets Manager stores passwords, tokens and keys safely. Your application asks for the secret when it needs it, and I A M decides who is allowed to ask."),
  c('s3', "It can also rotate a password automatically, on a schedule, so a stolen password stops working."),
  c('s4', "And every secret is encrypted with a key from K M S, the Key Management Service."),
 ]),
 ('secretlive', [
  c('c1', "Here is the real store a new secret page."),
  c('c2', "First, the secret type. Database credentials, or another type of secret, like an A P I key or a token."),
  c('c3', "Then the secret itself. A user name and a password. They are saved encrypted, never as plain text."),
  c('c4', "Below, the encryption key. By default, the A W S managed key, named A W S slash secrets manager. You can also choose your own key."),
  c('c5', "The Add new key link takes you to K M S, which is our next page."),
 ]),
 ('kms', [
  c('k1', "K M S creates and guards encryption keys. The key itself never leaves K M S. You send data in, and K M S sends back the encrypted result."),
  c('k2', "There are two kinds of key. A W S managed keys, which are free and automatic. And customer managed keys, which you create, so you control who can use them and when they rotate."),
  c('k3', "Remember the rule. Access to a secret needs two permissions: permission on the secret, and permission on its key."),
 ]),
 ('kmslive', [
  c('m1', "Here is the real create key page."),
  c('m2', "Key type. Symmetric is one key for both locking and unlocking. It is the normal choice, and the one most A W S services use."),
  c('m3', "Asymmetric is a public and private pair, for signing, or for sharing with other systems."),
  c('m4', "Key usage. Encrypt and decrypt, for protecting data. A customer managed key costs a small monthly fee, so we do not create one."),
 ]),
 ('iac', [
  c('i1', "Last topic. How do you build an environment, so that you can build it again, exactly the same?"),
  c('i2', "Not by clicking. Clicking cannot be repeated, reviewed, or undone cleanly. Instead, you describe the environment in a file."),
  c('i3', "In A W S, the built in tool is Cloud Formation. The file is a template. A running copy of it is a stack."),
  c('i4', "Create the stack, and everything in the template appears. Change the template, and Cloud Formation applies only the difference. Delete the stack, and everything it made is cleaned up."),
  c('i5', "Terraform does the same job, across many clouds. You will meet it in its own domain."),
 ]),
 ('cfnlive', [
  c('f1', "Here is the real create stack page."),
  c('f2', "Step one, prepare the template. Choose an existing template, or build one visually, in the template studio."),
  c('f3', "Then the template source. A link to a file in S three, a file you upload from your computer, or a Git repository, which keeps your templates under version control."),
  c('f4', "After this come the stack name, its settings, and a review. Then create. And later, delete, to clean up. We stop before creating anything."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes, in this lesson."),
  c('x2', "No alarms at all. You find out from your users."),
  c('x3', "Passwords inside code, or in a settings file. Use Secrets Manager."),
  c('x4', "Never turning on a trail, so history older than ninety days is gone."),
  c('x5', "Building by hand, so nobody can repeat it. Use a template."),
  c('x6', "Forgetting to delete the stack when the lab is over."),
 ]),
 ('recap', [
  c('y1', "Summary. Cloud Watch collects metrics and logs, and alarms act on them. Cloud Trail records who did what. Secrets Manager keeps passwords safe, and K M S holds the keys. Cloud Formation rebuilds an environment from a template, and deletes it cleanly."),
  c('y2', "Quick check."), c('y3', "Which service tells you who deleted a resource?"), c('y4', "Why keep a password in Secrets Manager, not in code?"), c('y5', "What do you gain by using a template, instead of clicking?"),
  c('y6', "Objectives covered: M C twenty six, objectives seven and eight."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next: lesson 203. Your mastery lab, to build all of this yourself."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0, 'a2': 1.2, 'a3': 1.2, 'a4': 1.2, 'r2': 1.2, 'r3': 1.2, 'r4': 1.2, 'c2': 1.2, 'c3': 1.2, 'c4': 1.2, 'c5': 1.2, 'm2': 1.2, 'm3': 1.2, 'm4': 1.2, 'f2': 1.2, 'f3': 1.2, 'f4': 1.2}
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "cw": "CloudWatch", "cwlive": "Live: create an alarm", "trail": "CloudTrail", "traillive": "Live: event history", "secrets": "Secrets Manager", "secretlive": "Live: store a secret", "kms": "KMS keys", "kmslive": "Live: create a key", "iac": "Reproducible provisioning", "cfnlive": "Live: create a stack", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
