import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _term(E, C, cid, y, col, title, lines, sf=28):
    E.append(Pop(card(1720, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), 100, y, C[cid]))
def _real(E, C, cid, tx='REAL SHELL  ·  real runs'): E.append(Pop(badge(tx, F('b', 30), INK, GOOD, padx=24, pady=12), 100, 300, C[cid] + 0.3))
def _termx(E, C, cid, x, y, w, col, title, lines, sf=28):
    E.append(Pop(card(w, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), x, y, C[cid]))
def s_hook(C, D, dur):
    E = [El(T('Secrets mastery lab', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('5 small files', 'real tools', ACC), ('5 hidden faults', 'find each cause', BAD), ('1 score', '0 of 5  ->  5 of 5', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 30), 100 + i * 590, 280, C['h1'] + 1.5 + i * 3.0))
    E.append(Pop(card(1710, 200, VIO, 'This lab', [('no new theory  ·  real runs  ·  real evidence  ·  your own proof', TXT)], 44, 34), 100, 560, C['h2'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'The last lesson of the Secrets and Configuration domain.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Find the lab', 'repo and folder', ACC, 'p2'), ('Run the check', 'score 0 of 5', BAD, 'p2'), ('Fix 5 faults', 'real evidence', WARN, 'p2'), ('Keep evidence', 'results, notes, cleanup', GOOD, 'p3')]
    _row(E, C, st, 410, 290, 4, 330, 38, 28); E.append(takeaway('Pause any time and try a fault yourself first.', 740, C['p3'], WARN, 1700)); return E
def s_labinfo(C, D, dur):
    E = head('Where to find the lab', 'Repo, account, branch, folder.', C['l1']); E.append(ill(C['l1'] + 0.2, 1400, 172))
    _term(E, C, 'l1', 360, ACC, 'LAB INFO', [('repo:  devops-ai', TXT), ('account:  it-waves', TXT), ('branch:  work', TXT)], 32)
    _term(E, C, 'l2', 600, VIO, 'folder:  academy/lab/lab228', [('f1_leak.sh  f2_perms.sh  f3_rotate.sh  f4_cert.sh  f5_nginx.conf', TXT), ('check.sh   clean.sh   README.md   solutions/   (try first)', MUTED)])
    _term(E, C, 'l3', 800, GOOD, 'you need:  a shell  +  openssl  +  nginx (config test only)', [('fake lab values, nothing leaves your machine, nothing to pay for', TXT)])
    E.append(takeaway('check.sh scores out of 5.   clean.sh removes everything.', 1000, C['l4'], WARN, 1700)); return E
def s_start(C, D, dur):
    E = head('Run the check', 'Start score: 0 of 5.', C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172)); _real(E, C, 's1', 'REAL SHELL  ·  real runs')
    _term(E, C, 's1', 360, ACC, '$ ./check.sh', [('lab228 check', TXT)])
    _term(E, C, 's2', 540, BAD, 'results', [('FAIL  1 no hardcoded secret       FAIL  2 file permissions', BAD), ('FAIL  3 rotation order             FAIL  4 certificate lifetime', BAD), ('FAIL  5 safe config', BAD), ('Score: 0 of 5', WARN)])
    E.append(takeaway('Method: run it, look at the evidence, fix one thing, check again.', 860, C['s3'], GOOD, 1700)); return E
def s_fix1(C, D, dur):
    E = head('Fault 1', 'A hardcoded secret.', C['a1']); E.append(ill(C['a1'] + 0.2, 1400, 172)); _real(E, C, 'a1', 'REAL DETECT-SECRETS  ·  fake lab value')
    _term(E, C, 'a1', 360, BAD, '$ detect-secrets scan --all-files f1_leak.sh', [('f1_leak.sh  line 4  Secret Keyword', BAD), ('4:DB_PASSWORD="lab-hardcoded-pw-4821"', TXT)])
    _term(E, C, 'a2', 560, WARN, 'why it matters', [('a secret in code is a leaked secret, and git keeps history', TXT), ('lesson 224', MUTED)])
    _term(E, C, 'a3', 760, GOOD, 'the fix:  read it from the environment          ->  Score: 1 of 5', [(': "${DB_PASSWORD:?DB_PASSWORD is not set}"', TXT), ('no password written in the script  (lesson 225)', MUTED)]); return E
def s_fix2(C, D, dur):
    E = head('Faults 2 and 3', 'Permissions and rotation order.', C['b1']); E.append(ill(C['b1'] + 0.2, 1400, 172)); _real(E, C, 'b1', 'REAL SHELL  ·  real runs')
    _termx(E, C, 'b1', 100, 360, 850, BAD, 'fault 2:  $ ls -l out/db_password.txt', [('-rw-r--r--   every user can open it', BAD)])
    _termx(E, C, 'b2', 970, 360, 850, GOOD, 'fix: umask 077 + chmod 600  ->  2 of 5', [('-rw-------   owner only', GOOD)])
    _termx(E, C, 'b3', 100, 590, 850, BAD, 'fault 3:  $ ls out/store', [('v2   the old version is gone: apps break', BAD)])
    _termx(E, C, 'b4', 970, 590, 850, GOOD, 'fix: new first, old later  ->  3 of 5', [('v1  v2   both exist in the grace window', GOOD)])
    E.append(takeaway('Lesson 225: files owner only.   Lesson 226: add the new secret before retiring the old one.', 840, C['b4'], WARN, 1700)); return E
def s_fix3(C, D, dur):
    E = head('Faults 4 and 5', 'A certificate and a config file.', C['c1']); E.append(ill(C['c1'] + 0.2, 1400, 172)); _real(E, C, 'c1', 'REAL OPENSSL + NGINX  ·  lab files')
    _term(E, C, 'c1', 360, BAD, 'fault 4:  expires in 3 days', [('notAfter=Dec  8 14:40:16 2026 GMT', TXT), ('-checkend 2592000 (30 days):   Certificate will expire', BAD)])
    _term(E, C, 'c2', 570, GOOD, 'fix:  -days 90          ->  Score: 4 of 5', [('(lesson 227)', MUTED)])
    _term(E, C, 'c3', 720, BAD, 'fault 5:  $ nginx -t -p . -c f5_nginx.conf', [('[emerg] invalid parameter "server_name" in ./f5_nginx.conf:7', BAD), ('nginx: configuration file ./f5_nginx.conf test failed', BAD)])
    E.append(takeaway('The semicolon is missing on line 6. Errors often point one line late.      ->  Score: 5 of 5', 950, C['c4'], WARN, 1700)); return E
def s_score(C, D, dur):
    E = head('5 of 5', 'Then clean up.', C['r1']); E.append(ill(C['r1'] + 0.2, 1400, 172)); _real(E, C, 'r1', 'REAL SHELL  ·  real runs')
    _term(E, C, 'r1', 360, GOOD, '$ ./check.sh', [('PASS  1 no hardcoded secret       PASS  2 file permissions', GOOD), ('PASS  3 rotation order             PASS  4 certificate lifetime', GOOD), ('PASS  5 safe config', GOOD), ('Score: 5 of 5          exit code 0', GOOD)])
    _term(E, C, 'r2', 640, ACC, '$ ./clean.sh', [('CLEAN: the out folder is gone', GOOD)])
    E.append(takeaway('Always clean up, and always verify.', 850, C['r3'], WARN, 1700)); return E
def s_evidence(C, D, dur):
    E = head('Mastery evidence', 'Proof you can do it alone.', C['m1']); E.append(ill(C['m1'] + 0.2, 1400, 172))
    st = [('1  Results', 'your 5 of 5 output, saved', GOOD, 'm2'), ('2  Troubleshooting', 'per fault: evidence, line, change', WARN, 'm3'), ('3  Cleanup', 'the CLEAN output', ACC, 'm4')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 260, col, n, [(sb, TXT)], 38, 28), 100 + i * 590, 330, C[cid]))
    E.append(takeaway('Keep all three together: a portfolio piece for interviews.', 700, C['m5'], VIO, 1700)); return E
