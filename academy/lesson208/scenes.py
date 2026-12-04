import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson208/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5

def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))

def _shot(C, img, a, b, hls=(), curs=(), fa=0.0, fb=None):
    """one capture shot from cue a (fraction fa) to cue b (fraction fb or end).
    hls: (cue, f0, f1, box, label, pos); curs: (cue, frac, x, y)"""
    t0 = _tt(C, a, fa); t1 = _end(C, b) if fb is None else _tt(C, b, fb)
    hl = [(_tt(C, cid, f0), (_end(C, cid) if f1 >= 1 else _tt(C, cid, f1)), box, lab, pos) for cid, f0, f1, box, lab, pos in hls]
    cur = [(t0, 800, 300)] + [(_tt(C, cid, f), x, y) for cid, f, x, y in curs]
    return dict(img=CAPS + img, t0=t0, t1=t1, hl=hl, cur=cur)

def s_hook(C, D, dur):
    E = [El(T('Fix it like a professional.', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Read', 'the error', ACC), ('Find', 'the layer', VIO), ('Fix', 'one thing, test', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 32), 100 + i * 590, 280, C['h2'] + i * 1.2))
    E.append(Pop(card(1710, 200, ACC, 'Then', [('a mastery lab with a score', TXT)], 44, 32), 100, 560, C['h4'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objective 9, and the domain mastery lab.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Method', 'five steps for any failure', ACC, 'p2'), ('Four layers', 'identity, network, compute, deploy', VIO, 'p2'), ('Lab', 'five faults, scored', GOOD, 'p3')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); E.append(takeaway('Free resources, one group, deleted at the end.', 740, C['p4'], WARN, 1700)); return E
def s_method(C, D, dur):
    E = head('The five step method', 'The same for every failure.', C['m1']); E.append(ill(C['m1'] + 0.2, 1400, 172))
    st = [('1  Read', 'the exact error', ACC, 'm2'), ('2  Find', 'the layer', VIO, 'm3'), ('3  Check', 'the evidence', WARN, 'm4'), ('4  Change', 'one thing only', PINK, 'm5')]
    _row(E, C, st)
    E.append(takeaway('5  Test again, and write it down.', 740, C['m6'], GOOD, 1700)); return E
def s_setup(C, D, dur):
    E = head('The broken app', 'Built for this lesson, from one template.', C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172))
    E.append(Pop(card(1710, 150, ACC, 'One resource group', [('rg-lab208-demo, six free resources', TXT)], 40, 30), 100, 330, C['s1']))
    st = [('Identity', 'wrong role', ACC), ('Network', 'wrong rules', VIO), ('Compute', 'wrong port', WARN), ('Deploy', 'no versioning', PINK), ('Monitoring', 'no logs', GOOD)]
    for i, (n, sb, col) in enumerate(st): E.append(Pop(card(320, 250, col, n, [(sb, TXT)], 40, 28), 100 + i * 348, 530, C['s2'] + i * 0.9))
    return E
def s_setuplive(C, D, dur):
    sh = [_shot(C, 'z1_rg.png', 's3', 's3', hls=[('s3', 0.05, 1, (380, 296, 1530, 606), 'six resources, one resource group', 'above')], curs=[('s3', 0.4, 700, 340), ('s3', 0.8, 700, 560)])]
    return cap_scene(C, sh, label=RB)
def s_ident(C, D, dur):
    E = head('Layer 1: identity', 'Authorization failed.', C['i1']); E.append(ill(C['i1'] + 0.2, 1400, 172))
    st = [('The action', 'which call was refused', ACC, 'i2'), ('The identity', 'who asked', VIO, 'i2'), ('Close, but wrong', 'Reader is not data', WARN, 'i3'), ('Deny or scope', 'beats any role', BAD, 'i4')]
    _row(E, C, st); return E
def s_identlive(C, D, dur):
    sh = [_shot(C, 'a1_check.png', 'a1', 'a1', hls=[('a1', 0.05, 0.5, (20, 368, 210, 400), 'Access control (IAM)', 'right'), ('a1', 0.5, 1, (480, 232, 630, 264), 'Role assignments', 'below')], curs=[('a1', 0.2, 110, 384), ('a1', 0.7, 555, 248)]),
          _shot(C, 'a2_roles.png', 'a2', 'a2', hls=[('a2', 0.05, 0.6, (360, 480, 1540, 526), 'Reader: can see, cannot read blob data', 'below'), ('a2', 0.6, 1, (840, 486, 920, 520), 'the fault', 'above')], curs=[('a2', 0.3, 900, 503)]),
          _shot(C, 'a4_search.png', 'a3', 'a3', hls=[('a3', 0.05, 0.5, (30, 430, 490, 466), 'search by role name', 'right'), ('a3', 0.5, 1, (316, 518, 790, 550), '...blob containers and data', 'below')], curs=[('a3', 0.2, 260, 448), ('a3', 0.7, 550, 534)]),
          _shot(C, 'a5_pickid.png', 'a4', 'a4', fb=0.5, hls=[('a4', 0.05, 0.5, (200, 340, 400, 380), 'Managed identity', 'right')], curs=[('a4', 0.2, 300, 360)]),
          _shot(C, 'a6_review.png', 'a4', 'a4', fa=0.5, hls=[('a4', 0.5, 0.8, (30, 404, 1160, 460), 'the member: lab208-id', 'below'), ('a4', 0.8, 1, (20, 674, 200, 710), 'Review + assign', 'above')], curs=[('a4', 0.6, 600, 432), ('a4', 0.9, 110, 692)]),
          _shot(C, 'a7_done.png', 'a5', 'a5', hls=[('a5', 0.05, 1, (360, 574, 1540, 624), 'Storage Blob Data Reader, added', 'above')], curs=[('a5', 0.4, 900, 599)])]
    return cap_scene(C, sh, label=RB)
def s_net(C, D, dur):
    E = head('Layer 2: network', 'A timeout, not a denial.', C['n1']); E.append(ill(C['n1'] + 0.2, 1400, 172))
    st = [('Public address', 'is there one?', ACC, 'n2'), ('NSG rules', 'right port, right source', WARN, 'n3'), ('Default rules', 'inbound internet denied', VIO, 'n3'), ('SSH open to all', 'a mistake', BAD, 'n4')]
    _row(E, C, st); return E
def s_netlive(C, D, dur):
    sh = [_shot(C, 'n1_nsg.png', 'b1', 'b3', fb=0.5, hls=[('b1', 0.05, 1, (362, 336, 560, 366), 'inbound security rules', 'right'), ('b2', 0.05, 0.5, (362, 370, 1560, 404), 'allow SSH from any source', 'below'), ('b2', 0.5, 1, (362, 408, 1560, 442), 'allow 8080, and no rule for 443', 'below'), ('b3', 0.05, 0.5, (1080, 372, 1180, 404), 'source: Any', 'above')],
                curs=[('b1', 0.5, 460, 351), ('b2', 0.3, 900, 386), ('b2', 0.8, 900, 424), ('b3', 0.3, 1130, 388)]),
          _shot(C, 'n1b_rule.png', 'b3', 'b3', fa=0.5, hls=[('b3', 0.5, 1, (878, 222, 1540, 256), 'Source: Any', 'left'), ('b3', 0.75, 1, (878, 514, 1540, 552), 'port 22', 'left')], curs=[('b3', 0.6, 1100, 238), ('b3', 0.9, 1100, 532)]),
          _shot(C, 'n2_cleared.png', 'b4', 'b4', hls=[('b4', 0.05, 1, (356, 404, 1560, 524), 'only the three default rules are left', 'above')], curs=[('b4', 0.5, 800, 464)]),
          _shot(C, 'n3_addrule.png', 'b5', 'b5', hls=[('b5', 0.05, 0.55, (874, 470, 1536, 508), 'destination port 443', 'left'), ('b5', 0.55, 1, (876, 660, 980, 692), 'Add', 'left')], curs=[('b5', 0.3, 1200, 488), ('b5', 0.8, 928, 676)]),
          _shot(C, 'n4_fixed.png', 'b6', 'b6', hls=[('b6', 0.05, 1, (356, 404, 1560, 444), 'allow-https, port 443', 'below')], curs=[('b6', 0.5, 800, 424)])]
    return cap_scene(C, sh, label=RB)
def s_compute(C, D, dur):
    E = head('Layer 3: compute', 'Running, but not answering.', C['c1']); E.append(ill(C['c1'] + 0.2, 1400, 172))
    st = [('Running?', 'and healthy', ACC, 'c1'), ('Right port', 'WEBSITES_PORT', VIO, 'c2'), ('No error', 'no denial, no timeout', WARN, 'c3'), ('Diagnose', 'and solve problems', GOOD, 'c4')]
    _row(E, C, st); return E
def s_computelive(C, D, dur):
    sh = [_shot(C, 'w1_envbad.png', 'd1', 'd2', hls=[('d1', 0.05, 1, (350, 296, 700, 330), 'App settings', 'above'), ('d2', 0.05, 1, (350, 346, 1540, 392), 'WEBSITES_PORT = 9999, wrong', 'below')], curs=[('d1', 0.5, 480, 313), ('d2', 0.5, 760, 369)]),
          _shot(C, 'w1b_env8080.png', 'd3', 'd3', hls=[('d3', 0.05, 0.5, (718, 350, 800, 388), 'value: 8080', 'above'), ('d3', 0.5, 1, (350, 660, 452, 698), 'Apply', 'above')], curs=[('d3', 0.3, 760, 369), ('d3', 0.8, 400, 678)]),
          _shot(C, 'w2_confirm.png', 'd4', 'd4', hls=[('d4', 0.05, 0.5, (350, 282, 990, 318), 'the app may restart', 'below'), ('d4', 0.5, 1, (356, 356, 474, 394), 'Confirm', 'right')], curs=[('d4', 0.3, 660, 300), ('d4', 0.8, 415, 375)]),
          _shot(C, 'w3_env_saved.png', 'd5', 'd5', hls=[('d5', 0.05, 0.6, (352, 346, 1560, 392), 'WEBSITES_PORT = 8080', 'below'), ('d5', 0.6, 1, (350, 660, 450, 698), 'Apply greyed: saved', 'above')], curs=[('d5', 0.3, 760, 369)])]
    return cap_scene(C, sh, label=RB)
def s_deploy(C, D, dur):
    E = head('Layer 4: deployment', 'How fast can you go back?', C['e1']); E.append(ill(C['e1'] + 0.2, 1400, 172))
    st = [('Validation', 'before it starts', ACC, 'e2'), ('Operations', 'while it runs', VIO, 'e2'), ('Templates, images', 'versioned', WARN, 'e3'), ('Blob versioning', 'restore the old file', GOOD, 'e4')]
    _row(E, C, st); return E
def s_deploylive(C, D, dur):
    sh = [_shot(C, 'd1_valfail.png', 'f1', 'f1', hls=[('f1', 0.05, 0.6, (20, 170, 1540, 214), 'Validation failed', 'below'), ('f1', 0.6, 1, (250, 674, 358, 710), 'Create is greyed out', 'above')], curs=[('f1', 0.3, 500, 192), ('f1', 0.8, 305, 692)]),
          _shot(C, 'd2_errname.png', 'f2', 'f2', hls=[('f2', 0.05, 1, (870, 340, 1552, 432), 'invalid storage account name', 'left')], curs=[('f2', 0.5, 1200, 386)]),
          _shot(C, 'd3_errquota.png', 'f3', 'f4', hls=[('f3', 0.05, 1, (924, 290, 1540, 520), 'second error: no quota for F1 here', 'left'), ('f7', 0.05, 1, (924, 510, 1540, 600), 'try a different region', 'left')], curs=[('f3', 0.5, 1230, 400), ('f7', 0.5, 1230, 556)]),
          _shot(C, 'f6_vers_off.png', 'f5', 'f5', hls=[('f5', 0.05, 0.5, (30, 290, 330, 330), 'Data protection', 'below'), ('f5', 0.5, 1, (366, 596, 1040, 634), 'versioning: off', 'above')], curs=[('f5', 0.3, 180, 310), ('f5', 0.8, 700, 614)]),
          _shot(C, 'f7_vers_on.png', 'f6', 'f6', hls=[('f6', 0.05, 0.6, (366, 592, 1040, 634), 'enable versioning for blobs', 'above'), ('f6', 0.6, 1, (348, 674, 452, 712), 'Save', 'right')], curs=[('f6', 0.3, 406, 612), ('f6', 0.8, 400, 692)]),
          _shot(C, 'f8_vers_saved.png', 'f8', 'f8', hls=[('f8', 0.05, 1, (1140, 66, 1566, 206), 'successfully updated', 'left')], curs=[('f8', 0.5, 1350, 130)])]
    return cap_scene(C, sh, label=RB)
def s_watch(C, D, dur):
    E = head('Monitoring', 'Do not wait to be told.', C['w1']); E.append(ill(C['w1'] + 0.2, 1400, 172))
    st = [('Diagnostic setting', 'send logs somewhere', ACC, 'w1'), ('Log Analytics', 'query with KQL', GOOD, 'w2')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); E.append(takeaway('Logs you never sent cannot help you later.', 740, C['w2'], GOOD, 1700)); return E
def s_watchlive(C, D, dur):
    sh = [_shot(C, 'm1_diag_empty.png', 'g1', 'g1', hls=[('g1', 0.05, 0.6, (380, 350, 640, 392), 'no diagnostic settings', 'right'), ('g1', 0.6, 1, (380, 394, 570, 432), 'Add diagnostic setting', 'right')], curs=[('g1', 0.4, 500, 372), ('g1', 0.9, 470, 413)]),
          _shot(C, 'm2_diag_form.png', 'g2', 'g3', hls=[('g2', 0.05, 0.5, (330, 292, 1004, 328), 'a name', 'below'), ('g2', 0.5, 1, (70, 408, 270, 448), 'HTTP logs', 'right'), ('g3', 0.05, 0.4, (668, 386, 1010, 424), 'send to Log Analytics', 'left'), ('g3', 0.4, 1, (672, 544, 1264, 582), 'our lab workspace, lab208-law', 'left')], curs=[('g2', 0.3, 660, 310), ('g2', 0.8, 440, 420), ('g3', 0.2, 840, 405), ('g3', 0.7, 960, 563)]),
          _shot(C, 'm3_diag_saved.png', 'g4', 'g4', hls=[('g4', 0.05, 1, (1126, 56, 1562, 162), 'diagnostics updated', 'left')], curs=[('g4', 0.5, 1340, 110)])]
    return cap_scene(C, sh, label=RB)
def s_lab(C, D, dur):
    E = head('Your mastery lab', 'lab208, free, with a score.', C['l1']); E.append(ill(C['l1'] + 0.2, 1400, 172))
    E.append(Pop(card(1710, 150, ACC, 'Where', [('github.com/it-waves/devops-ai  >  academy  >  lab  >  lab208', TXT)], 38, 32), 100, 330, C['l2']))
    fl = [('setup.sh', 'builds the broken app', ACC, 'l4'), ('check.sh', 'scores it, N of 5', GOOD, 'l4'), ('clean.sh', 'deletes everything', WARN, 'l4')]
    for i, (nm, sb, col, cid) in enumerate(fl): E.append(Pop(card(560, 200, col, nm, [(sb, TXT)], 44, 30), 100 + i * 575, 510, C[cid] + i * 0.8))
    E.append(Pop(card(1710, 150, VIO, 'Start', [('Azure Cloud Shell (bash)  >  curl the 3 files  >  ./setup.sh  >  ./check.sh  >  fix  >  5 of 5  >  ./clean.sh', TXT)], 34, 28), 100, 740, C['l6']))
    E.append(Pop(badge('UNVERIFIED: not yet run on a real subscription', F('b', 30), INK, PINK, padx=24, pady=12), 100, 920, C['l7'])); return E
def s_evidence(C, D, dur):
    E = head('Mastery evidence', 'Prove it.', C['v1']); E.append(ill(C['v1'] + 0.2, 1400, 172))
    st = [('Verifiable', 'check.sh says 5 of 5', GOOD, 'v2'), ('Documented', '3 lines per fault', ACC, 'v3'), ('Troubleshot', 'what you tried and saw', VIO, 'v4'), ('Cleaned up', 'check --clean: nothing left', WARN, 'v5')]
    _row(E, C, st); return E
def s_cleanup(C, D, dur):
    E = head('Cleanup', 'Delete the resource group.', C['k1']); E.append(ill(C['k1'] + 0.2, 1400, 172))
    st = [('One group', 'everything inside goes', ACC, 'k1'), ('Type the name', 'a safety check', WARN, 'k1'), ('Permanent', 'no undo', BAD, 'k1')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); return E
def s_cleanlive(C, D, dur):
    sh = [_shot(C, 'c1_rgres.png', 'k2', 'k2', hls=[('k2', 0.05, 0.5, (390, 462, 1540, 700), 'every resource in the group', 'above'), ('k2', 0.5, 1, (704, 316, 930, 356), 'Delete resource group', 'below')], curs=[('k2', 0.3, 900, 560), ('k2', 0.8, 816, 336)]),
          _shot(C, 'c2_delconfirm.png', 'k3', 'k3', hls=[('k3', 0.05, 0.4, (540, 328, 1150, 364), '6 resources being deleted', 'right'), ('k3', 0.4, 1, (540, 420, 1540, 570), 'check the list and the name', 'above')], curs=[('k3', 0.3, 800, 346), ('k3', 0.7, 900, 490)]),
          _shot(C, 'c3_deltyped.png', 'k4', 'k4', hls=[('k4', 0.05, 0.6, (540, 614, 1550, 652), 'type the group name', 'above'), ('k4', 0.6, 1, (544, 676, 666, 714), 'Delete', 'right')], curs=[('k4', 0.3, 900, 633), ('k4', 0.8, 605, 695)]),
          _shot(C, 'c4_delconfirm2.png', 'k5', 'k5', hls=[('k5', 0.05, 0.6, (836, 296, 1256, 566), 'permanent, cannot be undone', 'right'), ('k5', 0.6, 1, (966, 494, 1090, 534), 'Delete', 'below')], curs=[('k5', 0.3, 1050, 420), ('k5', 0.8, 1028, 514)]),
          _shot(C, 'c5_gone.png', 'k6', 'k6', hls=[('k6', 0.05, 1, (352, 672, 560, 706), 'the lab group is gone', 'above')], curs=[('k6', 0.5, 450, 689)])]
    return cap_scene(C, sh, label=RB)
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('Many changes', 'at once', BAD, 'x2'), ('Guessing', 'instead of evidence', WARN, 'x3'), ('Port open to all', 'just to make it work', PINK, 'x4'), ('Broad role', 'not the one permission', VIO, 'x5'), ('Lab left running', 'always clean up', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['read the error', 'find the layer', 'check evidence', 'one change', 'test', 'document', 'identity', 'network', 'compute', 'deployment', 'monitoring', 'clean up']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.2)); x_ += b_.width + 24
    qs = [('Why is Reader the wrong role for reading blob data?', 'y3'), ('Why change only one thing at a time?', 'y4'), ('What does the clean option of check tell you?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC27 objective 9, Azure domain complete', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: Cloud Networking and Security', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, method=s_method, setup=s_setup, setuplive=s_setuplive, ident=s_ident, identlive=s_identlive, net=s_net, netlive=s_netlive, compute=s_compute, computelive=s_computelive, deploy=s_deploy, deploylive=s_deploylive, watch=s_watch, watchlive=s_watchlive, lab=s_lab, evidence=s_evidence, cleanup=s_cleanup, cleanlive=s_cleanlive, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), method=('steps', VIO), setup=('server', ACC), ident=('eye', GOOD), net=('link', WARN), compute=('server', ACC), deploy=('rocket', VIO), watch=('eye', WARN), lab=('test', GOOD), evidence=('doc', ACC), cleanup=('doc', BAD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
