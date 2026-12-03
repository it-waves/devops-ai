import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson197/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5

def s_hook(C, D, dur):
    E = [El(T('Who may do what? Who can reach what?', 'x', 60), 100, 130, C['h1'])]
    E.append(Pop(glyph('people', 110, BAD, True), 1620, 120, C['h1'] + 0.3))
    E.append(Pop(card(820, 220, BAD, 'Too much access', [('every key, for every teammate', TXT), ('one wrong click, data gone', TXT)], 44, 32), 100, 330, C['h1'] + 1.5))
    E.append(Pop(card(820, 220, BAD, 'No boundary', [('a server open to the whole internet', TXT), ('nobody drew the line', TXT)], 44, 32), 990, 330, C['h2']))
    E.append(Pop(card(820, 190, ACC, 'IAM', [('identity and access: who may do what', TXT)], 44, 32), 100, 610, C['h3']))
    E.append(Pop(card(820, 190, VIO, 'VPC', [('the cloud network: who can reach what', TXT)], 44, 32), 990, 610, C['h3'] + 1.8))
    E.append(Pop(card(1710, 140, GOOD, 'Real account', [('both shown live, one rule behind each', TXT)], 40, 32), 100, 830, C['h4']))
    return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives 4 and 5.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Identity and access', 'users, groups, roles, policies', ACC, 'p2'), ('Cloud networks', 'VPC, subnets, routes, security groups', VIO, 'p3'), ('Live and clean', 'a demo user and a demo firewall', GOOD, 'p4')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 290, col, n, [(sb, TXT)], 40, 28), 100 + i * 590, 330, C[cid]))
    E.append(takeaway('Free to try, and deleted before we finish.', 700, C['p4'] + 1.0, GOOD, 1700)); return E
def s_domain(C, D, dur):
    E = head('The cloud domain', 'Where we are.', C['d1']); E.append(ill(C['d1'] + 0.2, 1400, 172))
    st = [('Lesson 196', 'models, regions', 'building blocks', GOOD, 'd2'), ('Lesson 197', 'identity, access', 'cloud networks', ACC, 'd3'), ('Lesson 198', 'cost, tags, choice', 'mastery lab', VIO, 'd4')]
    for i, (n, a_, b_, col, cid) in enumerate(st): E.append(Pop(card(540, 300, col, n, [(a_, TXT), (b_, TXT)], 40, 30), 100 + i * 590, 330, C[cid]))
    E.append(Pop(badge('TODAY  ·  OBJECTIVES 4, 5', F('b', 38), INK, ACC, padx=30, pady=16), 100, 700, C['d3'] + 0.5))
    E.append(takeaway('Cloud fundamentals, in three lessons.', 830, C['d4'] + 2.5, GOOD, 1700)); return E

def s_iam(C, D, dur):
    E = head('Identity and access', 'Who is asking?', C['i1']); E.append(ill(C['i1'] + 0.2, 1400, 172))
    st = [('User', 'one person or program', 'long-term password or key', GOOD, 'i2'), ('Group', 'many users', 'one set of permissions', ACC, 'i3'), ('Role', 'no password', 'worn for a short time', VIO, 'i4'), ('Policy', 'a document of rules', 'actions on resources', WARN, 'i5')]
    for i, (n, a_, b_, col, cid) in enumerate(st): E.append(Pop(card(410, 330, col, n, [(a_, TXT), (b_, TXT)], 44, 30), 100 + i * 440, 330, C[cid]))
    E.append(Pop(card(1710, 140, BAD, 'Root user', [('can do anything: MFA on, never for daily work', TXT)], 40, 32), 100, 720, C['i6']))
    return E
def s_decide(C, D, dur):
    E = head('How a request is decided', 'Three questions, in order.', C['k1']); E.append(ill(C['k1'] + 0.2, 1400, 172))
    st = [('1  Explicit deny?', 'yes: DENIED, final', BAD, 'k2'), ('2  A matching allow?', 'yes: ALLOWED', GOOD, 'k3'), ('3  Neither?', 'DENIED by default', BAD, 'k4')]
    for i, (n, a_, col, cid) in enumerate(st): E.append(Pop(card(540, 250, col, n, [(a_, TXT)], 42, 34), 100 + i * 590, 330, C[cid]))
    E.append(Pop(badge('deny  >  allow  >  default deny', F('b', 40), INK, ACC, padx=30, pady=16), 100, 640, C['k5']))
    E.append(takeaway('Everything starts closed. Open only what is needed.', 800, C['k5'] + 2.0, GOOD, 1700)); return E

