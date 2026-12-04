import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson203/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5

def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _cap(C, img, ids, boxes, curs):
    hl = []; cur = []
    for k, (cid, box, lab, pos) in enumerate(boxes): hl.append((_tt(C, cid, 0.05), _end(C, cid), box, lab, pos))
    for cid, x, y in curs: cur.append((_tt(C, cid, 0.3) if cid != ids[0] else _tt(C, cid), x, y))
    return cap_scene(C, [dict(img=CAPS + img, t0=_tt(C, ids[0]), t1=_end(C, ids[1]), hl=hl, cur=cur)])
def s_hook(C, D, dur):
    E = [El(T('Fix it like a professional.', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Read', 'the error', ACC), ('Find', 'the layer', VIO), ('Fix', 'one thing, test', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 32), 100 + i * 590, 280, C['h2'] + i * 1.2))
    E.append(Pop(card(1710, 200, ACC, 'Then', [('a mastery lab with a score', TXT)], 44, 32), 100, 560, C['h4'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objective 9, and the domain mastery lab.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Method', 'five steps for any failure', ACC, 'p2'), ('Four layers', 'IAM, network, compute, deploy', VIO, 'p2'), ('Lab', 'five faults, scored', GOOD, 'p3')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); return E
def s_method(C, D, dur):
    E = head('The five step method', 'The same for every failure.', C['m1']); E.append(ill(C['m1'] + 0.2, 1400, 172))
    st = [('1  Read', 'the exact error', ACC, 'm2'), ('2  Find', 'the layer', VIO, 'm3'), ('3  Check', 'the evidence', WARN, 'm4'), ('4  Change', 'one thing only', PINK, 'm5')]
    _row(E, C, st)
    E.append(takeaway('5  Test again, and write it down.', 740, C['m6'], GOOD, 1700)); return E
def s_iam(C, D, dur):
    E = head('Layer 1: IAM', 'Access denied.', C['i1']); E.append(ill(C['i1'] + 0.2, 1400, 172))
    st = [('The action', 'which call was refused', ACC, 'i2'), ('The identity', 'who asked', VIO, 'i2'), ('The resource', 'right action, wrong bucket', WARN, 'i3'), ('Explicit deny', 'always wins', BAD, 'i4')]
    _row(E, C, st); return E
def s_iamlive(C, D, dur):
    return _cap(C, 'n01_sim.png', ('a1', 'a4'), [('a1', (418, 150, 1512, 208), 'simulate, change nothing', 'below'), ('a2', (75, 215, 167, 241), 'add an identity', 'right'), ('a3', (1404, 234, 1493, 260), 'add actions to test', 'below'), ('a4', (417, 330, 1493, 352), 'allowed or denied', 'below')],
                [('a1', 800, 300), ('a2', 120, 228), ('a3', 1450, 247), ('a4', 1200, 342)])
def s_net(C, D, dur):
    E = head('Layer 2: network', 'A timeout, not a denial.', C['n1']); E.append(ill(C['n1'] + 0.2, 1400, 172))
    st = [('Route', 'to the internet gateway', ACC, 'n2'), ('Subnet', 'public or private', VIO, 'n2'), ('Security group', 'right port, right source', WARN, 'n3'), ('SSH open to all', 'a mistake', BAD, 'n4')]
    _row(E, C, st); return E
def s_netlive(C, D, dur):
    return _cap(C, 'n02_sg.png', ('b1', 'b4'), [('b1', (68, 318, 215, 340), 'inbound rules', 'right'), ('b2', (68, 346, 1440, 412), 'type, port, source', 'below'), ('b3', (903, 382, 1125, 410), '0.0.0.0/0 = the whole internet', 'below'), ('b4', (68, 505, 215, 527), 'outbound rules', 'right')],
                [('b1', 800, 300), ('b2', 400, 395), ('b3', 1010, 396), ('b4', 150, 516)])
def s_compute(C, D, dur):
    E = head('Layer 3: compute', 'Running, healthy, right size.', C['c1']); E.append(ill(C['c1'] + 0.2, 1400, 172))
    st = [('Running?', 'and both checks passed', ACC, 'c1'), ('Too small', 'slow or crashing', WARN, 'c2'), ('Too big', 'a big bill for nothing', BAD, 'c2'), ('t3.micro', 'free tier friendly', GOOD, 'c3')]
    _row(E, C, st); E.append(takeaway('A wrong template makes every server wrong.', 740, C['c4'], GOOD, 1700)); return E
def s_computelive(C, D, dur):
    return _cap(C, 'n03_lt.png', ('d1', 'd4'), [('d1', (22, 262, 1024, 404), 'nothing is created', 'above'), ('d2', (40, 322, 750, 362), 'instance type decides size and cost', 'below'), ('d3', (777, 366, 911, 386), 'compare instance types', 'below'), ('d4', (1065, 108, 1520, 330), 'summary: double check', 'left')],
                [('d1', 800, 300), ('d2', 400, 348), ('d3', 845, 377), ('d4', 1200, 200)])
def s_deploy(C, D, dur):
    E = head('Layer 4: deployment', 'How fast can you go back?', C['e1']); E.append(ill(C['e1'] + 0.2, 1400, 172))
    st = [('Templates', 'in Git', ACC, 'e2'), ('Images', 'with tags', VIO, 'e2'), ('S3 versioning', 'restore the old version', GOOD, 'e3'), ('Rollback plan', 'release with confidence', WARN, 'e4')]
    _row(E, C, st); return E
def s_deploylive(C, D, dur):
    return _cap(C, 'n04_s3.png', ('f1', 'f3'), [('f1', (68, 98, 210, 118), 'bucket versioning', 'right'), ('f2', (68, 188, 135, 208), 'disabled by default', 'right'), ('f3', (68, 208, 135, 230), 'enable: keep every version', 'right')],
                [('f1', 800, 300), ('f2', 100, 198), ('f3', 100, 219)])
def s_watch(C, D, dur):
    E = head('Monitoring', 'Do not wait to be told.', C['w1']); E.append(ill(C['w1'] + 0.2, 1400, 172))
    st = [('Alarm', 'on what breaks', ACC, 'w1'), ('Action', 'tell somebody', GOOD, 'w2')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); E.append(takeaway('An alarm that tells nobody is not an alarm.', 740, C['w2'], GOOD, 1700)); return E
def s_watchlive(C, D, dur):
    return _cap(C, 'n05_alarm.png', ('g1', 'g3'), [('g1', (22, 108, 240, 300), 'create alarm steps', 'right'), ('g2', (296, 228, 1527, 278), 'metric, threshold, condition', 'below'), ('g3', (296, 517, 394, 545), 'then the action', 'right')],
                [('g1', 800, 300), ('g2', 500, 253), ('g3', 345, 530)])
def s_lab(C, D, dur):
    E = head('Your mastery lab', 'lab203, free, with a score.', C['l1']); E.append(ill(C['l1'] + 0.2, 1400, 172))
    E.append(Pop(card(1710, 150, ACC, 'Where', [('github.com/it-waves/devops-ai  >  academy  >  lab  >  lab203', TXT)], 38, 32), 100, 330, C['l2']))
    fl = [('setup.sh', 'builds the broken app', ACC, 'l4'), ('check.sh', 'scores it, N of 5', GOOD, 'l4'), ('clean.sh', 'deletes everything', WARN, 'l4')]
    for i, (nm, sb, col, cid) in enumerate(fl): E.append(Pop(card(560, 200, col, nm, [(sb, TXT)], 44, 30), 100 + i * 575, 510, C[cid] + i * 0.8))
    E.append(Pop(card(1710, 150, VIO, 'Start', [('AWS CloudShell (the terminal icon)  >  curl the 3 files  >  ./setup.sh  >  ./check.sh  >  fix  >  5 of 5  >  ./clean.sh', TXT)], 34, 28), 100, 740, C['l6']))
    E.append(Pop(badge('tested on a local AWS emulator', F('b', 30), INK, PINK, padx=24, pady=12), 100, 920, C['l7'])); return E
def s_evidence(C, D, dur):
    E = head('Mastery evidence', 'Prove it.', C['v1']); E.append(ill(C['v1'] + 0.2, 1400, 172))
    st = [('Verifiable', 'check.sh says 5 of 5', GOOD, 'v2'), ('Documented', '3 lines per fault', ACC, 'v3'), ('Troubleshot', 'what you tried and saw', VIO, 'v4'), ('Cleaned up', 'check --clean: nothing left', WARN, 'v5')]
    _row(E, C, st); return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('Many changes', 'at once', BAD, 'x2'), ('Guessing', 'instead of evidence', WARN, 'x3'), ('Port open to all', 'just to make it work', PINK, 'x4'), ('Full access', 'not the one permission', VIO, 'x5'), ('Lab left running', 'always clean up', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['read the error', 'find the layer', 'check evidence', 'one change', 'test', 'document', 'IAM', 'network', 'compute', 'deployment', 'clean up']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.2)); x_ += b_.width + 24
    qs = [('Which layer is a timeout most likely to point at?', 'y3'), ('Why change only one thing at a time?', 'y4'), ('What does check with the clean option tell you?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC26 objective 9, AWS domain complete', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: Microsoft Azure', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, method=s_method, iam=s_iam, iamlive=s_iamlive, net=s_net, netlive=s_netlive, compute=s_compute, computelive=s_computelive, deploy=s_deploy, deploylive=s_deploylive, watch=s_watch, watchlive=s_watchlive, lab=s_lab, evidence=s_evidence, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), method=('steps', VIO), iam=('eye', GOOD), net=('link', WARN), compute=('server', ACC), deploy=('rocket', VIO), watch=('eye', WARN), lab=('test', GOOD), evidence=('doc', ACC), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
