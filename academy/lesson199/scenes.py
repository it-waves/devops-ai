import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson199/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5


def s_hook(C, D, dur):
    E = [El(T('Who gets in? What can reach what?', 'x', 60), 100, 130, C['h1'])]
    E.append(Pop(glyph('eye', 110, BAD, True), 1620, 120, C['h1'] + 0.3))
    E.append(Pop(card(820, 220, BAD, 'Password only', [('no second step, one stolen password', TXT), ('and the account is gone', TXT)], 44, 32), 100, 330, C['h2']))
    E.append(Pop(card(820, 220, BAD, 'Exposed database', [('on a network the internet can see', TXT), ('nobody drew the layers', TXT)], 44, 32), 990, 330, C['h2'] + 1.8))
    E.append(Pop(card(1710, 190, GOOD, 'Today', [('secure the account, then design the network', TXT)], 44, 32), 100, 610, C['h3']))
    return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives 1 and 2.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Account security', 'root, MFA, admin role, cost', ACC, 'p2'), ('Engineered network', 'public, private, NAT, groups', VIO, 'p3'), ('Look only', 'nothing created, nothing billed', GOOD, 'p4')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 290, col, n, [(sb, TXT)], 40, 28), 100 + i * 590, 330, C[cid]))
    return E
def s_secure(C, D, dur):
    E = head('Account security', 'Four rules.', C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172))
    st = [('1  Root + MFA', 'password is not enough', BAD, 's2'), ('2  No daily root', 'use an admin identity', WARN, 's3'), ('3  No stored keys', 'roles, temporary access', VIO, 's4'), ('4  Cost safeguards', 'budget + cleanup', GOOD, 's5')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(410, 300, col, n, [(sb, TXT)], 38, 30), 100 + i * 440, 330, C[cid]))
    E.append(takeaway('Root is a vault key. Lock it and leave it.', 740, C['s5'] + 1.5, GOOD, 1700)); return E
def s_dash(C, D, dur):
    sh = [dict(img=CAPS + 'm01_iam_dash.png', t0=_tt(C, 'd1'), t1=_end(C, 'd5'),
               hl=[(_tt(C, 'd2', 0.05), _end(C, 'd2'), (345, 185, 1070, 232), 'root user has MFA', 'below'), (_tt(C, 'd3', 0.05), _end(C, 'd3'), (345, 247, 1070, 292), 'this user has MFA', 'below'),
                   (_tt(C, 'd4', 0.05), _end(C, 'd4'), (345, 308, 1075, 350), 'unused access keys: remove', 'below'), (_tt(C, 'd5', 0.05), _end(C, 'd5'), (345, 455, 1075, 535), 'users, roles, policies', 'below')],
               cur=[(_tt(C, 'd1'), 800, 300), (_tt(C, 'd2', 0.3), 700, 208), (_tt(C, 'd3', 0.3), 700, 270), (_tt(C, 'd4', 0.3), 1000, 329), (_tt(C, 'd5', 0.3), 700, 500)])]
    return cap_scene(C, sh)
def s_net(C, D, dur):
    E = head('Designing the network', 'Layers.', C['n1']); E.append(ill(C['n1'] + 0.2, 1400, 172))
    row = [('Internet', ACC), ('Internet gateway', PINK), ('Public subnet', GOOD), ('NAT gateway', WARN), ('Private subnet', VIO)]
    for i, (n, col) in enumerate(row): E.append(Pop(card(320, 170, col, n, [], 36), 100 + i * 350, 340, C['n1'] + 0.8 + i * 0.9))
    E.append(Pop(card(840, 330, GOOD, 'Public subnet', [('route to the internet gateway', TXT), ('load balancer only', TXT), ('faces the internet', TXT)], 40, 32), 100, 570, C['n2']))
    E.append(Pop(card(840, 330, VIO, 'Private subnet', [('no route in from the internet', TXT), ('app servers and databases', TXT), ('out through the NAT gateway', TXT)], 40, 32), 980, 570, C['n3']))
    return E
