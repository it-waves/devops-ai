SCENES = [
 ('hook', [
  c('h1', "Imagine you give a new teammate the keys to your cloud account. All of them. They mean well. One wrong click, and the database is gone."),
  c('h2', "Now a second problem. A server sits wide open to the whole internet, because nobody drew a boundary around it."),
  c('h3', "Those are the two questions of this lesson. Who may do what? And who can reach what?"),
  c('h4', "The first is identity and access, I A M. The second is the cloud network, the V P C. You will see both in a real account, and you will learn the one rule behind each."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. The second lesson of the cloud fundamentals domain. Objectives four and five."),
  c('p2', "Four: identity and access. Users, groups, roles, and policies, and exactly how a permission is decided."),
  c('p3', "Five: cloud networks. The V P C, subnets, route tables, the internet gateway, and the firewalls called security groups."),
  c('p4', "Same promise as before. Everything is free to try. The two small things we create, a demo user and a demo firewall group, are deleted before we finish."),
 ]),
 ('domain', [
  c('d1', "The cloud fundamentals domain. Where we are."),
  c('d2', "Lesson 196: the models, regions, and building blocks. Done."),
  c('d3', "Lesson 197, today: who may do what, and how a cloud network is built."),
  c('d4', "Lesson 198: what it costs, how to tag and clean up, how to choose a service, and the mastery lab."),
 ]),
 ('iam', [
  c('i1', "Start with identity. Every request to the cloud comes from somebody, or something. We call that a principal."),
  c('i2', "A user is one person, or one program, with long-term credentials. A name, and a password or an access key."),
  c('i3', "A group is a collection of users. You give permissions to the group, and everyone inside inherits them. Developers, admins, auditors."),
  c('i4', "A role is different. It has no password. It is an identity that something else puts on, for a short time. A server can wear a role, so your code never needs a stored key."),
  c('i5', "And the permissions themselves live in policies. A policy is a document that says which actions are allowed, or denied, on which resources."),
  c('i6', "One more thing, about the very first login of an account, the root user. It can do anything. Protect it with M F A, and never use it for daily work."),
 ]),
 ('decide', [
  c('k1', "Now the most important idea in this lesson. How is a request decided? A W S asks three questions, in order."),
  c('k2', "First: is there an explicit deny, anywhere? If yes, stop. Denied. Nothing can override it."),
  c('k3', "Second: is there an allow that matches this action and this resource? If yes, allowed."),
  c('k4', "Third: if there is neither, the answer is no. Denied by default."),
  c('k5', "So everything starts closed. You open only what is needed. That is called least privilege. Deny, then allow, then default deny."),
 ]),
 ('policy', [
  c('y1', "Here is a real policy in the A W S console. I A M, then Policies, and a policy called Amazon S three Read Only Access. A W S wrote it and keeps it current, so it is called an A W S managed policy."),
  c('y2', "The summary view is friendly. Two services, S three and S three Object Lambda. Access level: list and read. Resource: all resources."),
  c('y3', "Now switch to the jay son view. This is the real document, and it is worth learning to read. Version is only the version of the policy language."),
  c('y4', "Statement is the list of rules. This policy has just one. Its effect is Allow."),
  c('y5', "Action is what may be done. S three colon Get star, S three colon List star, and Describe star. The star means anything that starts with Get, or List. Reading, never writing."),
  c('y6', "Resource is star, which means every bucket. A tighter policy would name one bucket. That is how you apply least privilege."),
  c('y7', "Effect, Action, Resource. Learn those three words, and you can read almost any policy."),
 ]),
 ('user', [
  c('u1', "Now we create a user. Not one of the real ones in this account. A throwaway, deleted at the end. I A M, Users, Create user."),
  c('u2', "A name: demo reader, one nine seven. And a choice about console access. We leave it off. This user is for the demo only, and cannot sign in to anything."),
  c('u3', "Step two: permissions. Three ways. Add the user to a group. Copy another user. Or attach a policy directly. The best practice is the first: groups. Each group here has a job, and its own policies."),
  c('u4', "For a quick demo we attach directly. Search for the policy by name, and tick it."),
  c('u5', "Review. The user name, no console password, and one permission: S three read only. Create user."),
  c('u6', "Done. The user exists. Look at the A R N, the unique name of this user across all of A W S. Console access: disabled. And one policy, attached directly."),
 ]),
 ('sim', [
  c('v1', "Does it work? We do not have to guess. The policy simulator asks A W S to test it. We choose the service, Amazon S three, and six actions."),
  c('v2', "Run the simulation. Get object: allowed. List all my buckets: allowed. Reading works."),
  c('v3', "Create bucket, delete bucket, delete object, put object: all denied. Read the reason. Implicitly denied: no matching statement. Nobody said no. Nobody said yes. And no statement means no."),
  c('v4', "That is deny by default, live. And the simulator is the safest way to test a policy before you give it to anyone."),
  c('v5', "Cleanup. Delete the user. A W S asks for written consent: type confirm. Delete user. The demo user is gone, and the account is exactly as we found it."),
 ]),
 ('roles', [
  c('o1', "One more identity, the role. Create role begins with one question: who will wear this role?"),
  c('o2', "An A W S service, like E C two or Lambda. Another A W S account. A web identity, for sign in with a social account. Or a company directory, through sam el."),
  c('o3', "The most common is the first. You make a role for E C two, attach a policy that lets it read one bucket, and give the role to a server. The server reads that bucket with no password, and no key stored anywhere. We stop here, since creating a role is not needed to understand it."),
  c('o4', "A rule of thumb. People get users, or better, single sign on. Programs running on A W S get roles."),
 ]),
 ('vpc', [
  c('n1', "Now the network. When you create a server, where does it live? In a V P C, a virtual private cloud. Your own private network inside the cloud, which nobody else shares."),
  c('n2', "A V P C has an address range, written as a cider block. For example, one seventy two dot thirty one dot zero dot zero, slash sixteen. That is about sixty five thousand private addresses."),
  c('n3', "You cut the V P C into subnets. A subnet is a smaller slice of the addresses, and it lives in exactly one availability zone. Remember zones from lesson 196? This is where they matter."),
  c('n4', "Traffic is steered by a route table. Each rule says: for this destination, send it to that target."),
  c('n5', "A subnet is public when its route table has a route to an internet gateway. Otherwise it is private. That is the whole difference. It is not a switch named public. It is a route."),
  c('n6', "Private subnets can still reach out, through a nat gateway. But a nat gateway is billed by the hour, so it is not part of our free demo."),
 ]),
 ('vlive', [
  c('w1', "Now the real one. The V P C console, under Your V P Cs. This account has one, named main V P C. It is the default V P C that every account starts with."),
  c('w2', "In the details: state available. The address range, one seventy two dot thirty one dot zero dot zero, slash sixteen. And the main route table."),
  c('w3', "The resource map draws it for you. On the left, the V P C. Then six subnets, one in each availability zone. They all use one route table, main R T. And that route table leads to an internet gateway."),
 ]),
 ('routes', [
  c('t1', "Open that route table. Two routes. This is the heart of a network."),
  c('t2', "The first: destination one seventy two dot thirty one dot zero dot zero, slash sixteen. Target: local. Anything inside the V P C stays inside. Every V P C has this route."),
  c('t3', "The second: destination zero dot zero dot zero dot zero, slash zero. That means every other address, the whole internet. Target: the internet gateway. That single route is what makes these subnets public."),
  c('t4', "Remove that second route, and the subnets become private. Same servers, one different line. We do not change it here. Look, and do not touch."),
 ]),
 ('layers', [
  c('g1', "Next: who may connect to a server? A request passes through layers. The internet gateway, the route table, then two firewalls."),
  c('g2', "A security group is attached to a server. It is stateful: if a request is allowed in, the reply goes out automatically. It has allow rules only. And by default, it allows nothing in."),
  c('g3', "A network A C L, a nack, is attached to a subnet. It is stateless: you must allow both directions. It can have deny rules too. The default one allows everything, so most people leave it alone, and do their work in security groups."),
 ]),
 ('sg', [
  c('z1', "Create one. E C two, Security groups, Create security group. A name, a description, and the V P C. We choose main V P C."),
  c('z2', "Inbound rules: the traffic coming in. We add one. Type: H T T P S, port four four three. Source: anywhere."),
  c('z3', "That means the whole world may open our web page over secure web. Notice the warning. Anywhere is right for a public website, and wrong for anything private, like S S H. For those, allow only your own address."),
  c('z4', "Outbound rules: by default, everything may go out. Create."),
  c('z5', "The group exists, with one inbound rule. Nothing is attached to it, so nothing is billed."),
  c('z6', "And the cleanup. Actions, delete security groups, delete. The list is back to what it was."),
 ]),
 ('mist', [
  c('x1', "Five mistakes beginners make."),
  c('x2', "Using the root user for daily work. Make a user, turn on M F A, and lock the root away."),
  c('x3', "Giving star on everything, because it is faster. Start with nothing, and add."),
  c('x4', "Opening S S H to the whole world. Allow your own address only."),
  c('x5', "Putting access keys into code. Use a role, so there is no key to leak."),
  c('x6', "Forgetting to clean up. A demo user or an open group is a risk, even when it costs nothing."),
 ]),
 ('recap', [
  c('f11', "Summary. Identity: users, groups, roles, and policies. Deny by default, and least privilege. And the network: the V P C, subnets, route tables, the internet gateway, and security groups."),
  c('f12', "Quick check."), c('f13', "What does deny by default mean?"), c('f14', "What makes a subnet public?"), c('f15', "Security group or network A C L: which is stateful, and attached to a server?"),
  c('f16', "Objectives covered: M C twenty five, objectives four and five."),
  c('f17', "Pause the video, and answer out loud."), c('f18', "Next: lesson 198. What the cloud costs, and the mastery lab."), c('f19', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'f17': 10.0}
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "domain": "The cloud domain", "iam": "Identity: users, groups, roles", "decide": "How a request is decided", "policy": "Live: reading a policy", "user": "Live: create a user", "sim": "Live: policy simulator and cleanup", "roles": "Roles", "vpc": "How a cloud network is built", "vlive": "Live: your VPC", "routes": "Live: the route table", "layers": "Security groups and network ACLs", "sg": "Live: a security group", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