def s_policy(C, D, dur):
    sh = [dict(img=CAPS + 'c01_policy.png', t0=_tt(C, 'y1'), t1=_end(C, 'y2'),
               hl=[(_tt(C, 'y1', 0.3), _tt(C, 'y1', 0.9), (305, 108, 585, 138), 'AmazonS3ReadOnlyAccess', 'below'), (_tt(C, 'y1', 0.5), _end(C, 'y1'), (326, 232, 900, 275), 'type: AWS managed', 'below'),
                   (_tt(C, 'y2', 0.05), _end(C, 'y2'), (326, 570, 1230, 672), 'two services: list + read, all resources', 'below')],
               cur=[(_tt(C, 'y1'), 800, 400), (_tt(C, 'y1', 0.5), 450, 125), (_tt(C, 'y2', 0.2), 600, 620)]),
          dict(img=CAPS + 'c02_policy_json.png', t0=_tt(C, 'y3'), t1=_end(C, 'y7'),
               hl=[(_tt(C, 'y3', 0.05), _tt(C, 'y3', 0.5), (1392, 311, 1516, 336), 'JSON view', 'below'), (_tt(C, 'y3', 0.5), _end(C, 'y3'), (340, 393, 540, 411), 'policy language version', 'right'),
                   (_tt(C, 'y4', 0.05), _tt(C, 'y4', 0.5), (340, 413, 480, 431), 'Statement: the rules', 'right'), (_tt(C, 'y4', 0.5), _end(C, 'y4'), (400, 452, 545, 470), 'Effect: Allow', 'right'),
                   (_tt(C, 'y5', 0.05), _end(C, 'y5'), (400, 472, 660, 590), 'Action: Get*, List*, Describe*', 'right'), (_tt(C, 'y6', 0.05), _end(C, 'y6'), (400, 608, 565, 630), 'Resource: every bucket', 'right'),
                   (_tt(C, 'y7', 0.05), _end(C, 'y7'), (293, 372, 900, 690), 'Effect · Action · Resource', 'right')],
               cur=[(_tt(C, 'y3'), 900, 330), (_tt(C, 'y3', 0.3), 1450, 324), (_tt(C, 'y4', 0.2), 420, 421), (_tt(C, 'y4', 0.6), 480, 461), (_tt(C, 'y5', 0.3), 520, 540), (_tt(C, 'y6', 0.3), 500, 619)], clk=[_tt(C, 'y3', 0.4)])]
    return cap_scene(C, sh)

