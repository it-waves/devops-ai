import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson210/caps/'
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
    E = [El(T('Safe in, private out', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Load balancer', 'the front door', ACC), ('TLS', 'the padlock', VIO), ('Endpoint', 'a private door', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 32), 100 + i * 590, 280, C['h2'] + i * 1.5))
    E.append(Pop(card(1710, 200, WARN, 'Then', [('build the private part for real in the AWS console', TXT)], 44, 32), 100, 560, C['h4'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives 3 and 4 of Cloud Networking and Security.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Ingress', 'load balancers and TLS', ACC, 'p2'), ('Real demo', 'VPC, S3 endpoint, route', VIO, 'p3'), ('Look only', 'billable or needs a domain', WARN, 'p4')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); E.append(takeaway('Free resources, deleted at the end.', 740, C['p4'], GOOD, 1700)); return E
def s_ing(C, D, dur):
    E = head('Ingress and load balancers', 'How visitors reach your app safely.', C['i1']); E.append(ill(C['i1'] + 0.2, 1400, 172))
    st = [('Ingress', 'traffic coming in', ACC, 'i1'), ('Load balancer', 'spreads requests', VIO, 'i2'), ('Health checks', 'skip failed servers', GOOD, 'i3'), ('End TLS here', 'one certificate, one place', WARN, 'i4')]
    _row(E, C, st); return E
def s_albtypes(C, D, dur):
    sh = [_shot(C, 'a1_types.png', 'a1', 'a1', hls=[('a1', 0.05, 1, (68, 228, 1270, 252), 'four load balancer types', 'below')], curs=[('a1', 0.5, 700, 240)]),
          _shot(C, 'a1_types.png', 'a2', 'a2', hls=[('a2', 0.05, 1, (68, 228, 345, 700), 'Application: HTTP and HTTPS', 'right')], curs=[('a2', 0.5, 200, 400)]),
          _shot(C, 'a1_types.png', 'a3', 'a3', hls=[('a3', 0.05, 1, (362, 228, 640, 700), 'Network: TCP, UDP, TLS', 'right')], curs=[('a3', 0.5, 500, 400)]),
          _shot(C, 'a1_types.png', 'a4', 'a4', hls=[('a4', 0.05, 0.5, (656, 228, 930, 670), 'Gateway: firewall appliances', 'right'), ('a4', 0.5, 1, (69, 696, 131, 720), 'Create: not pressed', 'above')], curs=[('a4', 0.3, 790, 400), ('a4', 0.8, 100, 708)])]
    return cap_scene(C, sh, label=RB)
def s_alblive(C, D, dur):
    sh = [_shot(C, 'a2_listener.png', 'l1', 'l1', hls=[('l1', 0.05, 1, (69, 262, 1008, 356), 'security group = the firewall', 'below')], curs=[('l1', 0.5, 500, 300)]),
          _shot(C, 'a2_listener.png', 'l2', 'l2', hls=[('l2', 0.05, 0.5, (88, 470, 1235, 580), 'listener: HTTP on port 80', 'above'), ('l2', 0.5, 1, (88, 640, 1467, 695), 'forward to target groups', 'above')], curs=[('l2', 0.3, 600, 530), ('l2', 0.8, 600, 676)]),
          _shot(C, 'a2_listener.png', 'l3', 'l3', hls=[('l3', 0.05, 1, (551, 660, 1004, 694), 'Redirect to URL: HTTP to HTTPS', 'above')], curs=[('l3', 0.5, 700, 677)]),
          _shot(C, 'a3_tls.png', 'l4', 'l4', hls=[('l4', 0.05, 1, (548, 240, 1168, 268), 'security policy: TLS 1.3', 'below')], curs=[('l4', 0.5, 850, 254)]),
          _shot(C, 'a3_tls.png', 'l5', 'l5', hls=[('l5', 0.05, 1, (69, 368, 1486, 402), 'certificate source: ACM, IAM or import', 'below')], curs=[('l5', 0.5, 400, 385)]),
          _shot(C, 'a3_tls.png', 'l6', 'l6', hls=[('l6', 0.05, 1, (69, 556, 1040, 590), 'mutual TLS: off for public sites', 'below')], curs=[('l6', 0.5, 300, 573)])]
    return cap_scene(C, sh, label=RB)
def s_tls(C, D, dur):
    E = head('How certificates work', 'Name, date, and who signed it.', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172))
    st = [('Certificate', 'I am this name, signed by a CA', ACC, 't1'), ('3 checks', 'name, date, trusted signer', VIO, 't2'), ('Self-signed', 'nobody else trusts it', BAD, 't3')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); return E
def s_tlsdemo(C, D, dur):
    E = head('Inspect a certificate', 'Local demo on my own machine.', C['o1']); E.append(ill(C['o1'] + 0.2, 1400, 172))
    E.append(Pop(badge('LOCAL DEMO  ·  not AWS', F('b', 30), INK, PINK, padx=24, pady=12), 100, 320, C['o1'] + 0.3))
    E.append(Pop(card(1720, 210, ACC, '$ openssl x509 -in cert.pem -noout -subject -issuer -dates', [('subject = issuer = shop.lab210.test  (self-signed)', TXT), ('valid 30 days, name: shop.lab210.test', TXT)], 30, 32), 100, 400, C['o2']))
    E.append(Pop(card(1720, 210, BAD, '$ openssl s_client -connect localhost:8443', [('verify error: self-signed certificate', TXT), ('but still TLSv1.3, TLS_AES_256_GCM_SHA384', TXT)], 30, 32), 100, 630, C['o3']))
    E.append(Pop(card(1720, 210, GOOD, '$ ... -CAfile cert.pem -verify_hostname shop.lab210.test', [('Verification: OK    Verify return code: 0 (ok)', TXT), ('encryption was fine: trust was the problem', TXT)], 30, 32), 100, 860, C['o4'])); return E
def s_acm(C, D, dur):
    sh = [_shot(C, 'c1_acmtype.png', 'm1', 'm1', hls=[('m1', 0.05, 1, (57, 137, 1512, 373), 'Request certificate', 'below')], curs=[('m1', 0.5, 700, 250)]),
          _shot(C, 'c2_acmform.png', 'm2', 'm2', hls=[('m2', 0.05, 1, (69, 214, 1130, 242), 'the domain name you own', 'below')], curs=[('m2', 0.5, 600, 228)]),
          _shot(C, 'c2_acmform.png', 'm3', 'm3', hls=[('m3', 0.05, 1, (69, 550, 830, 625), 'DNS validation, auto-renewed', 'right')], curs=[('m3', 0.5, 300, 575)]),
          _shot(C, 'c2_acmform.png', 'm4', 'm4', hls=[('m4', 0.05, 1, (69, 140, 1130, 270), 'look only: we have no domain', 'below')], curs=[('m4', 0.5, 600, 230)])]
    return cap_scene(C, sh, label=RB)
def s_priv(C, D, dur):
    E = head('Private access', 'Reach AWS services without the internet.', C['q1']); E.append(ill(C['q1'] + 0.2, 1400, 172))
    st = [('Default path', 'public address, maybe NAT', BAD, 'q2'), ('VPC endpoint', 'a private door', ACC, 'q3'), ('Gateway', 'S3, DynamoDB, free, route', GOOD, 'q4'), ('Interface', 'PrivateLink, billable', WARN, 'q5')]
    _row(E, C, st); return E
def s_vpclive(C, D, dur):
    sh = [_shot(C, 'v1_form.png', 'v1', 'v1', hls=[('v1', 0.05, 0.5, (69, 308, 480, 342), 'VPC only', 'right'), ('v1', 0.5, 1, (69, 390, 899, 414), 'name: vpc-lab210', 'right')], curs=[('v1', 0.3, 280, 325), ('v1', 0.8, 480, 402)]),
          _shot(C, 'v1_form.png', 'v2', 'v2', hls=[('v2', 0.05, 1, (69, 514, 899, 540), 'range: 10.20.0.0/16', 'right')], curs=[('v2', 0.5, 480, 527)]),
          _shot(C, 'v2_created.png', 'v3', 'v3', hls=[('v3', 0.05, 0.5, (575, 285, 700, 320), 'state: Available', 'below'), ('v3', 0.5, 1, (636, 664, 942, 710), 'no subnets yet', 'above')], curs=[('v3', 0.3, 640, 303), ('v3', 0.8, 780, 690)])]
    return cap_scene(C, sh, label=RB)
def s_eplive(C, D, dur):
    sh = [_shot(C, 'e1_type.png', 'e1', 'e1', hls=[('e1', 0.05, 1, (69, 402, 537, 465), 'type: AWS services', 'below')], curs=[('e1', 0.5, 300, 433)]),
          _shot(C, 'e2_filter.png', 'e2', 'e2', hls=[('e2', 0.05, 0.5, (69, 369, 1487, 391), 'S3 Gateway: free', 'above'), ('e2', 0.5, 1, (69, 392, 1487, 414), 'S3 Interface: billable', 'below')], curs=[('e2', 0.3, 600, 380), ('e2', 0.8, 600, 403)]),
          _shot(C, 'e3_created.png', 'e3', 'e3', hls=[('e3', 0.05, 1, (232, 340, 1553, 362), 'Gateway, Available, S3', 'below')], curs=[('e3', 0.5, 900, 351)])]
    return cap_scene(C, sh, label=RB)
def s_rtlive(C, D, dur):
    sh = [_shot(C, 'r1_form.png', 'r1', 'r1', hls=[('r1', 0.05, 0.5, (75, 300, 1015, 322), 'name: rt-private-lab210', 'right'), ('r1', 0.5, 1, (75, 366, 1015, 390), 'our VPC', 'right')], curs=[('r1', 0.3, 500, 311), ('r1', 0.8, 500, 378)]),
          _shot(C, 'e4_manage.png', 'r2', 'r2', hls=[('r2', 0.05, 0.5, (75, 318, 1493, 340), 'tick our route table', 'below'), ('r2', 0.5, 1, (1388, 449, 1512, 471), 'Modify route tables', 'above')], curs=[('r2', 0.3, 93, 328), ('r2', 0.8, 1450, 460)]),
          _shot(C, 'r3_s3route.png', 'r3', 'r4', hls=[('r3', 0.05, 1, (250, 536, 1535, 556), 'S3 prefix list to our endpoint', 'below'), ('r4', 0.05, 1, (250, 558, 1535, 578), 'local route inside the VPC', 'below')], curs=[('r3', 0.5, 700, 546), ('r4', 0.5, 700, 568)])]
    return cap_scene(C, sh, label=RB)
def s_cleanup(C, D, dur):
    E = head('Cleanup', 'Endpoint first, then the VPC.', C['k1']); E.append(ill(C['k1'] + 0.2, 1400, 172))
    st = [('1. Endpoint', 'delete it', ACC, 'k1'), ('2. VPC', 'route table goes too', WARN, 'k1'), ('Type delete', 'a safety check', BAD, 'k1')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); return E
def s_cleanlive(C, D, dur):
    sh = [_shot(C, 'd1_delvpce.png', 'd1', 'd1', hls=[('d1', 0.05, 0.5, (542, 395, 1243, 432), 'permanent, cannot be recovered', 'below'), ('d1', 0.5, 1, (542, 455, 1243, 480), 'type delete', 'below')], curs=[('d1', 0.3, 800, 413), ('d1', 0.8, 800, 467)]),
          _shot(C, 'd2_vpcegone.png', 'd2', 'd2', hls=[('d2', 0.05, 1, (232, 310, 1553, 335), 'No endpoint found', 'below')], curs=[('d2', 0.5, 890, 322)]),
          _shot(C, 'd3_delvpc.png', 'd3', 'd3', hls=[('d3', 0.05, 0.5, (558, 445, 1230, 475), 'route table deleted with it', 'above'), ('d3', 0.5, 1, (542, 514, 1243, 538), 'type delete', 'above')], curs=[('d3', 0.3, 800, 460), ('d3', 0.8, 800, 526)]),
          _shot(C, 'd4_allgone.png', 'd4', 'd4', hls=[('d4', 0.05, 1, (232, 335, 1553, 360), 'only my existing network remains', 'below')], curs=[('d4', 0.5, 900, 347)])]
    return cap_scene(C, sh, label=RB)
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('Plain HTTP', 'no redirect to HTTPS', BAD, 'x2'), ('Self-signed', 'on a public site', WARN, 'x3'), ('Expired cert', 'use ACM auto-renew', PINK, 'x4'), ('Paying for NAT', 'S3 gateway is free', VIO, 'x5'), ('Not attached', 'endpoint without route', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['load balancer', 'ALB vs NLB', 'listener', 'HTTPS redirect', 'TLS policy', 'ACM', 'self-signed', 'VPC endpoint', 'gateway: free', 'interface: PrivateLink', 'route table', 'clean up']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.2)); x_ += b_.width + 24
    qs = [('What does a browser check on a certificate?', 'y3'), ('Which endpoint type is free, gateway or interface?', 'y4'), ('Why does the endpoint need a route table?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC28 objectives 3 and 4', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: Least Privilege and Secrets', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, ing=s_ing, albtypes=s_albtypes, alblive=s_alblive, tls=s_tls, tlsdemo=s_tlsdemo, acm=s_acm, priv=s_priv, vpclive=s_vpclive, eplive=s_eplive, rtlive=s_rtlive, cleanup=s_cleanup, cleanlive=s_cleanlive, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), ing=('server', ACC), tls=('test', WARN), tlsdemo=('test', PINK), priv=('link', VIO), cleanup=('doc', BAD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
