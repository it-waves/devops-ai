SCENES = [
 ('hook', [
  c('h1', "You built a server. Now how do people reach it? Not by an I P address. By a name, over a secure connection, and without one server taking all the traffic."),
  c('h2', "That needs three things. A load balancer, to share the work. D N S, to give the site a name. And a T L S certificate, for the padlock."),
  c('h3', "And then we move your application into a container, and store the image in a registry. This is lesson two hundred one."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. Objectives five and six of the A W S domain."),
  c('p2', "Five: reaching your application. The application load balancer, Route fifty three for D N S, and certificates from A C M."),
  c('p3', "Six: containers. The E C R registry, and how an image gets from your laptop to a running service."),
  c('p4', "As before, we use the real console, and we only look. Nothing is created, and nothing costs money."),
 ]),
 ('alb', [
  c('a1', "First, the load balancer. It is the front door of your application."),
  c('a2', "Users connect to one address. The load balancer spreads their requests across several servers, in different availability zones."),
  c('a3', "It also checks health. A server that stops answering is taken out of rotation, and users never notice."),
  c('a4', "Three parts to remember. A listener, which waits on a port, like four four three. A target group, which is the list of servers. And rules, which say which requests go where."),
 ]),
 ('elb', [
  c('l1', "Now the real console. This is the page where you choose a load balancer type."),
  c('l2', "The Application Load Balancer. It understands H T T P and H T T P S, and can route by path or host name. This is the one for web applications and containers."),
  c('l3', "The Network Load Balancer. It works at the connection level, for T C P and U D P, and for very high speed."),
  c('l4', "The Gateway Load Balancer, for security appliances. Most of the time, you will choose the first one."),
  c('l5', "Press Create under the Application Load Balancer, to start. We will not do that today."),
 ]),
 ('dns', [
  c('d1', "Next, the name. D N S turns a name, like shop dot example dot com, into an address."),
  c('d2', "In A W S, this service is Route fifty three. You keep your names in a hosted zone. It is a container for all the records of one domain."),
  c('d3', "Three records to know. An A record points a name to an address. An alias record points a name to an A W S resource, like your load balancer, and it is free. And a C name points one name to another name."),
  c('d4', "The T T L, time to live, says how long others may remember the answer. Short while you are changing things, longer once it is stable."),
 ]),
 ('route53', [
  c('z1', "Here is the real create hosted zone page."),
  c('z2', "You type the domain name here. Then the type. A public hosted zone answers the whole internet. A private one answers only inside a V P C."),
  c('z3', "Below, the tier. Standard is the normal choice. Advanced adds extra protection against risky changes."),
  c('z4', "A hosted zone costs a small monthly fee, so we do not create one. We only read the page."),
 ]),
 ('tls', [
  c('t1', "Now the padlock. T L S encrypts the traffic between the user and your site, and it proves that the site is the one it claims to be."),
  c('t2', "It uses a certificate. In A W S, A C M, the Certificate Manager, issues public certificates for free, and renews them for you."),
  c('t3', "To get one, you prove that you own the domain. The easiest way is a D N S record, which A C M can even add for you in Route fifty three."),
  c('t4', "Then you attach the certificate to the H T T P S listener on the load balancer. Port four four three, with the certificate. And port eighty redirects to it."),
 ]),
 ('acm', [
  c('m1', "Here is the real request certificate page."),
  c('m2', "Request a public certificate. That is the free one, trusted by browsers."),
  c('m3', "The private option is greyed out. It needs a private certificate authority, which costs money. For most sites, public is right."),
  c('m4', "Press Next, then enter your domain, and choose D N S validation. We stop here."),
 ]),
 ('ecr', [
  c('e1', "Now, containers. A container image holds your application and everything it needs. It runs the same on any machine."),
  c('e2', "But the image has to live somewhere. That place is a registry. In A W S, it is E C R, the Elastic Container Registry."),
  c('e3', "The steps are always the same. Build the image. Log in to the registry. Tag the image with the repository address. And push it."),
  c('e4', "Then a service, like E C S, pulls that image, and runs it, behind your load balancer. That is the whole path, from code to users."),
 ]),
 ('ecrlive', [
  c('c1', "Here is the real create repository page."),
  c('c2', "First, the name. Notice the address in front. It is your registry address, with your account hidden in this video."),
  c('c3', "Then tag mutability. Mutable means a tag can be overwritten. Immutable means a tag, like version one point two, can never be changed. Immutable is safer for production."),
  c('c4', "Below, encryption. Images are encrypted at rest by default, and the page warns you that this cannot be changed later."),
  c('c5', "Scroll further, and you will also find image scanning, to look for known vulnerabilities. Turn it on. We do not create the repository today."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes, in this lesson."),
  c('x2', "Pointing D N S at a server address, instead of the load balancer. Addresses change."),
  c('x3', "Serving a site without H T T P S. Use a certificate, and redirect port eighty."),
  c('x4', "Using the latest tag in production. Use a fixed version, and make tags immutable."),
  c('x5', "Never scanning images. Turn scanning on."),
  c('x6', "Leaving a load balancer running. It bills by the hour, even with no traffic."),
 ]),
 ('recap', [
  c('r1', "Summary. The load balancer shares traffic and checks health, with listeners, target groups, and rules. Route fifty three names your site, with alias records to the load balancer. A C M gives free certificates for H T T P S. E C R stores your container images, and a service pulls them to run."),
  c('r2', "Quick check."), c('r3', "What does a target group hold?"), c('r4', "Why use an alias record?"), c('r5', "Why make image tags immutable?"),
  c('r6', "Objectives covered: M C twenty six, objectives five and six."),
  c('r7', "Pause the video, and answer out loud."), c('r8', "Next: lesson 202. Watching, logging, and protecting secrets."), c('r9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'r7': 10.0, 'l2': 1.2, 'l3': 1.2, 'l4': 1.2, 'z2': 1.2, 'z3': 1.2, 'z4': 1.2, 'm2': 1.2, 'm3': 1.2, 'c2': 1.2, 'c3': 1.2, 'c4': 1.2, 'c5': 1.2}
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "alb": "The load balancer", "elb": "Live: choosing a type", "dns": "DNS and Route 53", "route53": "Live: hosted zone", "tls": "TLS certificates", "acm": "Live: request a certificate", "ecr": "Containers and ECR", "ecrlive": "Live: create repository", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
