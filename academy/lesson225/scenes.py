import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _term(E, C, cid, y, col, title, lines, sf=28):
    E.append(Pop(card(1720, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), 100, y, C[cid]))
def _real(E, C, cid, tx='REAL ANSIBLE  ·  real SSH to managed hosts'): E.append(Pop(badge(tx, F('b', 30), INK, GOOD, padx=24, pady=12), 100, 300, C[cid] + 0.3))
def s_hook(C, D, dur):
    E = [El(T('Secrets arrive from outside', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Not in code', 'not in git', BAD), ('Inject at start', 'env var or file', ACC), ('Least privilege', 'one job, one identity', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 30), 100 + i * 590, 280, C['h1'] + 1.5 + i * 3.0))
    E.append(Pop(card(1710, 200, VIO, 'This lesson', [('environment configuration  ·  injection  ·  file permissions  ·  scoped identities', TXT)], 44, 34), 100, 560, C['h2'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives three and four.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Per environment', 'same code, new values', ACC, 'p2'), ('Real run', 'with and without', WARN, 'p2'), ('Files', 'and permissions', VIO, 'p2'), ('Least privilege', 'scoped identities', GOOD, 'p3')]
    _row(E, C, st, 410, 290, 4, 330, 38, 28); E.append(takeaway('Real shell runs with fake lab values. The cloud policy is an example.', 740, C['p3'], WARN, 1700)); return E
def s_config(C, D, dur):
    E = head('Configuration per environment', 'Same code, different settings.', C['c1']); E.append(ill(C['c1'] + 0.2, 1400, 172))
    st = [('Laptop', 'PORT 8080  ·  test database', GOOD, 'c1'), ('Test server', 'PORT 8080  ·  shared database', WARN, 'c1'), ('Production', 'real database  ·  real password', BAD, 'c1')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 220, col, n, [(sb, TXT)], 40, 26), 100 + i * 590, 330, C[cid] + i * 3.0))
    E.append(Pop(card(1710, 150, VIO, 'The rule', [('configuration stays out of the code; the environment supplies the values', TXT)], 38, 30), 100, 600, C['c2']))
    E.append(takeaway('Simplest carrier: an environment variable', 800, C['c3'], WARN, 1700)); return E
def s_inject(C, D, dur):
    E = head('Inject secrets', 'A real run, with and without.', C['i1']); E.append(ill(C['i1'] + 0.2, 1400, 172)); _real(E, C, 'i1', 'REAL SHELL  ·  fake lab values')
    _term(E, C, 'i1', 360, ACC, 'app.py', [('port = os.environ.get("PORT", "8080")', TXT), ('pw = os.environ["DB_PASSWORD"]      # required: no default', TXT)])
    _term(E, C, 'i2', 580, BAD, '$ python3 app.py', [('ERROR: DB_PASSWORD is not set', BAD)])
    _term(E, C, 'i3', 760, GOOD, '$ DB_PASSWORD=lab-only-pw-1234 PORT=9090 python3 app.py', [('cloudcart starting on port 9090, password length 16', GOOD)])
    E.append(takeaway('Platforms set these: systemd, containers, Kubernetes, CI. Outside in, at start up.', 960, C['i4'], WARN, 1700)); return E
def s_visible(C, D, dur):
    E = head('What other users can see', 'The process list.', C['v1']); E.append(ill(C['v1'] + 0.2, 1400, 172)); _real(E, C, 'v1', 'REAL SHELL  ·  fake lab values')
    _term(E, C, 'v2', 360, BAD, 'secret as an argument:  ps -o args=', [('python3 -c ... --db-password=lab-only-pw-1234', BAD), ('visible to everyone on the machine', MUTED)])
    _term(E, C, 'v3', 560, GOOD, 'secret as an environment variable:  ps -o args=', [('python3 -c import time;time.sleep(6)', GOOD), ('the secret is not on the command line', MUTED)])
    E.append(takeaway('Environment is better, not perfect: children inherit it, dumps can leak it. Never print it all.', 780, C['v4'], WARN, 1700)); return E
def s_files(C, D, dur):
    E = head('Secret files', 'And who can open them.', C['f1']); E.append(ill(C['f1'] + 0.2, 1400, 172)); _real(E, C, 'f1', 'REAL SHELL  ·  fake lab values')
    _term(E, C, 'f2', 360, VIO, '$ ls -l db_password', [('-rw-------   owner only   db_password', GOOD)])
    _term(E, C, 'f3', 540, BAD, 'another user, open permissions', [('$ sudo -u node1 cat db_password', TXT), ('lab-only-pw-1234        <- leaked on the same machine', BAD)])
    E.append(Pop(card(1720, 176, GOOD, 'another user, file 600 and folder 700', [('$ sudo -u node1 cat db_password', TXT), ('cat: db_password: Permission denied', GOOD)], 30, 28), 100, 780, C['f3'] + 9.0))
    E.append(takeaway('Least privilege, smallest form: who can touch it.', 990, C['f4'], WARN, 1700)); return E
def s_identity(C, D, dur):
    E = head('Machine identities', 'Every program is an identity.', C['n1']); E.append(ill(C['n1'] + 0.2, 1400, 172))
    _term(E, C, 'n1', 360, VIO, 'a machine identity', [('service account  ·  cloud role  ·  API token owner', TXT)])
    _term(E, C, 'n2', 540, BAD, 'wrong: one shared powerful identity', [('one app is attacked  ->  the attacker holds every key', BAD)])
    _term(E, C, 'n3', 720, GOOD, 'right: one identity per application', [('each one may do only what its job needs', GOOD)]); return E
def s_scoped(C, D, dur):
    E = head('A scoped policy', 'Example, not run in this lesson.', C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172))
    E.append(Pop(badge('EXAMPLE POLICY  ·  not run', F('b', 30), INK, WARN, padx=24, pady=12), 100, 300, C['s1'] + 0.3))
    _term(E, C, 's2', 370, GOOD, 'scoped', [('"Effect": "Allow"', TXT), ('"Action": "ssm:GetParameter"', TXT), ('"Resource": ".../parameter/cloudcart/prod/db_password"', TXT)])
    _term(E, C, 's3', 630, BAD, 'wildcard', [('"Action": "*"', BAD), ('"Resource": "*"', BAD)])
    E.append(takeaway('Start with nothing. Add one permission at a time. Short-lived where you can.', 900, C['s4'], WARN, 1700)); return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five to avoid.', C['u5']); E.append(ill(C['u5'] + 0.2, 1400, 172))
    st = [('Password as argument', 'visible in ps', BAD, 'u6'), ('Print all env', 'debug leaks it', WARN, 'u7'), ('World-readable file', 'any user can open', PINK, 'u8'), ('One shared identity', 'with wildcards', VIO, 'u9'), ('Default password', 'so it always starts', ACC, 'u10')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['out of code', 'env variable', 'secret file', 'not an argument', 'chmod 600', 'machine identity', 'least privilege', 'scoped policy', 'no wildcards', 'fail loudly']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.3)); x_ += b_.width + 24
    qs = [('Why not pass a secret as an argument?', 'y3'), ('What does a scoped policy name?', 'y4'), ('Why fail when the secret is missing?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC31 objectives 3 and 4 covered', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: Lesson 226, rotation and a real secret store', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, config=s_config, inject=s_inject, visible=s_visible, files=s_files, identity=s_identity, scoped=s_scoped, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), config=('server', ACC), inject=('test', GOOD), visible=('test', BAD), files=('doc', VIO), identity=('server', VIO), scoped=('test', GOOD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
