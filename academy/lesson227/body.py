SCENES = [
 ('hook', [
  c('h1', "It is two in the morning. The shop is down. Every customer sees a security warning. The reason? A certificate expired, and nobody remembered."),
  c('h2', "This lesson makes sure that never happens to you. You will inspect a real certificate, check its expiry, and renew it. Then you will change a configuration safely, with a way back. And you will recover from a leaked password, step by step."),
 ]),
 ('plan', [
  c('p1', "Lesson two twenty seven, the fourth lesson of the Secrets and Configuration domain, M C thirty one."),
  c('p2', "First, certificates. What they are, how to inspect one, and how to check when it expires. Then renewal."),
  c('p3', "Then safe configuration changes. Test first, keep a backup, and roll back if it breaks. And last, recovering from a leaked credential. This covers objectives seven and eight."),
 ]),
 ('cert', [
  c('c1', "A certificate is a small file that says, this public key belongs to this name. It is what lets a browser trust a web site, and encrypt the connection with T L S. A certificate has a name, a public key, and an expiry date."),
  c('c2', "Let us make one. I use open S S L, a real tool, installed on almost every server. One command creates a private key, and a certificate for the name shop dot lab dot local. This one is valid for two days, so the demo can show an expiry."),
  c('c3', "Now inspect it. The subject is the name. And here are two dates. Not before, and not after. After that last date, browsers reject this certificate."),
  c('c4', "The private key is a secret. Treat it exactly like a password. The certificate is public, and it is fine to share."),
 ]),
 ('renew', [
  c('n1', "Checking by eye does not scale. Open S S L has a check for this. Check end, with a number of seconds. It asks one question, will this certificate expire within that time?"),
  c('n2', "I ask about seven days. The answer is, will expire, and the exit code is one. That is the signal for a monitoring script to raise an alert."),
  c('n3', "I ask about one hour. Will not expire, exit code zero. Two days is long enough for an hour, but not for a week."),
  c('n4', "Renewal. We make a fresh request with the same private key, and sign a new certificate, valid for ninety days. Now the check says, will not expire."),
  c('n5', "In real life, a certificate authority signs the new certificate, and tools such as cert manager or an automatic client do this for you, every sixty days or so. The lesson is the same. Monitor expiry. Renew before it hurts. Never rely on memory."),
 ]),
 ('config', [
  c('f1', "Now safe configuration changes. Most outages are not hacks. They are a change that someone made with confidence."),
  c('f2', "The safe routine has four steps. Test, back up, apply, and verify. And always keep a way back."),
  c('f3', "Here is a real web server, engine X, and its configuration file. First, test it. The command dash t checks the file without running anything. It says, syntax is ok."),
  c('f4', "Now a risky edit. I want to change the port. But I make a typo, and forget a semicolon. The diff command shows exactly what changed, one line. Always look at the diff."),
  c('f5', "I test the new file. The test fails, and it points at the problem. Because I tested first, nothing broke. The running server never saw this file."),
  c('f6', "Now the same change, done right. The semicolon is there. The diff shows one small change. And the test passes."),
 ]),
 ('apply', [
  c('a1', "The server is running now, on port eight thousand eighty, and answers with, shop version one."),
  c('a2', "I keep a backup of the working file. Then I apply the change, and reload. A reload does not drop connections. The new port works."),
  c('a3', "But look at the old address. Connection refused. Clients still use it, and they are now broken. The change was valid, but it was not safe, because nobody told the clients."),
  c('a4', "Rollback. I copy the backup back, and reload. The old address answers again. That is why we keep the backup. A change without a way back is a gamble."),
  c('a5', "The habit to build. Small changes. Test before apply. Backup before change. Verify after. And roll back first, ask questions later."),
 ]),
 ('leak', [
  c('l1', "Now the bad day. Someone committed a password to git. Treat it as leaked, because it is. Do not panic, and follow the order."),
  c('l2', "Here is a lab repository with an environment file. It holds a fake password. First, detect. A scanner, detect secrets, checks the file, and finds a secret keyword on line two. In a real team, this runs on every commit."),
  c('l3', "Step one is to revoke and rotate. Before anything else. Put a new secret in the store, switch the application over, and retire the old one, exactly like the last lesson. From this moment, the leaked value is worthless."),
  c('l4', "Step two. Remove the value from the file, and have the application fetch it from the environment, or from a store. I commit that fix."),
  c('l5', "Step three, and this surprises beginners. The history still has it. Git log with the search flag finds both commits. And git show prints the old password, from the old commit."),
  c('l6', "So deleting the line is not recovery. Rotation is. Rewriting history can help, but anyone who already cloned the repository keeps their copy. That is why we revoke first."),
 ]),
 ('recover', [
  c('v1', "Here is the recovery checklist, to keep. One. Revoke or rotate the secret. Two. Check the audit logs, to see whether it was used. Three. Remove it from the code, and move it to a store. Four. Add a scanner, so it cannot happen again. Five. Write down what happened, and what changed."),
  c('v2', "Notice the order. The damage is stopped first. The cleanup comes after. And the last step, the write up, is how a team learns without blaming anyone."),
 ]),
 ('mist', [
  c('u5', "Five beginner mistakes."),
  c('u6', "Letting a certificate expire, because nobody monitors it."),
  c('u7', "Changing a configuration without testing it first."),
  c('u8', "No backup, so no rollback."),
  c('u9', "Deleting the leaked line, and calling it fixed."),
  c('u10', "Sharing the private key, instead of only the certificate."),
 ]),
 ('recap', [
  c('y1', "Summary. A certificate has a name, a key, and an expiry. Check the expiry, and renew early. Change configuration in small steps. Test, back up, apply, verify, and keep a way back. When a secret leaks, revoke first, then clean up, then prevent."),
  c('y2', "Quick check."), c('y3', "Which open S S L option tells you whether a certificate is about to expire?"), c('y4', "Why test a configuration before applying it?"), c('y5', "Why is deleting a leaked password from the file not enough?"),
  c('y6', "Objectives seven and eight of M C thirty one covered."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next, lesson two twenty eight. The mastery lab for the whole Secrets and Configuration domain."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 'c2 c3 n2 n3 n4 f3 f5 f6 a2 a3 a4 l2 l5'.split(): EXTRA[_k] = 1.5
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "cert": "Inspect a certificate", "renew": "Expiry check and renewal", "config": "Test before you change", "apply": "Apply and roll back", "leak": "A leaked password", "recover": "Recovery checklist", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
