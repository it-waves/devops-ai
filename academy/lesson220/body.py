SCENES = [
 ('hook', [
  c('h1', "Ad hoc commands are good for one quick task. But a real server needs ten tasks, in order, the same way every time, and you want to keep them in Git."),
  c('h2', "That is a playbook. A file that says, on these hosts, do these tasks. In this lesson you write one, with variables, a template, and a handler, and you run it for real."),
 ]),
 ('plan', [
  c('p1', "Lesson two twenty, the second lesson of the Ansible domain."),
  c('p2', "First, the anatomy of a playbook. Then variables. Then templates. Then the run, and the second run."),
  c('p3', "Then handlers, and last, the safe ways to test, check mode and diff. Everything is real Ansible, over real S S H, on the same two hosts."),
 ]),
 ('anatomy', [
  c('a1', "A playbook is a Y A M L file. It has a list of plays. Each play says three things. Which hosts, which variables, and which tasks."),
  c('a2', "Here is ours. Hosts, servers. That is the group from the inventory. Vars, an app name, a port, and a folder. And then tasks."),
  c('a3', "Each task has a name, a module, and the module's arguments. The first one uses the file module, to create the app folder. Notice the name. A good name is a sentence, because it is printed when the task runs."),
  c('a4', "The second task renders a template. The third prints a message with the debug module. And at the bottom, handlers. I come back to that."),
  c('a5', "Y A M L cares about spaces. Two spaces for each level, never tabs. A wrong indent is the most common beginner error."),
 ]),
 ('variables', [
  c('v1', "Variables. Defined in the play, with vars. And used with double curly braces. App underscore dir uses the user name and the app name, and Ansible builds the path for each host."),
  c('v2', "Variables come from many places. The play, the inventory, a group variables folder, facts, and the command line. Dash e on the command line wins over almost everything. We will use that in a moment."),
  c('v3', "Remember facts from the last lesson? Ansible gathers them at the start of every play, that is the first line, gathering facts. So the distribution and the version are ready to use."),
  c('v4', "Keep the rule simple. Put defaults in the play, or in a vars file, put values that belong to a group in group variables, and use dash e only for a quick override."),
 ]),
 ('templates', [
  c('t1', "Templates. A template is a text file with holes, written in Jinja two. It is stored in a folder called templates, and it ends with dot j two."),
  c('t2', "Ours has five lines. A comment with the host name. The app name, the environment, from the inventory group variable, the port, and the operating system, from facts."),
  c('t3', "The template module fills the holes, separately for every host, and writes the file. Here is the result on node one. Its own name, the app, the environment lab, port eight thousand eighty, Ubuntu twenty four oh four."),
  c('t4', "This is why templates matter. One file, and every server gets the right values."),
 ]),
 ('run1', [
  c('r1', "Now run it. Ansible dash playbook, and the file name. The output follows the file. A play line, then one block for each task."),
  c('r2', "Gathering facts, ok. Create the app folder, changed, on both hosts. Render the config, changed. The message, ok, because debug changes nothing."),
  c('r3', "At the end, the recap. Node one, ok five, changed three. Same for node two. Read the recap first, always. It tells you unreachable, and failed, at a glance."),
 ]),
 ('run2', [
  c('q1', "Now the most important experiment. Run the very same playbook again."),
  c('q2', "Every task says ok. Changed zero, on both hosts. Nothing was touched, because everything was already in the right state."),
  c('q3', "That is the proof that the playbook is safe to run again. Run it every hour, and nothing breaks. If something is changed by hand, the next run puts it back."),
 ]),
 ('handlers', [
  c('k4', "Now handlers. Some tasks should trigger an action only when something changed. After a config file changes, restart the service. If the file did not change, do not restart."),
  c('k5', "That is a handler. The template task has a notify line, with the handler's name. A handler is a normal task, in the handlers section, and it runs once, at the end of the play, and only if it was notified by a changed task."),
  c('k6', "In the first run, the file changed, so the handler ran. In the second run, nothing changed, and there is no handler line at all."),
  c('k7', "Now I change the port to nine thousand ninety, on the command line. Only the template changes, and the handler runs again. The log on node one shows two lines. One for each real change."),
  c('k8', "In this lab, the handler only writes a line to a log, because my hosts have no real service. On a real web server, the handler would be the service module, with state restarted."),
 ]),
 ('safe', [
  c('s1', "Three ways to test, before you touch anything."),
  c('s2', "Syntax check. It parses the file, and it prints the playbook name, if the Y A M L is fine."),
  c('s3', "List tasks. It shows the plan, the play, and the names of the tasks, without running anything."),
  c('s4', "And check mode, with dash dash check, and dash dash diff. Ansible pretends to run, and shows what would change, with a diff of each file. Here it would create the folder, and the five lines of the config. Nothing was changed. Use this before every important run."),
 ]),
 ('mist', [
  c('u5', "Five beginner mistakes."),
  c('u6', "Wrong indentation in Y A M L, or tabs."),
  c('u7', "Tasks with no name, so the output tells you nothing."),
  c('u8', "Using shell and command for everything, so every run says changed."),
  c('u9', "A handler name that does not match the notify line, exactly."),
  c('u10', "Skipping check mode on a production run."),
 ]),
 ('recap', [
  c('y1', "Summary. A playbook is a Y A M L file of plays. Each play has hosts, variables, tasks, and handlers. Templates fill in values for each host. A second run changes nothing, if the state is right. Handlers run only after a change. Test with syntax check, list tasks, and check mode with diff."),
  c('y2', "Quick check."), c('y3', "What does the recap line, changed zero, tell you?"), c('y4', "When does a handler run?"), c('y5', "Which option shows what would change, without changing it?"),
  c('y6', "Objective three of M C thirty covered."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next, roles and collections, and then privilege escalation and Ansible Vault."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 'a3 r3 q2 q3 k6 k7 s4 t3 v2'.split(): EXTRA[_k] = 1.5
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "anatomy": "Anatomy of a playbook", "variables": "Variables and facts", "templates": "Templates with Jinja2", "run1": "The first run", "run2": "The second run: changed 0", "handlers": "Handlers", "safe": "Syntax check, list tasks, check and diff", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
