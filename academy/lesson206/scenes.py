import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson206/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5

def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _cap(C, img, ids, boxes, curs):
    hl = [(_tt(C, cid, 0.05), _end(C, cid), box, lab, pos) for cid, box, lab, pos in boxes]
    cur = [(_tt(C, cid, 0.3) if cid != ids[0] else _tt(C, cid), x, y) for cid, x, y in curs]
    return cap_scene(C, [dict(img=CAPS + img, t0=_tt(C, ids[0]), t1=_end(C, ids[1]), hl=hl, cur=cur)], label=RB)
def s_hook(C, D, dur):
    E = [El(T('Getting traffic to your app', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Ingress', 'let traffic in', ACC), ('DNS', 'your own name', VIO), ('TLS', 'the padlock', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 32), 100 + i * 590, 280, C['h2'] + i * 2.5))
    E.append(Pop(card(1710, 200, ACC, 'Azure', [('ingress, DNS, TLS, container registry', TXT)], 44, 32), 100, 560, C['h3'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives 5 and 6.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Part 1', 'ingress and the address', ACC, 'p2'), ('Part 2', 'DNS and TLS', VIO, 'p3'), ('Part 3', 'container registry', GOOD, 'p4')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); return E
def s_ingress(C, D, dur):
    E = head('Ingress', 'Traffic coming in.', C['a1']); E.append(ill(C['a1'] + 0.2, 1400, 172))
    st = [('External', 'accepts the internet', ACC, 'a2'), ('Internal', 'only inside the environment', VIO, 'a2'), ('Target port', 'where your app listens', WARN, 'a3'), ('Free address', 'works before any domain', GOOD, 'a4')]
    _row(E, C, st); E.append(takeaway('Nothing is reachable until you open the door on purpose.', 740, C['a4'], GOOD, 1700)); return E
def s_ingdemo(C, D, dur):
    sh = [dict(img=CAPS + 'e1_container.png', t0=_tt(C, 'b1'), t1=_end(C, 'b1'),
               hl=[(_tt(C, 'b1', 0.05), _tt(C, 'b1', 0.4), (330, 480, 920, 556), 'image source: registry or Docker Hub', 'right'), (_tt(C, 'b1', 0.55), _end(C, 'b1'), (330, 640, 920, 676), 'no registries found yet', 'right')],
               cur=[(_tt(C, 'b1'), 800, 300), (_tt(C, 'b1', 0.2), 600, 518), (_tt(C, 'b1', 0.7), 600, 658)]),
          dict(img=CAPS + 'e3_review2.png', t0=_tt(C, 'b2'), t1=_end(C, 'b3'),
               hl=[(_tt(C, 'b2', 0.05), _end(C, 'b2'), (24, 490, 900, 690), 'quickstart image, Consumption, 0.25 CPU, 0.5 Gi', 'right'), (_tt(C, 'b3', 0.05), _end(C, 'b3'), (24, 626, 900, 686), 'external ingress, port 80', 'right')],
               cur=[(_tt(C, 'b2'), 800, 300), (_tt(C, 'b2', 0.4), 500, 504), (_tt(C, 'b3', 0.3), 500, 640), (_tt(C, 'b3', 0.9), 75, 740)]),
          dict(img=CAPS + 'e4_overview.png', t0=_tt(C, 'b4'), t1=_end(C, 'b6'),
               hl=[(_tt(C, 'b4', 0.05), _end(C, 'b4'), (354, 376, 700, 490), 'status: Running, West US 2', 'right'), (_tt(C, 'b5', 0.05), _end(C, 'b5'), (946, 312, 1470, 362), 'the free application URL', 'below'), (_tt(C, 'b6', 0.05), _end(C, 'b6'), (354, 578, 700, 622), 'subscription ID hidden here', 'right')],
               cur=[(_tt(C, 'b4'), 800, 300), (_tt(C, 'b4', 0.5), 450, 430), (_tt(C, 'b5', 0.4), 1100, 350), (_tt(C, 'b6', 0.4), 540, 600)]),
          dict(img=CAPS + 'e5_ingress1.png', t0=_tt(C, 'b7'), t1=_end(C, 'b8'),
               hl=[(_tt(C, 'b7', 0.05), _tt(C, 'b7', 0.45), (350, 340, 700, 372), 'ingress: enabled', 'right'), (_tt(C, 'b7', 0.45), _end(C, 'b7'), (660, 390, 1210, 550), 'external or environment only', 'below'), (_tt(C, 'b8', 0.05), _end(C, 'b8'), (350, 575, 900, 610), 'type: HTTP', 'right')],
               cur=[(_tt(C, 'b7'), 800, 300), (_tt(C, 'b7', 0.2), 450, 355), (_tt(C, 'b7', 0.7), 900, 490), (_tt(C, 'b8', 0.4), 780, 592)]),
          dict(img=CAPS + 'e6_ingress2.png', t0=_tt(C, 'b9'), t1=_end(C, 'b10'),
               hl=[(_tt(C, 'b9', 0.05), _tt(C, 'b9', 0.4), (350, 422, 1250, 452), 'transport: Auto', 'below'), (_tt(C, 'b9', 0.4), _end(C, 'b9'), (350, 460, 700, 490), 'insecure connections: off', 'right'), (_tt(C, 'b10', 0.05), _end(C, 'b10'), (350, 497, 1250, 527), 'target port: 80', 'below')],
               cur=[(_tt(C, 'b9'), 800, 300), (_tt(C, 'b9', 0.2), 900, 437), (_tt(C, 'b9', 0.6), 668, 474), (_tt(C, 'b10', 0.4), 900, 512)])]
    return cap_scene(C, sh, label=RB)
def s_dns(C, D, dur):
    E = head('DNS', 'A name instead of a long address.', C['c1']); E.append(ill(C['c1'] + 0.2, 1400, 172))
    st = [('A record', 'name to IP address', ACC, 'c3'), ('CNAME record', 'name to another name', VIO, 'c3'), ('DNS zone', 'all records of a domain', WARN, 'c4'), ('TXT record', 'prove you own it', GOOD, 'c5')]
    _row(E, C, st); E.append(takeaway('DNS turns a name into an address.', 740, C['c2'] + 1.0, GOOD, 1700)); return E
def s_domdemo(C, D, dur):
    sh = [dict(img=CAPS + 'e7_domains.png', t0=_tt(C, 'd1'), t1=_end(C, 'd3'),
               hl=[(_tt(C, 'd2', 0.05), _tt(C, 'd2', 0.5), (350, 308, 965, 338), 'IP address of the app', 'below'), (_tt(C, 'd2', 0.5), _end(C, 'd2'), (350, 360, 1125, 392), 'verification ID (hidden here)', 'below'), (_tt(C, 'd3', 0.05), _end(C, 'd3'), (355, 538, 550, 566), 'Add custom domain', 'right')],
               cur=[(_tt(C, 'd1'), 800, 300), (_tt(C, 'd2', 0.2), 800, 323), (_tt(C, 'd2', 0.7), 800, 376), (_tt(C, 'd3', 0.4), 450, 552)]),
          dict(img=CAPS + 'e8_adddomain.png', t0=_tt(C, 'd4'), t1=_end(C, 'd4'),
               hl=[(_tt(C, 'd4', 0.05), _tt(C, 'd4', 0.5), (1180, 355, 1550, 397), 'the domain you own', 'left'), (_tt(C, 'd4', 0.5), _end(C, 'd4'), (1180, 150, 1550, 265), 'certificate choices', 'left')],
               cur=[(_tt(C, 'd4'), 800, 300), (_tt(C, 'd4', 0.25), 1360, 376), (_tt(C, 'd4', 0.7), 1360, 205)])]
    return cap_scene(C, sh, label=RB)
def s_tls(C, D, dur):
    E = head('TLS certificates', 'The padlock in the browser.', C['e1']); E.append(ill(C['e1'] + 0.2, 1400, 172))
    st = [('Managed', 'Azure creates and renews', GOOD, 'e3'), ('Bring your own', 'your company certificate', VIO, 'e3'), ('Later', 'add it afterwards', WARN, 'e3'), ('Redirect', 'HTTP to HTTPS', ACC, 'e4')]
    _row(E, C, st); E.append(takeaway('A certificate expires. Plan the renewal.', 740, C['e4'], GOOD, 1700)); return E
def s_gwdemo(C, D, dur):
    sh = [dict(img=CAPS + 'e12_appgw.png', t0=_tt(C, 'f4'), t1=_end(C, 'f4'),
               hl=[(_tt(C, 'f4', 0.05), _tt(C, 'f4', 0.5), (340, 580, 920, 610), 'gateway name', 'right'), (_tt(C, 'f4', 0.5), _end(C, 'f4'), (340, 677, 920, 700), 'tier: Standard V2', 'above')],
               cur=[(_tt(C, 'f4'), 800, 300), (_tt(C, 'f4', 0.3), 630, 595), (_tt(C, 'f4', 0.7), 630, 690)])]
    return cap_scene(C, sh, label=RB)
def s_gateway(C, D, dur):
    E = head('Gateways', 'In front of your apps.', C['f1']); E.append(ill(C['f1'] + 0.2, 1400, 172))
    st = [('Built-in ingress', 'one app, one region', ACC, 'f1'), ('App Gateway', 'one region, paths, WAF', VIO, 'f2'), ('Front Door', 'global entry, caching', WARN, 'f3'), ('Rule', 'smallest tool that fits', GOOD, 'f5')]
    _row(E, C, st); E.append(takeaway('Start with built-in ingress. Add a gateway when you need more.', 740, C['f5'], GOOD, 1700)); return E
def s_acr(C, D, dur):
    E = head('Container registries', 'Where images are kept.', C['g1']); E.append(ill(C['g1'] + 0.2, 1400, 172))
    st = [('Build', 'make the image', ACC, 'g3'), ('Push', 'send it to the registry', VIO, 'g3'), ('Pull', 'the app runs it', GOOD, 'g3'), ('ACR', 'your private registry', WARN, 'g2')]
    _row(E, C, st); E.append(takeaway('Pull with a managed identity, not a shared password.', 740, C['g5'], GOOD, 1700)); return E
def s_acrdemo(C, D, dur):
    sh = [dict(img=CAPS + 'e10_acr2.png', t0=_tt(C, 'h4'), t1=_end(C, 'h6'),
               hl=[(_tt(C, 'h5', 0.05), _end(C, 'h5'), (340, 229, 920, 259), 'registry name: unique, .azurecr.io', 'below'), (_tt(C, 'h6', 0.05), _end(C, 'h6'), (340, 527, 920, 556), 'pricing plan: check before Create', 'above')],
               cur=[(_tt(C, 'h4'), 800, 300), (_tt(C, 'h5', 0.3), 630, 244), (_tt(C, 'h6', 0.3), 630, 541)])]
    return cap_scene(C, sh, label=RB)
def s_cleanup(C, D, dur):
    E = head('Cleanup', 'Delete what you created.', C['m1']); E.append(ill(C['m1'] + 0.2, 1400, 172))
    st = [('Created', 'container app + environment', ACC, 'm1'), ('One group', 'one delete removes all', GOOD, 'm2'), ('Look-only', 'registry, DNS, gateway', VIO, 'm3'), ('Check', 'the group list', WARN, 'm3')]
    _row(E, C, st); E.append(takeaway('Delete the resource group when the lab is over.', 740, C['m2'] + 1.0, GOOD, 1700)); return E
def s_cleandemo(C, D, dur):
    sh = [dict(img=CAPS + 'e14_rgres.png', t0=_tt(C, 'n1'), t1=_end(C, 'n1'),
               hl=[(_tt(C, 'n1', 0.1), _end(C, 'n1'), (400, 465, 1510, 565), 'two resources in the group', 'above')],
               cur=[(_tt(C, 'n1'), 800, 300), (_tt(C, 'n1', 0.4), 600, 487), (_tt(C, 'n1', 0.7), 600, 541)]),
          dict(img=CAPS + 'e16_rgdel.png', t0=_tt(C, 'n2'), t1=_end(C, 'n2'),
               hl=[(_tt(C, 'n2', 0.1), _end(C, 'n2'), (546, 385, 1547, 500), 'everything that will be deleted', 'above')],
               cur=[(_tt(C, 'n2'), 800, 300), (_tt(C, 'n2', 0.4), 900, 450)]),
          dict(img=CAPS + 'e17_rgtyped.png', t0=_tt(C, 'n3'), t1=_end(C, 'n3'),
               hl=[(_tt(C, 'n3', 0.1), _end(C, 'n3'), (546, 635, 1547, 700), 'type the group name to confirm', 'above')],
               cur=[(_tt(C, 'n3'), 800, 300), (_tt(C, 'n3', 0.5), 900, 680)]),
          dict(img=CAPS + 'e18_rgconfirm.png', t0=_tt(C, 'n4'), t1=_end(C, 'n4'),
               hl=[(_tt(C, 'n4', 0.1), _end(C, 'n4'), (838, 320, 1255, 585), 'permanent: cannot be undone', 'left')],
               cur=[(_tt(C, 'n4'), 800, 300), (_tt(C, 'n4', 0.6), 1028, 538)]),
          dict(img=CAPS + 'e19_rgdeleted.png', t0=_tt(C, 'n5'), t1=_end(C, 'n6'),
               hl=[(_tt(C, 'n5', 0.1), _end(C, 'n5'), (24, 305, 1546, 365), 'only the pre-existing group remains', 'below'), (_tt(C, 'n6', 0.1), _end(C, 'n6'), (24, 700, 400, 760), 'check after every lab', 'right')],
               cur=[(_tt(C, 'n5'), 800, 300), (_tt(C, 'n5', 0.5), 400, 335), (_tt(C, 'n6', 0.5), 200, 735)])]
    return cap_scene(C, sh, label=RB)
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('Wrong target port', 'must match the app', BAD, 'x2'), ('Plain HTTP', 'redirect to HTTPS', WARN, 'x3'), ('Expired certificate', 'own the renewal', PINK, 'x4'), ('Registry password', 'use a managed identity', VIO, 'x5'), ('Paid leftovers', 'registry, gateway', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['ingress', 'external / internal', 'target port', 'DNS zone', 'A + CNAME', 'TXT verify', 'TLS', 'managed certificate', 'gateway', 'container registry']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.6)); x_ += b_.width + 24
    qs = [('What does the target port mean?', 'y3'), ('Which DNS record points a name to an IP address?', 'y4'), ('Easiest way to get a TLS certificate on Azure?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC27 objectives 5 and 6', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: Monitor, Key Vault, Bicep', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, ingress=s_ingress, ingdemo=s_ingdemo, dns=s_dns, domdemo=s_domdemo, tls=s_tls, gateway=s_gateway, gwdemo=s_gwdemo, acr=s_acr, acrdemo=s_acrdemo, cleanup=s_cleanup, cleandemo=s_cleandemo, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), ingress=('link', VIO), dns=('tag', GOOD), tls=('gear', ACC), gateway=('board', GOOD), acr=('steps', WARN), cleanup=('steps', VIO), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
