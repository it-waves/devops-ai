SCENES = [
 ('hook', [
  c('h1', "Your playbook works. But it keeps growing. Fifty tasks in one file, copied into every project, with a database password sitting in plain text."),
  c('h2', "This lesson fixes all three. Roles, to organize and reuse. Collections, to share. And Ansible Vault, to lock the secrets. Everything runs for real."),
 ]),
 ('plan', [
  c('p1', "Lesson two twenty one, the third lesson of the Ansible domain."),
  c('p2', "First, roles. What is inside one, and how a playbook uses it. Then collections, with a real one built and installed."),
  c('p3', "Then privilege escalation, which is how Ansible becomes root. And last, Ansible Vault. This covers objectives four and five of M C thirty."),
 ]),
 ('roles', [
  c('o1', "A role is a playbook, cut into standard folders. Same tasks, same template, same handler as last lesson. But each one in its own place."),
  c('o2', "One command makes the skeleton. Ansible dash galaxy, role init, and a name. It creates the folders for you."),
  c('o3', "Tasks, in main dot Y M L. Handlers, in main dot Y M L. Defaults, the variables you let people override. Templates, files, and vars. And meta, for the role's description."),
  c('o4', "Ansible knows these names. You never write an import line. Put a task in tasks main, and the role finds it."),
  c('o5', "Now the playbook becomes tiny. Hosts, servers. Roles, and the name, cloudcart. That is the whole file."),
  c('o6', "One more detail. Defaults are the weakest variables. So anyone using the role can change the port, and your role still works with no changes at all."),
 ]),
 ('rolerun', [
  c('r1', "Run it. The task names now begin with the role name, cloudcart, a colon, and the task. So the output tells you which role did what."),
  c('r2', "The folder already existed, so it says ok. The template changed the file, and the handler ran. Then run it again. Changed zero. A role is just as safe to repeat."),
  c('r3', "Now override a default. In the playbook I give the role a variable, app port, nine thousand ninety. Ansible changes two things on each host. The config file, and the handler."),
  c('r4', "Check the file on node one. Port nine thousand ninety. Same role, a different value, and no copy of the code."),
 ]),
 ('collections', [
  c('c1', "A collection is a bigger package. It can hold modules, roles, and plugins, shared under one name. The name has two parts. A namespace, a dot, and the collection."),
  c('c2', "You have been using one all along. Ansible dot builtin. It ships with Ansible, and every module in these lessons starts with it. The full name of a module is called its fully qualified name. Always use it. It never gets confused with another module of the same name."),
  c('c3', "Other collections come from Ansible Galaxy, or from your company. You list them in a file named requirements dot Y M L, and install them with one command."),
  c('c4', "Galaxy is a website. This workspace cannot reach it, so I cannot run that install for you. Instead, here is something just as real."),
 ]),
 ('colldemo', [
  c('d1', "I made a tiny collection of my own, named devops dot cloudcart, with one module called hello. I built it into a package, and installed it from that file. No internet needed."),
  c('d2', "Installed successfully. And the list command shows it, with its version."),
  c('d3', "Now call the module by its full name. Devops dot cloudcart dot hello. Node one answers, hello students, from devops dot cloudcart."),
  c('d4', "That is exactly how a company shares its own modules. Build once, install anywhere, and call it by its full name."),
 ]),
 ('become', [
  c('b1', "Privilege escalation. Most system tasks need root. But you log in as a normal user. So Ansible logs in as you, and then becomes root, only for the tasks that need it."),
  c('b2', "The keyword is become, set to true. You can put it on one task, or on the whole play. Become user picks someone other than root. And the method is sudo by default."),
  c('b3', "Here is a play with two tasks, which print the user name. Without become, node one. With become, root. That is the proof that it works."),
  c('b4', "On node two, it failed. Missing sudo password. Node two's account is not allowed to use sudo without a password, so Ansible stopped, at exactly that task. Look at the message. It tells you precisely what is wrong."),
  c('b5', "There are two fixes. Allow the account to use sudo on the host, which is the clean way. Or add dash capital K to the command, and Ansible asks you for the password."),
  c('b6', "I allowed it on node two, and ran again. Both hosts now show root. A real use. Writing a file in the etc folder, owned by root. Changed, and the listing shows root root."),
  c('b7', "Rule of thumb. Log in as a normal user. Use become only where you need it. Never log in as root."),
 ]),
 ('vault1', [
  c('v1', "Now the secrets. A database password cannot sit in a Git repository, in plain text. Ansible Vault encrypts it, with a password you choose."),
  c('v2', "I have a variables file, with one line, the database password. I run ansible dash vault, encrypt, with a password file. Now look at the file. It starts with a header, Ansible vault, and then only unreadable numbers. It is encrypted with A E S, two fifty six."),
  c('v3', "Ansible dash vault, view, and the password file, shows the content again. Without the password, nobody can see it. The file is safe to commit."),
  c('v4', "You can also create, edit, and change the password of a vault file. Same command, different word. And there is a smaller option. Encrypt string, which encrypts a single value, that you paste inside a normal file."),
 ]),
 ('vault2', [
  c('w1', "Now use it. A playbook loads the file with vars files, and writes the password to the app. Two details. The task has no underscore log, set to true, so the value never goes to the output. And the file is saved with permissions six hundred."),
  c('w2', "Run it with no password. It fails at once. Attempting to decrypt, but no vault secrets found."),
  c('w3', "Run it with the wrong password. Decryption failed. Both are safe failures. The playbook never starts guessing."),
  c('w4', "Run it with the right one. Changed. The debug line says, secret deployed, fourteen characters. It tells us the length, and never the value. And the file on the host belongs to node one, with permissions only for the owner."),
  c('w5', "Three habits. Keep the vault password file out of Git. Always use no log on tasks that handle secrets. And in a team, use a password manager, or a secrets service, instead of a password file on disk."),
 ]),
 ('mist', [
  c('u5', "Five beginner mistakes."),
  c('u6', "Committing the vault password file to Git."),
  c('u7', "Forgetting no log, so the secret appears in the output."),
  c('u8', "Putting become on everything, even tasks that do not need root."),
  c('u9', "Calling a module by its short name, when two collections have the same one."),
  c('u10', "Putting everything in one giant playbook, instead of roles."),
 ]),
 ('recap', [
  c('y1', "Summary. A role is a playbook in standard folders, and a playbook uses it with one line. Defaults can be overridden. A collection packages modules and roles, and you call them by their full name. Become runs a task as root, and the failure message tells you what to fix. Vault encrypts secrets, and needs a password to run."),
  c('y2', "Quick check."), c('y3', "Which folder holds the variables that users of a role can override?"), c('y4', "What does Missing sudo password mean?"), c('y5', "What happens when you run a vaulted playbook with no password?"),
  c('y6', "Objectives four and five of M C thirty covered."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next, idempotency, deploying a real Java application with Ansible, and diagnosing failures."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 'o3 o5 r3 c2 d3 b3 b4 b6 v2 w1 w4'.split(): EXTRA[_k] = 1.5
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "roles": "Roles", "rolerun": "Running a role", "collections": "Collections", "colldemo": "A real collection, built and installed", "become": "Privilege escalation: become", "vault1": "Ansible Vault: encrypt", "vault2": "Ansible Vault: use it", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
