SCENES = [
 ('hook', [
  c('h1', "This is the secrets and configuration mastery lab. Five small scripts, five hidden faults, and one score. Zero of five today. Your goal is five of five."),
  c('h2', "No new theory. You use what you learned in lessons two twenty four to two twenty seven, and you prove it with real runs."),
 ]),
 ('plan', [
  c('p1', "Lesson two twenty eight, the last lesson of the Secrets and Configuration domain, M C thirty one."),
  c('p2', "First, where to find the lab, and what you need. Then we run the check and see zero of five. Then we fix every fault, using real evidence."),
  c('p3', "At the end, the score, the cleanup, and the mastery evidence you keep. Pause whenever you want to try a fault yourself first."),
 ]),
 ('labinfo', [
  c('l1', "Where is the lab? It is in the course repository, named devops dash A I. The account is it dash waves. The branch is work."),
  c('l2', "Open the folder academy, lab, lab two twenty eight. You will find five small files, one for each fault, a check script, a clean script, and a guide file. The solutions are in a subfolder. Try before you look."),
  c('l3', "What do you need? A shell, open S S L, and engine X, only to test a configuration file. It never starts a server. Every value is fake, nothing leaves your machine, and nothing costs money."),
  c('l4', "The check script runs each fix for real, and gives a score out of five. The clean script removes everything the lab created."),
 ]),
 ('start', [
  c('s1', "Copy the folder somewhere empty. Run the check script."),
  c('s2', "Five fail. Score, zero of five. Notice what the check tells you. Not the fix. Only the goal for each one. Finding the cause is your job."),
  c('s3', "Here is the method. For each fault, run the file by hand, and look at the evidence. Fix one thing. Run the check again. The score goes up by one."),
 ]),
 ('fix1', [
  c('a1', "Fault one. A start script for the app. Run the secret scanner on it. It finds a secret keyword, on line four. Look at the line. The database password is written right there in the script."),
  c('a2', "This is the lesson from two twenty four. A secret in code is a leaked secret, even if you delete it later. Remember, git keeps history."),
  c('a3', "The fix, from lesson two twenty five. Take the secret from the environment. One line, with a clear message if it is missing. Now the script holds no password. Run the check. One of five."),
 ]),
 ('fix2', [
  c('b1', "Fault two. The script creates a secret file. List it, with ls dash l. The mode is rw, r, r. That means every user on the machine can open it. Not safe."),
  c('b2', "The fix. Set the mode to six hundred, owner only. And set the umask first, so the file is never visible, even for a moment. Two of five."),
  c('b3', "Fault three is about rotation, from lesson two twenty six. After the script runs, the store has only version two. The old version is gone. Every app still using it breaks at once."),
  c('b4', "The fix. Add the new secret first, and keep the old one until every app has switched. Both versions exist. Three of five."),
 ]),
 ('fix3', [
  c('c1', "Fault four, from lesson two twenty seven. The script makes a certificate. Check the end date. Only three days away. And the expiry check, with thirty days, says, will expire. Nobody wants a three day certificate."),
  c('c2', "Change days to ninety. Run the check again. Four of five."),
  c('c3', "Fault five. A configuration file for engine X. Test it with dash t. It fails, with an invalid parameter, server name, on line seven."),
  c('c4', "But look at line six. The semicolon is missing there. The error shows the line after, because the parser only notices when the next word arrives. That is a useful lesson. When a configuration error points at a line, look just above it too."),
  c('c5', "Add the semicolon. The test passes. And because we tested first, nothing ever broke. Five of five."),
 ]),
 ('score', [
  c('r1', "Run the check one last time. Five pass. Score, five of five. The script exits with zero, which is how a pipeline would know it succeeded."),
  c('r2', "Now the cleanup. Run the clean script. It removes the out folder, and then proves it is gone. The word is clean."),
  c('r3', "Always do it, and always verify. That habit matters most when the resources cost money, or when a leftover file holds a secret."),
 ]),
 ('evidence', [
  c('m1', "Now the mastery evidence. This is what proves you can do it, independently. Three parts."),
  c('m2', "One, results. Your five of five output, saved. Not a screenshot of a green mark. The real output of the check script."),
  c('m3', "Two, troubleshooting. A short note, for each fault. What the evidence showed, which line you looked at, and what you changed. If you can explain the cause in one sentence, you understand it."),
  c('m4', "Three, cleanup. The clean output, showing the lab is removed."),
  c('m5', "Keep these three together. They are your proof, and a portfolio piece for interviews."),
 ]),
 ('domain', [
  c('d1', "Let us look back at the whole domain. M C thirty one, Secrets and Configuration Management. Five lessons."),
  c('d2', "Lesson two twenty four. Why a secret in code is a leaked secret, and how to find one. Lesson two twenty five. Injecting secrets with environment variables and files, and least privilege."),
  c('d3', "Lesson two twenty six. Rotation, revocation, audit trails, and a real secret store. Lesson two twenty seven. Certificates, safe configuration changes, and recovering from a leak. And this lab."),
  c('d4', "You can now keep secrets out of code, give each application only what it needs, change them safely, and recover when one leaks."),
 ]),
 ('recap', [
  c('y1', "Summary. Find the evidence. Fix one thing at a time. Add the new secret before removing the old. Test every change first. Keep your evidence. And clean up."),
  c('y2', "Quick check."), c('y3', "What does the check script give you at the start, and what should it give at the end?"), c('y4', "Why must a secret file be owner only?"), c('y5', "Why add the new secret before removing the old one?"),
  c('y6', "M C thirty one mastery lab complete."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next domain, M C thirty two. Kubernetes. How teams run containers at scale."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 's2 a1 a2 b1 b3 c1 c3 c4 r1 r2 m2 m3'.split(): EXTRA[_k] = 1.5
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "labinfo": "Where to find the lab", "start": "Run the check: 0 of 5", "fix1": "Fault 1: a hardcoded secret", "fix2": "Faults 2 and 3: permissions and rotation", "fix3": "Faults 4 and 5: certificate and config", "score": "5 of 5 and cleanup", "evidence": "Mastery evidence", "domain": "Secrets domain review", "recap": "Summary"}
UIFULL = {}
