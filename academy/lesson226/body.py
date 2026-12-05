SCENES = [
 ('hook', [
  c('h1', "A password never changes. For three years. Everyone who ever saw it, still has it. Every old laptop, every old backup, every person who left the company."),
  c('h2', "This lesson fixes that. You will rotate a secret, revoke the old one, and keep a record of who touched it. Then we use a real secret store, in the real cloud console."),
 ]),
 ('plan', [
  c('p1', "Lesson two twenty six, the third lesson of the Secrets and Configuration domain, M C thirty one."),
  c('p2', "First, rotation, with a real run. Then revocation and an audit trail. Then encrypted files, and how to change their password."),
  c('p3', "Then a real secret store in the A W S console. And last, secrets in a C I pipeline. This covers objectives five and six."),
 ]),
 ('rotate', [
  c('r1', "Rotation means replacing a secret on a schedule, before anyone has to. If a secret leaks, rotation is what limits the damage. A stolen password that changes every month is worth much less."),
  c('r2', "Here is a small lab secret store. It keeps every secret as a numbered version, and it never prints the value, only a short fingerprint. I store the first secret. It is version one, and the app accepts it."),
  c('r3', "Now rotate. I store a new secret. That is version two. But watch the old one. It is still accepted, and the store says, grace window."),
  c('r4', "This is the safe way to rotate. Add the new secret first. Let every application switch over. Then, and only then, remove the old one. If you remove it first, everything breaks at once."),
 ]),
 ('revoke', [
  c('k1', "Revocation is the other half. Rotation is planned. Revocation is for the bad day, when you know a secret has leaked, and the old one must stop working now."),
  c('k2', "I retire the old versions. Now the old secret is rejected, with the reason, revoked. And a random guess is rejected too."),
  c('k3', "And look at the audit log. Every action is a line. Who did it, what they did, and a fingerprint of the secret. Never the secret itself. An audit trail answers the question, who touched what, and when."),
  c('k4', "A good rule. Rotate on a schedule. Revoke immediately on a leak. And always log, without logging the value."),
 ]),
 ('vault', [
  c('t1', "Secrets can also live in a file, as long as the file is encrypted. Ansible Vault does this, and it is a real tool. I encrypt a small file. Open it, and you see only encrypted text. Safe to keep in git."),
  c('t2', "Rotating the vault password is one command, re key. It decrypts with the old password, and encrypts again with the new one."),
  c('t3', "Now test. The old password fails. Decryption failed. The new password works. Same secret, new key."),
  c('t4', "Notice the limit. The file is safe, but the vault password is now the secret. Someone has to hold it. That is why teams move to a proper secret store."),
 ]),
 ('store', [
  c('s1', "A secret store keeps secrets in one place, encrypted, with access control and history. Here is a real one. In the A W S console, open Systems Manager, then Parameter Store. Standard parameters are free."),
  c('s2', "Choose create parameter. Give it a path, like a folder. Slash cloudcart, slash lab, slash D B password. Keep the standard tier."),
  c('s3', "The type matters. Choose Secure String. This encrypts the value with a K M S key. A plain String would store it as readable text."),
  c('s4', "Type the value. This is a fake lab value. Create the parameter, and it appears in the list."),
  c('s5', "Open it. The value is hidden by default. And there is a version number. Version one."),
  c('s6', "Now rotate, the store way. Choose edit, and type a new value. Save. The store makes version two, and keeps the old one."),
  c('s7', "The history tab shows both versions, with who changed them and when. That is versioning and an audit trail, built in."),
  c('s8', "Your application never holds the password in its code. At start up, it asks the store for the value, using its own identity. And the scoped policy from the last lesson decides which single parameter it may fetch."),
  c('s9', "Cleanup. Delete the parameter, and confirm. Always delete lab resources when you finish. Nothing is left behind."),
 ]),
 ('ci', [
  c('g1', "A C I pipeline needs secrets too. Git Hub Actions has a store for this. In the repository settings, open Secrets and variables, then Actions. You add a name and a value, and it is encrypted."),
  c('g2', "The workflow refers to it by name. This is an example, and it is not run in this lesson. The secret becomes an environment variable for that one step."),
  c('g3', "Git Hub masks the value in the logs, and shows stars instead. But masking is not a guarantee. A script can still change or encode the value, and bypass the mask. So never print secrets."),
  c('g4', "For production, use an environment secret, with required reviewers. Then a deployment waits for a human to approve. Also, pull requests from forks do not receive secrets. That is on purpose."),
 ]),
 ('mist', [
  c('u5', "Five beginner mistakes."),
  c('u6', "Rotating by deleting the old secret first."),
  c('u7', "Logging the secret value in the audit log."),
  c('u8', "Never rotating, because it might break something."),
  c('u9', "Storing secrets as plain String parameters."),
  c('u10', "Leaving lab resources running after the lesson."),
 ]),
 ('recap', [
  c('y1', "Summary. Rotate on a schedule, new first, then retire the old. Revoke at once on a leak. Log every action, without the value. Keep secrets in a store with versions and access control. And inject them into C I by name, and never print them."),
  c('y2', "Quick check."), c('y3', "Why add the new secret before removing the old one?"), c('y4', "What should an audit log contain, and what should it never contain?"), c('y5', "Which parameter type encrypts the value?"),
  c('y6', "Objectives five and six of M C thirty one covered."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next, lesson two twenty seven. Certificates, safe configuration changes, and recovering from a leaked secret."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 'r2 r3 k2 t1 t3 s4 s6 s9'.split(): EXTRA[_k] = 1.5
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "rotate": "Rotation: a real run", "revoke": "Revocation and audit trail", "vault": "Encrypted files and re-keying", "store": "A real secret store: AWS Parameter Store", "ci": "Secrets in a CI pipeline", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
