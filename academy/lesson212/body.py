SCENES = [
 ('hook', [
  c('h1', "Friday afternoon. The new website is deployed, and it will not load. Four people join the call, and each one has a different guess."),
  c('h2', "One says, it is D N S. One says, it is the firewall. One says, it is the certificate. And one says, just restart it. Nobody is checking. Everybody is guessing."),
  c('h3', "Guessing is slow. Checking is fast, if you check in the right order."),
  c('h4', "Today you learn that order, and you use it for real. Then you review a small deployment, and find what is exposed."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. Lesson two twelve, in the Cloud Networking and Security domain. Objectives seven and eight."),
  c('p2', "Seven is diagnosing problems. D N S, routing, firewalls, and certificates. Eight is reviewing a deployment, for exposure and mistakes."),
  c('p3', "Some demos run on my own machine, and are labelled local demo. The rest is the real A W S console. All free, and all deleted at the end."),
 ]),
 ('method', [
  c('m1', "A request takes a journey. If any step breaks, the page fails. So we check the steps in order, from the outside in."),
  c('m2', "Step one, D N S. Does the name turn into an I P address? The tools are dig, N S lookup, or curl."),
  c('m3', "Step two, routing. Is there a path from the client to that address? In A W S, that means the route table, and the internet gateway."),
  c('m4', "Step three, the firewall. Is the port allowed? In A W S, that means the security group, and the network A C L."),
  c('m5', "Step four, T L S. Is the certificate valid, trusted, and made for the right name? The tool is open S S L."),
  c('m6', "Step five, the application itself. Only after the first four are healthy do we open the app, and its logs."),
 ]),
 ('symptoms', [
  c('n1', "Learn to read the symptom, because the symptom points to the layer."),
  c('n2', "Could not resolve host, or name not found. That is D N S."),
  c('n3', "Connection refused. The address works, but nothing is listening on that port. Check the application, and the port number."),
  c('n4', "A timeout. Silence. A firewall, or a missing route, is dropping the traffic quietly. Check the security group, and the route table."),
  c('n5', "A certificate error. The connection works, but trust fails. That is T L S."),
 ]),
 ('dnsdemo', [
  c('o1', "Let us see real errors. This is a local demo, on my own machine, not A W S. I run curl against a website name that does not exist in D N S."),
  c('o2', "Error six. Could not resolve host. The name has no address. That is a D N S problem, and nothing after this step can work yet."),
  c('o3', "Now a name that works, but nothing is listening. Localhost, port eighty eighty. Error seven. Couldn't connect to server. This is refused. The address is fine, the application is not there."),
  c('o4', "I start a small web server, and tell curl which address the name uses. Now the page answers, with a heading, lab two twelve shop. One layer fixed, at a time."),
  c('o5', "A timeout is different, and I cannot fake it honestly on this machine. So we diagnose it in the real A W S console, next."),
 ]),
 ('vpclive', [
  c('v1', "Here is the real console. I created an empty V P C named V P C lab two twelve, with the range ten dot thirty dot zero dot zero slash sixteen. I never touch the V P C that was already in this account."),
  c('v2', "Open its route table. This is routing, step two. There is exactly one route. Ten dot thirty dot zero dot zero slash sixteen, target local. Local means, inside this V P C only."),
  c('v3', "There is no route to the internet. Anything outside the range has nowhere to go. A client would wait, and then time out."),
  c('v4', "The fix has three parts. First, an internet gateway. Press Create internet gateway, and name it I G W lab two twelve."),
  c('v5', "Created. But look at the state. Detached. A gateway that is not attached does nothing. That is the second common mistake."),
  c('v6', "Attach it to the V P C. Now the state is Attached, to V P C lab two twelve."),
  c('v7', "Still not enough. Open Edit routes, and press Add route. The destination is zero dot zero dot zero dot zero slash zero, which means, everywhere else. The target is the internet gateway."),
  c('v8', "Save. Now the table has two routes. The default route sends everything else to the gateway. Gateway, attachment, route. All three, or it still fails."),
 ]),
 ('fwlive', [
  c('f1', "Step three, the firewall. A security group is a firewall around a server. I create one named lab two twelve web S G. Check the V P C field. The form picks the old V P C by default, so I change it to V P C lab two twelve."),
  c('f2', "Here is a mistake you will see in real reviews. An inbound rule. Port twenty two, which is S S H, from anywhere. Zero dot zero dot zero dot zero slash zero. The console itself shows a warning."),
  c('f3', "Created. In the rule list, S S H, port twenty two, source zero dot zero dot zero dot zero slash zero. Anyone on the internet may try to log in. That is exposure."),
  c('f4', "The fix. Edit inbound rules. Remove the world, and enter our own range, ten dot thirty dot zero dot zero slash sixteen. In real life, this would be your office address."),
  c('f5', "Save. The rule now allows S S H only from inside our network, and the warning is gone. One small change, and the world is locked out."),
 ]),
 ('tlsdemo', [
  c('t1', "Step four, T L S. Another local demo. I made a self signed certificate for shop dot lab two twelve dot test, and I run a tiny secure server."),
  c('t2', "Curl says error sixty. Certificate problem, self signed certificate. We reached the server, but the certificate is not trusted."),
  c('t3', "Open S S L ess client shows the same. Verify error, self signed. But notice, it still negotiated T L S one point three, with a strong cipher. Encryption worked. Trust did not."),
  c('t4', "I tell curl to trust this one certificate. Now the page comes back. So the fix was trust, not the network."),
  c('t5', "Last one. The right certificate, but I ask for a different name, other dot lab two twelve dot test. Error sixty again. No alternative certificate subject name matches. The name must match the certificate."),
 ]),
 ('exposure', [
  c('e1', "Objective eight. Reviewing a deployment. You are not hunting bugs. You are hunting exposure. Ask, what can the internet reach, who has too much power, and where are the secrets?"),
  c('e2', "Doors. Is any port open to zero dot zero dot zero dot zero slash zero, other than eighty and four forty three? We just saw S S H."),
  c('e3', "Data. Is any storage bucket public? Is the data encrypted?"),
  c('e4', "Permissions. Does anything use Administrator Access, or a star on a resource? That was lesson two eleven."),
  c('e5', "Secrets. Is any password in code, or in plain text configuration?"),
  c('e6', "Visibility. Are logs switched on, so that you can see what happened?"),
 ]),
 ('s3live', [
  c('u1', "Let us check data. I create a temporary S three bucket. Look at Block Public Access. All four settings are on by default. Keep it that way."),
  c('u2', "On the Permissions tab, Block all public access says On. The console adds, public access is blocked. A public policy would be ignored. A reviewer confirms this is still on."),
 ]),
 ('look', [
  c('k1', "Two tools help reviewers, and we only talk about them. I A M Access Analyzer finds resources shared outside your account, such as a public bucket. On my console it returned an error today, so I show no page, and I do not pretend."),
  c('k2', "V P C Reachability Analyzer answers one question. Can this source reach that destination, and if not, which component blocks it? It charges for every analysis, so it is look only."),
 ]),
 ('cleanup', [
  c('d1', "Now cleanup. Order matters again. The bucket first. Then the security group. Then detach, and delete, the internet gateway. Then the V P C."),
  c('d2', "A gateway must be detached before it can be deleted. And a V P C cannot be deleted while things still depend on it."),
 ]),
 ('cleanlive', [
  c('z1', "Delete the bucket. Type its name to confirm. The banner says, successfully deleted bucket. My other buckets are untouched."),
  c('z2', "I deleted the security group, then detached and deleted the gateway, then the V P C. The list shows V P C lab two twelve deleting, and the original V P C, available, untouched. Nothing from this lesson is left."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes, in this lesson."),
  c('x2', "Creating an internet gateway, but never attaching it."),
  c('x3', "Attaching it, but forgetting the default route."),
  c('x4', "Opening S S H to the whole internet."),
  c('x5', "Using a certificate made for a different name."),
  c('x6', "Turning off Block Public Access, to make an error go away."),
 ]),
 ('recap', [
  c('y1', "Summary. Check in order. D N S, route, firewall, T L S, then the application. Read the symptom, because it points to the layer. And review every deployment for exposure. Doors, data, permissions, secrets, and logs."),
  c('y2', "Quick check."), c('y3', "Which error means, nothing is listening on the port?"), c('y4', "What three things does an internet gateway need, before a server can reach the internet?"), c('y5', "Why is S S H from zero dot zero dot zero dot zero slash zero a problem?"),
  c('y6', "Objectives covered: M C twenty eight, objectives seven and eight."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next, the mastery lab for this domain. You build a private, secured network, and prove that it works."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 'v1 v2 v3 v4 v5 v6 v7 v8 f1 f2 f3 f4 f5 u1 u2 z1 z2'.split(): EXTRA[_k] = 1.2
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "method": "The checking order", "symptoms": "Read the symptom", "dnsdemo": "Local demo: DNS and refused", "vpclive": "Demo: routing and gateway", "fwlive": "Demo: firewall exposure", "tlsdemo": "Local demo: TLS", "exposure": "Review for exposure", "s3live": "Demo: block public access", "look": "Look only: analyzers", "cleanup": "Cleanup", "cleanlive": "Demo: delete everything", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
