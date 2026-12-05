SCENES = [
 ('hook', [
  c('h1', "Delete a password from your code, commit it, push it. Is it gone? It is not. Anyone can still find it, in seconds."),
  c('h2', "This lesson shows you why, with a real repository, and a real scanner. First, what counts as a secret at all."),
 ]),
 ('plan', [
  c('p1', "Lesson two twenty four, the first lesson of the Secrets and Configuration domain, M C thirty one."),
  c('p2', "First, four kinds of configuration. Public settings, credentials, tokens, and certificates. Then hardcoded secrets, and every path a secret leaks along."),
  c('p3', "Then a real demo. We commit a fake password, delete it, and still find it. And we catch it with a scanner. This covers objectives one and two."),
 ]),
 ('kinds', [
  c('k1', "Four kinds. Learn to tell them apart, because each one is handled differently."),
  c('k2', "Public configuration. The port, the log level, the application name. If someone sees it, nothing bad happens. It can stay in git, in plain text."),
  c('k3', "Credentials. A database password, or a user name and password pair. Whoever holds it, is you, to the database."),
  c('k4', "Tokens. An A P I token, or a cloud access key. Like a credential, but often short term, and scoped to a task. Still dangerous, until it expires."),
  c('k5', "Certificates. The public certificate is safe to share. The private key beside it is a secret. Never put the private key in git."),
 ]),
 ('test', [
  c('t1', "A simple test for any value. If a stranger saw it, could they do harm? If yes, it is a secret."),
  c('t2', "Public configuration goes in git, with the code. Secrets never do. They are injected at run time, from outside the code. The next lessons show how."),
  c('t3', "A hint. Names help. Words like password, token, key, and secret, in a variable name, mean stop and think."),
 ]),
 ('leak', [
  c('l1', "Here is the mistake, in a real file. The CloudCart config. Port, log level, fine. And then a database password, and an A P I token, written straight into the code."),
  c('l2', "Why do people do this? It works. It is quick. And nobody is watching. This is what we call a hardcoded secret."),
  c('l3', "Now the developer notices, and fixes it. Remove the two lines, take the password from the environment instead, and commit. The file is clean now."),
 ]),
 ('history', [
  c('g1', "Is it fixed? Search the current files for the password. Not found. That feels like success."),
  c('g2', "Now ask git. Git log, dash S, with the password. And there it is. Two commits. The first one added the password and the token. The second removed them. Both are still in the history."),
  c('g3', "Anyone who can clone the repository, can see the old commit. Deleting a secret from the latest version does not delete it from history. That is the most important fact of this lesson."),
 ]),
 ('paths', [
  c('w1', "Git history is one leak path. There are more."),
  c('w2', "Logs. An application prints its settings at start up, and the password is in the log file. Then the log goes to a shared search tool."),
  c('w3', "C I output. A pipeline echoes a variable for debugging, and the token is in the build log, for everyone with access."),
  c('w4', "Container images. A secret copied or baked into a layer is there for everyone who pulls the image. Later layers do not erase earlier ones."),
  c('w5', "And people. Screenshots, chat messages, tickets, and shared documents. Treat anything pasted in a chat as published."),
 ]),
 ('scan', [
  c('s1', "So how do we catch it, before it spreads? Use a scanner. This is detect dash secrets, a real open source tool. I run it on the first commit of our repository."),
  c('s2', "Three findings. A secret keyword on line four. A high entropy string, and a git hub token, on line five. It recognised the token, by its shape."),
  c('s3', "The second defence is a git ignore file. Local files such as dot env, and private keys, are listed there. Git status is clean, and git check dash ignore explains why."),
  c('s4', "And if someone tries to add the file anyway, git refuses, and says use dash f if you really want to. A useful speed bump."),
  c('s5', "The best place for a scanner is a pre commit hook, and in C I. Then a secret is stopped before it is pushed, not after."),
 ]),
 ('after', [
  c('a1', "And what if a secret does reach the repository? Rule one. Assume it is stolen. Removing it from history is not enough, because someone may already have a copy."),
  c('a2', "The fix is to revoke it, and issue a new one. We practise that in lesson two twenty seven. For now, remember the order. Revoke first, clean up second."),
 ]),
 ('mist', [
  c('u5', "Five beginner mistakes."),
  c('u6', "Hardcoding a password because it is only a test."),
  c('u7', "Thinking that a delete commit removes the secret."),
  c('u8', "Printing settings or tokens in logs and build output."),
  c('u9', "Committing private keys and dot env files."),
  c('u10', "Cleaning the history, but never revoking the secret."),
 ]),
 ('recap', [
  c('y1', "Summary. Four kinds of configuration. Secrets stay out of code. History keeps everything. Scan early, ignore local files, and if a secret leaks, revoke it first."),
  c('y2', "Quick check."), c('y3', "Which part of a certificate is a secret?"), c('y4', "Does a delete commit remove a password from git?"), c('y5', "Name two places, other than git, where secrets leak."),
  c('y6', "Objectives one and two of M C thirty one covered."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next, lesson two twenty five. Injecting secrets safely, and giving each machine only the access it needs."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 'k2 k5 t1 l3 g2 g3 w4 s2 s3 a1'.split(): EXTRA[_k] = 1.5
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "kinds": "Four kinds of configuration", "test": "The stranger test", "leak": "A hardcoded secret", "history": "Delete it: still in history", "paths": "Where secrets leak", "scan": "Catch it: scanner and gitignore", "after": "If it leaks: revoke first", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