def s_user(C, D, dur):
    sh = [dict(img=CAPS + 'c03_create_user.png', t0=_tt(C, 'u1'), t1=_end(C, 'u2'),
               hl=[(_tt(C, 'u1', 0.4), _end(C, 'u1'), (55, 60, 235, 75), 'IAM, Users, Create user', 'below'), (_tt(C, 'u2', 0.05), _tt(C, 'u2', 0.45), (330, 238, 1099, 266), 'user name', 'below'), (_tt(C, 'u2', 0.5), _end(C, 'u2'), (330, 295, 700, 313), 'console access: off', 'below')],
               cur=[(_tt(C, 'u1'), 800, 400), (_tt(C, 'u2', 0.1), 700, 252), (_tt(C, 'u2', 0.55), 345, 304)]),
          dict(img=CAPS + 'c04_permissions.png', t0=_tt(C, 'u3'), t1=_end(C, 'u3'),
               hl=[(_tt(C, 'u3', 0.05), _tt(C, 'u3', 0.45), (330, 228, 1493, 308), 'three ways to give permissions', 'below'), (_tt(C, 'u3', 0.5), _end(C, 'u3'), (330, 432, 1493, 560), 'groups: each has a job', 'below')],
               cur=[(_tt(C, 'u3'), 800, 350), (_tt(C, 'u3', 0.2), 500, 268), (_tt(C, 'u3', 0.55), 500, 510)]),
          dict(img=CAPS + 'c05_attach.png', t0=_tt(C, 'u4'), t1=_end(C, 'u4'),
               hl=[(_tt(C, 'u4', 0.05), _tt(C, 'u4', 0.4), (330, 434, 849, 460), 'search by name', 'below'), (_tt(C, 'u4', 0.45), _end(C, 'u4'), (330, 505, 1493, 538), 'tick the policy', 'below')],
               cur=[(_tt(C, 'u4'), 800, 300), (_tt(C, 'u4', 0.2), 600, 447), (_tt(C, 'u4', 0.5), 348, 521)], clk=[_tt(C, 'u4', 0.6)]),
          dict(img=CAPS + 'c06_review.png', t0=_tt(C, 'u5'), t1=_end(C, 'u5'),
               hl=[(_tt(C, 'u5', 0.05), _tt(C, 'u5', 0.4), (330, 225, 1500, 262), 'name, no console password', 'below'), (_tt(C, 'u5', 0.4), _tt(C, 'u5', 0.7), (330, 385, 1493, 410), 'one policy: S3 read only', 'below'), (_tt(C, 'u5', 0.72), _end(C, 'u5'), (1423, 614, 1513, 641), 'Create user', 'left')],
               cur=[(_tt(C, 'u5'), 700, 300), (_tt(C, 'u5', 0.5), 700, 397), (_tt(C, 'u5', 0.8), 1468, 628)], clk=[_tt(C, 'u5', 0.9)]),
          dict(img=CAPS + 'c07_user.png', t0=_tt(C, 'u6'), t1=_end(C, 'u6'),
               hl=[(_tt(C, 'u6', 0.05), _tt(C, 'u6', 0.4), (293, 314, 580, 334), 'ARN: unique name', 'below'), (_tt(C, 'u6', 0.4), _tt(C, 'u6', 0.65), (706, 300, 900, 334), 'console access: disabled', 'below'), (_tt(C, 'u6', 0.65), _end(C, 'u6'), (293, 658, 1516, 682), 'policy, attached directly', 'above')],
               cur=[(_tt(C, 'u6'), 700, 400), (_tt(C, 'u6', 0.2), 450, 325), (_tt(C, 'u6', 0.7), 480, 670)])]
    return cap_scene(C, sh)

def s_sim(C, D, dur):
    sh = [dict(img=CAPS + 'c08_sim.png', t0=_tt(C, 'v1'), t1=_end(C, 'v4'),
               hl=[(_tt(C, 'v1', 0.3), _end(C, 'v1'), (450, 78, 700, 104), 'Amazon S3, 6 actions', 'below'), (_tt(C, 'v2', 0.0), _tt(C, 'v2', 0.4), (1337, 78, 1447, 104), 'Run Simulation', 'below'), (_tt(C, 'v2', 0.4), _end(C, 'v2'), (450, 300, 1442, 358), 'allowed: read', 'below'),
                   (_tt(C, 'v3', 0.05), _end(C, 'v3'), (450, 208, 1442, 298), 'denied: no matching statement', 'below'), (_tt(C, 'v4', 0.05), _end(C, 'v4'), (450, 208, 1442, 388), 'deny by default', 'below')],
               cur=[(_tt(C, 'v1'), 800, 300), (_tt(C, 'v1', 0.5), 520, 91), (_tt(C, 'v2', 0.1), 1390, 91), (_tt(C, 'v2', 0.6), 700, 330), (_tt(C, 'v3', 0.3), 1300, 250)], clk=[_tt(C, 'v2', 0.2)]),
          dict(img=CAPS + 'c10_delete.png', t0=_tt(C, 'v5'), t1=_end(C, 'v5'),
               hl=[(_tt(C, 'v5', 0.05), _tt(C, 'v5', 0.45), (532, 477, 1035, 505), 'type: confirm', 'below'), (_tt(C, 'v5', 0.5), _end(C, 'v5'), (948, 530, 1037, 558), 'Delete user', 'below')],
               cur=[(_tt(C, 'v5'), 800, 400), (_tt(C, 'v5', 0.3), 700, 491), (_tt(C, 'v5', 0.7), 990, 544)], clk=[_tt(C, 'v5', 0.85)])]
    return cap_scene(C, sh)

