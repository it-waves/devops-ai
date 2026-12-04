SCENES = [
 ('hook', [
  c('h1', "Day one on a new cloud account. You can create anything, in seconds. And that is exactly the danger."),
  c('h2', "One wrong permission, and a stranger can change your servers. One forgotten resource, and the bill surprises you. One open network rule, and the whole internet can knock on your door."),
  c('h3', "Today, on Microsoft Azure, you put the safeguards in place first. Your subscription, who can do what, a budget, and a private network with a firewall."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. This is the first lesson of the Azure Engineering domain. Objectives one and two."),
  c('p2', "Part one. Subscriptions, role based access control, and budgets."),
  c('p3', "Part two. Virtual networks, subnets, and network security groups."),
  c('p4', "We use the real Azure portal. We look at the pages, and the one thing we create is free, and we delete it before we finish."),
 ]),
 ('hier', [
  c('r1', "First, the map. Everything in Azure lives inside a hierarchy, and permissions flow down it."),
  c('r2', "At the top, your Microsoft Entra tenant. That is your organization, and its identities."),
  c('r3', "Below it, management groups, which let a company organize many subscriptions."),
  c('r4', "Then the subscription. This is the billing boundary, and the main container you work in."),
  c('r5', "Inside a subscription, resource groups. A folder for related things. And inside those, the resources themselves, like a network or a server."),
  c('r6', "The rule to remember. Access and policies set high up are inherited by everything below."),
 ]),
 ('sublive', [
  c('s1', "Here is the real Subscriptions page."),
  c('s2', "Each row is a subscription, with its name, and its I D, which we keep hidden."),
  c('s3', "My role shows what I can do here. Owner, which is the highest role, so I must be careful."),
  c('s4', "And the parent management group, here the tenant root group, the very top of the tree."),
 ]),
 ('rbac', [
  c('b1', "Now, who can do what. Azure uses role based access control, R B A C."),
  c('b2', "A role assignment answers three questions. Who? That is the security principal, a user, a group, or an application. What? That is the role. And where? That is the scope."),
  c('b3', "Three roles cover most beginners. Owner can do everything, including giving access to others. Contributor can create and change resources, but cannot give access. Reader can only look."),
  c('b4', "The principle is least privilege. Give the smallest role, at the smallest scope, that gets the job done."),
 ]),
 ('rbaclive', [
  c('i1', "Here is the real Access control page of the subscription. I A M, in Azure words."),
  c('i2', "The tabs. Check access, to see what someone can do. Role assignments, to see who has what. And Roles, the full list."),
  c('i3', "To grant access, you press Add, then Add role assignment. We open it, and we will not assign anything."),
  c('i4', "Step one is the role. Reader is the first one listed, view everything, change nothing. There are hundreds of built in roles, so use the search."),
  c('i5', "Step two, the members, who gets the role. Then review, and assign. Remember, who, what, where."),
 ]),
 ('budget', [
  c('c1', "Next safeguard, money. In Azure, a budget is a monthly amount that you choose, with alerts."),
  c('c2', "A budget does not stop your resources by itself. It warns you, by email, when spending reaches a percentage, like fifty, ninety, or one hundred."),
  c('c3', "So create one on day one, at the subscription scope, with a small amount that you are comfortable with."),
  c('c4', "And use Cost analysis, to see which resource is spending."),
 ]),
 ('budgetlive', [
  c('d1', "Here is the real create budget page, from the subscription's Budgets menu."),
  c('d2', "You give it a name. Make it obvious, like monthly budget."),
  c('d3', "The reset period. Monthly is the usual choice."),
  c('d4', "And the creation and expiration dates. Next comes the amount, and the alert conditions. We stop here, since nothing is created."),
 ]),
 ('vnet', [
  c('v1', "Part two, the network. A virtual network, a V Net, is your private network in Azure."),
  c('v2', "It has an address space, written in C I D R notation. For example, ten dot zero dot zero dot zero, slash sixteen. That means sixty five thousand five hundred thirty six addresses."),
  c('v3', "You cut the address space into subnets. A subnet like ten dot zero dot zero dot zero, slash twenty four holds two hundred fifty six addresses. Azure keeps five of them for itself."),
  c('v4', "Why subnets? To separate tiers. Web servers in one, databases in another, each with its own rules."),
  c('v5', "Two more ideas. Peering joins two V Nets privately. And private endpoints let you reach services like storage over your private addresses, not the public internet."),
 ]),
 ('vnetlive', [
  c('n1', "Here is the real create virtual network page."),
  c('n2', "The tab to open is Address space."),
  c('n3', "Here is the address space, with its starting address, and its size."),
  c('n4', "The size slash sixteen, sixty five thousand five hundred thirty six addresses, shown for you."),
  c('n5', "And Add a subnet, where you cut it into smaller pieces. Again, we do not create it."),
 ]),
 ('nsg', [
  c('g1', "A network needs a firewall. In Azure, that is the network security group, an N S G."),
  c('g2', "It is a list of rules, and each rule has a priority number. The lowest number is checked first, and the first match wins."),
  c('g3', "Each rule says source, destination, port, protocol, and allow or deny."),
  c('g4', "You attach it to a subnet, or to a single network interface."),
  c('g5', "And it is stateful. If you allow a request in, the reply goes out automatically."),
 ]),
 ('nsglive', [
  c('m1', "To see one for real, I created a free network security group, in a temporary resource group. A network security group costs nothing."),
  c('m2', "These are the default inbound rules, which you cannot delete. Priority sixty five thousand."),
  c('m3', "Allow virtual network inbound, so resources in the same network can talk to each other."),
  c('m4', "And the important one. Deny all inbound. Anything not allowed above it is blocked. So by default, the internet cannot reach you."),
  c('m5', "Below are the outbound defaults. Traffic to the internet is allowed, and the final rule denies the rest."),
 ]),
 ('nsgrule', [
  c('u1', "To let traffic in, you add your own rule, with a number lower than sixty five thousand."),
  c('u2', "The source. Any, or better, your own I P address, or a service tag."),
  c('u3', "The service and the destination port. The panel starts with eight zero eight zero. For web traffic you would use four four three, for H T T P S."),
  c('u4', "Then protocol, action, a priority, and a name. We close it without adding anything."),
  c('u5', "One rule to remember. Never open S S H or R D P to Any, from the whole internet. Allow only your own address."),
 ]),
 ('cleanup', [
  c('k1', "Cleanup. Nothing may be left running, or left behind."),
  c('k2', "In Azure, the easy way is to delete the resource group. It deletes everything inside it."),
  c('k3', "You type the name of the group, to confirm. This is the real delete pane, for the temporary group we made."),
  c('k4', "And Azure asks once more, because deleting is permanent. After that, the group is gone, and so is everything in it."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes, in this lesson."),
  c('x2', "Giving Owner to everyone, instead of Reader or Contributor."),
  c('x3', "Granting access at the whole subscription, when one resource group was enough."),
  c('x4', "Skipping the budget, and finding out from the invoice."),
  c('x5', "Opening a port to Any, from the whole internet."),
  c('x6', "And forgetting to delete the resource group after a lab."),
 ]),
 ('recap', [
  c('y1', "Summary. The hierarchy is tenant, management group, subscription, resource group, resource. R B A C is who, what, and where, and you give the least privilege. A budget warns you about spending. A V Net is your private network, cut into subnets. And a network security group is the firewall, lowest priority number first, with deny all inbound by default."),
  c('y2', "Quick check."), c('y3', "What three things does a role assignment contain?"), c('y4', "Which priority number is checked first, a low one or a high one?"), c('y5', "What is the easiest way to remove everything from a lab?"),
  c('y6', "Objectives covered: M C twenty seven, objectives one and two."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next: lesson 205. Virtual machines, App Service, and storage."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0, 's2': 1.2, 's3': 1.2, 's4': 1.2, 'i2': 1.2, 'i3': 1.2, 'i4': 1.2, 'i5': 1.2, 'd2': 1.2, 'd3': 1.2, 'd4': 1.2, 'n2': 1.2, 'n3': 1.2, 'n4': 1.2, 'n5': 1.2, 'm2': 1.2, 'm3': 1.2, 'm4': 1.2, 'm5': 1.2, 'u2': 1.2, 'u3': 1.2, 'u4': 1.2, 'k3': 1.2, 'k4': 1.2}
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "hier": "The Azure hierarchy", "sublive": "Live: subscriptions", "rbac": "RBAC: who, what, where", "rbaclive": "Live: access control", "budget": "Budgets", "budgetlive": "Live: create a budget", "vnet": "Virtual networks and subnets", "vnetlive": "Live: create a VNet", "nsg": "Network security groups", "nsglive": "Live: default rules", "nsgrule": "Live: add a rule", "cleanup": "Cleanup", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
