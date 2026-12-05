import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _term(E, C, cid, y, col, title, lines, sf=28):
    E.append(Pop(card(1720, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), 100, y, C[cid]))
def _real(E, C, cid, tx='REAL ANSIBLE  ·  real SSH to managed hosts'): E.append(Pop(badge(tx, F('b', 30), INK, GOOD, padx=24, pady=12), 100, 300, C[cid] + 0.3))
def s_hook(C, D, dur):
    E = [El(T('Ansible mastery lab', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('5 playbooks', 'real Ansible', ACC), ('5 hidden faults', 'find each cause', BAD), ('1 score', '0 of 5  ->  5 of 5', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 30), 100 + i * 590, 280, C['h1'] + 1.5 + i * 3.0))
    E.append(Pop(card(1710, 200, VIO, 'This lab', [('no new theory  ·  real runs  ·  real error messages  ·  your own proof', TXT)], 44, 34), 100, 560, C['h2'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'The last lesson of the Ansible domain.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Find the lab', 'repo and folder', ACC, 'p2'), ('Run the check', 'score 0 of 5', BAD, 'p2'), ('Fix 5 faults', 'real messages', WARN, 'p2'), ('Keep evidence', 'results, notes, cleanup', GOOD, 'p3')]
    _row(E, C, st, 410, 290, 4, 330, 38, 28); E.append(takeaway('Pause any time and try a fault yourself first.', 740, C['p3'], WARN, 1700)); return E
def s_labinfo(C, D, dur):
    E = head('Where to find the lab', 'Repo, account, branch, folder.', C['l1']); E.append(ill(C['l1'] + 0.2, 1400, 172))
    _term(E, C, 'l1', 360, ACC, 'LAB INFO', [('repo:  devops-ai', TXT), ('account:  it-waves', TXT), ('branch:  work', TXT)], 32)
    _term(E, C, 'l2', 600, VIO, 'folder:  academy/lab/lab223', [('p1_yaml.yml  p2_vars.yml  p3_module.yml  p4_idempotent.yml  p5_handler.yml', TXT), ('check.sh   clean.sh   README.md   solutions/   (try first)', MUTED), ('ansible.cfg   inventory.ini', MUTED)])
    _term(E, C, 'l3', 840, GOOD, 'you need:  ansible-core  +  a shell', [('local connection: no servers, no cloud, nothing to pay for', TXT)])
    E.append(takeaway('check.sh scores out of 5.   clean.sh removes everything.', 1000, C['l4'], WARN, 1700)); return E
def s_start(C, D, dur):
    E = head('Run the check', 'Start score: 0 of 5.', C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172)); _real(E, C, 's1', 'REAL ANSIBLE  ·  real runs, local connection')
    _term(E, C, 's1', 360, ACC, '$ ./check.sh', [('lab223 check', TXT)])
    _term(E, C, 's2', 540, BAD, 'results', [('FAIL  1 YAML structure         FAIL  2 variable name', BAD), ('FAIL  3 module name            FAIL  4 idempotent', BAD), ('FAIL  5 handler runs', BAD), ('Score: 0 of 5', WARN)])
    E.append(takeaway('Method: run it, find the first error, fix one thing, check again.', 860, C['s3'], GOOD, 1700)); return E
def s_fix1(C, D, dur):
    E = head('Fault 1', 'YAML indentation.', C['a1']); E.append(ill(C['a1'] + 0.2, 1400, 172)); _real(E, C, 'a1', 'REAL ANSIBLE  ·  real error message')
    _term(E, C, 'a1', 360, BAD, '$ ansible-playbook p1_yaml.yml', [('[ERROR]: conflicting action statements: ansible.builtin.copy, content', BAD), ('Origin: p1_yaml.yml:12:7        task: Write the banner', MUTED)])
    _term(E, C, 'a2', 560, WARN, 'the cause', [('content: sits at the same level as the module name', TXT), ('so Ansible reads it as a second action', MUTED)])
    _term(E, C, 'a3', 760, GOOD, 'the fix:  indent the arguments under the module     ->  Score: 1 of 5', [('ansible.builtin.copy:', TXT), ('    content: "CloudCart v0.2.0"        dest: out/p1.txt', TXT), ('(two more spaces, both lines)', MUTED)]); return E
def s_fix2(C, D, dur):
    E = head('Faults 2 and 3', 'A variable and a module name.', C['b1']); E.append(ill(C['b1'] + 0.2, 1400, 172)); _real(E, C, 'b1', 'REAL ANSIBLE  ·  real error messages')
    _term(E, C, 'b1', 360, BAD, 'fault 2:  p2_vars.yml', [("'app_prt' is undefined", BAD), ('vars: defines app_port        task uses {{ app_prt }}', TXT)])
    _term(E, C, 'b2', 560, GOOD, 'fix:  {{ app_port }}      ->  Score: 2 of 5', [('compare the name in the error with the name you defined', MUTED)])
    _term(E, C, 'b3', 740, BAD, 'fault 3:  p3_module.yml', [("couldn't resolve module/action 'ansible.builtin.copyy'", BAD), ('misspelling, missing collection, or wrong module path', MUTED)])
    E.append(takeaway('fix: ansible.builtin.copy      ->  Score: 3 of 5      (ansible-doc -l lists real names)', 950, C['b4'], GOOD, 1700)); return E
def s_fix3(C, D, dur):
    E = head('Faults 4 and 5', 'Idempotent, and a handler name.', C['c1']); E.append(ill(C['c1'] + 0.2, 1400, 172)); _real(E, C, 'c1', 'REAL ANSIBLE  ·  real runs')
    _term(E, C, 'c1', 360, WARN, 'fault 4:  nothing fails, but run 2 must say changed=0', [('shell: echo "port=8080" >> out/p4.conf      adds a line every run', BAD), ('this is the habit from lesson 222', MUTED)])
    _term(E, C, 'c3', 560, GOOD, 'fix:  lineinfile  line: "port=8080"  create: true        ->  Score: 4 of 5', [('run 1: changed=2        run 2: changed=0        out/p4.conf: one line', GOOD)])
    _term(E, C, 'c4', 740, BAD, 'fault 5:  p5_handler.yml', [("[ERROR]: The requested handler 'Reload the app' was not found", BAD)])
    E.append(takeaway('notify: Reload app  must equal the handler name exactly.      ->  Score: 5 of 5', 920, C['c5'], GOOD, 1700)); return E
def s_score(C, D, dur):
    E = head('5 of 5', 'Then clean up.', C['r1']); E.append(ill(C['r1'] + 0.2, 1400, 172)); _real(E, C, 'r1', 'REAL ANSIBLE  ·  real runs')
    _term(E, C, 'r1', 360, GOOD, '$ ./check.sh', [('PASS  1 YAML structure         PASS  2 variable name', GOOD), ('PASS  3 module name            PASS  4 idempotent', GOOD), ('PASS  5 handler runs', GOOD), ('Score: 5 of 5          exit code 0', GOOD)])
    _term(E, C, 'r2', 600, ACC, '$ ./clean.sh', [('CLEAN: the out folder is gone', GOOD)])
    E.append(takeaway('Always clean up, and always verify.', 800, C['r3'], WARN, 1700)); return E
def s_evidence(C, D, dur):
    E = head('Mastery evidence', 'Proof you can do it alone.', C['m1']); E.append(ill(C['m1'] + 0.2, 1400, 172))
    st = [('1  Results', 'your 5 of 5 output, saved', GOOD, 'm2'), ('2  Troubleshooting', 'per fault: error, line, change', WARN, 'm3'), ('3  Cleanup', 'the CLEAN output', ACC, 'm4')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 260, col, n, [(sb, TXT)], 38, 28), 100 + i * 590, 330, C[cid]))
    E.append(takeaway('Keep all three together: a portfolio piece for interviews.', 700, C['m5'], VIO, 1700)); return E
