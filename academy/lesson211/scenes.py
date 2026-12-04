import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson211/caps/'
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
    E = [El(T('One leaked key', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Public repo', 'a key in the code', WARN), ('A bot finds it', 'within minutes', BAD), ('Admin rights', 'your account is theirs', BAD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 32), 100 + i * 590, 280, C[['h1','h2','h3'][i]]))
    E.append(Pop(card(1710, 200, GOOD, 'Today', [('least privilege, roles and secrets, built for real in the AWS console', TXT)], 44, 32), 100, 560, C['h4'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives 5 and 6 of Cloud Networking and Security.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Access', 'who may do what', ACC, 'p2'), ('Real demo', 'policy, role, secret', VIO, 'p3'), ('Look only', 'billable pages', WARN, 'p4')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); E.append(takeaway('Free resources, deleted at the end.', 740, C['p4'], GOOD, 1700)); return E
def s_iam(C, D, dur):
    E = head('Identity and permissions', 'Who are you, and what may you do?', C['i1']); E.append(ill(C['i1'] + 0.2, 1400, 172))
    st = [('Identity', 'a user or a role', ACC, 'i2'), ('Policy', 'what it may do', VIO, 'i2'), ('4 parts', 'effect, action, resource, condition', GOOD, 'i3'), ('Least privilege', 'only what is needed', WARN, 'i4')]
    _row(E, C, st); E.append(takeaway('Action *  on  Resource *  =  one leaked key, total disaster', 700, C['i5'], BAD, 1700)); return E
def s_polbuild(C, D, dur):
    sh = [_shot(C, 'p1_start.png', 'b1', 'b1', hls=[('b1', 0.05, 1, (295, 327, 1111, 354), 'choose a service: S3', 'below')], curs=[('b1', 0.5, 700, 340)]),
          _shot(C, 'p2_action.png', 'b2', 'b2', hls=[('b2', 0.05, 0.5, (313, 387, 905, 413), 'search: GetObject', 'below'), ('b2', 0.5, 1, (313, 465, 425, 485), 'tick only GetObject', 'right')], curs=[('b2', 0.3, 600, 400), ('b2', 0.8, 320, 475)]),
          _shot(C, 'p3_resources.png', 'b3', 'b3', hls=[('b3', 0.05, 0.5, (313, 493, 395, 511), 'Specific, not All', 'right'), ('b3', 0.5, 1, (618, 573, 1085, 593), 'needs an object ARN', 'below')], curs=[('b3', 0.3, 330, 502), ('b3', 0.8, 850, 583)]),
          _shot(C, 'p4_arn.png', 'b4', 'b4', hls=[('b4', 0.05, 0.5, (433, 318, 895, 345), 'one bucket', 'above'), ('b4', 0.5, 1, (433, 433, 895, 460), 'arn:aws:s3:::lab211-reports/*', 'below')], curs=[('b4', 0.3, 660, 331), ('b4', 0.8, 660, 446)]),
          _shot(C, 'p5_json.png', 'b5', 'b5', hls=[('b5', 0.05, 1, (330, 298, 715, 346), 'Allow, GetObject, one bucket', 'right')], curs=[('b5', 0.5, 600, 322)]),
          _shot(C, 'p6_name.png', 'b6', 'b6', hls=[('b6', 0.05, 0.5, (295, 230, 1103, 257), 'policy-lab211-read-reports', 'below'), ('b6', 0.5, 1, (297, 635, 1515, 692), 'Limited: Read, one bucket', 'above')], curs=[('b6', 0.3, 700, 243), ('b6', 0.8, 900, 662)]),
          _shot(C, 'p8_created.png', 'b7', 'b7', hls=[('b7', 0.05, 1, (275, 92, 1535, 128), 'policy created', 'below')], curs=[('b7', 0.5, 800, 110)])]
    return cap_scene(C, sh, label=RB)
def s_rolecon(C, D, dur):
    E = head('Roles and trust', 'An identity for an application.', C['r1']); E.append(ill(C['r1'] + 0.2, 1400, 172))
    st = [('Role', 'no password', ACC, 'r1'), ('Temporary keys', 'expire by themselves', VIO, 'r2'), ('Trust policy', 'who may assume it', GOOD, 'r3'), ('Permissions policy', 'what it may do', WARN, 'r3')]
    _row(E, C, st); return E
def s_rolelive(C, D, dur):
    sh = [_shot(C, 'q1_trust.png', 'c1', 'c1', hls=[('c1', 0.05, 1, (296, 252, 557, 334), 'AWS service', 'right')], curs=[('c1', 0.5, 420, 290)]),
          _shot(C, 'q2_ec2.png', 'c2', 'c2', hls=[('c2', 0.05, 0.5, (296, 548, 1102, 575), 'service: EC2', 'below'), ('c2', 0.5, 1, (296, 634, 700, 665), 'use case: EC2', 'below')], curs=[('c2', 0.3, 700, 561), ('c2', 0.8, 400, 650)]),
          _shot(C, 'q3_perms.png', 'c3', 'c3', hls=[('c3', 0.05, 1, (296, 472, 1516, 495), 'AdministratorAccess: do not tick', 'below')], curs=[('c3', 0.5, 600, 484)]),
          _shot(C, 'q4_pick.png', 'c4', 'c4', hls=[('c4', 0.05, 1, (296, 433, 1527, 467), 'our own policy only', 'below')], curs=[('c4', 0.5, 560, 450)]),
          _shot(C, 'q5_trust.png', 'c5', 'c5', hls=[('c5', 0.05, 0.5, (400, 345, 570, 365), 'sts:AssumeRole', 'right'), ('c5', 0.5, 1, (400, 405, 650, 445), 'only EC2 may assume it', 'right')], curs=[('c5', 0.3, 480, 355), ('c5', 0.8, 540, 433)]),
          _shot(C, 'q6_created.png', 'c6', 'c6', hls=[('c6', 0.05, 1, (275, 92, 1535, 128), 'role-lab211-app created', 'below')], curs=[('c6', 0.5, 800, 110)]),
          _shot(C, 'q7_role.png', 'c7', 'c7', hls=[('c7', 0.05, 0.5, (293, 592, 1520, 622), 'one policy: ours', 'above'), ('c7', 0.5, 1, (1120, 270, 1520, 292), 'instance profile', 'below')], curs=[('c7', 0.3, 600, 607), ('c7', 0.8, 1300, 281)])]
    return cap_scene(C, sh, label=RB)
def s_wid(C, D, dur):
    E = head('Workload identities', 'The platform proves who the app is.', C['w1']); E.append(ill(C['w1'] + 0.2, 1400, 172))
    st = [('EC2 role', 'the server gets an identity', ACC, 'w2'), ('Service account', 'a container mapped to a role', VIO, 'w2'), ('Managed identity', 'the Azure name for it', GOOD, 'w2')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); E.append(takeaway('No key in the code. Nothing to leak. Nothing to rotate by hand.', 740, C['w3'], GOOD, 1700)); return E
def s_sec(C, D, dur):
    E = head('Secrets and encryption', 'Keep them out of code.', C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172))
    st = [('Secret', 'password, token, login', BAD, 's1'), ('Secret service', 'the app asks at startup', ACC, 's2'), ('KMS', 'encrypts at rest', VIO, 's3'), ('Parameter Store', 'free (standard)', GOOD, 's4'), ('Secrets Manager', 'rotation, billable', WARN, 's4'), ('KMS key', 'your own, billable', PINK, 's4')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 38, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 260, C[cid]))
    return E
def s_ssmlive(C, D, dur):
    sh = [_shot(C, 's1_form.png', 'm1', 'm1', hls=[('m1', 0.05, 1, (69, 205, 1487, 232), 'name with a path: /lab211/db-password', 'below')], curs=[('m1', 0.5, 700, 218)]),
          _shot(C, 's2_secure.png', 'm2', 'm2', hls=[('m2', 0.05, 0.5, (69, 108, 470, 140), 'type: SecureString', 'right'), ('m2', 0.5, 1, (69, 158, 1487, 232), 'real DB passwords: Secrets Manager', 'below')], curs=[('m2', 0.3, 80, 118), ('m2', 0.8, 700, 195)]),
          _shot(C, 's3_value.png', 'm3', 'm3', hls=[('m3', 0.05, 0.5, (69, 115, 1008, 207), 'free AWS managed key', 'right'), ('m3', 0.5, 1, (69, 246, 1487, 308), 'a dummy value only', 'above')], curs=[('m3', 0.3, 500, 160), ('m3', 0.8, 600, 277)]),
          _shot(C, 's4_created.png', 'm4', 'm4', hls=[('m4', 0.05, 1, (57, 405, 1511, 447), 'SecureString, Standard tier', 'below')], curs=[('m4', 0.5, 400, 426)]),
          _shot(C, 's5_detail.png', 'm5', 'm5', hls=[('m5', 0.05, 0.5, (75, 482, 300, 500), 'value hidden', 'right'), ('m5', 0.5, 1, (120, 461, 275, 480), 'show decrypted value', 'right')], curs=[('m5', 0.3, 150, 491), ('m5', 0.8, 131, 470)]),
          _shot(C, 's6_shown.png', 'm6', 'm6', hls=[('m6', 0.05, 1, (75, 483, 260, 500), 'dummy text only', 'right')], curs=[('m6', 0.5, 150, 491)])]
    return cap_scene(C, sh, label=RB)
def s_billed(C, D, dur):
    sh = [_shot(C, 'k1_kms.png', 'k1', 'k1', hls=[('k1', 0.05, 0.6, (330, 270, 906, 335), 'symmetric: encrypt and decrypt', 'below'), ('k1', 0.6, 1, (1405, 596, 1512, 622), 'look only: not created', 'above')], curs=[('k1', 0.3, 600, 300), ('k1', 0.8, 1460, 609)]),
          _shot(C, 'k2_secrets.png', 'k2', 'k2', hls=[('k2', 0.05, 0.6, (324, 207, 1486, 303), 'secret types', 'below'), ('k2', 0.6, 1, (324, 619, 826, 646), 'encrypted with a KMS key', 'above')], curs=[('k2', 0.3, 800, 255), ('k2', 0.8, 570, 632)])]
    return cap_scene(C, sh, label=RB)
def s_cleanup(C, D, dur):
    E = head('Cleanup', 'Parameter, role, then policy.', C['d1']); E.append(ill(C['d1'] + 0.2, 1400, 172))
    st = [('1. Parameter', 'delete it', ACC, 'd1'), ('2. Role', 'instance profile goes too', WARN, 'd1'), ('3. Policy', 'customer managed: delete', BAD, 'd1')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); return E
def s_cleanlive(C, D, dur):
    sh = [_shot(C, 'c1_delparam.png', 'e1', 'e1', hls=[('e1', 0.05, 1, (515, 275, 1053, 458), 'delete the parameter', 'below')], curs=[('e1', 0.5, 1004, 435)]),
          _shot(C, 'c2_paramgone.png', 'e2', 'e2', hls=[('e2', 0.05, 1, (52, 92, 1505, 128), 'successfully deleted', 'below')], curs=[('e2', 0.5, 700, 110)]),
          _shot(C, 'c3_delrole.png', 'e3', 'e3', hls=[('e3', 0.05, 1, (532, 465, 1035, 491), 'type the role name', 'below')], curs=[('e3', 0.5, 780, 478)]),
          _shot(C, 'c4_rolegone.png', 'e4', 'e4', hls=[('e4', 0.05, 1, (275, 92, 1535, 128), 'Role deleted', 'below')], curs=[('e4', 0.5, 800, 110)]),
          _shot(C, 'c5_delpolicy.png', 'e5', 'e5', hls=[('e5', 0.05, 1, (532, 427, 1035, 453), 'type the policy name', 'below')], curs=[('e5', 0.5, 780, 440)]),
          _shot(C, 'c6_policygone.png', 'e6', 'e6', hls=[('e6', 0.05, 0.5, (275, 92, 1535, 128), 'Policy deleted', 'below'), ('e6', 0.5, 1, (274, 300, 1547, 330), 'no matches for lab211', 'below')], curs=[('e6', 0.3, 800, 110), ('e6', 0.8, 900, 314)])]
    return cap_scene(C, sh, label=RB)
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('AdministratorAccess', 'to silence an error', BAD, 'x2'), ('Resource: *', 'instead of one name', WARN, 'x3'), ('Key in code', 'instead of a role', PINK, 'x4'), ('Trust vs permissions', 'mixed up', VIO, 'x5'), ('Plain text secret', 'not encrypted', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['least privilege', 'policy', 'effect', 'action', 'resource', 'ARN', 'role', 'trust policy', 'temporary keys', 'workload identity', 'Parameter Store', 'KMS', 'clean up']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.2)); x_ += b_.width + 24
    qs = [('What are the four parts of a policy statement?', 'y3'), ('Which policy says who may assume a role?', 'y4'), ('Why use a role, instead of an access key in code?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC28 objectives 5 and 6', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: Troubleshoot and Review', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, iam=s_iam, polbuild=s_polbuild, rolecon=s_rolecon, rolelive=s_rolelive, wid=s_wid, sec=s_sec, ssmlive=s_ssmlive, billed=s_billed, cleanup=s_cleanup, cleanlive=s_cleanlive, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), iam=('server', ACC), rolecon=('link', VIO), wid=('server', GOOD), sec=('doc', WARN), cleanup=('doc', BAD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
