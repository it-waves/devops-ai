SCENES = [
 ('hook', [
  c('h1', "Your app is in the cloud. But who can reach it? And what can it reach?"),
  c('h2', "Every cloud security story starts with one idea. Some things are public, and some things are private, and traffic crosses between them only where you allow it."),
  c('h3', "Today you learn how that works. Subnets, route tables, N A T, and security rules."),
  c('h4', "And you build it for real, in the Azure portal, step by step."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. The first lesson of the Cloud Networking and Security domain. Objectives one and two."),
  c('p2', "First, the big picture. Public and private, and the four tools that control traffic."),
  c('p3', "Then a real demo. A virtual network with two subnets, a route table, and a network security group, all free."),
  c('p4', "We also look at a N A T gateway. It is not free, so we only look, and I say so plainly. Then we delete everything."),
 ]),
 ('bound', [
  c('b1', "Start with the picture. A network is a set of addresses, and your servers sit inside it."),
  c('b2', "Some servers must be reachable from the internet. A website, for example. We call that public."),
  c('b3', "Most servers should not be. A database, a queue, an internal service. We call that private. Nobody on the internet can start a conversation with them."),
  c('b4', "But a private server still needs to go out. To download updates, or to call an A P I. That is outbound traffic, and it needs a controlled door."),
  c('b5', "So you design three things. Where servers sit, how traffic finds its way, and who is allowed through."),
 ]),
 ('vnet', [
  c('v1', "In Azure, the network is called a virtual network. It is your own private address space, inside Azure."),
  c('v2', "You choose a range of addresses, written in C I D R form, like ten dot zero dot zero dot zero slash sixteen. The number after the slash says how big the range is."),
  c('v3', "Then you cut that range into subnets. A subnet is a smaller piece, for one purpose. One for web servers, one for databases."),
  c('v4', "Azure keeps five addresses in every subnet for itself. So a slash twenty four subnet, which has two hundred fifty six addresses, gives you two hundred fifty one."),
 ]),
 ('vnetlive', [
  c('a1', "Here is the real portal. I created a resource group for this lesson, and then a virtual network. The important choices are the resource group, the name, and the region."),
  c('a2', "Open the virtual network, then Subnets. Azure created one subnet for us, called default, ten dot zero dot zero dot zero slash twenty four. Two hundred fifty one addresses are available."),
  c('a3', "Let us add a second subnet. Press plus subnet."),
  c('a4', "Give it a name that says what it is for. Private subnet. The next range is ten dot zero dot one dot zero slash twenty four."),
  c('a5', "Further down are advanced options, like service endpoints and delegation. Leave them alone for now. Press add, and Azure creates the second subnet in a few seconds."),
 ]),
 ('route', [
  c('r1', "Now, how does traffic find its way? Azure decides with routes. Each route says, for this destination, send the traffic to that next hop."),
  c('r2', "Azure adds default routes for you. Inside the virtual network, traffic goes straight to its destination."),
  c('r3', "When you want to change that, you build a route table, with your own routes, and attach it to a subnet. The most specific range wins."),
  c('r4', "The next hop can be a gateway, an appliance, the internet, or the special value, none. None means, drop it. It is a dead end, on purpose."),
 ]),
 ('routelive', [
  c('t1', "Here is the real Create route table page. Choose our resource group, give it a name, route table private, and review and create."),
  c('t2', "Open it, then Routes. Empty. Press add."),
  c('t3', "Give the route a name, block internet. The destination is zero dot zero dot zero dot zero slash zero. That means every address."),
  c('t4', "Now the next hop type. Here are the choices. Virtual network gateway, virtual network, internet, virtual appliance, and none."),
  c('t5', "I choose none, on purpose. This makes a dead end for internet traffic, so you can see how a route table cuts a subnet off. In a real design you would send this traffic to a N A T gateway or a firewall instead."),
  c('t6', "The portal confirms the route was added. One route, destination everything, next hop none."),
  c('t7', "A route table does nothing until it is attached. Open Subnets, and press associate."),
  c('t8', "Pick the virtual network, then open the subnet list."),
  c('t9', "Choose private subnet. Only the private subnet, not default."),
  c('t10', "Press O K. The portal says it saved the route table for the subnet. Now this one subnet follows our route."),
 ]),
 ('nsg', [
  c('n1', "Routes decide where traffic goes. Security rules decide whether it is allowed. That is the job of a network security group, or N S G."),
  c('n2', "An N S G is a list of rules. Each rule has a priority number, a direction, a port, a protocol, a source, a destination, and an action. Allow or deny."),
  c('n3', "Rules are checked from the lowest number to the highest. The first match wins, and the checking stops."),
  c('n4', "Azure adds three default rules at the bottom. Allow traffic inside the virtual network. Allow the load balancer probe. And deny everything else coming in."),
  c('n5', "So the safe pattern is simple. Deny by default, and then allow only the exact ports you need."),
 ]),
 ('nsglive', [
  c('s1', "Here is the real Create network security group page. Same pattern. Our resource group, the name, N S G private, and the region."),
  c('s2', "Validation passed, so we press create."),
  c('s3', "Open Inbound security rules. These three are the defaults. Priority sixty five thousand, and above. Allow virtual network, allow load balancer, and at the bottom, deny all inbound."),
  c('s4', "Press add, to create our own rule. The form asks for the source, the source port, the destination, the service, and the destination port."),
  c('s5', "We allow H T T P S. Destination port four four three, protocol T C P, action allow. The priority is one hundred, which is checked first."),
  c('s6', "Add it. The new rule sits at the top of the list, above all the defaults. Everything else inbound is still denied."),
  c('s7', "Notice one thing. The source is any. That is fine for a public web port. For a database port, you would never do this. You would allow only the subnet that needs it."),
  c('s8', "Like the route table, an N S G does nothing until you attach it. Open Subnets, press associate, and choose the private subnet."),
  c('s9', "The portal confirms it saved the network security group for the subnet."),
  c('s10', "Back on the virtual network, refresh the subnet list. Now the private subnet shows both. Security group N S G private, and route table, R T private."),
 ]),
 ('nat', [
  c('g1', "Remember the private server that needs to go out? That is what a N A T gateway is for. N A T stands for network address translation."),
  c('g2', "The server sends traffic out, and the gateway swaps its private address for a public one. Replies come back. But nobody on the internet can start a connection inward."),
  c('g3', "One important fact. A N A T gateway is billable. It charges by the hour, plus data. So in this lesson, we only look at the page. We do not create it."),
 ]),
 ('natlive', [
  c('u1', "Here is the real Create N A T gateway page. Notice the tabs. Basics, outbound I P, networking, tags."),
  c('u2', "Outbound I P is the public address that the world sees. Networking is where you choose the virtual network and the subnets that should use the gateway. I have not created it, and I will leave this page now."),
 ]),
 ('cleanup', [
  c('k1', "Now cleanup. Everything we built is in one resource group, so one delete removes it all."),
 ]),
 ('cleanlive', [
  c('d1', "Here is the resource group. Three resources. The network security group, the route table, and the virtual network. Press delete resource group."),
  c('d2', "The panel lists exactly what will be deleted. Three resources. Check that the name is the group you made."),
  c('d3', "Type the group name to confirm. This step exists so you never delete the wrong group by accident."),
  c('d4', "Azure asks one last time. This is permanent."),
  c('d5', "Back on the list, I filter for lab two oh nine, and no resource groups match. Everything we built is gone, and nothing is left to bill."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes, in this lesson."),
  c('x2', "Making a subnet range that overlaps another one. Plan your ranges before you build."),
  c('x3', "Creating a route table or an N S G, and forgetting to attach it to a subnet."),
  c('x4', "Opening a port to the whole internet, when only one subnet needs it."),
  c('x5', "Sending internet traffic to none by mistake, and then wondering why nothing works."),
  c('x6', "And leaving a billable N A T gateway running. Always clean up."),
 ]),
 ('recap', [
  c('y1', "Summary. A virtual network holds subnets. Route tables decide where traffic goes. Network security groups decide what is allowed. A N A T gateway lets private servers go out, and keeps the internet from coming in."),
  c('y2', "Quick check."), c('y3', "Why does a route table do nothing until it is attached?"), c('y4', "In an N S G, which rule is checked first, priority one hundred, or sixty five thousand?"), c('y5', "What is a N A T gateway for?"),
  c('y6', "Objectives covered: M C twenty eight, objectives one and two."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next, ingress with T L S and load balancing, and private endpoints. Two ways to let traffic in safely."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0, 'a2': 1.2, 'a4': 1.2, 'a5': 1.2, 't2': 1.2, 't3': 1.2, 't4': 1.2, 't5': 1.2, 't6': 1.2, 't7': 1.2, 't8': 1.2, 't9': 1.2, 't10': 1.2, 's1': 1.2, 's2': 1.2, 's3': 1.2, 's4': 1.2, 's5': 1.2, 's6': 1.2, 's8': 1.2, 's9': 1.2, 's10': 1.2, 'u1': 1.2, 'u2': 1.2, 'd1': 1.2, 'd2': 1.2, 'd3': 1.2, 'd4': 1.2, 'd5': 1.2}
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "bound": "Public and private", "vnet": "Virtual networks and subnets", "vnetlive": "Demo: create subnets", "route": "Route tables", "routelive": "Demo: route table", "nsg": "Security groups", "nsglive": "Demo: NSG rule", "nat": "NAT gateway", "natlive": "Look only: NAT page", "cleanup": "Cleanup", "cleanlive": "Demo: delete the group", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
