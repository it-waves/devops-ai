import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson212/caps/'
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
    E = [El(T('The site will not load', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('"It is DNS"', 'guess one', WARN), ('"It is the firewall"', 'guess two', BAD), ('"It is the certificate"', 'guess three', VIO)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 40, 32), 100 + i * 590, 280, C['h2'] + i * 1.8))
    E.append(Pop(card(1710, 200, GOOD, 'Today', [('check in the right order, then review a deployment for exposure', TXT)], 44, 32), 100, 560, C['h4'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives 7 and 8 of Cloud Networking and Security.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Diagnose', 'DNS, routing, firewall, TLS', ACC, 'p2'), ('Review', 'exposure and mistakes', VIO, 'p2'), ('Real demo', 'AWS console, free, deleted', GOOD, 'p3')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); E.append(takeaway('Local demos are labelled. AWS demos are real.', 740, C['p3'], WARN, 1700)); return E
def s_method(C, D, dur):
    E = head('The checking order', 'Outside in, one layer at a time.', C['m1']); E.append(ill(C['m1'] + 0.2, 1400, 172))
    st = [('1  DNS', 'name to address', ACC, 'm2'), ('2  Route', 'a path exists', VIO, 'm3'), ('3  Firewall', 'the port is allowed', WARN, 'm4'), ('4  TLS', 'valid, trusted, right name', PINK, 'm5'), ('5  App', 'only then, logs', GOOD, 'm6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 30), 100 + (i % 3) * 590, 330 + (i // 3) * 260, C[cid]))
    E.append(takeaway('dig / nslookup  ·  route table  ·  security group  ·  openssl', 880, C['m6'], ACC, 1700)); return E
def s_symptoms(C, D, dur):
    E = head('Read the symptom', 'The symptom points to the layer.', C['n1']); E.append(ill(C['n1'] + 0.2, 1400, 172))
    st = [('Name not found', 'DNS', ACC, 'n2'), ('Refused', 'nothing listening: app or port', WARN, 'n3'), ('Timeout', 'firewall or route drops it', BAD, 'n4'), ('Certificate error', 'TLS: trust or name', PINK, 'n5')]
    _row(E, C, st, 410, 300, 4, 330, 36, 28); return E
def s_dnsdemo(C, D, dur):
    E = head('Read real errors', 'Local demo on my own machine.', C['o1']); E.append(ill(C['o1'] + 0.2, 1400, 172))
    E.append(Pop(badge('LOCAL DEMO  ·  not AWS', F('b', 30), INK, PINK, padx=24, pady=12), 100, 320, C['o1'] + 0.3))
    E.append(Pop(card(1720, 170, ACC, '$ curl http://shop.lab212.test:8080/', [('curl: (6) Could not resolve host: shop.lab212.test', TXT), ('no address for the name: a DNS problem', TXT)], 30, 30), 100, 400, C['o2']))
    E.append(Pop(card(1720, 170, WARN, '$ curl http://localhost:8080/    (nothing is listening)', [('curl: (7) Failed to connect to localhost port 8080 ... Couldn\'t connect to server', TXT), ('refused: the address is fine, the app is not there', TXT)], 30, 30), 100, 590, C['o3']))
    E.append(Pop(card(1720, 170, GOOD, '$ curl --resolve shop.lab212.test:8080:127.0.0.1 http://shop.lab212.test:8080/', [('<h1>lab212 shop</h1>', TXT), ('name fixed, server running: the page answers', TXT)], 30, 30), 100, 780, C['o4']))
    E.append(takeaway('Timeouts need a real network: next, the AWS console.', 980, C['o5'], WARN, 1700)); return E
def s_vpclive(C, D, dur):
    sh = [_shot(C, 'v1_created.png', 'v1', 'v1', hls=[('v1', 0.05, 0.5, (231, 202, 570, 226), 'our lab VPC: vpc-lab212', 'below'), ('v1', 0.5, 1, (1227, 378, 1530, 412), 'range 10.30.0.0/16', 'below')], curs=[('v1', 0.3, 400, 214), ('v1', 0.8, 1380, 395)]),
          _shot(C, 'r1_localonly.png', 'v2', 'v3', hls=[('v2', 0.05, 1, (251, 535, 1535, 557), 'one route: 10.30.0.0/16 local', 'below'), ('v3', 0.05, 1, (251, 510, 1535, 560), 'no route to the internet', 'below')], curs=[('v2', 0.5, 600, 546)]),
          _shot(C, 'g1_form.png', 'v4', 'v4', hls=[('v4', 0.05, 0.6, (75, 301, 884, 323), 'name: igw-lab212', 'below'), ('v4', 0.6, 1, (1165, 529, 1314, 551), 'Create internet gateway', 'above')], curs=[('v4', 0.3, 480, 312), ('v4', 0.8, 1240, 540)]),
          _shot(C, 'g2_detached.png', 'v5', 'v5', hls=[('v5', 0.05, 1, (580, 297, 700, 316), 'State: Detached', 'right')], curs=[('v5', 0.5, 620, 305)]),
          _shot(C, 'g3_attached.png', 'v6', 'v6', hls=[('v6', 0.05, 0.5, (580, 314, 650, 330), 'State: Attached', 'right'), ('v6', 0.5, 1, (907, 314, 1095, 330), 'attached to vpc-lab212', 'below')], curs=[('v6', 0.3, 610, 322), ('v6', 0.8, 1000, 322)]),
          _shot(C, 'r2_addroute.png', 'v7', 'v7', hls=[('v7', 0.05, 0.4, (75, 305, 418, 328), 'destination: 0.0.0.0/0', 'below'), ('v7', 0.4, 1, (433, 305, 777, 358), 'target: the internet gateway', 'below')], curs=[('v7', 0.2, 250, 316), ('v7', 0.7, 600, 330)]),
          _shot(C, 'r3_withigw.png', 'v8', 'v8', hls=[('v8', 0.05, 0.5, (251, 594, 1535, 613), 'default route to the gateway', 'above'), ('v8', 0.5, 1, (251, 594, 1535, 636), 'two routes now', 'below')], curs=[('v8', 0.3, 700, 603), ('v8', 0.8, 700, 626)])]
    return cap_scene(C, sh, label=RB)
def s_fwlive(C, D, dur):
    sh = [_shot(C, 's1_open22.png', 'f1', 'f1', hls=[('f1', 0.05, 1, (68, 215, 566, 242), 'VPC field: vpc-lab212', 'below')], curs=[('f1', 0.5, 300, 228)]),
          _shot(C, 's1_open22.png', 'f2', 'f2', hls=[('f2', 0.05, 0.5, (430, 358, 652, 384), 'port 22 = SSH', 'below'), ('f2', 0.5, 1, (50, 490, 1506, 525), 'warning: 0.0.0.0/0 allows all addresses', 'above')], curs=[('f2', 0.3, 540, 371), ('f2', 0.8, 700, 507)]),
          _shot(C, 's2_created.png', 'f3', 'f3', hls=[('f3', 0.05, 1, (250, 505, 1540, 527), 'SSH, 22, source 0.0.0.0/0: exposed', 'above')], curs=[('f3', 0.5, 1430, 516)]),
          _shot(C, 's3_fixform.png', 'f4', 'f4', hls=[('f4', 0.05, 1, (1027, 288, 1250, 312), 'source: 10.30.0.0/16 only', 'below')], curs=[('f4', 0.5, 1090, 300)]),
          _shot(C, 's4_fixed.png', 'f5', 'f5', hls=[('f5', 0.05, 0.5, (231, 90, 1553, 130), 'rules modified', 'below'), ('f5', 0.5, 1, (1346, 505, 1520, 527), 'source: our network only', 'above')], curs=[('f5', 0.3, 800, 110), ('f5', 0.8, 1430, 516)])]
    return cap_scene(C, sh, label=RB)
def s_tlsdemo(C, D, dur):
    E = head('Read real TLS errors', 'Local demo on my own machine.', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172))
    E.append(Pop(badge('LOCAL DEMO  ·  not AWS', F('b', 30), INK, PINK, padx=24, pady=12), 100, 320, C['t1'] + 0.3))
    E.append(Pop(card(1720, 150, BAD, '$ curl https://shop.lab212.test:8443/', [('curl: (60) SSL certificate problem: self-signed certificate', TXT)], 28, 30), 100, 400, C['t2']))
    E.append(Pop(card(1720, 150, WARN, '$ openssl s_client -connect localhost:8443', [('verify error: self-signed certificate   but still TLSv1.3, TLS_AES_256_GCM_SHA384', TXT)], 28, 28), 100, 570, C['t3']))
    E.append(Pop(card(1720, 150, GOOD, '$ curl --cacert cert.pem https://shop.lab212.test:8443/', [('the page comes back: trust was the problem', TXT)], 28, 30), 100, 740, C['t4']))
    E.append(Pop(card(1720, 150, BAD, '$ curl --cacert cert.pem https://other.lab212.test:8443/', [('curl: (60) no alternative certificate subject name matches target host name', TXT)], 28, 28), 100, 910, C['t5'])); return E
def s_exposure(C, D, dur):
    E = head('Review for exposure', 'What can the internet reach?', C['e1']); E.append(ill(C['e1'] + 0.2, 1400, 172))
    st = [('Doors', 'ports open to 0.0.0.0/0', BAD, 'e2'), ('Data', 'public buckets, encryption', WARN, 'e3'), ('Permissions', 'AdministratorAccess, *', VIO, 'e4'), ('Secrets', 'in code or plain text', PINK, 'e5'), ('Logs', 'switched on?', GOOD, 'e6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 30), 100 + (i % 3) * 590, 330 + (i // 3) * 260, C[cid]))
    return E
def s_s3live(C, D, dur):
    sh = [_shot(C, 'b1_bpa.png', 'u1', 'u1', hls=[('u1', 0.05, 0.5, (69, 116, 215, 134), 'Block all public access', 'right'), ('u1', 0.5, 1, (76, 166, 1420, 315), 'all four settings on by default', 'below')], curs=[('u1', 0.3, 140, 125), ('u1', 0.8, 700, 240)]),
          _shot(C, 'b2_perms.png', 'u2', 'u2', hls=[('u2', 0.05, 0.5, (69, 435, 475, 470), 'Block all public access: On', 'right'), ('u2', 0.5, 1, (69, 625, 1487, 670), 'public access is blocked', 'above')], curs=[('u2', 0.3, 200, 452), ('u2', 0.8, 700, 648)])]
    return cap_scene(C, sh, label=RB)
def s_look(C, D, dur):
    E = head('Look only: two analyzers', 'Not run in this lesson.', C['k1']); E.append(ill(C['k1'] + 0.2, 1400, 172))
    E.append(Pop(card(840, 300, VIO, 'IAM Access Analyzer', [('finds resources shared outside', TXT), ('the account, like a public bucket', TXT), ('(its console errored today: no page shown)', MUTED)], 40, 30), 100, 340, C['k1']))
    E.append(Pop(card(840, 300, WARN, 'VPC Reachability Analyzer', [('can A reach B? if not,', TXT), ('which component blocks it?', TXT), ('billed per analysis: look only', TXT)], 40, 30), 980, 340, C['k2'])); return E
def s_cleanup(C, D, dur):
    E = head('Cleanup', 'Bucket, security group, gateway, VPC.', C['d1']); E.append(ill(C['d1'] + 0.2, 1400, 172))
    st = [('1. Bucket', 'type its name', ACC, 'd1'), ('2. Security group', 'delete it', VIO, 'd1'), ('3. Gateway', 'detach, then delete', WARN, 'd1'), ('4. VPC', 'last, when empty', BAD, 'd1')]
    _row(E, C, st, 410, 300, 4, 330, 36, 28); E.append(takeaway('Detach before delete. The VPC goes last.', 700, C['d2'], GOOD, 1700)); return E
def s_cleanlive(C, D, dur):
    sh = [_shot(C, 'c1_bucketgone.png', 'z1', 'z1', hls=[('z1', 0.05, 1, (57, 92, 1512, 130), 'bucket deleted', 'below')], curs=[('z1', 0.5, 800, 110)]),
          _shot(C, 'c2_vpcgone.png', 'z2', 'z2', hls=[('z2', 0.05, 0.4, (231, 160, 1541, 190), 'vpc-lab212 deleted', 'below'), ('z2', 0.4, 0.7, (231, 371, 1535, 393), 'vpc-lab212: Deleting', 'below'), ('z2', 0.7, 1, (231, 394, 1535, 416), 'mainVPC: untouched', 'below')], curs=[('z2', 0.2, 800, 175), ('z2', 0.5, 700, 382), ('z2', 0.85, 700, 405)])]
    return cap_scene(C, sh, label=RB)
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('Gateway not attached', 'state: Detached', BAD, 'x2'), ('No default route', '0.0.0.0/0 missing', WARN, 'x3'), ('SSH open to the world', 'use your own range', PINK, 'x4'), ('Wrong certificate name', 'name must match', VIO, 'x5'), ('Public access on', 'keep Block Public Access', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['DNS', 'route', 'firewall', 'TLS', 'application', 'symptom', 'refused', 'timeout', 'internet gateway', 'attach', 'default route', 'security group', 'exposure', 'clean up']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.2)); x_ += b_.width + 24
    qs = [('Which error means nothing is listening on the port?', 'y3'), ('What three things does an internet gateway need?', 'y4'), ('Why is SSH from 0.0.0.0/0 a problem?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC28 objectives 7 and 8', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: Mastery lab', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, method=s_method, symptoms=s_symptoms, dnsdemo=s_dnsdemo, vpclive=s_vpclive, fwlive=s_fwlive, tlsdemo=s_tlsdemo, exposure=s_exposure, s3live=s_s3live, look=s_look, cleanup=s_cleanup, cleanlive=s_cleanlive, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), method=('server', ACC), symptoms=('test', WARN), dnsdemo=('test', PINK), tlsdemo=('test', PINK), exposure=('doc', BAD), look=('doc', VIO), cleanup=('doc', BAD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
