import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _term(E, C, cid, y, col, title, lines, sf=28):
    E.append(Pop(card(1720, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), 100, y, C[cid]))
def _real(E, C, cid, tx='REAL ANSIBLE  ·  real SSH to managed hosts'): E.append(Pop(badge(tx, F('b', 30), INK, GOOD, padx=24, pady=12), 100, 300, C[cid] + 0.3))
def _termx(E, C, cid, x, y, w, col, title, lines, sf=28):
    E.append(Pop(card(w, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), x, y, C[cid]))
def s_hook(C, D, dur):
    E = [El(T('Expired. Broken. Leaked.', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Certificates', 'check expiry, renew early', ACC), ('Safe changes', 'test, backup, roll back', WARN), ('Leak recovery', 'revoke first', BAD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 30), 100 + i * 590, 280, C['h1'] + 1.5 + i * 3.0))
    E.append(Pop(card(1710, 200, VIO, 'This lesson', [('openssl  ·  expiry check  ·  nginx -t  ·  rollback  ·  leaked secret recovery', TXT)], 44, 34), 100, 560, C['h2'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives seven and eight.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Certificates', 'inspect and renew', ACC, 'p2'), ('Expiry check', 'a monitor signal', WARN, 'p2'), ('Safe changes', 'test, backup, rollback', GOOD, 'p3'), ('Leak recovery', 'revoke, clean, prevent', BAD, 'p3')]
    _row(E, C, st, 410, 290, 4, 330, 38, 28); E.append(takeaway('Every run in this lesson is a real tool: openssl, nginx, git and detect-secrets.', 740, C['p3'], WARN, 1700)); return E
def s_cert(C, D, dur):
    E = head('A certificate', 'A name, a public key and an expiry date.', C['c1']); E.append(ill(C['c1'] + 0.2, 1400, 172)); _real(E, C, 'c1', 'REAL OPENSSL  ·  lab certificate')
    _term(E, C, 'c2', 360, ACC, 'create a key and a certificate', [('$ openssl req -x509 -newkey rsa:2048 -nodes \\', TXT), ('    -keyout app.key -out app.crt -days 2 -subj "/CN=shop.lab.local"', TXT)])
    _term(E, C, 'c3', 570, WARN, 'inspect it', [('$ openssl x509 -in app.crt -noout -subject -dates', TXT), ('subject=CN = shop.lab.local', GOOD), ('notBefore=Dec  5 13:59:22 2026 GMT', TXT), ('notAfter=Dec  7 13:59:22 2026 GMT', WARN)])
    E.append(takeaway('app.key is a secret. app.crt is public.', 860, C['c4'], BAD, 1700)); return E
def s_renew(C, D, dur):
    E = head('Expiry check', 'And renewal.', C['n1']); E.append(ill(C['n1'] + 0.2, 1400, 172)); _real(E, C, 'n1', 'REAL OPENSSL  ·  lab certificate')
    _term(E, C, 'n2', 360, BAD, 'will it expire within 7 days?', [('$ openssl x509 -in app.crt -noout -checkend 604800', TXT), ('Certificate will expire        exit code: 1', BAD)])
    _term(E, C, 'n3', 540, GOOD, 'within one hour?', [('$ openssl x509 -in app.crt -noout -checkend 3600', TXT), ('Certificate will not expire    exit code: 0', GOOD)])
    _term(E, C, 'n4', 720, ACC, 'renew: same key, new certificate, 90 days', [('$ openssl x509 -req -in app.csr -signkey app.key -days 90 -out app_new.crt', TXT), ('notAfter=Mar  5 13:59:22 2027 GMT', GOOD), ('Certificate will not expire    exit code: 0', GOOD)])
    E.append(takeaway('Monitor expiry. Renew before it hurts.', 960, C['n5'], WARN, 1700)); return E
def s_config(C, D, dur):
    E = head('Test before you change', 'A real nginx configuration.', C['f1']); E.append(ill(C['f1'] + 0.2, 1400, 172)); _real(E, C, 'f1', 'REAL NGINX  ·  lab config')
    for i, (n, col) in enumerate([('1 Test', ACC), ('2 Back up', WARN), ('3 Apply', GOOD), ('4 Verify', VIO)]):
        E.append(Pop(badge(n, F('b', 30), INK, col, padx=24, pady=12), 700 + i * 270, 300, C['f2'] + i * 1.6))
    _term(E, C, 'f3', 380, GOOD, 'test the working file', [('$ nginx -t -p . -c nginx.conf', TXT), ('configuration file ./nginx.conf test is successful', GOOD)])
    _term(E, C, 'f4', 570, WARN, 'a typo: the semicolon is missing', [('$ diff nginx.conf nginx.new', TXT), ('<     listen 8080;', BAD), ('>     listen 8081', GOOD)])
    _term(E, C, 'f5', 800, BAD, 'test fails, nothing was touched', [('$ nginx -t -p . -c nginx.new', TXT), ('[emerg] invalid parameter "server_name" ...   test failed', BAD)])
    return E
def s_apply(C, D, dur):
    E = head('Apply, and roll back', 'A change that is valid is not always safe.', C['a1']); E.append(ill(C['a1'] + 0.2, 1400, 172)); _real(E, C, 'a1', 'REAL NGINX  ·  lab config')
    _termx(E, C, 'a1', 100, 360, 850, GOOD, 'the server is running', [('$ curl -s localhost:8080', TXT), ('shop v1', GOOD)])
    _termx(E, C, 'a2', 100, 560, 850, ACC, 'back up, apply, reload', [('$ cp nginx.conf nginx.conf.bak', TXT), ('$ nginx ... -s reload', TXT), ('$ curl -s localhost:8081      shop v1', GOOD)])
    _termx(E, C, 'a3', 970, 360, 850, BAD, 'but the old address is gone', [('$ curl -s localhost:8080', TXT), ('curl: connection refused', BAD)])
    _termx(E, C, 'a4', 970, 560, 850, VIO, 'roll back from the backup', [('$ cp nginx.conf.bak nginx.conf', TXT), ('$ nginx ... -s reload', TXT), ('$ curl -s localhost:8080      shop v1', GOOD)])
    return E
def s_leak(C, D, dur):
    E = head('A leaked password', 'Revoke first. Clean up after.', C['l1']); E.append(ill(C['l1'] + 0.2, 1400, 172)); _real(E, C, 'l1', 'REAL GIT + DETECT-SECRETS  ·  fake lab value')
    _term(E, C, 'l2', 360, WARN, 'detect', [('$ detect-secrets scan --all-files .env', TXT), ('.env  line 2  Secret Keyword', BAD)])
    E.append(Pop(card(1720, 136, BAD, 'Step 1:  revoke and rotate', [('new secret in the store, apps switched, old one retired', TXT)], 34, 28), 100, 550, C['l3']))
    _termx(E, C, 'l4', 100, 710, 850, GOOD, 'Step 2:  remove it from the file', [('$ git commit -m "remove password"', TXT), ('$ grep -c lab-leaked .env      0', GOOD)])
    _termx(E, C, 'l5', 970, 710, 850, VIO, 'Step 3:  the history still has it', [('$ git log -S lab-leaked-pw --oneline', TXT), ('f9af2fc remove password from file', BAD), ('a14fa53 add config', BAD)])
    return E
def s_recover(C, D, dur):
    E = head('Recovery checklist', 'Keep this one.', C['v1']); E.append(ill(C['v1'] + 0.2, 1400, 172))
    st = [('1  Revoke', 'rotate the secret', BAD), ('2  Audit', 'was it used?', WARN), ('3  Remove', 'move it to a store', ACC), ('4  Prevent', 'add a scanner', GOOD), ('5  Write up', 'learn, no blame', VIO)]
    for i, (n, sb, col) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 38, 30), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C['v1'] + 0.5 + i * 2.2))
    E.append(takeaway('Stop the damage first. Clean up second.', 820, C['v2'], WARN, 1700)); return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five to avoid.', C['u5']); E.append(ill(C['u5'] + 0.2, 1400, 172))
    st = [('Expired cert', 'nobody monitors it', BAD, 'u6'), ('No test first', 'apply and hope', WARN, 'u7'), ('No backup', 'no way back', PINK, 'u8'), ('Delete the line', 'history still has it', VIO, 'u9'), ('Sharing the key', 'share only the cert', GOOD, 'u10')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['certificate', 'expiry check', 'renew early', 'test first', 'backup', 'rollback', 'revoke first', 'history keeps it', 'scanner', 'write up']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.3)); x_ += b_.width + 24
    qs = [('Which openssl option checks for upcoming expiry?', 'y3'), ('Why test a configuration before applying it?', 'y4'), ('Why is deleting a leaked password not enough?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC31 objectives 7 and 8 covered', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: Lesson 228, the mastery lab', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, cert=s_cert, renew=s_renew, config=s_config, apply=s_apply, leak=s_leak, recover=s_recover, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), cert=('doc', ACC), renew=('test', WARN), config=('server', GOOD), apply=('server', VIO), leak=('test', BAD), recover=('board', GOOD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
