import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _term(E, C, cid, y, col, title, lines, sf=28):
    E.append(Pop(card(1720, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), 100, y, C[cid]))
def _real(E, C, cid, tx='REAL ANSIBLE  ·  real SSH to managed hosts'): E.append(Pop(badge(tx, F('b', 30), INK, GOOD, padx=24, pady=12), 100, 300, C[cid] + 0.3))
def s_hook(C, D, dur):
    E = [El(T('Deleted is not gone', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Delete + commit', 'still in history', BAD), ('Real repository', 'real git commands', ACC), ('Real scanner', 'detect-secrets', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 30), 100 + i * 590, 280, C['h1'] + 1.5 + i * 3.0))
    E.append(Pop(card(1710, 200, VIO, 'This lesson', [('four kinds of configuration  ·  hardcoded secrets  ·  leak paths  ·  scanning', TXT)], 44, 34), 100, 560, C['h2'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives one and two.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Four kinds', 'public to certificate', ACC, 'p2'), ('Hardcoded', 'and why it fails', BAD, 'p2'), ('Real demo', 'commit, delete, find', WARN, 'p3'), ('Scanning', 'catch it early', GOOD, 'p3')]
    _row(E, C, st, 410, 290, 4, 330, 38, 28); E.append(takeaway('Fake lab values only. The git commands and the scanner are real.', 740, C['p3'], WARN, 1700)); return E
def s_kinds(C, D, dur):
    E = head('Four kinds of configuration', 'Each one is handled differently.', C['k1']); E.append(ill(C['k1'] + 0.2, 1400, 172))
    st = [('Public config', 'PORT, LOG_LEVEL: safe in git', GOOD, 'k2'), ('Credentials', 'DB password: a secret', BAD, 'k3'), ('Tokens', 'API token, access key', WARN, 'k4'), ('Certificates', 'cert public, key secret', VIO, 'k5')]
    _row(E, C, st, 410, 330, 4, 330, 38, 26); return E
def s_test(C, D, dur):
    E = head('The stranger test', 'Could a stranger do harm with it?', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172))
    _term(E, C, 't1', 360, VIO, 'If a stranger saw this value, could they do harm?', [('yes  ->  it is a secret          no  ->  it is public configuration', TXT)])
    _term(E, C, 't2', 540, GOOD, 'goes in git, with the code', [('port, log level, application name', TXT)])
    E.append(Pop(card(1720, 136, BAD, 'never in git: injected at run time', [('passwords, tokens, access keys, private keys', TXT)], 30, 28), 100, 700, C['t2'] + 4.0))
    E.append(takeaway('Names are hints:  password   token   key   secret', 900, C['t3'], WARN, 1700)); return E
def s_leak(C, D, dur):
    E = head('A hardcoded secret', 'A real file, with fake lab values.', C['l1']); E.append(ill(C['l1'] + 0.2, 1400, 172)); _real(E, C, 'l1', 'REAL GIT  ·  fake lab secrets')
    _term(E, C, 'l1', 360, BAD, 'config.py', [('APP_NAME = "cloudcart"      PORT = 8080      LOG_LEVEL = "info"', TXT), ('DB_PASSWORD = "Sup3rS3cret-Pa55w0rd!"', BAD), ('API_TOKEN = "ghp_FAKE1234567890abcdefghijklmnopqrstuv"', BAD)])
    E.append(takeaway('It works, it is quick, and it leaks.', 610, C['l2'], WARN, 1700))
    _term(E, C, 'l3', 720, GOOD, 'config.py after the fix      commit: Remove secrets from config', [('import os', TXT), ('DB_PASSWORD = os.environ["DB_PASSWORD"]', GOOD)]); return E
def s_history(C, D, dur):
    E = head('Delete it: still in history', 'Search the files, then ask git.', C['g1']); E.append(ill(C['g1'] + 0.2, 1400, 172)); _real(E, C, 'g1', 'REAL GIT  ·  fake lab secrets')
    _term(E, C, 'g1', 360, GOOD, '$ grep Sup3r config.py', [('not in current files', GOOD)])
    _term(E, C, 'g2', 540, BAD, '$ git log -p -S"Sup3rS3cret" --oneline', [('c1e9b5f Remove secrets from config', TXT), ('-DB_PASSWORD = "Sup3rS3cret-Pa55w0rd!"', BAD), ('f94b4f2 Add config', TXT), ('+DB_PASSWORD = "Sup3rS3cret-Pa55w0rd!"', BAD), ('+API_TOKEN = "ghp_FAKE1234567890abcdefghijklmnopqrstuv"', BAD)])
    E.append(takeaway('Deleting from the latest version does not delete it from history.', 880, C['g3'], BAD, 1700)); return E
def s_paths(C, D, dur):
    E = head('Where secrets leak', 'Git history is only one path.', C['w1']); E.append(ill(C['w1'] + 0.2, 1400, 172))
    st = [('Git history', 'old commits stay', BAD, 'w1'), ('Logs', 'settings printed at start', WARN, 'w2'), ('CI output', 'echo of a variable', PINK, 'w3'), ('Container images', 'baked into a layer', VIO, 'w4'), ('People', 'chat, tickets, screenshots', ACC, 'w5')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 220, col, n, [(sb, TXT)], 36, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 250, C[cid]))
    return E
def s_scan(C, D, dur):
    E = head('Catch it early', 'A scanner and a gitignore file.', C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172)); _real(E, C, 's1', 'REAL GIT  ·  real detect-secrets')
    _term(E, C, 's1', 360, ACC, '$ detect-secrets scan config.py', [('real open source scanner, run on the first commit', MUTED)])
    _term(E, C, 's2', 560, BAD, 'findings', [('config.py   Secret Keyword            line 4', BAD), ('config.py   Base64 High Entropy String   line 5', BAD), ('config.py   GitHub Token                line 5', BAD)])
    _term(E, C, 's3', 800, GOOD, '$ git check-ignore -v .env', [('.gitignore:1:.env      git status: 0 changes', GOOD)])
    E.append(takeaway('git add .env   ->   refused: use -f if you really want to', 960, C['s4'], WARN, 1700)); return E
def s_after(C, D, dur):
    E = head('If it leaks', 'Revoke first, clean up second.', C['a1']); E.append(ill(C['a1'] + 0.2, 1400, 172))
    _term(E, C, 'a1', 360, BAD, 'a secret reached the repository', [('assume it is stolen', TXT), ('removing it from history is not enough: someone may have a copy', TXT)])
    st = [('1  Revoke', 'the old secret stops working', BAD, 'a2'), ('2  Replace', 'issue a new one', GOOD, 'a2'), ('3  Clean up', 'history and logs', WARN, 'a2')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 38, 28), 100 + i * 590, 620, C[cid] + i * 3.0))
    E.append(takeaway('Practised in lesson 227.', 900, C['a2'] + 8, VIO, 1700)); return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five to avoid.', C['u5']); E.append(ill(C['u5'] + 0.2, 1400, 172))
    st = [('"It is only a test"', 'hardcoded anyway', BAD, 'u6'), ('Delete commit = gone', 'history keeps it', WARN, 'u7'), ('Secrets in logs', 'and in CI output', PINK, 'u8'), ('Private keys in git', 'and .env files', VIO, 'u9'), ('Clean, never revoke', 'the copy still works', ACC, 'u10')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['public config', 'credential', 'token', 'private key', 'hardcoded', 'git history', 'leak paths', 'detect-secrets', '.gitignore', 'revoke first']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.3)); x_ += b_.width + 24
    qs = [('Which part of a certificate is secret?', 'y3'), ('Does a delete commit remove a password?', 'y4'), ('Two leak paths besides git?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC31 objectives 1 and 2 covered', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: Lesson 225, injecting secrets safely', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, kinds=s_kinds, test=s_test, leak=s_leak, history=s_history, paths=s_paths, scan=s_scan, after=s_after, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), kinds=('doc', ACC), test=('test', VIO), leak=('doc', BAD), history=('test', BAD), paths=('server', WARN), scan=('test', GOOD), after=('test', BAD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
