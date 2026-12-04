SCENES = [
 ('hook', [
  c('h1', "You deploy an app, and nobody can reach it. Or it works on a long ugly address that you cannot share. Or the browser warns that the site is not secure."),
  c('h2', "Today you learn how traffic reaches an app on Azure. Ingress, D N S names, T L S certificates, and container registries."),
  c('h3', "And we build a real container app in the real Azure portal, look at every setting, and then delete it."),
 ]),
 ('plan', [
  c('p1', "Here is what to expect. This is lesson three of the Azure Engineering domain. Objectives five and six."),
  c('p2', "Part one. How traffic gets in. Ingress, and the address of your app."),
  c('p3', "Part two. Names and trust. D N S, and T L S certificates."),
  c('p4', "Part three. Where your container image is kept, the container registry. We create one real, free resource, a container app. The registry, the D N S zone, and the gateway we only look at, because they can cost money. Everything is deleted at the end."),
 ]),
 ('ingress', [
  c('a1', "Start with ingress. Ingress means traffic coming in from outside to your app. By default, an app that runs in the cloud is not reachable from the internet. You open the door on purpose."),
  c('a2', "You decide who can come in. External ingress accepts traffic from anywhere on the internet. Internal ingress accepts traffic only from inside your own environment."),
  c('a3', "You also choose the target port. That is the port your application listens on inside the container."),
  c('a4', "And Azure gives your app an address automatically, so it works before you buy any domain name."),
 ]),
 ('ingdemo', [
  c('b1', "Now we build one, for real. This is the Create container app page. On the Container tab, notice the image source. Azure Container Registry, or Docker Hub and other registries. And the registry says, no registries found, because we have not created one."),
  c('b2', "So we use the quickstart image, a small sample from Microsoft. This is the review page. The image, the Consumption plan, a quarter of a C P U, and half a gigabyte of memory."),
  c('b3', "Look at the last two lines. Ingress settings, accepting traffic from anywhere. Port, eighty. Then we click Create."),
  c('b4', "And here is the container app. Status, running. In West U S two. Inside a Container Apps environment, which is the shared boundary around your apps."),
  c('b5', "On the right, the Application U R L. This is the free address that Azure gave us. It is made from the app name, the environment, and the region."),
  c('b6', "Your subscription I D is hidden in this video. In your own portal, you will see it here."),
  c('b7', "Now the real settings. In the left menu, under Networking, choose Ingress. Ingress is enabled. And the traffic is set to accepting traffic from anywhere. The other choice limits it to the environment."),
  c('b8', "The ingress type is H T T P. That is for web traffic."),
  c('b9', "Scroll down. The transport is Auto. And look at insecure connections. It is not ticked. That means plain H T T P is not allowed, and visitors are sent to H T T P S."),
  c('b10', "And the target port is eighty, the port that this sample listens on. If your app listens on three thousand, this is where you change it."),
 ]),
 ('dns', [
  c('c1', "The free address works, but it is long. You want your own name, like app dot example dot com. That is where D N S comes in."),
  c('c2', "D N S is the phone book of the internet. It turns a name into an address."),
  c('c3', "Two record types matter here. An A record points a name to an I P address. A C name record points a name to another name."),
  c('c4', "On Azure, you can host your D N S in a D N S zone. A zone holds all the records for one domain."),
  c('c5', "To prove that you own a domain, Azure asks you to add a T X T record with a verification code."),
 ]),
 ('domdemo', [
  c('d1', "Here is the real Custom domains page of our container app."),
  c('d2', "At the top, the I P address of the app, and the Custom Domain Verification I D. You copy these two values into your D N S records."),
  c('d3', "There are no custom domains yet. We click Add custom domain."),
  c('d4', "This pane asks for the domain, and for the certificate. We do not add one, because we do not own a domain for this lab. But look at the certificate choices. That is the next topic."),
 ]),
 ('tls', [
  c('e1', "T L S is what puts the padlock in the browser, and the S in H T T P S. It encrypts the traffic, and it proves that the site is really the one it claims to be."),
  c('e2', "For that, the site needs a certificate. A certificate is tied to a domain name, and it expires, so it must be renewed."),
  c('e3', "In Azure you have three choices. A managed certificate. Azure creates it, and renews it for you. This is the easiest. Bring your own certificate, when your company must use its own. Or add the certificate later."),
  c('e4', "A good rule. Redirect H T T P to H T T P S, so that nobody uses the unencrypted version. And never let a certificate expire without a plan to renew it."),
 ]),
 ('gateway', [
  c('f1', "Container Apps and web apps give you ingress for free. But sometimes you need more in front of your apps. That is the job of a gateway."),
  c('f2', "An application gateway works inside one region. It routes traffic by path, and it can include a web application firewall, a W A F, which blocks common attacks."),
  c('f3', "Front Door works across the world. It adds a global entry point, and caching, and fast failover between regions."),
  c('f5', "A simple rule. One app, one region? Use the built in ingress. Several apps behind one entry point? An application gateway. Users around the world? Front Door."),
 ]),
 ('gwdemo', [
  c('f4', "Here is the real Create application gateway page. The tier, Standard V two. We stop here and do not create it, because a gateway costs money while it runs."),
 ]),
 ('acr', [
  c('g1', "Now the container image. Where does it come from? From a registry. A registry stores your images, like a library for container images."),
  c('g2', "Docker Hub is public. Azure Container Registry, A C R, is your private registry in Azure."),
  c('g3', "The flow is simple. You build an image. You push it to the registry. Then your app pulls it, and runs it."),
  c('g4', "Azure can even build the image for you in the cloud, with A C R Tasks, so you do not need Docker on your own machine."),
  c('g5', "Access matters too. Your app should pull from the registry with a managed identity, and not with a shared password."),
 ]),
 ('acrdemo', [
  c('h4', "This is the real Create container registry page. We do not create one, because a registry has a monthly cost."),
  c('h5', "You pick the resource group, and the registry name. The name becomes your address, dot azure c r dot i o, so it must be unique."),
  c('h6', "And the pricing plan. Standard is the default here. Basic is the lowest tier, which is enough for learning. Premium adds more features, for large teams. Always check the price before you click Create."),
 ]),
 ('cleanup', [
  c('m1', "Now the most important step. Cleanup. We created a real container app, so we delete it."),
  c('m2', "Because we used one resource group, one delete removes the app and its environment."),
  c('m3', "And remember. The pages that we only looked at, the registry, the D N S zone, and the gateway, created nothing, so there is nothing to delete."),
 ]),
 ('cleandemo', [
  c('n1', "Here is the demo resource group. Two resources inside. The container app, and its Container Apps environment."),
  c('n2', "We choose Delete resource group. Azure lists everything that will be deleted. Read this list before you confirm."),
  c('n3', "To confirm, you must type the name of the group. This protects you from deleting the wrong one."),
  c('n4', "Then a second confirmation. This is permanent, and it cannot be undone. We click Delete."),
  c('n5', "After some time, the group is gone. Deleting the environment can take a while, so be patient. The only group left is one that was already in the subscription."),
  c('n6', "Always check after a lab. A resource group that you forgot can quietly keep costing money."),
 ]),
 ('mist', [
  c('x1', "Five beginner mistakes, in this lesson."),
  c('x2', "Forgetting that the target port must match the port your app listens on."),
  c('x3', "Allowing plain H T T P, and not redirecting to H T T P S."),
  c('x4', "Letting a certificate expire, because nobody owns the renewal."),
  c('x5', "Using a registry password, instead of a managed identity."),
  c('x6', "And leaving a paid registry or gateway running after the lab."),
 ]),
 ('recap', [
  c('y1', "Summary. Ingress lets traffic into your app. External accepts the internet, internal stays inside, and the target port is where your app listens. Azure gives a free address, and D N S gives you your own name, with A records, C name records, and a T X T record for verification. T L S encrypts the traffic, and a managed certificate is the easiest way to get one. A gateway or Front Door adds routing and protection in front of your apps. And a container registry stores your images, so push an image, and let the app pull it. Then delete the resource group when the lab is over."),
  c('y2', "Quick check."), c('y3', "What does the target port mean?"), c('y4', "Which D N S record type points a name to an I P address?"), c('y5', "What is the easiest way to get a T L S certificate on Azure?"),
  c('y6', "Objectives covered: M C twenty seven, objectives five and six."),
  c('y7', "Pause the video, and answer out loud."), c('y8', "Next: lesson 207. Azure Monitor, Key Vault, managed identities, and Bicep."), c('y9', "If this helped, like, share, and subscribe, so you do not miss it."),
 ]),
]
CLEAR = False
EXTRA = {'y7': 10.0, **{k: 1.2 for k in 'b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 d1 d2 d3 d4 f4 h4 h5 h6 n2 n3 n4 n5 n6'.split()}}
SHIFT = {}
LEAD = {}
CHAP = {"plan": "What to expect", "ingress": "Ingress", "ingdemo": "Demo: create a container app", "dns": "DNS", "domdemo": "Demo: custom domains", "tls": "TLS certificates", "gateway": "Gateways and Front Door", "gwdemo": "Demo: the gateway page", "acr": "Container registries", "acrdemo": "Demo: the registry page", "cleanup": "Cleanup", "cleandemo": "Demo: delete the resource group", "mist": "Beginner mistakes", "recap": "Summary"}
UIFULL = {}
