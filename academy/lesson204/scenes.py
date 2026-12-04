import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson204/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5

def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _cap(C, img, ids, boxes, curs):
    hl = [(_tt(C, cid, 0.05), _end(C, cid), box, lab, pos) for cid, box, lab, pos in boxes]
    cur = [(_tt(C, cid, 0.3) if cid != ids[0] else _tt(C, cid), x, y) for cid, x, y in curs]
    return cap_scene(C, [dict(img=CAPS + img, t0=_tt(C, ids[0]), t1=_end(C, ids[1]), hl=hl, cur=cur)], label=RB)
def s_hook(C, D, dur):
    E = [El(T('Safeguards first.', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col, cid) in enumerate([('Who', 'can do what', ACC, 'h2'), ('Budget', 'warn before the bill', VIO, 'h2'), ('Network', 'private + firewalled', GOOD, 'h2')]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 32), 100 + i * 590, 280, C['h2'] + i * 2.5))
    E.append(Pop(card(1710, 200, ACC, 'Azure', [('subscription, RBAC, budget, VNet, NSG', TXT)], 44, 32), 100, 560, C['h3'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives 1 and 2.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Part 1', 'subscriptions, RBAC, budgets', ACC, 'p2'), ('Part 2', 'VNets, subnets, NSGs', VIO, 'p3'), ('Free', 'one resource, deleted after', GOOD, 'p4')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); return E
def s_hier(C, D, dur):
    E = head('The Azure hierarchy', 'Permissions flow downward.', C['r1']); E.append(ill(C['r1'] + 0.2, 1400, 172))
    st = [('Tenant', 'Entra: your identities', ACC, 'r2'), ('Management group', 'many subscriptions', VIO, 'r3'), ('Subscription', 'billing boundary', WARN, 'r4'), ('Resource group', 'folder of resources', GOOD, 'r5')]
    _row(E, C, st); E.append(takeaway('Access set high up is inherited downward.', 740, C['r6'], GOOD, 1700)); return E
def s_sublive(C, D, dur):
    return _cap(C, 'a1_subs.png', ('s1', 's4'), [('s1', (30, 388, 1530, 426), 'one row per subscription', 'below'), ('s2', (255, 396, 330, 418), 'ID (hidden)', 'below'), ('s3', (511, 396, 585, 418), 'your role: Owner', 'below'), ('s4', (1058, 396, 1285, 418), 'parent: tenant root group', 'below')],
                [('s1', 800, 300), ('s2', 300, 407), ('s3', 548, 407), ('s4', 1120, 407)])
def s_rbac(C, D, dur):
    E = head('RBAC', 'Who, what, where.', C['b1']); E.append(ill(C['b1'] + 0.2, 1400, 172))
    st = [('Who', 'user, group, app', ACC, 'b2'), ('What', 'the role', VIO, 'b2'), ('Where', 'the scope', WARN, 'b2'), ('Least privilege', 'smallest role, smallest scope', GOOD, 'b4')]
    _row(E, C, st); E.append(takeaway('Owner: all. Contributor: change. Reader: look.', 740, C['b3'], GOOD, 1700)); return E
def s_rbaclive(C, D, dur):
    sh = [dict(img=CAPS + 'a2_iam.png', t0=_tt(C, 'i1'), t1=_end(C, 'i3'),
               hl=[(_tt(C, 'i1', 0.05), _end(C, 'i1'), (20, 95, 640, 135), 'Access control (IAM)', 'below'), (_tt(C, 'i2', 0.05), _end(C, 'i2'), (353, 238, 860, 262), 'check, assignments, roles', 'below'), (_tt(C, 'i3', 0.05), _end(C, 'i3'), (368, 734, 568, 764), 'Add role assignment', 'above')],
               cur=[(_tt(C, 'i1'), 800, 300), (_tt(C, 'i2', 0.3), 600, 250), (_tt(C, 'i3', 0.3), 468, 749)]),
          dict(img=CAPS + 'a3_role.png', t0=_tt(C, 'i4'), t1=_end(C, 'i5'),
               hl=[(_tt(C, 'i4', 0.05), _end(C, 'i4'), (44, 520, 780, 545), 'Reader: view only', 'below'), (_tt(C, 'i4', 0.5), _end(C, 'i4'), (35, 433, 475, 461), 'search the roles', 'right'), (_tt(C, 'i5', 0.05), _end(C, 'i5'), (114, 198, 190, 220), 'step 2: members', 'below')],
               cur=[(_tt(C, 'i4'), 300, 532), (_tt(C, 'i4', 0.6), 250, 447), (_tt(C, 'i5', 0.3), 150, 209)])]
    return cap_scene(C, sh, label=RB)
def s_budget(C, D, dur):
    E = head('Budgets', 'A warning before the bill.', C['c1']); E.append(ill(C['c1'] + 0.2, 1400, 172))
    st = [('Amount', 'you choose, monthly', ACC, 'c1'), ('Alerts', 'email at 50, 90, 100%', GOOD, 'c2'), ('Scope', 'the subscription', VIO, 'c3'), ('Cost analysis', 'who is spending', WARN, 'c4')]
    _row(E, C, st); E.append(takeaway('A budget warns you. It does not stop resources.', 740, C['c2'] + 1.0, GOOD, 1700)); return E
def s_budgetlive(C, D, dur):
    return _cap(C, 'a4_budget.png', ('d1', 'd4'), [('d1', (24, 280, 790, 380), 'budget details', 'right'), ('d2', (237, 415, 769, 442), 'a clear name', 'right'), ('d3', (237, 462, 769, 490), 'reset: monthly', 'right'), ('d4', (237, 508, 769, 588), 'start and end dates', 'right')],
                [('d1', 800, 300), ('d2', 500, 428), ('d3', 500, 476), ('d4', 500, 548)])
def s_vnet(C, D, dur):
    E = head('Virtual networks', 'Your private network.', C['v1']); E.append(ill(C['v1'] + 0.2, 1400, 172))
    st = [('VNet', 'address space 10.0.0.0/16', ACC, 'v2'), ('Subnet', '10.0.0.0/24: 256 addresses', VIO, 'v3'), ('Tiers', 'web, app, database', WARN, 'v4'), ('Peering', 'join VNets privately', GOOD, 'v5')]
    _row(E, C, st); E.append(takeaway('Private endpoints: reach services without the internet.', 740, C['v5'] + 2.0, GOOD, 1700)); return E
def s_vnetlive(C, D, dur):
    return _cap(C, 'a5_vnet.png', ('n1', 'n5'), [('n2', (219, 193, 333, 215), 'Address space tab', 'below'), ('n3', (75, 527, 694, 626), 'starting address + size', 'right'), ('n4', (75, 637, 505, 657), '65,536 addresses', 'right'), ('n5', (46, 448, 171, 472), 'Add a subnet', 'right')],
                [('n1', 800, 300), ('n2', 276, 204), ('n3', 380, 612), ('n4', 300, 647), ('n5', 110, 460)])
def s_nsg(C, D, dur):
    E = head('Network security groups', 'The firewall of a subnet.', C['g1']); E.append(ill(C['g1'] + 0.2, 1400, 172))
    st = [('Rules', 'each has a priority', ACC, 'g2'), ('Lowest first', 'first match wins', WARN, 'g2'), ('Five fields', 'source, dest, port, protocol, action', VIO, 'g3'), ('Attached to', 'subnet or NIC', GOOD, 'g4')]
    _row(E, C, st); E.append(takeaway('Stateful: allow a request, the reply is allowed.', 740, C['g5'], GOOD, 1700)); return E
def s_nsglive(C, D, dur):
    return _cap(C, 'a8_nsg.png', ('m1', 'm5'), [('m1', (24, 95, 330, 150), 'a free NSG, made for this lesson', 'right'), ('m2', (360, 498, 1530, 606), 'default inbound rules', 'below'), ('m3', (365, 498, 1530, 528), 'same network may talk', 'below'), ('m4', (365, 578, 1530, 606), 'DenyAllInBound', 'below'), ('m5', (360, 617, 1530, 760), 'outbound defaults', 'above')],
                [('m1', 800, 300), ('m2', 700, 550), ('m3', 700, 512), ('m4', 700, 592), ('m5', 700, 690)])
def s_nsgrule(C, D, dur):
    return _cap(C, 'a9_rule.png', ('u1', 'u5'), [('u1', (852, 55, 1568, 125), 'add inbound security rule', 'left'), ('u2', (876, 155, 1531, 207), 'source: Any, an IP, a tag', 'left'), ('u3', (876, 378, 1531, 506), 'service + port', 'left'), ('u4', (876, 524, 1000, 690), 'protocol, action, priority, name', 'left')],
                [('u1', 1200, 90), ('u2', 1200, 192), ('u3', 1200, 440), ('u4', 940, 600), ('u5', 1200, 192)])
def s_cleanup(C, D, dur):
    return _cap(C, 'b1_delete.png', ('k1', 'k4'), [('k2', (545, 247, 1000, 285), 'delete the resource group', 'right'), ('k3', (545, 632, 1545, 697), 'type the name to confirm', 'above'), ('k4', (545, 721, 664, 760), 'Delete, then confirm again', 'above')],
                [('k1', 800, 300), ('k2', 700, 266), ('k3', 900, 664), ('k4', 604, 740)])
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('Owner for all', 'use Reader or Contributor', BAD, 'x2'), ('Too wide', 'subscription, not resource group', WARN, 'x3'), ('No budget', 'learn it from the invoice', PINK, 'x4'), ('Port open to Any', 'the whole internet', VIO, 'x5'), ('Lab left behind', 'delete the resource group', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['tenant', 'subscription', 'resource group', 'RBAC', 'least privilege', 'budget', 'VNet', 'subnet', 'NSG', 'lowest priority first', 'delete the group']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.6)); x_ += b_.width + 24
    qs = [('What three things does a role assignment contain?', 'y3'), ('Which priority is checked first, low or high?', 'y4'), ('How do you remove everything from a lab?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC27 objectives 1 and 2', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: VMs, App Service, storage', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, hier=s_hier, sublive=s_sublive, rbac=s_rbac, rbaclive=s_rbaclive, budget=s_budget, budgetlive=s_budgetlive, vnet=s_vnet, vnetlive=s_vnetlive, nsg=s_nsg, nsglive=s_nsglive, nsgrule=s_nsgrule, cleanup=s_cleanup, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), hier=('steps', VIO), rbac=('people', GOOD), budget=('tag', WARN), vnet=('link', ACC), nsg=('gear', VIO), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