def s_roles(C, D, dur):
    sh = [dict(img=CAPS + 'c09_role.png', t0=_tt(C, 'o1'), t1=_end(C, 'o4'),
               hl=[(_tt(C, 'o1', 0.2), _end(C, 'o1'), (277, 120, 700, 150), 'Create role: who wears it?', 'below'), (_tt(C, 'o2', 0.0), _tt(C, 'o2', 0.35), (296, 207, 560, 287), 'AWS service', 'below'), (_tt(C, 'o2', 0.35), _tt(C, 'o2', 0.55), (571, 207, 835, 287), 'another account', 'below'),
                   (_tt(C, 'o2', 0.55), _tt(C, 'o2', 0.75), (846, 207, 1110, 287), 'web identity', 'below'), (_tt(C, 'o2', 0.75), _end(C, 'o2'), (296, 298, 560, 378), 'SAML', 'below'), (_tt(C, 'o3', 0.05), _end(C, 'o3'), (296, 207, 560, 287), 'most common: a role for EC2', 'below')],
               cur=[(_tt(C, 'o1'), 800, 300), (_tt(C, 'o2', 0.1), 430, 250), (_tt(C, 'o2', 0.4), 700, 250), (_tt(C, 'o2', 0.6), 980, 250), (_tt(C, 'o2', 0.8), 430, 340), (_tt(C, 'o3', 0.1), 430, 250)])]
    return cap_scene(C, sh)

def s_vpc(C, D, dur):
    E = head('How a cloud network is built', 'Your private network in the cloud.', C['n1']); E.append(ill(C['n1'] + 0.2, 1400, 172))
    E.append(Pop(card(1720, 560, ACC, 'VPC  ·  your private network', [], 44), 100, 310, C['n1']))
    E.append(Pop(badge('172.31.0.0/16  ·  about 65,000 addresses', F('b', 32), INK, ACC, padx=24, pady=10), 760, 330, C['n2']))
    sub = [('Subnet  ·  zone A', 'public', 'route to the internet gateway', GOOD), ('Subnet  ·  zone B', 'public', 'route to the internet gateway', GOOD), ('Subnet  ·  zone C', 'private', 'no route to the internet', VIO)]
    for i, (n, p_, r_, col) in enumerate(sub):
        x = 150 + i * 560
        E.append(Pop(card(500, 300, col, n, [(p_, TXT), (r_, TXT)], 40, 30), x, 420, C['n3'] + i * 0.8 if i < 3 else C['n3']))
    E.append(Pop(badge('route table: destination  →  target', F('b', 32), INK, WARN, padx=24, pady=10), 150, 750, C['n4']))
    E.append(Pop(badge('internet gateway', F('b', 32), INK, PINK, padx=24, pady=10), 1000, 750, C['n5']))
    E.append(Pop(card(1720, 110, WARN, 'NAT gateway', [('lets private subnets reach out  ·  billed by the hour', TXT)], 36, 30), 100, 900, C['n6']))
    return E