def s_domain(C, D, dur):
    E = head('Secrets domain review', 'MC31, five lessons.', C['d1']); E.append(ill(C['d1'] + 0.2, 1400, 172))
    st = [('224', 'secrets in code, scanning', ACC, 'd2'), ('225', 'inject secrets, least privilege', VIO, 'd2'), ('226', 'rotate, revoke, secret store', WARN, 'd3'), ('227', 'certificates, safe changes, leaks', PINK, 'd3'), ('228', 'mastery lab', GOOD, 'd3')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 210, col, 'Lesson ' + n, [(sb, TXT)], 38, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 240, C[cid]))
    E.append(takeaway('Keep secrets out of code  ·  least privilege  ·  change safely  ·  recover', 840, C['d4'], GOOD, 1700)); return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['evidence first', 'one fix at a time', 'new before old', 'owner-only files', 'test every change', 'check.sh', 'clean.sh', 'mastery evidence', 'detect-secrets', 'Score: 5 of 5']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.3)); x_ += b_.width + 24
    qs = [('Start score and end score?', 'y3'), ('Why must a secret file be owner only?', 'y4'), ('Why add the new secret before removing the old?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC31 Secrets mastery lab complete', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next domain: MC32 Kubernetes', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, labinfo=s_labinfo, start=s_start, fix1=s_fix1, fix2=s_fix2, fix3=s_fix3, score=s_score, evidence=s_evidence, domain=s_domain, recap=s_recap)
_GL = dict(plan=('board', ACC), labinfo=('doc', VIO), start=('test', BAD), fix1=('doc', BAD), fix2=('test', WARN), fix3=('test', GOOD), score=('test', GOOD), evidence=('board', ACC), domain=('server', VIO))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
