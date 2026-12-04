SCENES = [
 ('hook', [
  c('h1', "You have learned the pieces. Routes, firewalls, private access, permissions, and how to diagnose a failure. Now comes the part that matters most."),
  c('h2', "Someone hands you a small network, and says, it is broken, and it is exposed. Fix it, and prove that you fixed it."),
  c('h3', "That is the mastery lab for this domain. Five faults, one score, and a clean finish."),
  c('h4', "By the end, you will have evidence that you can do this, not just watch it."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. Lesson two thirteen, the last lesson of the Cloud Networking and Security domain."),
  c('p2', "I show you where to find the lab, what it builds, and how it scores you."),
  c('p3', "Then each of the five faults, where to look, and the fix. Then the evidence you keep, and the cleanup."),
  c('p4', "One honest note first. The lab scripts have been tested on a local emulator only, not on real A W S. I will show you exactly what that means, later in the lesson."),
 ]),
 ('scenario', [
  c('s1', "The scenario. A teammate built a small network in a hurry. It has five faults, and each one comes from a lesson in this domain."),
  c('s2', "Fault one is routing. The public route table has no route to the internet gateway. That was lesson two oh nine."),
  c('s3', "Fault two is the firewall. S S H is open to the whole world, and there is no secure web rule. Lessons two oh nine and two twelve."),
  c('s4', "Fault three is exposure. The storage bucket has Block Public Access switched off. Lesson two twelve."),
  c('s5', "Fault four is permissions. The application role may do everything in S three, on everything. Lesson two eleven."),
  c('s6', "Fault five is private access. Traffic to S three still leaves through the internet, because there is no gateway endpoint. Lesson two ten."),
 ]),
 ('getlab', [
  c('g1', "Where is the lab? Everything is kept in one folder of our public repository, so you never have to hunt for files."),
  c('g2', "The repository is called devops dash A I, under the account it dash waves. Open the branch named work, then academy, then lab, then lab two thirteen."),
  c('g3', "Inside are four files. A readme with the steps and hints. A setup script that builds the broken network. A check script that scores you. And a clean script that deletes everything."),
  c('g4', "The easiest place to run it is A W S CloudShell, the terminal icon in your console. It is already signed in. Download the three scripts with one curl command, and make them executable."),
  c('g5', "Everything the lab creates is free. No server is launched. Every resource name starts with lab two thirteen, so nothing can be confused with your own work."),
 ]),
 ('runsetup', [
  c('u1', "Let us run it. This is a local demo, on an emulator on my own machine, not real A W S. The commands and the messages are the real scripts."),
  c('u2', "First, the setup script. It builds a V P C, a subnet, an internet gateway, a route table, a security group, a bucket, and a role. And it tells you, on purpose, what is wrong."),
  c('u3', "Now the check script. Five lines, five fails. The result is zero of five. This is your starting point, and every line tells you what is expected."),
  c('u4', "Notice the style. The check does not tell you how to fix it. It tells you the goal. Finding the way is your job."),
 ]),
 ('fix1', [
  c('a1', "Fault one, routing. Symptom, traffic from the subnet cannot reach the internet. It would time out."),
  c('a2', "Where to look. Open the route table, and read its routes. Remember lesson two twelve. A gateway needs three things, the gateway, the attachment, and the default route."),
  c('a3', "The gateway is attached, but the default route is missing. Add a route, destination zero dot zero dot zero dot zero slash zero, target the internet gateway."),
  c('a4', "Run the check. Line one turns to pass. Change one thing, then test, always."),
 ]),
 ('fix2', [
  c('b1', "Fault two, the firewall. The security group allows S S H from the whole world, and has no rule for secure web traffic."),
  c('b2', "Where to look. The security group, inbound rules. Read each source. Zero dot zero dot zero dot zero slash zero on port twenty two is the mistake."),
  c('b3', "Two changes. Remove the S S H rule for the world. Then allow port four forty three, from anywhere, because a public website needs it."),
  c('b4', "Notice what we did not do. We did not open everything. We fixed exactly what the goal asked."),
 ]),
 ('fix3', [
  c('c1', "Fault three, exposure. The bucket has no Block Public Access. One wrong policy, or one wrong setting, and its files are public."),
  c('c2', "Where to look. The bucket, then the Permissions tab, then Block Public Access."),
  c('c3', "Switch on all four settings. They block new public A C Els, ignore existing public A C Els, block public bucket policies, and restrict public buckets."),
  c('c4', "A reviewer's rule. If a bucket must be public, that is a decision with a reason, written down. Never a side effect."),
 ]),
 ('fix4', [
  c('d1', "Fault four, permissions. The role may do everything in S three, on every bucket. This is the classic shortcut, and the classic breach."),
  c('d2', "Where to look. The role, then its policy. A star in the action, and a star in the resource, are both red flags."),
  c('d3', "Replace it. One action only, S three get object. One resource only, the lab bucket, with slash star after its name. That is least privilege, from lesson two eleven."),
  c('d4', "Test it, if you like, in the I A M policy simulator, from lesson two oh three. It proves the change without touching anything."),
 ]),
 ('fix5', [
  c('f1', "Fault five, private access. The network has no gateway endpoint for S three."),
  c('f2', "That means traffic from your subnet to S three leaves toward the public internet, when it could stay on A W S's private network. A gateway endpoint is free, and it also lets you restrict access later."),
  c('f3', "Where to look. The V P C, then Endpoints. Create one for S three, of type gateway, and attach it to the public route table."),
  c('f4', "That was lesson two ten. And this is the check that surprises people, because nothing is broken. The fault is a missed improvement."),
 ]),
 ('rerun', [
  c('r1', "Back to the emulator, to see the score move. Again, a local demo."),
  c('r2', "After fault one, the check says one of five. One pass, four to go."),
  c('r3', "After faults two, three and four, four of five. Only the private endpoint is left."),
  c('r4', "After fault five, all five pass. Five of five. That is the goal. Now comes the part that makes it mastery."),
 ]),
 ('evidence', [
  c('e1', "A score is a start. Mastery evidence is something another person can check."),
  c('e2', "So write three short lines for each fault. What was wrong. How you found it. How you fixed it."),
  c('e3', "Keep the final check result, with the line, five of five. That is your results."),
  c('e4', "Keep a note of anything that confused you, and what cleared it up. That is your troubleshooting record."),
  c('e5', "And keep the cleanup proof, which comes next. Results, troubleshooting, and cleanup. Those three together are your Mastery evidence for this domain."),
 ]),
 ('clean', [
  c('z1', "Now cleanup. Run the clean script. It deletes in the right order. The bucket, the role, the security group. Then the gateway is detached and deleted, then the route table, the subnet, and last of all, the V P C."),
  c('z2', "Then run the check script with the clean option. It counts what is left. Zero means nothing is left, and nothing can bill you."),
  c('z3', "Make this a habit. Whatever you create in a lab, you delete, and you prove that you deleted it."),
 ]),
 ('status', [
  c('t1', "An honest status report, because you deserve one. This lab is marked unverified."),
  c('t2', "I tested the script logic, from zero to five and back to clean, on a local emulator. An emulator is not A W S, so it cannot count as proof."),
  c('t3', "I also tried to run it for real in CloudShell. That account is still waiting for verification, so CloudShell would not start today. Every fix in this lab, however, was shown in the real console, in lessons two oh nine to two twelve."),
  c('t4', "So here is your part. Run it in your own account. If a check line disagrees with what the console shows, trust the console, and tell us in the comments."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes in this lab."),
  c('x2', "Changing several things at once, then not knowing which one worked."),
  c('x3', "Fixing the check, instead of the network."),
  c('x4', "Opening a port to the world, just to make the error disappear."),
  c('x5', "Forgetting to fix the region, and looking for resources in the wrong place."),
  c('x6', "Skipping the cleanup check."),
 ]),
 ('recap', [
  c('y1', "Domain summary. Cloud Networking and Security. Map the traffic, public and private. Understand subnets, route tables, and security rules. Put ingress behind T L S and load balancing. Use private endpoints. Apply least privilege. Protect secrets. Diagnose in order. And review for exposure."),
  c('y2', "Quick check."), c('y3', "Which of the five faults was not a failure, but a missed improvement?"), c('y4', "What three things make up your Mastery evidence?"), c('y5', "Why do we run the check after every single change?"),
  c('y6', "Objectives covered, all eight of M C twenty eight, through the mastery lab."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next domain, Terraform. You will describe all of this networking as code, and build it again with one command."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0}
for _k in 'u2 u3 r2 r3 r4 z1 z2'.split(): EXTRA[_k] = 1.2
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "scenario": "The five faults", "getlab": "Where to find the lab", "runsetup": "Local demo: setup and score", "fix1": "Fix 1: routing", "fix2": "Fix 2: firewall", "fix3": "Fix 3: exposure", "fix4": "Fix 4: permissions", "fix5": "Fix 5: private access", "rerun": "Score to five of five", "evidence": "Mastery evidence", "clean": "Cleanup", "status": "Honest lab status", "mist": "Beginner mistakes", "recap": "Domain summary"}
UIFULL = {}
