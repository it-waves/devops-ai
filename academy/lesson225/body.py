SCENES = [
 ('hook', [
  c('h1', "Your code needs a database password. Where does it come from? Not from the code. Not from git. It has to arrive from outside, at the moment the program starts."),
  c('h2', "This lesson shows how, with real runs. And then the second half of the problem. Even a safe secret is dangerous, if the wrong program can use it."),
 ]),
 ('plan', [
  c('p1', "Lesson two twenty five, the second lesson of the Secrets and Configuration domain, M C thirty one."),
  c('p2', "First, configuration that changes per environment, and the environment variable pattern. Then a real run, with and without the secret. Then files, and permissions."),
  c('p3', "Then least privilege, and scoped machine identities. This covers objectives three and four."),
 ]),
 ('config', [
  c('c1', "One program, many environments. Your laptop, a test server, and production. The code is the same. The settings are not. The port, the database address, the password."),
  c('c2', "The rule is simple. Keep configuration out of the code. Code is the same everywhere, and the environment supplies the values. Developers call this the twelve factor way."),
  c('c3', "The simplest carrier is an environment variable. The program asks the environment for a name, and the platform decides the value."),
 ]),
 ('inject', [
  c('i1', "Here is a small CloudCart start up script. It takes the port from the environment, with a default of eight thousand eighty. And it requires the database password."),
  c('i2', "Run it with no password set. It stops, with a clear error. D B password is not set. This is good. A program that fails loudly is better than one that runs with a bad default."),
  c('i3', "Now supply the values, on the same command line. Port nine thousand ninety, and a lab password. It starts on the port we chose, and it knows the password, sixteen characters. Same code, different environment."),
  c('i4', "On a real platform, something else sets these. A systemd service, a container setting, a Kubernetes secret, or a C I variable. The pattern is always the same. Outside in, at start up."),
 ]),
 ('visible', [
  c('v1', "But how you pass a secret matters. Watch what other users can see. The process list shows the command line of every program."),
  c('v2', "I start a program with the password as an argument. Now look at the process list. There it is, in plain text, for everyone on the machine. Never pass a secret as a command line argument."),
  c('v3', "Now the same secret, as an environment variable. The process list shows the program, and nothing else. The secret is not on the command line."),
  c('v4', "Environment variables are better, but not perfect. They are inherited by child processes, and they show up in crash dumps and debug output. So never print the whole environment."),
 ]),
 ('files', [
  c('f1', "The other common carrier is a file. Many platforms mount a secret as a file, and the program opens it."),
  c('f2', "Look at the permissions. The owner can open and change it. Nobody else has any access."),
  c('f3', "Test it, as another user. With open permissions, another account prints the password. That is a leak, inside one machine. Now restrict the file and the folder. The same user gets, permission denied."),
  c('f4', "That is least privilege in its smallest form. Not who the secret is for, but who can touch it."),
 ]),
 ('identity', [
  c('n1', "Now the bigger picture. Who is allowed to use a secret? Every program that runs in your system is an identity. A machine identity. A service account, or a cloud role."),
  c('n2', "The mistake is one powerful identity, shared by everything. If any one application is attacked, the attacker holds the keys to everything."),
  c('n3', "Least privilege means the opposite. One identity per application. And each identity may do only what its job needs."),
 ]),
 ('scoped', [
  c('s1', "Here is what a scoped policy looks like. This is an example, written for a cloud secret store. It is not run in this lesson."),
  c('s2', "One action, get parameter. One resource, the CloudCart production database password. Nothing else. The application can fetch that one value. It cannot list, change, or delete."),
  c('s3', "Compare that with a wildcard. Every action, on every resource. It works on the first day, and it is a disaster on the day of an attack."),
  c('s4', "A good habit. Start with nothing. Add one permission at a time, when an error tells you it is needed. And give identities a short life where you can."),
 ]),
 ('mist', [
  c('u5', "Five beginner mistakes."),
  c('u6', "Passing a password as a command line argument."),
  c('u7', "Printing the whole environment, for debugging."),
  c('u8', "Secret files readable by everyone."),
  c('u9', "One shared identity, with wildcard permissions."),
  c('u10', "A default password in the code, so it always starts."),
 ]),
 ('recap', [
  c('y1', "Summary. Keep configuration out of code. Inject secrets at start up, with environment variables or files. Never on the command line. Lock the permissions. And give each application its own identity, with the least access it needs."),
  c('y2', "Quick check."), c('y3', "Why is a command line argument a bad way to pass a secret?"), c('y4', "What does a scoped policy name?"), c('y5', "Why should a program fail when the secret is missing?"),
  c('y6', "Objectives three and four of M C thirty one covered."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next, lesson two twenty six. Rotation, revocation, audit trails, and a real secret store."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 'c2 i2 i3 v2 f3 n3 s2 s3'.split(): EXTRA[_k] = 1.5
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "config": "Configuration per environment", "inject": "Inject secrets: a real run", "visible": "What other users can see", "files": "Secret files and permissions", "identity": "Machine identities", "scoped": "Least privilege: a scoped policy", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
