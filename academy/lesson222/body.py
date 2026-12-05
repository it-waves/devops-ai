SCENES = [
 ('hook', [
  c('h1', "Two questions decide whether your automation is any good. Can I run it again safely? And when it breaks, can I find out why, fast?"),
  c('h2', "This lesson answers both. First, idempotency, with real examples that fail and succeed. Then a real Tomcat deployment, and then the errors you will actually meet, with the real messages."),
 ]),
 ('plan', [
  c('p1', "Lesson two twenty two, the fourth lesson of the Ansible domain."),
  c('p2', "First, what idempotent means, and the habits that break it. Then we deploy Tomcat and the CloudCart W A R file to a managed host, and run it twice."),
  c('p3', "Last, diagnosing failures. Unreachable hosts, S S H errors, Y A M L mistakes, and variable typos. This covers objectives six, seven, and eight of M C thirty."),
 ]),
 ('idem', [
  c('i1', "Idempotent is a long word for a simple promise. Run it once, or run it ten times, and the result is the same."),
  c('i2', "Here is a playbook that breaks the promise. Two tasks. One makes a folder with the command module. One adds a line to a file with shell."),
  c('i3', "Run it once. Changed, changed. Run it again. Changed, changed again. The command module cannot tell whether the folder is already there, so it always says changed."),
  c('i4', "And look at the file. The line is there twice. The shell task did not check anything. It added the line again. Run this every hour, and the file grows forever."),
 ]),
 ('idemfix', [
  c('f1', "Now the fix. Use modules that describe a state. The file module says, this folder should exist. The lineinfile module says, this line should be in the file, once."),
  c('f2', "First run, changed three. Second run, changed zero. The file has one line, not two."),
  c('f3', "Sometimes you must use command. Then give it a guard. The creates option says, skip this task, if that file already exists. The first run makes the flag file. The second run skips."),
  c('f4', "And for a command that only looks, add changed when false. The task still runs, but it never reports a change. Your recap stays honest."),
  c('f5', "The rule. Prefer a module. If you must use command, add creates, removes, or changed when. Then run the playbook twice, and check that the second run says changed zero."),
 ]),
 ('tomcat', [
  c('t1', "Now a real deployment. The goal. Tomcat, with the CloudCart W A R file from the earlier lessons, on the app host, node two. In one playbook, repeatable."),
  c('t2', "Task one. Unarchive Tomcat to the home folder. The creates option skips it when Tomcat is already there. Task two. Replace the port in server dot X M L, and notify a handler."),
  c('t3', "Task three. Copy the W A R file into the webapps folder. Then a task that flushes handlers, so any pending stop happens before the start."),
  c('t4', "Then start Tomcat, wait for the port, and call the application with the U R I module, and expect H T T P two hundred. If the app does not answer, the playbook fails. The check is part of the deployment."),
  c('t5', "The handler is a real one. It stops Tomcat, but only if the pid file exists. That is the removes option, the opposite of creates."),
 ]),
 ('tomcatrun', [
  c('r1', "Run it. Unpack, changed. Set the port, changed. Deploy the W A R, changed. Start Tomcat, changed. Wait for the port, ok. And the check that the app answers, ok."),
  c('r2', "The recap. Four changed, no failures. And the application really answers. Here is the home page of CloudCart, status two hundred."),
  c('r3', "Now run the same playbook again. Unpack is skipped, because Tomcat is already there. Every other task says ok. Changed zero. The server keeps running, and nothing restarts."),
  c('r4', "I was honest with you in the last lessons about this lab, so here is a detail. My first attempt failed. Two real problems. Tomcat's own settings file sets the pid file name, so my path was wrong. And Tomcat stopped when the S S H session ended, because these hosts have no systemd."),
  c('r5', "I fixed the first by using the right pid path. And the second by starting Tomcat detached from the session. On a real server you would use the service module and systemd instead. This is the lab version."),
 ]),
 ('tomcatchg', [
  c('c1', "Now a change. I run the playbook with the port set to eight thousand eighty three, on the command line."),
  c('c2', "Only the port task says changed. The handler runs, and stops Tomcat. Then the start task runs, because the pid file is gone. The wait and the check pass on the new port."),
  c('c3', "And the application answers on eighty eighty three. That is the loop. Change a variable, run the playbook, and Ansible does only what is needed."),
 ]),
 ('diag1', [
  c('d1', "Now diagnosing failures. Rule one. Start with the first error, not the last line. Ansible tells you the host, the task, and the reason."),
  c('d2', "Unreachable. I point the inventory at the wrong port. The message says, connection refused, port two thousand two hundred ninety nine. Unreachable always means the connection. Check the host, the port, and whether S S H is running."),
  c('d3', "Permission denied, public key. Here I used a wrong user name. The server refuses the login. Check the user, the key file, and the authorized keys on the host."),
  c('d4', "And the quiet one. A host pattern that matches nothing. Ansible only warns, could not match supplied host pattern, and then, no hosts matched, nothing to do. A typo in a group name looks like success, so watch for it."),
 ]),
 ('diag2', [
  c('e1', "Errors in your own files. First, Y A M L. I moved one line, the message, out of its task. Ansible says, conflicting action statements, debug and message, and points at the task, line five. The caret shows the place."),
  c('e2', "Second, a variable typo. App underscore p r t, instead of app port. The message is clear. App p r t is undefined, in the debug task. Compare the name in the error with the name you defined."),
  c('e3', "Third, a module name with a typo. Copy with two Y's. Ansible says, couldn't resolve module action, and suggests a misspelling, a missing collection, or a wrong module path."),
  c('e4', "Notice the pattern. Each message names the file, the line, and the task. Go to that line first."),
 ]),
 ('toolkit', [
  c('k1', "A small toolkit for when the message is not enough."),
  c('k2', "Dash v adds detail. Dash v v v shows the real S S H command that Ansible runs, with the port, the key, and the user. You can copy that command, and run it yourself."),
  c('k3', "Ansible dash inventory, dash dash graph, shows the groups and hosts that Ansible really sees. And dash dash host shows every variable for one host. This catches wrong ports, wrong users, and wrong groups."),
  c('k4', "Dash dash limit runs the playbook on one host only. Dash dash list tasks shows the plan, without running. And dash dash check with dash dash diff shows what would change."),
  c('k5', "A good order. Inventory graph, then a ping, then check mode, and only then the real run."),
 ]),
 ('mist', [
  c('u5', "Five beginner mistakes."),
  c('u6', "Using command or shell for everything, so every run says changed."),
  c('u7', "Never running the playbook a second time to test it."),
  c('u8', "No check after the deployment, so a broken app looks like success."),
  c('u9', "Ignoring the first error, and chasing the last line instead."),
  c('u10', "Starting a real run, with no check mode and no limit."),
 ]),
 ('recap', [
  c('y1', "Summary. Idempotent means the same result, however many runs. Use modules, add creates, removes, or changed when, and always run twice. A deployment should start, wait, and check. For failures, find the first error, and check the file, the line, and the task. Use the inventory graph, dash v v v, limit, and check mode."),
  c('y2', "Quick check."), c('y3', "What should the second run of a good playbook report?"), c('y4', "What does the creates option do?"), c('y5', "What does unreachable tell you, compared to failed?"),
  c('y6', "Objectives six, seven, and eight of M C thirty covered."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next, the Ansible mastery lab. Five faults in a CloudCart project, and you find and fix every one."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 'i3 i4 f2 t4 r2 r3 r4 c2 d2 d3 d4 e1 e2 k3'.split(): EXTRA[_k] = 1.5
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "idem": "Idempotency: what breaks it", "idemfix": "Idempotency: how to fix it", "tomcat": "Deploying Tomcat and CloudCart", "tomcatrun": "Run it twice", "tomcatchg": "A change: only what is needed", "diag1": "Failures: unreachable and SSH", "diag2": "Failures: YAML, variables, modules", "toolkit": "Debugging toolkit", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