def s_vlive(C, D, dur):
    sh = [dict(img=CAPS + 'v01_vpc.png', t0=_tt(C, 'w1'), t1=_end(C, 'w2'),
               hl=[(_tt(C, 'w1', 0.1), _tt(C, 'w1', 0.5), (231, 130, 330, 150), 'VPC console', 'below'), (_tt(C, 'w1', 0.5), _end(C, 'w1'), (231, 262, 1560, 285), 'mainVPC: the default VPC', 'below'),
                   (_tt(C, 'w2', 0.05), _tt(C, 'w2', 0.5), (1218, 722, 1330, 748), '172.31.0.0/16', 'above'), (_tt(C, 'w2', 0.5), _end(C, 'w2'), (264, 718, 560, 750), 'main route table', 'above')],
               cur=[(_tt(C, 'w1'), 800, 400), (_tt(C, 'w1', 0.3), 90, 262), (_tt(C, 'w1', 0.7), 330, 272), (_tt(C, 'w2', 0.3), 1260, 735)]),
          dict(img=CAPS + 'v03_map.png', t0=_tt(C, 'w3'), t1=_end(C, 'w3'),
               hl=[(_tt(C, 'w3', 0.05), _tt(C, 'w3', 0.2), (277, 322, 565, 350), 'VPC', 'below'), (_tt(C, 'w3', 0.2), _tt(C, 'w3', 0.55), (636, 325, 924, 665), 'six subnets, one per zone', 'below'), (_tt(C, 'w3', 0.55), _tt(C, 'w3', 0.78), (996, 322, 1283, 350), 'one route table', 'below'), (_tt(C, 'w3', 0.78), _end(C, 'w3'), (1355, 322, 1540, 350), 'internet gateway', 'below')],
               cur=[(_tt(C, 'w3'), 600, 500), (_tt(C, 'w3', 0.15), 420, 336), (_tt(C, 'w3', 0.35), 780, 500), (_tt(C, 'w3', 0.6), 1140, 336), (_tt(C, 'w3', 0.8), 1450, 336)])]
    return cap_scene(C, sh)

def s_routes(C, D, dur):
    sh = [dict(img=CAPS + 'v04_routes.png', t0=_tt(C, 't1'), t1=_end(C, 't4'),
               hl=[(_tt(C, 't1', 0.2), _end(C, 't1'), (231, 345, 1550, 510), 'Routes (2)', 'below'), (_tt(C, 't2', 0.05), _end(C, 't2'), (251, 485, 1534, 505), '172.31.0.0/16 → local: stays inside', 'below'),
                   (_tt(C, 't3', 0.05), _end(C, 't3'), (251, 461, 1534, 481), '0.0.0.0/0 → internet gateway', 'above'), (_tt(C, 't4', 0.05), _end(C, 't4'), (1454, 358, 1534, 380), 'Edit routes (we do not touch)', 'above')],
               cur=[(_tt(C, 't1'), 800, 300), (_tt(C, 't1', 0.5), 600, 440), (_tt(C, 't2', 0.3), 540, 495), (_tt(C, 't3', 0.3), 540, 471), (_tt(C, 't4', 0.4), 1000, 600)])]
    return cap_scene(C, sh)

def s_layers(C, D, dur):
    E = head('Who may connect?', 'Layers of defense.', C['g1']); E.append(ill(C['g1'] + 0.2, 1400, 172))
    row = [('Internet', ACC), ('Internet gateway', PINK), ('Route table', WARN), ('Network ACL', VIO), ('Security group', GOOD), ('Server', ACC)]
    for i, (n, col) in enumerate(row): E.append(Pop(card(270, 170, col, n, [], 34), 100 + i * 298, 340, C['g1'] + 0.5 + i * 0.7))
    E.append(Pop(card(840, 330, GOOD, 'Security group  ·  on the server', [('stateful: replies allowed automatically', TXT), ('allow rules only', TXT), ('default: nothing in', TXT)], 40, 32), 100, 570, C['g2']))
    E.append(Pop(card(840, 330, VIO, 'Network ACL  ·  on the subnet', [('stateless: allow both directions', TXT), ('allow and deny rules', TXT), ('default: allow all', TXT)], 40, 32), 980, 570, C['g3']))
    return E

