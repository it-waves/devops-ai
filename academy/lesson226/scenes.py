import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _term(E, C, cid, y, col, title, lines, sf=28):
    E.append(Pop(card(1720, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), 100, y, C[cid]))
def _real(E, C, cid, tx='REAL ANSIBLE  ·  real SSH to managed hosts'): E.append(Pop(badge(tx, F('b', 30), INK, GOOD, padx=24, pady=12), 100, 300, C[cid] + 0.3))
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson226/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5
def s_hook(C, D, dur):
    E = [El(T('Secrets must change', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Rotate', 'replace on a schedule', ACC), ('Revoke', 'stop the old one now', BAD), ('Audit', 'who touched what', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 30), 100 + i * 590, 280, C['h1'] + 1.5 + i * 3.0))
    E.append(Pop(card(1710, 200, VIO, 'This lesson', [('rotation  ·  revocation  ·  audit trail  ·  a real secret store  ·  CI secrets', TXT)], 44, 34), 100, 560, C['h2'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives five and six.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Rotation', 'a real run', ACC, 'p2'), ('Revoke + audit', 'who touched what', BAD, 'p2'), ('Real secret store', 'AWS console', WARN, 'p3'), ('CI secrets', 'GitHub Actions', GOOD, 'p3')]
    _row(E, C, st, 410, 290, 4, 330, 38, 28); E.append(takeaway('Shell runs and the AWS console are real. The GitHub Actions workflow is an example.', 740, C['p3'], WARN, 1700)); return E
def s_rotate(C, D, dur):
    E = head('Rotation', 'New first, old later.', C['r1']); E.append(ill(C['r1'] + 0.2, 1400, 172)); _real(E, C, 'r1', 'REAL SHELL  ·  lab secret store, fake values')
    _term(E, C, 'r2', 360, ACC, 'version 1', [('$ ./store.sh put "$FIRST"', TXT), ('stored version 1  fingerprint 71e2bb56', GOOD)])
    _term(E, C, 'r3', 570, WARN, 'rotate: version 2, and the old one in the grace window', [('$ ./store.sh put "$NEW"        stored version 2', TXT), ('$ ./store.sh check "$OLD"      ACCEPTED  previous (v1) - grace window', WARN)])
    E.append(takeaway('Add the new secret. Switch every app. Then remove the old one.', 800, C['r4'], GOOD, 1700)); return E
def s_revoke(C, D, dur):
    E = head('Revocation', 'And the audit trail.', C['k1']); E.append(ill(C['k1'] + 0.2, 1400, 172)); _real(E, C, 'k1', 'REAL SHELL  ·  lab secret store, fake values')
    _term(E, C, 'k2', 360, BAD, 'retire the old versions', [('$ ./store.sh retire', TXT), ('$ ./store.sh check "$OLD"      REJECTED  revoked', BAD), ('$ ./store.sh check guess123    REJECTED  unknown', BAD)])
    _term(E, C, 'k3', 610, VIO, 'audit.log  (who, what, fingerprint: never the value)', [('13:12:12 ops put id=bed281d2', TXT), ('13:12:12 ops retire-old', TXT), ('13:12:12 app rejected-revoked id=71e2bb56', BAD), ('13:12:12 app rejected id=bbf3fa9e', BAD)])
    E.append(takeaway('Rotate on a schedule. Revoke on a leak. Log without the value.', 900, C['k4'], WARN, 1700)); return E
def s_vault(C, D, dur):
    E = head('Encrypted files', 'And re-keying them.', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172)); _real(E, C, 't1', 'REAL ANSIBLE VAULT  ·  fake lab value')
    _term(E, C, 't1', 360, ACC, '$ ansible-vault encrypt secrets.yml', [('$ head -c 26 secrets.yml', TXT), ('$ANSIBLE_VAULT;1.1;AES256', GOOD)])
    _term(E, C, 't2', 570, WARN, 'rotate the vault password', [('$ ansible-vault rekey secrets.yml ... --new-vault-password-file p_new', TXT), ('Rekey successful', GOOD)])
    E.append(Pop(card(1720, 216, VIO, 'test both passwords', [('old password:  ERROR: Decryption failed', BAD), ('new password:  db_password: lab-only-pw-1234', GOOD)], 30, 28), 100, 780, C['t3']))
    E.append(takeaway('The file is safe. Now the vault password is the secret.', 1010, C['t4'], WARN, 1700)); return E
def s_store(C, D, dur):
    sh = [dict(img=CAPS + 'c01_home.png', t0=_tt(C, 's1'), t1=_end(C, 's1'),
               hl=[(_tt(C, 's1', 0.35), _tt(C, 's1', 0.75), (278, 160, 700, 190), 'Systems Manager, Parameter Store', 'below'), (_tt(C, 's1', 0.8), _end(C, 's1'), (933, 213, 1056, 243), 'Create parameter', 'below')],
               cur=[(_tt(C, 's1', 0.3), 900, 300), (_tt(C, 's1', 0.85), 994, 228)], clk=[_tt(C, 's1', 0.98)]),
          dict(img=CAPS + 'c02_form.png', t0=_tt(C, 's2'), t1=_end(C, 's2'),
               hl=[(_tt(C, 's2', 0.05), _tt(C, 's2', 0.5), (68, 204, 1487, 233), 'name: a path, like a folder', 'below'), (_tt(C, 's2', 0.5), _end(C, 's2'), (70, 447, 773, 618), 'Standard tier: free', 'below')]),
          dict(img=CAPS + 'c03_secure.png', t0=_tt(C, 's3'), t1=_end(C, 's3'),
               hl=[(_tt(C, 's3', 0.05), _tt(C, 's3', 0.5), (68, 286, 470, 322), 'type: SecureString', 'below'), (_tt(C, 's3', 0.5), _end(C, 's3'), (70, 340, 1487, 410), 'encrypted with a KMS key', 'below')],
               cur=[(_tt(C, 's3', 0.05), 600, 450), (_tt(C, 's3', 0.3), 77, 296)], clk=[_tt(C, 's3', 0.4)]),
          dict(img=CAPS + 'c04_value.png', t0=_tt(C, 's4'), t1=_tt(C, 's4', 0.6),
               hl=[(_tt(C, 's4', 0.05), _tt(C, 's4', 0.6), (68, 452, 1487, 516), 'fake lab value', 'below')]),
          dict(img=CAPS + 'c05_created.png', t0=_tt(C, 's4', 0.6), t1=_end(C, 's4'),
               hl=[(_tt(C, 's4', 0.65), _tt(C, 's4', 0.85), (56, 92, 1512, 128), 'created', 'below'), (_tt(C, 's4', 0.85), _end(C, 's4'), (75, 408, 1495, 442), 'SecureString, Standard', 'below')]),
          dict(img=CAPS + 'c06_v1.png', t0=_tt(C, 's5'), t1=_end(C, 's5'),
               hl=[(_tt(C, 's5', 0.05), _tt(C, 's5', 0.5), (75, 462, 330, 498), 'value hidden by default', 'below'), (_tt(C, 's5', 0.5), _end(C, 's5'), (810, 462, 960, 496), 'version 1', 'below')]),
          dict(img=CAPS + 'c07_edit.png', t0=_tt(C, 's6'), t1=_tt(C, 's6', 0.7),
               hl=[(_tt(C, 's6', 0.05), _tt(C, 's6', 0.7), (68, 468, 1487, 532), 'type the new value', 'below')]),
          dict(img=CAPS + 'c08_saved.png', t0=_tt(C, 's6', 0.7), t1=_end(C, 's6'),
               hl=[(_tt(C, 's6', 0.75), _end(C, 's6'), (56, 92, 1512, 128), 'saved: a new version', 'below')]),
          dict(img=CAPS + 'c09_hist.png', t0=_tt(C, 's7'), t1=_end(C, 's8'),
               hl=[(_tt(C, 's7', 0.05), _tt(C, 's7', 0.45), (75, 310, 1500, 408), 'version 2 and version 1', 'below'), (_tt(C, 's7', 0.5), _end(C, 's7'), (918, 318, 1190, 395), 'when it changed', 'below'), (_tt(C, 's8', 0.1), _end(C, 's8'), (75, 310, 1500, 408), 'app fetches the latest at start up', 'below')]),
          dict(img=CAPS + 'c10_del.png', t0=_tt(C, 's9'), t1=_end(C, 's9'),
               hl=[(_tt(C, 's9', 0.05), _end(C, 's9'), (515, 297, 1053, 481), 'delete the lab parameter', 'below')])]
    return cap_scene(C, sh)
def s_ci(C, D, dur):
    E = head('Secrets in CI', 'GitHub Actions, as an example.', C['g1']); E.append(ill(C['g1'] + 0.2, 1400, 172))
    E.append(Pop(badge('EXAMPLE  ·  not run in this lesson', F('b', 30), INK, WARN, padx=24, pady=12), 100, 300, C['g1'] + 0.3))
    _term(E, C, 'g1', 370, VIO, 'repository settings', [('Settings  >  Secrets and variables  >  Actions  >  New secret', TXT), ('name: DB_PASSWORD   value: (encrypted, write-only)', MUTED)])
    _term(E, C, 'g2', 580, ACC, '.github/workflows/deploy.yml', [('env:', TXT), ('  DB_PASSWORD: ${{ secrets.DB_PASSWORD }}', GOOD)])
    _term(E, C, 'g3', 790, BAD, 'in the logs', [('DB_PASSWORD=***     masked, but not a guarantee', BAD)])
    E.append(takeaway('Production: environment secret + required reviewers. Forks get no secrets.', 990, C['g4'], WARN, 1700)); return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five to avoid.', C['u5']); E.append(ill(C['u5'] + 0.2, 1400, 172))
    st = [('Delete old first', 'everything breaks', BAD, 'u6'), ('Value in the log', 'audit logs never hold it', WARN, 'u7'), ('Never rotating', 'fear of breakage', PINK, 'u8'), ('Plain String', 'readable, not encrypted', VIO, 'u9'), ('Lab left running', 'delete when done', GOOD, 'u10')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['rotate', 'new first', 'revoke', 'audit log', 'no values in logs', 'versions', 'SecureString', 'secret store', 'CI secrets', 'delete lab resources']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.3)); x_ += b_.width + 24
    qs = [('Why add the new secret before removing the old?', 'y3'), ('What goes in an audit log, and what never does?', 'y4'), ('Which parameter type encrypts the value?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC31 objectives 5 and 6 covered', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: Lesson 227, certificates and leak recovery', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, rotate=s_rotate, revoke=s_revoke, vault=s_vault, store=s_store, ci=s_ci, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), rotate=('server', ACC), revoke=('test', BAD), vault=('doc', VIO), ci=('test', GOOD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
