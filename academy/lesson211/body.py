SCENES = [
 ('hook', [
  c('h1', "Here is a story that happens every month. A developer pushes code to a public repository. Inside the code is an access key."),
  c('h2', "Within minutes, a bot finds it. And that key had full administrator rights. Now someone else is running servers in your account."),
  c('h3', "Two mistakes made that possible. Too much permission. And a secret stored in the wrong place."),
  c('h4', "Today you fix both. Least privilege, workload identities, and secrets. And you build them for real, in the AWS console."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. Lesson two eleven, in the Cloud Networking and Security domain. Objectives five and six."),
  c('p2', "First, access. Who may do what, and how an application proves who it is, without any password."),
  c('p3', "Then a real demo. A policy, a role, and a secret, all free. Then we delete everything."),
  c('p4', "Some pages are billable. For those we only look, and I say so plainly."),
 ]),
 ('iam', [
  c('i1', "Start with two questions. Who are you? And what are you allowed to do? Those are authentication, and authorization."),
  c('i2', "In A W S, I A M answers both. An identity is a user, or a role. A policy is the list of what that identity may do."),
  c('i3', "Every policy statement has four parts. Effect, allow or deny. Action, what is done. Resource, which thing it is done to. And optionally, a condition."),
  c('i4', "Least privilege means giving only the actions that are needed, on only the resources that are needed. Nothing more."),
  c('i5', "The opposite is a star. Action star, resource star, means everything, everywhere. That is how one leaked key becomes a disaster."),
 ]),
 ('polbuild', [
  c('b1', "Let us build a least privilege policy. In I A M, Policies, press Create policy. This is the Visual editor. First, choose a service."),
  c('b2', "I choose S three, and search for the action Get Object. I tick only that one. It means, download a file. Not upload, not delete, not list."),
  c('b3', "Now the resource. Choose Specific, not All. The yellow warning says the actions need an object resource A R N, so we add one."),
  c('b4', "An A R N is the full name of a thing in A W S. Here, the bucket is lab two eleven reports, and the star means any object inside it."),
  c('b5', "Switch to the J S O N view. This is the real policy. Effect Allow. Action, s three Get Object. Resource, that one bucket. Four lines that matter."),
  c('b6', "Name it policy lab two eleven read reports. The summary says, Limited, read, on one bucket. Press create."),
  c('b7', "Created. This is a customer managed policy. It is yours, you can edit it, and you can attach it to many roles."),
 ]),
 ('rolecon', [
  c('r1', "A policy does nothing alone. It must be attached to an identity. For an application, the right identity is a role."),
  c('r2', "A role has no password and no long term keys. Something assumes the role, and receives temporary credentials. They expire by themselves."),
  c('r3', "Every role has two policies. A trust policy says who may assume it. A permissions policy says what it may do. Do not mix them up."),
 ]),
 ('rolelive', [
  c('c1', "In Roles, press Create role. First, the trusted entity. The choices are an A W S service, another account, web identity, S A M L, or a custom trust policy. Our application runs on a server, so choose A W S service."),
  c('c2', "For the use case, I choose E C two. This means, an E C two server may assume this role."),
  c('c3', "Now permissions. Look at this list. Near the top is Administrator Access. It allows everything. It is tempting, and it is wrong. We do not tick it."),
  c('c4', "I search for lab two eleven, and tick our own policy. One policy, one bucket, one action."),
  c('c5', "Here is the trust policy that was generated. The action is S T S assume role. The principal is the service, e c two dot amazonaws dot com. Only E C two servers may use this role. Nobody can log in as it."),
  c('c6', "Role created. Name it role lab two eleven app. The list shows my other roles too, and this new one."),
  c('c7', "Open the role. The Permissions tab shows exactly one policy, ours. The summary also shows an instance profile. That is how an E C two server receives the role."),
 ]),
 ('wid', [
  c('w1', "This idea has a name. A workload identity. The application gets its identity from the platform it runs on, not from a file you paste in."),
  c('w2', "On A W S, an E C two role. In containers, a service account mapped to a role. On Azure, the same idea is called a managed identity."),
  c('w3', "The result. No access key in the code. No key in the repository. Nothing to leak, and nothing to rotate by hand."),
 ]),
 ('sec', [
  c('s1', "Now the second half. Secrets. A secret is a password, a token, or a database login. It must never sit in code, or in plain text configuration."),
  c('s2', "Instead, store it in a secret service. The application asks for it when it starts, and the service checks the role first."),
  c('s3', "Secrets are encrypted at rest, using a key from K M S, the Key Management Service. A W S offers three places to keep a secret."),
  c('s4', "Parameter Store is free, for standard parameters. Secrets Manager adds automatic rotation, and costs money per secret. A K M S customer key gives you full control, and also costs money."),
 ]),
 ('ssmlive', [
  c('m1', "Let us use Parameter Store for real. In Systems Manager, press Create parameter. We name it with a path, slash lab two eleven slash db dash password. Paths keep parameters organized."),
  c('m2', "The tier is Standard, which is free. The type, Secure String. Notice the note. For real database credentials, A W S recommends Secrets Manager, because of rotation. Today we use the free option to learn the idea."),
  c('m3', "Choosing Secure String shows the encryption key. It is alias slash a w s slash s s m, the free A W S managed key. For the value, I type a dummy text. Never a real password in a demo."),
  c('m4', "Press create. The parameter exists. The type is Secure String, the tier is Standard."),
  c('m5', "Open it. The value is hidden, shown as stars. Anyone with permission to read the parameter, and to use the key, may toggle show decrypted value."),
  c('m6', "Toggled. There is our dummy text. So encryption protects it at rest. And access to the value is controlled by I A M. That is least privilege again."),
 ]),
 ('billed', [
  c('k1', "Two more pages, look only, because they are billable. First, K M S. Create key. A symmetric key, to encrypt and decrypt. A customer managed key costs money every month, so we only look."),
  c('k2', "Second, Secrets Manager. Store a new secret. It can create database credentials, with automatic rotation. Each secret costs money, so we only look, and do not store anything."),
 ]),
 ('cleanup', [
  c('d1', "Now cleanup. Order matters. Delete the parameter. Then the role. Then the policy, because a policy attached to a role is harder to remove."),
 ]),
 ('cleanlive', [
  c('e1', "Open the parameter, and choose delete. Confirm."),
  c('e2', "The message says, your parameters were successfully deleted."),
  c('e3', "Now the role. Type the role name to confirm. This also removes the instance profile."),
  c('e4', "Role deleted. Back to the list."),
  c('e5', "Now the policy. It is customer managed, so it stays until you delete it. Type its name to confirm."),
  c('e6', "Policy deleted. A search for lab two eleven shows no matches. Nothing from this lesson is left."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes, in this lesson."),
  c('x2', "Attaching Administrator Access, because it makes the error go away."),
  c('x3', "Using star as the resource, instead of a specific name."),
  c('x4', "Putting an access key in code, instead of using a role."),
  c('x5', "Mixing up the trust policy, and the permissions policy."),
  c('x6', "Leaving a secret as plain text, instead of encrypting it."),
 ]),
 ('recap', [
  c('y1', "Summary. Least privilege means only the needed actions, on only the needed resources. Applications use roles, with temporary credentials, instead of keys. Secrets are kept in a secret service, encrypted, and access is controlled by I A M."),
  c('y2', "Quick check."), c('y3', "What are the four parts of a policy statement?"), c('y4', "Which policy says who may assume a role?"), c('y5', "Why use a role, instead of an access key in code?"),
  c('y6', "Objectives covered: M C twenty eight, objectives five and six."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next, how to troubleshoot. When D N S, routing, firewalls, or certificates break, where do you look first?"), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 'b1 b2 b3 b4 b5 b6 b7 c1 c2 c3 c4 c5 c6 c7 m1 m2 m3 m4 m5 m6 k1 k2 e1 e2 e3 e4 e5 e6'.split(): EXTRA[_k] = 1.2
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "iam": "Identity and permissions", "polbuild": "Demo: a least privilege policy", "rolecon": "Roles and trust", "rolelive": "Demo: create a role", "wid": "Workload identities", "sec": "Secrets and encryption", "ssmlive": "Demo: encrypted parameter", "billed": "Look only: KMS and Secrets Manager", "cleanup": "Cleanup", "cleanlive": "Demo: delete everything", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