def s_domain(C, D, dur):
    E = head('Ansible domain review', 'MC30, five lessons.', C['d1']); E.append(ill(C['d1'] + 0.2, 1400, 172))
    st = [('219', 'install, inventory, ad hoc', ACC, 'd2'), ('220', 'playbooks, variables, handlers', VIO, 'd2'), ('221', 'roles, collections, become, Vault', WARN, 'd3'), ('222', 'idempotency, Tomcat, debugging', PINK, 'd3'), ('223', 'mastery lab', GOOD, 'd3')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 210, col, 'Lesson ' + n, [(sb, TXT)], 38, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 240, C[cid]))
    E.append(takeaway('Describe state  ·  apply safely  ·  run again  ·  find the cause', 840, C['d4'], GOOD, 1700)); return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['first error', 'one fix at a time', 'changed=0', 'lineinfile', 'notify = handler name', 'check.sh', 'clean.sh', 'evidence', 'ansible-doc -l', 'Score: 5 of 5']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.3)); x_ += b_.width + 24
    qs = [('Start score and end score?', 'y3'), ('What do conflicting action statements mean?', 'y4'), ('Why must notify match the handler name?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC30 Ansible mastery lab complete', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next domain: MC31 Secrets and configuration', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, labinfo=s_labinfo, start=s_start, fix1=s_fix1, fix2=s_fix2, fix3=s_fix3, score=s_score, evidence=s_evidence, domain=s_domain, recap=s_recap)
_GL = dict(plan=('board', ACC), labinfo=('doc', VIO), start=('test', BAD), fix1=('doc', BAD), fix2=('test', WARN), fix3=('test', GOOD), score=('test', GOOD), evidence=('board', ACC), domain=('server', VIO))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
