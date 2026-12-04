import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson202/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5

def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def s_hook(C, D, dur):
    E = [El(T('Watch. Audit. Protect. Rebuild.', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('CloudWatch', 'is it healthy?', ACC), ('CloudTrail', 'who did what?', VIO), ('Secrets + KMS', 'keep them safe', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 40, 30), 100 + i * 590, 280, C['h2'] + i * 1.2))
    E.append(Pop(card(1710, 200, ACC, 'Then', [('rebuild a whole environment from one template file', TXT)], 44, 32), 100, 560, C['h3'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives 7 and 8.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Operate safely', 'CloudWatch, CloudTrail, secrets, KMS', ACC, 'p2'), ('Rebuild', 'templates and stacks', VIO, 'p3'), ('Look only', 'nothing created, nothing billed', GOOD, 'p4')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); return E
def s_cw(C, D, dur):
    E = head('CloudWatch', 'The eyes of your account.', C['w1']); E.append(ill(C['w1'] + 0.2, 1400, 172))
    st = [('Metrics', 'numbers over time, like CPU', ACC, 'w2'), ('Logs', 'text your apps write', VIO, 'w2'), ('Alarms', 'act when a metric crosses a line', WARN, 'w2'), ('SNS', 'sends the message to you', GOOD, 'w4')]
    _row(E, C, st)
    E.append(takeaway('CPU above 80% for 5 minutes: alarm, then a message.', 740, C['w3'], GOOD, 1700)); return E
def s_cwlive(C, D, dur):
    sh = [dict(img=CAPS + 'q01_alarm.png', t0=_tt(C, 'a1'), t1=_end(C, 'a4'),
               hl=[(_tt(C, 'a1', 0.05), _end(C, 'a1'), (276, 118, 560, 148), 'Create alarm', 'below'), (_tt(C, 'a2', 0.05), _end(C, 'a2'), (22, 108, 240, 300), 'four steps', 'right'),
                   (_tt(C, 'a3', 0.05), _end(C, 'a3'), (296, 228, 1527, 278), 'data source: metrics, logs, alarms', 'below'), (_tt(C, 'a4', 0.05), _end(C, 'a4'), (296, 517, 394, 545), 'Select metric', 'right')],
               cur=[(_tt(C, 'a1'), 800, 300), (_tt(C, 'a2', 0.3), 150, 200), (_tt(C, 'a3', 0.3), 500, 253), (_tt(C, 'a4', 0.3), 345, 530)])]
    return cap_scene(C, sh)
def s_trail(C, D, dur):
    E = head('CloudTrail', 'Who did what, and when.', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172))
    st = [('Every action', 'is an API call', ACC, 't2'), ('Each record', 'who, from where, when, what', VIO, 't3'), ('90 days free', 'in the event history', GOOD, 't4'), ('A trail', 'saves records in S3 for longer', WARN, 't4')]
    _row(E, C, st); E.append(takeaway('CloudWatch: what is happening. CloudTrail: who did it.', 740, C['t1'] + 1.0, GOOD, 1700)); return E
def s_traillive(C, D, dur):
    sh = [dict(img=CAPS + 'q02_cloudtrail.png', t0=_tt(C, 'r1'), t1=_end(C, 'r4'),
               hl=[(_tt(C, 'r1', 0.05), _end(C, 'r1'), (220, 148, 600, 195), 'Event history', 'right'), (_tt(C, 'r2', 0.05), _end(C, 'r2'), (258, 270, 430, 580), 'event name: what happened', 'right'),
                   (_tt(C, 'r3', 0.05), _end(C, 'r3'), (664, 270, 830, 580), 'user name: who (hidden here)', 'below'), (_tt(C, 'r4', 0.05), _end(C, 'r4'), (440, 270, 990, 580), 'time + service called', 'below')],
               cur=[(_tt(C, 'r1'), 800, 300), (_tt(C, 'r2', 0.3), 340, 460), (_tt(C, 'r3', 0.3), 690, 460), (_tt(C, 'r4', 0.3), 700, 460)])]
    return cap_scene(C, sh)
def s_secrets(C, D, dur):
    E = head('Secrets Manager', 'No passwords in code.', C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172))
    st = [('Store', 'passwords, tokens, keys', ACC, 's2'), ('IAM decides', 'who may ask for it', VIO, 's2'), ('Rotate', 'change it on a schedule', WARN, 's3'), ('Encrypted', 'with a KMS key', GOOD, 's4')]
    _row(E, C, st); return E
def s_secretlive(C, D, dur):
    sh = [dict(img=CAPS + 'q03_secret.png', t0=_tt(C, 'c1'), t1=_end(C, 'c5'),
               hl=[(_tt(C, 'c1', 0.05), _end(C, 'c1'), (305, 118, 760, 148), 'Store a new secret', 'below'), (_tt(C, 'c2', 0.05), _end(C, 'c2'), (324, 205, 1486, 305), 'secret type', 'below'),
                   (_tt(C, 'c3', 0.05), _end(C, 'c3'), (324, 380, 1094, 500), 'user name + password, saved encrypted', 'right'), (_tt(C, 'c4', 0.05), _end(C, 'c4'), (324, 612, 866, 650), 'encryption key', 'above'),
                   (_tt(C, 'c5', 0.05), _end(C, 'c5'), (324, 646, 412, 666), 'Add new key: KMS', 'right')],
               cur=[(_tt(C, 'c1'), 800, 300), (_tt(C, 'c2', 0.3), 600, 255), (_tt(C, 'c3', 0.3), 700, 440), (_tt(C, 'c4', 0.3), 560, 632), (_tt(C, 'c5', 0.3), 360, 656)])]
    return cap_scene(C, sh)
def s_kms(C, D, dur):
    E = head('KMS keys', 'Keys that never leave KMS.', C['k1']); E.append(ill(C['k1'] + 0.2, 1400, 172))
    st = [('AWS managed', 'free and automatic', ACC, 'k2'), ('Customer managed', 'you control access and rotation', VIO, 'k2'), ('Two permissions', 'on the secret AND on its key', WARN, 'k3')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); return E
def s_kmslive(C, D, dur):
    sh = [dict(img=CAPS + 'q04_kms.png', t0=_tt(C, 'm1'), t1=_end(C, 'm4'),
               hl=[(_tt(C, 'm1', 0.05), _end(C, 'm1'), (312, 118, 560, 148), 'Create key', 'below'), (_tt(C, 'm2', 0.05), _end(C, 'm2'), (330, 205, 906, 273), 'symmetric: the normal choice', 'below'),
                   (_tt(C, 'm3', 0.05), _end(C, 'm3'), (917, 205, 1493, 273), 'asymmetric: public + private pair', 'below'), (_tt(C, 'm4', 0.05), _end(C, 'm4'), (330, 356, 906, 410), 'encrypt and decrypt', 'below')],
               cur=[(_tt(C, 'm1'), 800, 300), (_tt(C, 'm2', 0.3), 600, 240), (_tt(C, 'm3', 0.3), 1200, 240), (_tt(C, 'm4', 0.3), 600, 385)])]
    return cap_scene(C, sh)
def s_iac(C, D, dur):
    E = head('Reproducible provisioning', 'Describe it. Build it. Delete it.', C['i1']); E.append(ill(C['i1'] + 0.2, 1400, 172))
    st = [('Template', 'a file that describes it', ACC, 'i3'), ('Stack', 'a running copy of it', VIO, 'i3'), ('Change', 'only the difference is applied', WARN, 'i4'), ('Delete', 'everything it made is cleaned up', GOOD, 'i4')]
    _row(E, C, st); E.append(takeaway('Clicking cannot be repeated. A template can.', 740, C['i2'], GOOD, 1700)); return E
def s_cfnlive(C, D, dur):
    sh = [dict(img=CAPS + 'q05_cfn.png', t0=_tt(C, 'f1'), t1=_end(C, 'f4'),
               hl=[(_tt(C, 'f1', 0.05), _end(C, 'f1'), (305, 118, 560, 148), 'Create stack', 'right'), (_tt(C, 'f2', 0.05), _end(C, 'f2'), (324, 262, 1486, 315), 'existing template, or build visually', 'below'),
                   (_tt(C, 'f3', 0.05), _end(C, 'f3'), (324, 454, 1486, 505), 'S3 link, upload, or Git', 'below'), (_tt(C, 'f4', 0.05), _end(C, 'f4'), (1456, 677, 1506, 703), 'Next (we do not)', 'left')],
               cur=[(_tt(C, 'f1'), 800, 300), (_tt(C, 'f2', 0.3), 600, 290), (_tt(C, 'f3', 0.3), 900, 480), (_tt(C, 'f4', 0.3), 1480, 690)])]
    return cap_scene(C, sh)
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('No alarms', 'you hear it from users', BAD, 'x2'), ('Password in code', 'use Secrets Manager', WARN, 'x3'), ('No trail', 'history gone after 90 days', PINK, 'x4'), ('Built by hand', 'use a template', VIO, 'x5'), ('Stack left behind', 'delete it after the lab', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    E.append(takeaway('Watch it. Record it. Protect it. Rebuild it.', 830, C['x6'] + 2.5, GOOD, 1700)); return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['CloudWatch', 'metrics', 'alarms', 'CloudTrail', 'Secrets Manager', 'KMS', 'template', 'stack', 'delete to clean up']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.5)); x_ += b_.width + 24
    qs = [('Which service tells you who deleted a resource?', 'y3'), ('Why keep a password in Secrets Manager?', 'y4'), ('What does a template give you over clicking?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC26, objectives 7 and 8', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: the mastery lab', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, cw=s_cw, cwlive=s_cwlive, trail=s_trail, traillive=s_traillive, secrets=s_secrets, secretlive=s_secretlive, kms=s_kms, kmslive=s_kmslive, iac=s_iac, cfnlive=s_cfnlive, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), cw=('eye', VIO), trail=('doc', GOOD), secrets=('tag', WARN), kms=('gear', ACC), iac=('code', VIO), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