def s_sg(C, D, dur):
    sh = [dict(img=CAPS + 's01_sg_form.png', t0=_tt(C, 'z1'), t1=_end(C, 'z3'),
               hl=[(_tt(C, 'z1', 0.05), _tt(C, 'z1', 0.45), (69, 226, 566, 254), 'name', 'right'), (_tt(C, 'z1', 0.5), _end(C, 'z1'), (69, 377, 566, 404), 'VPC: mainVPC', 'right'),
                   (_tt(C, 'z2', 0.05), _tt(C, 'z2', 0.4), (69, 519, 298, 547), 'type: HTTPS', 'below'), (_tt(C, 'z2', 0.4), _tt(C, 'z2', 0.7), (431, 519, 652, 547), 'port 443', 'below'), (_tt(C, 'z2', 0.7), _end(C, 'z2'), (667, 519, 990, 575), 'source: anywhere', 'below'),
                   (_tt(C, 'z3', 0.3), _end(C, 'z3'), (51, 650, 1506, 687), 'warning: anywhere is for public sites only', 'above')],
               cur=[(_tt(C, 'z1'), 800, 300), (_tt(C, 'z1', 0.2), 400, 240), (_tt(C, 'z1', 0.6), 400, 390), (_tt(C, 'z2', 0.1), 180, 532), (_tt(C, 'z2', 0.45), 540, 532), (_tt(C, 'z2', 0.75), 780, 532)]),
          dict(img=CAPS + 's02_sg_outbound.png', t0=_tt(C, 'z4'), t1=_end(C, 'z4'),
               hl=[(_tt(C, 'z4', 0.05), _tt(C, 'z4', 0.6), (69, 320, 1360, 348), 'outbound: everything out', 'below'), (_tt(C, 'z4', 0.65), _end(C, 'z4'), (1360, 682, 1506, 712), 'Create security group', 'above')],
               cur=[(_tt(C, 'z4'), 800, 300), (_tt(C, 'z4', 0.3), 400, 334), (_tt(C, 'z4', 0.7), 1432, 697)], clk=[_tt(C, 'z4', 0.85)]),
          dict(img=CAPS + 's03_sg_created.png', t0=_tt(C, 'z5'), t1=_end(C, 'z5'),
               hl=[(_tt(C, 'z5', 0.05), _tt(C, 'z5', 0.45), (232, 153, 606, 180), 'demo-web-l197', 'right'), (_tt(C, 'z5', 0.5), _end(C, 'z5'), (250, 505, 1550, 527), 'one inbound rule: HTTPS 443', 'below')],
               cur=[(_tt(C, 'z5'), 800, 300), (_tt(C, 'z5', 0.2), 420, 166), (_tt(C, 'z5', 0.6), 700, 516)]),
          dict(img=CAPS + 's04_sg_delete.png', t0=_tt(C, 'z6'), t1=_end(C, 'z6'),
               hl=[(_tt(C, 'z6', 0.05), _tt(C, 'z6', 0.45), (1476, 153, 1554, 178), 'Actions', 'left'), (_tt(C, 'z6', 0.5), _end(C, 'z6'), (524, 342, 1260, 488), 'Delete security groups', 'above')],
               cur=[(_tt(C, 'z6'), 800, 300), (_tt(C, 'z6', 0.3), 1514, 165), (_tt(C, 'z6', 0.7), 1214, 469)], clk=[_tt(C, 'z6', 0.85)])]
    return cap_scene(C, sh)

def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('root for daily work', 'user + MFA, root locked', BAD, 'x2'), ('star on everything', 'start at nothing, add', WARN, 'x3'), ('SSH open to the world', 'your own address only', PINK, 'x4'), ('keys in code', 'use a role instead', VIO, 'x5'), ('no cleanup', 'delete what you made', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    E.append(takeaway('Least privilege. Narrow rules. No stored keys.', 830, C['x6'] + 2.5, GOOD, 1700)); return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['f11'])]
    sk = ['user', 'group', 'role', 'policy', 'deny by default', 'least privilege', 'VPC', 'subnet', 'route table', 'internet gateway', 'security group']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['f11'] + 1.0 + i * 1.2)); x_ += b_.width + 24
    qs = [('What does deny by default mean?', 'f13'), ('What makes a subnet public?', 'f14'), ('Which firewall is stateful, on the server?', 'f15')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['f16'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['f16'] + 0.2))
    E.append(El(T('MC25, objectives 4 and 5', 'b', 28, TXT, maxw=960), 220, 818, C['f16'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['f17']))
    E.append(El(T('Next: lesson 198, cost and the mastery lab', 'x', 46, ACC, maxw=1700), 100, 1000, C['f18'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['f19']))
    return E
FN = dict(hook=s_hook, plan=s_plan, domain=s_domain, iam=s_iam, decide=s_decide, policy=s_policy, user=s_user, sim=s_sim, roles=s_roles, vpc=s_vpc, vlive=s_vlive, routes=s_routes, layers=s_layers, sg=s_sg, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), domain=('board', VIO), iam=('people', ACC), decide=('test', GOOD), layers=('gear', VIO), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