def s_subnets(C, D, dur):
    sh = [dict(img=CAPS + 'm02_subnets.png', t0=_tt(C, 'b1'), t1=_end(C, 'b3'),
               hl=[(_tt(C, 'b1', 0.2), _end(C, 'b1'), (232, 165, 450, 190), 'Subnets (6)', 'below'), (_tt(C, 'b2', 0.05), _tt(C, 'b2', 0.5), (1030, 255, 1250, 395), 'all in one VPC', 'below'), (_tt(C, 'b2', 0.5), _end(C, 'b2'), (232, 255, 1555, 395), 'six subnets, default network', 'below')],
               cur=[(_tt(C, 'b1'), 800, 300), (_tt(C, 'b1', 0.4), 340, 178), (_tt(C, 'b2', 0.3), 1100, 320), (_tt(C, 'b3', 0.3), 800, 500)])]
    return cap_scene(C, sh)
def s_wizard(C, D, dur):
    sh = [dict(img=CAPS + 'm03_vpc_wizard.png', t0=_tt(C, 'w1'), t1=_end(C, 'w2'),
               hl=[(_tt(C, 'w1', 0.1), _end(C, 'w1'), (92, 315, 488, 350), 'VPC and more', 'right'), (_tt(C, 'w2', 0.05), _end(C, 'w2'), (570, 285, 1465, 640), 'the design, drawn for you', 'above')],
               cur=[(_tt(C, 'w1'), 800, 300), (_tt(C, 'w1', 0.5), 390, 332), (_tt(C, 'w2', 0.3), 1050, 450)]),
          dict(img=CAPS + 'm04_nat.png', t0=_tt(C, 'w3'), t1=_end(C, 'w5'),
               hl=[(_tt(C, 'w3', 0.05), _end(C, 'w3'), (90, 440, 490, 530), 'NAT gateway: charges apply', 'right'), (_tt(C, 'w4', 0.05), _end(C, 'w4'), (90, 500, 490, 530), 'per hour + per GB', 'right'),
                   (_tt(C, 'w5', 0.05), _end(C, 'w5'), (90, 625, 490, 690), 'VPC endpoints: reach S3 directly', 'right')],
               cur=[(_tt(C, 'w3'), 800, 300), (_tt(C, 'w3', 0.4), 300, 515), (_tt(C, 'w5', 0.3), 300, 660)])]
    return cap_scene(C, sh)
def s_sg(C, D, dur):
    E = head('Security groups that chain', 'Each layer trusts the one above.', C['g1']); E.append(ill(C['g1'] + 0.2, 1400, 172))
    st = [('Load balancer group', 'from the internet: 443', ACC, 'g2'), ('Application group', 'only from the load balancer group', VIO, 'g3'), ('Database group', 'only from the application group', GOOD, 'g4')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 290, col, n, [(sb, TXT)], 38, 28), 100 + i * 590, 330, C[cid]))
    E.append(takeaway('A breach in one layer stays small.', 700, C['g5'] + 0.3, GOOD, 1700)); return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('daily root use', 'admin identity + MFA', BAD, 'x2'), ('old access keys', 'delete what is unused', WARN, 'x3'), ('public database', 'keep it private', PINK, 'x4'), ('NAT left running', 'bills by the hour', VIO, 'x5'), ('open to everyone', 'allow the layer above', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    E.append(takeaway('Lock root. Layer the network. Watch the NAT.', 830, C['x6'] + 2.5, GOOD, 1700)); return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['r1'])]
    sk = ['root + MFA', 'admin role', 'delete old keys', 'public subnet', 'private subnet', 'route table', 'NAT gateway', 'endpoint', 'chained groups']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['r1'] + 1.0 + i * 1.5)); x_ += b_.width + 24
    qs = [('Why not use root every day?', 'r3'), ('What makes a subnet private?', 'r4'), ('Why is a NAT gateway a cost risk?', 'r5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['r6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['r6'] + 0.2))
    E.append(El(T('MC26, objectives 1 and 2', 'b', 28, TXT, maxw=960), 220, 818, C['r6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['r7']))
    E.append(El(T('Next: servers and storage', 'x', 46, ACC, maxw=1700), 100, 1000, C['r8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['r9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, secure=s_secure, dash=s_dash, net=s_net, subnets=s_subnets, wizard=s_wizard, sg=s_sg, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), secure=('eye', BAD), net=('grid', VIO), sg=('link', GOOD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
