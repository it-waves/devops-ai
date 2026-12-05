SCENES = [
 ('hook', [
  c('h1', "This is the Ansible mastery lab. Five playbooks, five hidden faults, and one score. Zero of five today. Your goal is five of five."),
  c('h2', "No new theory. You use what you learned in lessons two nineteen to two twenty two, and you prove it with real runs."),
 ]),
 ('plan', [
  c('p1', "Lesson two twenty three, the last lesson of the Ansible domain, M C thirty."),
  c('p2', "First, where to find the lab, and what you need. Then we run the check and see zero of five. Then we fix every fault, using the real error messages."),
  c('p3', "At the end, the score, the cleanup, and the mastery evidence you keep. Pause whenever you want to try a fault yourself first."),
 ]),
 ('labinfo', [
  c('l1', "Where is the lab? It is in the course repository, named devops dash A I. The account is it dash waves. The branch is work."),
  c('l2', "Open the folder academy, lab, lab two twenty three. You will find five playbooks, a check script, a clean script, and a guide file. The solutions are in a subfolder. Try before you look."),
  c('l3', "What do you need? Only Ansible core, and a shell. The playbooks run on your own machine with a local connection. No servers, no cloud, and nothing to pay for."),
  c('l4', "The check script runs each playbook for real, and gives a score out of five. The clean script removes everything the lab created."),
 ]),
 ('start', [
  c('s1', "Copy the folder somewhere empty. Run the check script."),
  c('s2', "Five fail. Score, zero of five. Notice what the check tells you. Not the fix. Only the goal for each playbook. Finding the cause is your job."),
  c('s3', "Here is the method. For each fault, run the playbook by hand, and look at the first error. It names the file, the line, and the task. Fix one thing. Run the check again. The score goes up by one."),
 ]),
 ('fix1', [
  c('a1', "Fault one. Run the first playbook. The error says, conflicting action statements, copy and content. And it points at the task, line twelve."),
  c('a2', "What does that mean? Content is an argument, but it sits at the same level as the module name. So Ansible thinks it is a second action. The cause is indentation."),
  c('a3', "The fix. Indent content and dest by two more spaces, so they sit under the module. Run the check. One of five."),
 ]),
 ('fix2', [
  c('b1', "Fault two. The error says, app p r t is undefined. Look at the variable name in the error. Then look at the variables block. The play defines app port. The task wrote app p r t. A typo."),
  c('b2', "Fix the name. Two of five."),
  c('b3', "Fault three. The error says, couldn't resolve module action, ansible dot builtin dot copy with two Y's. A misspelled module. Remember the message offers three causes. A misspelling, a missing collection, or a wrong path. Here it is the first."),
  c('b4', "Fix the name. Three of five. You can confirm a real module name with ansible dash doc, dash l."),
 ]),
 ('fix3', [
  c('c1', "Fault four is different. Nothing fails. The playbook runs. But the check says no, because the goal is idempotency. Run it twice, and the second run must say changed zero."),
  c('c2', "Look at the task. It uses shell, with an echo that appends a line. Every run adds one more line. This is the exact habit from lesson two twenty two."),
  c('c3', "Replace it with the lineinfile module, line port equals eight thousand eighty, create true. First run, changed. Second run, changed zero. One line in the file. Four of five."),
  c('c4', "Fault five. The play runs the config task, and notifies a handler. The error says, the requested handler Reload the app was not found."),
  c('c5', "Compare. The task notifies Reload the app. The handler is named Reload app. The names must match exactly. Fix the notify, and run it. The handler runs, and writes the reloaded file."),
  c('c6', "One more detail. This error only appears when the task changes something. So if you already ran the config task once, delete the out folder, and run again."),
 ]),
 ('score', [
  c('r1', "Run the check one last time. Five pass. Score, five of five. The script exits with zero, which is how a pipeline would know it succeeded."),
  c('r2', "Now the cleanup. Run the clean script. It removes the out folder, and then proves it is gone. The word is clean."),
  c('r3', "In this lab the cleanup is simple, because the playbooks only touched your own folder. Always do it, and always verify. That habit matters most when the resources cost money."),
 ]),
 ('evidence', [
  c('m1', "Now the mastery evidence. This is what proves you can do it, independently. Three parts."),
  c('m2', "One, results. Your five of five output, saved. Not a screenshot of a green mark. The real output of the check script."),
  c('m3', "Two, troubleshooting. A short note, for each fault. What the error said, which line you looked at, and what you changed. If you can explain the cause in one sentence, you understand it."),
  c('m4', "Three, cleanup. The clean output, showing the lab is removed."),
  c('m5', "Keep these three together. They are your proof, and a portfolio piece for interviews."),
 ]),
 ('domain', [
  c('d1', "Let us look back at the whole domain. M C thirty, Ansible. Five lessons."),
  c('d2', "Lesson two nineteen. Why Ansible, install, inventory, and ad hoc commands. Lesson two twenty. Playbooks, variables, handlers, and templates."),
  c('d3', "Lesson two twenty one. Roles, collections, become, and Vault. Lesson two twenty two. Idempotency, a real Tomcat deployment, and diagnosing failures. And this lab."),
  c('d4', "You can now describe the desired state, apply it safely, run it again with no side effects, and find the cause when it breaks."),
 ]),
 ('recap', [
  c('y1', "Summary. Find the first error. Fix one thing at a time. Run twice to prove idempotency. Keep your evidence. And clean up."),
  c('y2', "Quick check."), c('y3', "What does the check script give you at the start, and what should it give at the end?"), c('y4', "What do conflicting action statements usually mean?"), c('y5', "Why must a notify match the handler name exactly?"),
  c('y6', "M C thirty mastery lab complete."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next domain, M C thirty one. Secrets and configuration management. How teams keep passwords, keys, and settings out of code."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 's2 a1 a2 b1 b3 c2 c4 c5 r1 r2 m2 m3'.split(): EXTRA[_k] = 1.5
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "labinfo": "Where to find the lab", "start": "Run the check: 0 of 5", "fix1": "Fault 1: YAML indentation", "fix2": "Faults 2 and 3: variable and module", "fix3": "Faults 4 and 5: idempotent and handler", "score": "5 of 5 and cleanup", "evidence": "Mastery evidence", "domain": "Ansible domain review", "recap": "Summary"}
UIFULL = {}
