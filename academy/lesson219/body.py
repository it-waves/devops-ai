SCENES = [
 ('hook', [
  c('h1', "You have ten servers. They all need the same user, the same folder, the same config file. Do you log in to each one, and type the same commands ten times?"),
  c('h2', "And next month, when you need to change one line, do you do it all again, and hope that you do not miss one?"),
  c('h3', "Ansible does it from one place, to all of them, over S S H, with nothing to install on the servers. In this lesson you set it up, and you run your first commands, for real."),
 ]),
 ('plan', [
  c('p1', "Lesson two nineteen, the first lesson of the Ansible domain."),
  c('p2', "First, the pieces. The control node, the managed hosts, the inventory, and the S S H connection."),
  c('p3', "Then ad hoc commands, and the core modules. Ping, command, shell, file, copy, and facts."),
  c('p4', "Everything you see is real Ansible, running over real S S H, on two managed hosts. They are two Linux accounts on my machine, not cloud servers. The commands work the same on yours."),
 ]),
 ('concepts', [
  c('c1', "The pieces. The control node is the machine where you install Ansible, and where you type the commands. Your laptop, or a small admin server."),
  c('c2', "The managed hosts are the machines you control. Web servers, app servers, databases. Ansible needs no agent on them. It needs S S H, and Python."),
  c('c3', "The inventory is the list of those hosts, in groups. And the modules are small programs. Ansible copies a module to the host, runs it, and removes it."),
  c('c4', "So the flow is simple. You write what you want. Ansible connects over S S H, runs a module on each host, and reports what changed."),
 ]),
 ('inventory', [
  c('i1', "The inventory. Here is mine, in the I N I format. A group name in square brackets, then one host per line."),
  c('i2', "Each host has a name, node one, and variables on the same line. The address, the S S H port, and the user. On real servers, the address is the host name, and the port is twenty two."),
  c('i3', "Groups can contain groups. Servers has two children, web and app. And variables for a whole group go in a vars section. Here, the key file, and an environment name."),
  c('i4', "Ask Ansible to show it. Ansible dash inventory, dash dash graph, draws the tree. And dash dash host shows every variable that node one will get."),
  c('i5', "The same inventory can be written in Y A M L. Both work. Start with I N I, because it is the easiest to read."),
 ]),
 ('ssh', [
  c('s1', "The connection. Ansible uses plain S S H, the same one you use by hand. So first, make sure that S S H works."),
  c('s2', "Create a key pair, with S S H keygen. Then put the public key on each managed host. That is the one file, authorized keys, in the dot S S H folder of the user."),
  c('s3', "Test it by hand first. S S H, dash i, the key, the port, the user and the address, and a command. It prints the user name and the home folder, with no password."),
  c('s4', "If this works, Ansible will work. If it does not, Ansible will fail the same way, so always test S S H first."),
  c('s5', "And a note. Ansible, by default, checks the host key. In a lab, you can turn that off, in ansible dot C F G. On real servers, keep it on."),
 ]),
 ('adhoc', [
  c('a1', "Now the first command. An ad hoc command is one task, run right now, with no file. The form is Ansible, a pattern, dash m, the module, and dash a, the arguments."),
  c('a2', "The pattern says which hosts. All means everything. A group name, like web, means one group. A host name means one host."),
  c('a3', "Start with ping. It is not a network ping. It connects, finds Python, and answers pong. Both hosts say success, changed false, pong. That is your health check."),
  c('a4', "Now the command module. Dash m command, dash a, who am I. It runs on every host in the servers group, and prints the user of each. Node one, and node two."),
 ]),
 ('modules', [
  c('m1', "Now modules that change things. The file module. Path, a folder, and state equals directory. On the first run, both hosts say changed true. The folder was created."),
  c('m2', "Run the exact same command again. Now it says success, changed false. The folder is already right, so Ansible did nothing. Remember this. It is the most important idea in Ansible."),
  c('m3', "The copy module works the same way. Content, and a destination. The first run says changed. The second run says success, because the file is already identical."),
  c('m4', "Ansible does not run commands. It describes a state, a folder that exists, a file with this content, and makes it true, only if needed."),
 ]),
 ('facts', [
  c('f1', "Facts. Every time Ansible connects, the setup module can collect facts about the host. The operating system, the version, memory, addresses."),
  c('f2', "Run it with a filter, to see only the distribution. Ubuntu, version twenty four oh four. Later, a playbook can use this to do different things on different systems."),
  c('f3', "In a playbook, these become variables. Ansible underscore distribution, for example."),
 ]),
 ('cmdshell', [
  c('x1', "One more thing that surprises beginners. Command, and shell."),
  c('x2', "The command module runs the program directly. It does not understand pipes. I send echo, a pipe, and translate. And it prints the text, as it is. The pipe was not used."),
  c('x3', "The shell module uses a shell. The same line prints H I in capitals. The pipe worked."),
  c('x4', "Use command by default. It is safer. Use shell only when you need pipes, or redirects. And always prefer a real module, like file or copy, because modules know whether anything changed."),
  c('x5', "Also notice, command says changed, every time. Ansible cannot know if a command changed anything. A module can."),
 ]),
 ('mist', [
  c('t1', "Five beginner mistakes."),
  c('t2', "Not testing S S H by hand first."),
  c('t3', "Using shell, when a module exists."),
  c('t4', "A wrong host pattern. Ansible only warns, no hosts matched, and does nothing."),
  c('t5', "Keeping private keys in the inventory file, or in Git."),
  c('t6', "Turning off host key checking on real servers."),
 ]),
 ('recap', [
  c('y1', "Summary. The control node runs Ansible. Managed hosts need only S S H and Python. The inventory lists hosts in groups, with variables. Ad hoc commands run one module, on a pattern of hosts. Modules describe a state, and report changed, only when they changed something."),
  c('y2', "Quick check."), c('y3', "What do you need on a managed host?"), c('y4', "What does changed false mean?"), c('y5', "When do you use shell, instead of command?"),
  c('y6', "Objectives one and two of M C thirty covered."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next, playbooks. Many tasks, in one file, with variables, handlers, and templates."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 'a3 a4 m1 m2 m3 x2 x3 i4 s3'.split(): EXTRA[_k] = 1.5
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "concepts": "Control node, managed hosts, inventory", "inventory": "The inventory", "ssh": "The SSH connection", "adhoc": "Your first ad hoc commands", "modules": "Modules and changed false", "facts": "Facts", "cmdshell": "command versus shell", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
