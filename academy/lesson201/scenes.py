import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson201/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5

def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def s_hook(C, D, dur):
    E = [El(T('Name. Padlock. Container.', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Load balancer', 'shares the work', ACC), ('DNS name', 'not an IP address', VIO), ('TLS certificate', 'the padlock', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 40, 30), 100 + i * 590, 280, C['h2'] + i * 1.2))
    E.append(Pop(card(1710, 200, ACC, 'Then', [('put the application in a container, store the image in a registry', TXT)], 44, 32), 100, 560, C['h3'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives 5 and 6.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Reach the app', 'load balancer, Route 53, ACM', ACC, 'p2'), ('Containers', 'ECR and running an image', VIO, 'p3'), ('Look only', 'nothing created, nothing billed', GOOD, 'p4')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); return E
def s_alb(C, D, dur):
    E = head('The load balancer', 'The front door.', C['a1']); E.append(ill(C['a1'] + 0.2, 1400, 172))
    row = [('Users', ACC), ('Load balancer', PINK), ('Server, zone A', GOOD), ('Server, zone B', VIO)]
    for i, (n, col) in enumerate(row): E.append(Pop(card(380, 170, col, n, [], 36), 100 + i * 420, 330, C['a2'] + i * 0.8))
    st = [('Listener', 'waits on a port, like 443', ACC, 'a4'), ('Target group', 'the list of servers', VIO, 'a4'), ('Rules', 'which request goes where', GOOD, 'a4')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 250, col, n, [(sb, TXT)], 38, 28), 100 + i * 590, 560, C[cid] + i * 1.4))
    E.append(Pop(card(500, 170, WARN, 'Health check', [('bad server removed', TXT)], 34, 28), 1250, 330, C['a3'])); return E
def s_elb(C, D, dur):
    sh = [dict(img=CAPS + 'p01_elb_types.png', t0=_tt(C, 'l1'), t1=_end(C, 'l5'),
               hl=[(_tt(C, 'l1', 0.05), _end(C, 'l1'), (50, 95, 450, 125), 'choose a load balancer type', 'below'), (_tt(C, 'l2', 0.05), _end(C, 'l2'), (68, 228, 340, 252), 'Application LB: web and containers', 'below'),
                   (_tt(C, 'l3', 0.05), _end(C, 'l3'), (362, 228, 640, 252), 'Network LB: TCP, UDP, speed', 'below'), (_tt(C, 'l4', 0.05), _end(C, 'l4'), (656, 228, 930, 252), 'Gateway LB: security appliances', 'below'),
                   (_tt(C, 'l5', 0.05), _end(C, 'l5'), (66, 694, 132, 722), 'Create (we do not)', 'right')],
               cur=[(_tt(C, 'l1'), 800, 300), (_tt(C, 'l2', 0.3), 200, 242), (_tt(C, 'l3', 0.3), 480, 242), (_tt(C, 'l4', 0.3), 780, 242), (_tt(C, 'l5', 0.3), 100, 708)])]
    return cap_scene(C, sh)
def s_dns(C, D, dur):
    E = head('DNS and Route 53', 'A name to an address.', C['d1']); E.append(ill(C['d1'] + 0.2, 1400, 172))
    st = [('Hosted zone', 'all records of one domain', ACC, 'd2'), ('A record', 'name to an IP address', VIO, 'd3'), ('Alias record', 'name to an AWS resource, free', GOOD, 'd3'), ('CNAME', 'one name to another name', WARN, 'd3')]
    _row(E, C, st); E[-2] = E[-2]
    E.append(takeaway('TTL: how long others remember the answer.', 740, C['d4'], GOOD, 1700)); return E
def s_route53(C, D, dur):
    sh = [dict(img=CAPS + 'p02_route53.png', t0=_tt(C, 'z1'), t1=_end(C, 'z4'),
               hl=[(_tt(C, 'z1', 0.05), _end(C, 'z1'), (50, 95, 400, 125), 'Create hosted zone', 'below'), (_tt(C, 'z2', 0.05), _tt(C, 'z2', 0.4), (68, 238, 1008, 268), 'domain name', 'below'), (_tt(C, 'z2', 0.4), _end(C, 'z2'), (68, 472, 1008, 524), 'public or private zone', 'below'),
                   (_tt(C, 'z3', 0.05), _end(C, 'z3'), (68, 582, 1008, 670), 'tier: Standard or Advanced', 'above'), (_tt(C, 'z4', 0.05), _end(C, 'z4'), (50, 95, 1008, 125), 'small monthly fee: not created', 'below')],
               cur=[(_tt(C, 'z1'), 800, 300), (_tt(C, 'z2', 0.2), 400, 253), (_tt(C, 'z2', 0.7), 400, 498), (_tt(C, 'z3', 0.3), 400, 626), (_tt(C, 'z4', 0.3), 800, 400)])]
    return cap_scene(C, sh)
def s_tls(C, D, dur):
    E = head('TLS certificates', 'The padlock.', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172))
    st = [('Encrypts', 'and proves who you are', ACC, 't1'), ('ACM', 'free public certificates, auto renewal', VIO, 't2'), ('Prove the domain', 'with a DNS record', WARN, 't3'), ('HTTPS listener', 'port 443 + certificate', GOOD, 't4')]
    _row(E, C, st); E.append(takeaway('Port 80 redirects to port 443.', 740, C['t4'] + 1.5, GOOD, 1700)); return E
def s_acm(C, D, dur):
    sh = [dict(img=CAPS + 'p03_acm.png', t0=_tt(C, 'm1'), t1=_end(C, 'm4'),
               hl=[(_tt(C, 'm1', 0.05), _end(C, 'm1'), (50, 95, 330, 125), 'Request certificate', 'below'), (_tt(C, 'm2', 0.05), _end(C, 'm2'), (75, 203, 740, 236), 'public: free, trusted by browsers', 'below'),
                   (_tt(C, 'm3', 0.05), _end(C, 'm3'), (75, 243, 740, 262), 'private: needs a paid CA', 'below'), (_tt(C, 'm4', 0.05), _end(C, 'm4'), (1460, 390, 1514, 420), 'Next', 'left')],
               cur=[(_tt(C, 'm1'), 800, 300), (_tt(C, 'm2', 0.3), 300, 218), (_tt(C, 'm3', 0.3), 300, 252), (_tt(C, 'm4', 0.3), 1485, 405)])]
    return cap_scene(C, sh)
def s_ecr(C, D, dur):
    E = head('Containers and ECR', 'From code to users.', C['e1']); E.append(ill(C['e1'] + 0.2, 1400, 172))
    st = [('1  Build', 'make the image', ACC, 'e3'), ('2  Log in', 'to the registry', VIO, 'e3'), ('3  Tag', 'with the repository address', WARN, 'e3'), ('4  Push', 'image goes to ECR', GOOD, 'e3')]
    _row(E, C, [(a, b, c_, d) for a, b, c_, d in st])
    E.append(takeaway('A service pulls the image and runs it behind the load balancer.', 740, C['e4'], GOOD, 1700)); return E
def s_ecrlive(C, D, dur):
    sh = [dict(img=CAPS + 'p04_ecr.png', t0=_tt(C, 'c1'), t1=_end(C, 'c5'),
               hl=[(_tt(C, 'c1', 0.05), _end(C, 'c1'), (50, 95, 500, 125), 'Create private repository', 'below'), (_tt(C, 'c2', 0.05), _end(C, 'c2'), (68, 218, 1488, 248), 'registry address + repo name', 'below'),
                   (_tt(C, 'c3', 0.05), _end(C, 'c3'), (68, 350, 500, 455), 'immutable tags are safer', 'right'), (_tt(C, 'c4', 0.05), _end(C, 'c4'), (68, 600, 1488, 745), 'encryption cannot change later', 'above'),
                   (_tt(C, 'c5', 0.05), _end(C, 'c5'), (68, 740, 1488, 770), 'scroll: image scanning, turn on', 'above')],
               cur=[(_tt(C, 'c1'), 800, 300), (_tt(C, 'c2', 0.3), 800, 233), (_tt(C, 'c3', 0.3), 90, 432), (_tt(C, 'c4', 0.3), 400, 655), (_tt(C, 'c5', 0.3), 800, 720)])]
    return cap_scene(C, sh)
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('DNS to a server IP', 'point at the load balancer', BAD, 'x2'), ('no HTTPS', 'certificate + redirect', WARN, 'x3'), ('latest tag in prod', 'fixed, immutable tags', PINK, 'x4'), ('no image scan', 'turn scanning on', VIO, 'x5'), ('LB left running', 'bills by the hour', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    E.append(takeaway('Name it. Encrypt it. Pin the version.', 830, C['x6'] + 2.5, GOOD, 1700)); return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['r1'])]
    sk = ['load balancer', 'listener', 'target group', 'Route 53', 'alias record', 'ACM certificate', 'HTTPS', 'ECR', 'immutable tags', 'image scan']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['r1'] + 1.0 + i * 1.5)); x_ += b_.width + 24
    qs = [('What does a target group hold?', 'r3'), ('Why use an alias record?', 'r4'), ('Why make image tags immutable?', 'r5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['r6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['r6'] + 0.2))
    E.append(El(T('MC26, objectives 5 and 6', 'b', 28, TXT, maxw=960), 220, 818, C['r6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['r7']))
    E.append(El(T('Next: monitoring, logs, secrets', 'x', 46, ACC, maxw=1700), 100, 1000, C['r8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['r9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, alb=s_alb, elb=s_elb, dns=s_dns, route53=s_route53, tls=s_tls, acm=s_acm, ecr=s_ecr, ecrlive=s_ecrlive, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), alb=('server', VIO), dns=('link', GOOD), tls=('eye', WARN), ecr=('box' if False else 'grid', VIO), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
