import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson209/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _shot(C, img, a, b, hls=(), curs=(), fa=0.0, fb=None):
    t0 = _tt(C, a, fa); t1 = _end(C, b) if fb is None else _tt(C, b, fb)
    hl = [(_tt(C, cid, f0), (_end(C, cid) if f1 >= 1 else _tt(C, cid, f1)), box, lab, pos) for cid, f0, f1, box, lab, pos in hls]
    cur = [(t0, 800, 300)] + [(_tt(C, cid, f), x, y) for cid, f, x, y in curs]
    return dict(img=CAPS + img, t0=t0, t1=t1, hl=hl, cur=cur)

def s_hook(C, D, dur):
    E = [El(T('Public or private?', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Subnets', 'where servers sit', ACC), ('Routes', 'where traffic goes', VIO), ('Rules', 'what is allowed', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 32), 100 + i * 590, 280, C['h3'] + i * 1.0))
    E.append(Pop(card(1710, 200, WARN, 'Then', [('build it for real in the Azure portal', TXT)], 44, 32), 100, 560, C['h4'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives 1 and 2 of Cloud Networking and Security.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Big picture', 'public, private, 4 tools', ACC, 'p2'), ('Real demo', 'subnets, routes, NSG', VIO, 'p3'), ('Look only', 'NAT gateway, billable', WARN, 'p4')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); E.append(takeaway('Free resources, one group, deleted at the end.', 740, C['p4'], GOOD, 1700)); return E
def s_bound(C, D, dur):
    E = head('Public and private', 'Traffic crosses only where you allow it.', C['b1']); E.append(ill(C['b1'] + 0.2, 1400, 172))
    st = [('Public', 'reachable from the internet', ACC, 'b2'), ('Private', 'nobody can start a call', VIO, 'b3'), ('Outbound', 'private going out, controlled', WARN, 'b4'), ('You design', 'where, how, who', GOOD, 'b5')]
    _row(E, C, st); return E
def s_vnet(C, D, dur):
    E = head('Virtual networks and subnets', 'Your private address space in Azure.', C['v1']); E.append(ill(C['v1'] + 0.2, 1400, 172))
    st = [('Virtual network', 'one big address range', ACC, 'v1'), ('CIDR', '10.0.0.0/16, size after the slash', VIO, 'v2'), ('Subnets', 'smaller pieces, one purpose', GOOD, 'v3'), ('5 reserved', '/24 gives 251 usable', WARN, 'v4')]
    _row(E, C, st); return E
def s_vnetlive(C, D, dur):
    sh = [_shot(C, 'v1_basics.png', 'a1', 'a1', hls=[('a1', 0.05, 0.4, (340, 290, 928, 320), 'the resource group', 'right'), ('a1', 0.4, 0.7, (340, 456, 928, 486), 'the name', 'right'), ('a1', 0.7, 1, (340, 500, 928, 530), 'the region', 'right')], curs=[('a1', 0.2, 640, 305), ('a1', 0.55, 640, 471), ('a1', 0.85, 640, 515)]),
          _shot(C, 's1_subnets_default.png', 'a2', 'a2', hls=[('a2', 0.05, 0.6, (350, 400, 1000, 440), 'default: 10.0.0.0/24', 'below'), ('a2', 0.6, 1, (840, 400, 1000, 440), '251 available', 'below')], curs=[('a2', 0.3, 600, 418), ('a2', 0.8, 900, 418)]),
          _shot(C, 's2_add_subnet.png', 'a3', 'a3', hls=[('a3', 0.05, 1, (350, 180, 440, 218), '+ Subnet', 'below')], curs=[('a3', 0.5, 400, 198)]),
          _shot(C, 's3_private_name.png', 'a4', 'a4', hls=[('a4', 0.05, 0.5, (852, 256, 1532, 286), 'a name that says its purpose', 'left'), ('a4', 0.5, 1, (852, 462, 1532, 492), 'starts at 10.0.1.0', 'left')], curs=[('a4', 0.3, 1100, 270), ('a4', 0.8, 1100, 477)]),
          _shot(C, 's4_subnet_bottom.png', 'a5', 'a5', hls=[('a5', 0.05, 0.7, (546, 400, 1532, 600), 'advanced options: leave as is', 'above'), ('a5', 0.7, 1, (546, 664, 644, 694), 'Add', 'right')], curs=[('a5', 0.4, 1000, 500), ('a5', 0.9, 595, 679)])]
    return cap_scene(C, sh, label=RB)
def s_route(C, D, dur):
    E = head('Route tables', 'Where does the traffic go next?', C['r1']); E.append(ill(C['r1'] + 0.2, 1400, 172))
    st = [('A route', 'destination plus next hop', ACC, 'r1'), ('Default routes', 'Azure adds them', VIO, 'r2'), ('Route table', 'your routes, per subnet', GOOD, 'r3'), ('Next hop: none', 'a dead end, on purpose', BAD, 'r4')]
    _row(E, C, st); return E
def s_routelive(C, D, dur):
    sh = [_shot(C, 'r1_rt_form.png', 't1', 't1', hls=[('t1', 0.05, 0.4, (340, 404, 892, 434), 'our resource group', 'right'), ('t1', 0.4, 0.7, (340, 552, 892, 582), 'route table name', 'right'), ('t1', 0.7, 1, (247, 687, 412, 716), 'Review + create', 'above')], curs=[('t1', 0.2, 600, 419), ('t1', 0.55, 600, 567), ('t1', 0.85, 330, 701)]),
          _shot(C, 'r2_routes_empty.png', 't2', 't2', hls=[('t2', 0.05, 0.5, (350, 410, 1544, 434), 'no routes yet', 'below'), ('t2', 0.5, 1, (350, 180, 426, 218), 'Add', 'below')], curs=[('t2', 0.3, 800, 420), ('t2', 0.8, 390, 199)]),
          _shot(C, 'r3_add_route.png', 't3', 't3', hls=[('t3', 0.05, 0.5, (876, 216, 1544, 254), 'route name', 'left'), ('t3', 0.5, 1, (876, 358, 1544, 396), 'destination: every address', 'left')], curs=[('t3', 0.3, 1100, 235), ('t3', 0.8, 1100, 377)]),
          _shot(C, 'r4_nexthop.png', 't4', 't4', hls=[('t4', 0.05, 1, (876, 458, 1544, 708), 'five next hop types', 'left')], curs=[('t4', 0.5, 1100, 580)]),
          _shot(C, 'r5_none.png', 't5', 't5', hls=[('t5', 0.05, 0.6, (876, 410, 1544, 448), 'next hop: none', 'left'), ('t5', 0.6, 1, (545, 668, 663, 706), 'Add', 'right')], curs=[('t5', 0.3, 1100, 429), ('t5', 0.8, 604, 687)]),
          _shot(C, 'r6_route_added.png', 't6', 't6', hls=[('t6', 0.05, 0.5, (1140, 66, 1562, 158), 'route added', 'left'), ('t6', 0.5, 1, (350, 438, 1544, 480), '0.0.0.0/0, next hop none', 'below')], curs=[('t6', 0.3, 1350, 112), ('t6', 0.8, 800, 459)]),
          _shot(C, 'r7_assoc_form.png', 't7', 't7', hls=[('t7', 0.05, 1, (876, 178, 1544, 276), 'associate to a subnet', 'left')], curs=[('t7', 0.5, 1100, 228)]),
          _shot(C, 'r8_assoc_dd.png', 't8', 't8', hls=[('t8', 0.05, 1, (876, 288, 1544, 442), 'the subnet list', 'left')], curs=[('t8', 0.5, 1100, 360)]),
          _shot(C, 'r9_assoc_picked.png', 't9', 't9', hls=[('t9', 0.05, 0.6, (876, 247, 1544, 277), 'private-subnet only', 'left'), ('t9', 0.6, 1, (876, 679, 974, 709), 'OK', 'right')], curs=[('t9', 0.3, 1100, 262), ('t9', 0.8, 925, 694)]),
          _shot(C, 'r10_assoc_saved.png', 't10', 't10', hls=[('t10', 0.05, 0.5, (1140, 66, 1562, 158), 'saved for the subnet', 'left'), ('t10', 0.5, 1, (350, 306, 1544, 342), 'private-subnet, 10.0.1.0/24', 'below')], curs=[('t10', 0.3, 1350, 112), ('t10', 0.8, 800, 324)])]
    return cap_scene(C, sh, label=RB)
def s_nsg(C, D, dur):
    E = head('Network security groups', 'Is this traffic allowed?', C['n1']); E.append(ill(C['n1'] + 0.2, 1400, 172))
    st = [('A rule', 'priority, port, source, action', ACC, 'n2'), ('Lowest first', 'first match wins', VIO, 'n3'), ('3 defaults', 'deny all inbound at the end', WARN, 'n4'), ('Deny by default', 'allow only what you need', GOOD, 'n5')]
    _row(E, C, st); return E
def s_nsglive(C, D, dur):
    sh = [_shot(C, 'n1_nsg_basics.png', 's1', 's1', hls=[('s1', 0.05, 0.4, (340, 328, 938, 358), 'our resource group', 'right'), ('s1', 0.4, 0.75, (340, 446, 938, 476), 'nsg-private', 'right'), ('s1', 0.75, 1, (340, 493, 938, 523), 'region', 'right')], curs=[('s1', 0.2, 640, 343), ('s1', 0.55, 640, 461), ('s1', 0.9, 640, 508)]),
          _shot(C, 'n2_nsg_review.png', 's2', 's2', hls=[('s2', 0.05, 0.5, (24, 162, 1544, 222), 'Validation passed', 'below'), ('s2', 0.5, 1, (24, 679, 122, 707), 'Create', 'above')], curs=[('s2', 0.3, 400, 192), ('s2', 0.8, 73, 693)]),
          _shot(C, 'n3_default_rules.png', 's3', 's3', hls=[('s3', 0.05, 0.5, (350, 406, 1544, 524), 'three default rules, 65000 and up', 'below'), ('s3', 0.5, 1, (350, 484, 1544, 524), 'DenyAllInBound', 'below')], curs=[('s3', 0.3, 800, 445), ('s3', 0.8, 700, 503)]),
          _shot(C, 'n4_add_rule.png', 's4', 's4', hls=[('s4', 0.05, 0.4, (876, 178, 1530, 208), 'source', 'left'), ('s4', 0.4, 0.7, (876, 388, 1530, 430), 'service', 'left'), ('s4', 0.7, 1, (876, 476, 1530, 506), 'destination port', 'left')], curs=[('s4', 0.2, 1200, 193), ('s4', 0.55, 1200, 408), ('s4', 0.85, 1200, 491)]),
          _shot(C, 'n5_rule_filled.png', 's5', 's5', hls=[('s5', 0.05, 0.4, (876, 475, 1530, 503), 'port 443', 'left'), ('s5', 0.4, 0.7, (876, 578, 960, 604), 'TCP', 'left'), ('s5', 0.7, 1, (876, 661, 974, 691), 'Add', 'right')], curs=[('s5', 0.2, 1200, 490), ('s5', 0.55, 920, 591), ('s5', 0.9, 925, 676)]),
          _shot(C, 'n6_rule_added.png', 's6', 's7', hls=[('s6', 0.05, 1, (350, 406, 1544, 444), 'allow-https-in, priority 100, port 443', 'below'), ('s7', 0.05, 1, (1112, 406, 1180, 444), 'source: Any', 'below')], curs=[('s6', 0.5, 800, 425), ('s7', 0.5, 1146, 425)]),
          _shot(C, 'n7_nsg_assoc.png', 's8', 's9', hls=[('s8', 0.05, 1, (355, 293, 1538, 330), 'private-subnet', 'below'), ('s9', 0.05, 1, (1140, 66, 1562, 158), 'saved for the subnet', 'left')], curs=[('s8', 0.5, 800, 312), ('s9', 0.5, 1350, 112)]),
          _shot(C, 'a1_subnets_assoc.png', 's10', 's10', hls=[('s10', 0.05, 1, (1150, 440, 1380, 480), 'nsg-private and rt-private', 'above')], curs=[('s10', 0.3, 1190, 460), ('s10', 0.8, 1330, 460)])]
    return cap_scene(C, sh, label=RB)
def s_nat(C, D, dur):
    E = head('NAT gateway', 'Private servers, going out.', C['g1']); E.append(ill(C['g1'] + 0.2, 1400, 172))
    st = [('Private server', 'sends traffic out', VIO, 'g2'), ('NAT gateway', 'swaps private for public address', ACC, 'g2'), ('Replies come back', 'no inbound connections', GOOD, 'g2')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); E.append(Pop(badge('BILLABLE: look only, we do not create it', F('b', 32), INK, PINK, padx=24, pady=12), 100, 740, C['g3'])); return E
def s_natlive(C, D, dur):
    sh = [_shot(C, 'g1_nat_basics.png', 'u1', 'u1', hls=[('u1', 0.05, 1, (24, 180, 630, 216), 'Basics, Outbound IP, Networking, Tags', 'below')], curs=[('u1', 0.3, 240, 198), ('u1', 0.8, 560, 198)]),
          _shot(C, 'g2_nat_net.png', 'u2', 'u2', hls=[('u2', 0.05, 0.5, (130, 180, 232, 216), 'Outbound IP', 'below'), ('u2', 0.5, 1, (340, 294, 892, 392), 'choose the network and subnets', 'right')], curs=[('u2', 0.3, 180, 198), ('u2', 0.8, 620, 340)])]
    return cap_scene(C, sh, label=RB)
def s_cleanup(C, D, dur):
    E = head('Cleanup', 'Delete the resource group.', C['k1']); E.append(ill(C['k1'] + 0.2, 1400, 172))
    st = [('One group', 'everything inside goes', ACC, 'k1'), ('Type the name', 'a safety check', WARN, 'k1'), ('Permanent', 'no undo', BAD, 'k1')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); return E
def s_cleanlive(C, D, dur):
    sh = [_shot(C, 'd1_rg_overview.png', 'd1', 'd1', hls=[('d1', 0.05, 0.5, (390, 458, 1496, 616), 'three resources, one group', 'above'), ('d1', 0.5, 1, (689, 318, 925, 356), 'Delete resource group', 'below')], curs=[('d1', 0.3, 900, 540), ('d1', 0.8, 807, 337)]),
          _shot(C, 'd2_delete_panel.png', 'd2', 'd2', hls=[('d2', 0.05, 0.4, (546, 332, 1140, 356), '3 resources being deleted', 'right'), ('d2', 0.4, 1, (546, 418, 1544, 538), 'check the list and the name', 'above')], curs=[('d2', 0.3, 800, 344), ('d2', 0.7, 900, 480)]),
          _shot(C, 'd3_typed.png', 'd3', 'd3', hls=[('d3', 0.05, 0.6, (546, 614, 1544, 652), 'type the group name', 'above'), ('d3', 0.6, 1, (546, 677, 662, 715), 'Delete', 'right')], curs=[('d3', 0.3, 900, 633), ('d3', 0.8, 604, 696)]),
          _shot(C, 'd4_confirm.png', 'd4', 'd4', hls=[('d4', 0.05, 0.6, (837, 298, 1253, 562), 'permanent, cannot be undone', 'right'), ('d4', 0.6, 1, (968, 494, 1086, 533), 'Delete', 'below')], curs=[('d4', 0.3, 1040, 420), ('d4', 0.8, 1027, 514)]),
          _shot(C, 'd5_gone.png', 'd5', 'd5', hls=[('d5', 0.05, 0.4, (24, 224, 330, 262), 'filter: lab209', 'below'), ('d5', 0.4, 1, (400, 520, 1160, 560), 'no resource groups match: gone', 'above')], curs=[('d5', 0.3, 180, 243), ('d5', 0.8, 780, 540)])]
    return cap_scene(C, sh, label=RB)
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('Overlapping ranges', 'plan before you build', BAD, 'x2'), ('Not attached', 'route table or NSG idle', WARN, 'x3'), ('Port open to all', 'when one subnet needs it', PINK, 'x4'), ('Next hop none', 'by mistake', VIO, 'x5'), ('NAT left running', 'always clean up', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['virtual network', 'subnets', 'CIDR', 'route table', 'next hop', 'NSG', 'priority', 'deny by default', 'NAT gateway', 'attach it', 'clean up']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.2)); x_ += b_.width + 24
    qs = [('Why does a route table do nothing until it is attached?', 'y3'), ('Which NSG rule is checked first, 100 or 65000?', 'y4'), ('What is a NAT gateway for?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC28 objectives 1 and 2', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: Ingress, TLS and Private Endpoints', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, bound=s_bound, vnet=s_vnet, vnetlive=s_vnetlive, route=s_route, routelive=s_routelive, nsg=s_nsg, nsglive=s_nsglive, nat=s_nat, natlive=s_natlive, cleanup=s_cleanup, cleanlive=s_cleanlive, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), bound=('eye', GOOD), vnet=('server', ACC), route=('link', VIO), nsg=('test', WARN), nat=('rocket', VIO), cleanup=('doc', BAD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
