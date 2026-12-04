SCENES = [
 ('hook', [
  c('h1', "Your website is online. Is it safe? Look at the little padlock in the browser."),
  c('h2', "That padlock is T L S. It keeps every visitor's traffic private, and proves the site is really yours."),
  c('h3', "But there is a second question. Your servers talk to other cloud services all day. Does that traffic have to cross the public internet?"),
  c('h4', "Today you learn both. Safe ingress, and private service to service access. And you build the private part for real, in the AWS console."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. Lesson two ten, in the Cloud Networking and Security domain. Objectives three and four."),
  c('p2', "First, ingress. Load balancers, T L S certificates, and how a visitor reaches your app safely."),
  c('p3', "Then a real demo. A V P C, an S three gateway endpoint, and a route table. All free."),
  c('p4', "Some pages are billable, or need a domain you own. For those we only look, and I say so plainly. Then we delete everything."),
 ]),
 ('ing', [
  c('i1', "Ingress means traffic coming in. A visitor types your address, and the request must reach the right server."),
  c('i2', "You do not point visitors at one server. You put a load balancer in front. It accepts the connection, and spreads requests across healthy servers."),
  c('i3', "If a server fails its health check, the load balancer stops sending it traffic. So visitors never notice."),
  c('i4', "The load balancer is also the right place to end T L S. One place, one certificate, one security setting."),
 ]),
 ('albtypes', [
  c('a1', "Here is the real AWS page, Compare and select load balancer type. Four choices."),
  c('a2', "The Application Load Balancer works with H T T P and H T T P S. It reads each request, so it can route by path or host name. For a website or an A P I, this is your default."),
  c('a3', "The Network Load Balancer works at the connection level. T C P, U D P, and T L S. It is built for very high speed and fixed I P addresses."),
  c('a4', "The Gateway Load Balancer is for firewall appliances. We will not use it today. A load balancer is billable, so on this page we only look."),
 ]),
 ('alblive', [
  c('l1', "Here is the Create Application Load Balancer form. Further down, the security group. A security group is the firewall for the load balancer. It must allow the port your visitors use."),
  c('l2', "Then, listeners and routing. A listener checks for connections on one port. By default, it is H T T P on port eighty, and it forwards to a target group, your servers."),
  c('l3', "Plain H T T P is not encrypted. So for a real site, you add an H T T P S listener on port four four three. Better still, make the port eighty listener redirect to H T T P S. Notice the redirect option right here."),
  c('l4', "Now the secure listener settings. First, the security policy. It decides which T L S versions and ciphers are allowed. Choose the recommended one, which includes T L S one point three."),
  c('l5', "Next, the server certificate. You choose it from A C M, from I A M, or import one. A C M is the easy path."),
  c('l6', "At the bottom, mutual T L S. That makes the client prove who it is, too. Leave it off for a public website. It is for service to service trust. I stop here. We do not create this load balancer."),
 ]),
 ('tls', [
  c('t1', "Let us understand the certificate. When a browser connects, the server shows a certificate. It says, I am this name, and it is signed by a certificate authority."),
  c('t2', "The browser checks three things. Is the name correct? Is the date still valid? And is it signed by an authority I already trust?"),
  c('t3', "If any check fails, you see a warning. The classic mistake is a self signed certificate. The server signed its own certificate, so nobody else trusts it."),
 ]),
 ('tlsdemo', [
  c('o1', "Let us see this with a real tool. This demo runs on my own machine, with a certificate I made. It is a local demo, not an AWS page."),
  c('o2', "First, open the certificate. The subject and the issuer are the same name. That is what self signed means. Below are the valid dates, and the allowed name, shop dot lab two ten dot test."),
  c('o3', "Now connect with open S S L. The tool reports, verify error, self signed certificate. The connection still uses T L S one point three, but the trust check fails."),
  c('o4', "Now tell the tool to trust that certificate, and to check the host name. The result is Verification O K, return code zero. So the encryption was never the problem. Trust was."),
 ]),
 ('acm', [
  c('m1', "In AWS, certificates come from A C M, the Certificate Manager. Here is the real Request certificate page."),
  c('m2', "Choose a public certificate. It is trusted by browsers. Then you type the domain name you own."),
  c('m3', "Validation proves you own the domain. Choose D N S validation. You add one record, and A C M renews the certificate for you. Email validation is deprecated."),
  c('m4', "I do not own a domain for this lab, and a request would be pointless. So this page is look only."),
 ]),
 ('priv', [
  c('q1', "Now the second half. Private access. Your servers call other services. Like S three, for files."),
  c('q2', "By default, that call goes to a public address. From a private subnet, it needs a N A T gateway, which costs money. And it travels over the public internet."),
  c('q3', "A V P C endpoint fixes this. It is a private door from your network to the service. The traffic stays on the AWS network."),
  c('q4', "There are two kinds. A gateway endpoint, for S three and Dynamo D B. It is free, and works through a route. And an interface endpoint, for most other services. It places a private address in your subnet, and it is billable."),
  c('q5', "Interface endpoints use a feature named Private Link. It also lets you reach another team's service privately."),
 ]),
 ('vpclive', [
  c('v1', "Now build it. In the V P C console, press Create V P C. I choose V P C only, and name it V P C lab two ten."),
  c('v2', "The address range is ten dot twenty dot zero dot zero slash sixteen. I chose a range that does not overlap my other network."),
  c('v3', "It is created. The state is Available. A V P C with no subnets costs nothing. Notice the main route table, and the empty subnet list."),
 ]),
 ('eplive', [
  c('e1', "Now the endpoint. In Endpoints, press Create endpoint. The type is A W S services. The other types are Private Link partner services, Marketplace, and more."),
  c('e2', "I filter for S three. Look at the Type column. The same name appears twice. One is Gateway, and one is Interface. We want Gateway, the free one."),
  c('e3', "Created. The type is Gateway, the status is Available, and the service is com dot amazonaws dot us east one dot S three."),
 ]),
 ('rtlive', [
  c('r1', "A gateway endpoint works through a route table. So we create a route table for our private subnets. Name, and V P C. Press create."),
  c('r2', "The new route table has only the local route. Now we attach the endpoint. Back on the endpoint, press Manage route tables, and tick our route table. Subnets that use it will be able to reach the endpoint."),
  c('r3', "Press modify. Now open the route table. A new route appeared. The destination is a prefix list. That is the list of S three addresses. The target is our endpoint. So S three traffic now takes the private door."),
  c('r4', "The second route is local, for traffic inside the V P C. Any subnet that uses this route table reaches S three privately, with no internet and no N A T."),
 ]),
 ('cleanup', [
  c('k1', "Now cleanup. Delete the endpoint first, then the V P C. Deleting the V P C also removes its route table."),
 ]),
 ('cleanlive', [
  c('d1', "Select the endpoint and choose delete. Type the word delete to confirm."),
  c('d2', "It is gone. The list says, no endpoint found."),
  c('d3', "Now the V P C. The dialog lists the route table that will also be deleted. Type delete."),
  c('d4', "Back on the list. Only my own existing network remains. Nothing from this lesson is left to bill."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes, in this lesson."),
  c('x2', "Serving a site over plain H T T P, with no redirect to H T T P S."),
  c('x3', "Using a self signed certificate on a public site."),
  c('x4', "Letting a certificate expire, instead of using A C M with automatic renewal."),
  c('x5', "Paying for a N A T gateway, when a free S three gateway endpoint would do."),
  c('x6', "Creating the endpoint, and forgetting to attach it to the route table."),
 ]),
 ('recap', [
  c('y1', "Summary. A load balancer is the front door. Terminate T L S there, with a certificate from A C M. Gateway endpoints give private, free access to S three, through a route table. Interface endpoints use Private Link, and are billable."),
  c('y2', "Quick check."), c('y3', "What does a browser check on a certificate?"), c('y4', "Which endpoint type is free, gateway or interface?"), c('y5', "Why does the endpoint need a route table?"),
  c('y6', "Objectives covered: M C twenty eight, objectives three and four."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next, least privilege access and secrets. Who may do what, and how to keep the keys safe."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 'l1 l2 l3 l4 l5 l6 m1 m2 m3 m4 v1 v2 v3 e1 e2 e3 r1 r2 r3 r4 d1 d2 d3 d4 a1 a2 a3 a4 o1 o2 o3 o4'.split(): EXTRA[_k] = 1.2
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "ing": "Ingress and load balancers", "albtypes": "Look only: load balancer types", "alblive": "Look only: listeners and TLS", "tls": "How certificates work", "tlsdemo": "Local demo: inspect a certificate", "acm": "Look only: ACM certificates", "priv": "Private access", "vpclive": "Demo: create a VPC", "eplive": "Demo: S3 gateway endpoint", "rtlive": "Demo: route table", "cleanup": "Cleanup", "cleanlive": "Demo: delete everything", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
