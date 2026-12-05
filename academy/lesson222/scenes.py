import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _term(E, C, cid, y, col, title, lines, sf=28):
    E.append(Pop(card(1720, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), 100, y, C[cid]))
def _real(E, C, cid, tx='REAL ANSIBLE  ·  real SSH to managed hosts'): E.append(Pop(badge(tx, F('b', 30), INK, GOOD, padx=24, pady=12), 100, 300, C[cid] + 0.3))
def s_hook(C, D, dur):
    E = [El(T('Idempotency, deployment, diagnosis', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Run it again', 'is it safe?', GOOD), ('Real deploy', 'Tomcat + CloudCart', ACC), ('It broke', 'find out why', BAD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 30), 100 + i * 590, 280, C['h1'] + 1.5 + i * 3.0))
    E.append(Pop(card(1710, 200, VIO, 'This lesson', [('idempotency  ·  Tomcat deploy  ·  real error messages  ·  debugging toolkit', TXT)], 44, 34), 100, 560, C['h2'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives six, seven and eight.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Idempotency', 'what breaks it', WARN, 'p2'), ('Deploy Tomcat', 'and CloudCart', ACC, 'p2'), ('Failures', 'real messages', BAD, 'p3'), ('Toolkit', 'debug fast', GOOD, 'p3')]
    _row(E, C, st, 410, 290, 4, 330, 38, 28); E.append(takeaway('All real Ansible, over real SSH, on the same two hosts.', 740, C['p3'], WARN, 1700)); return E
def s_idem(C, D, dur):
    E = head('Idempotency', 'What breaks it.', C['i1']); E.append(ill(C['i1'] + 0.2, 1400, 172)); _real(E, C, 'i1')
    _term(E, C, 'i2', 360, BAD, 'idem_bad.yml', [('command: mkdir -p /home/node1/idem', TXT), ('shell: echo "port=8080" >> /home/node1/idem/app.conf', TXT)])
    _term(E, C, 'i3', 560, WARN, 'run it twice', [('run 1:  changed=2', TXT), ('run 2:  changed=2      <- still changed', BAD)])
    _term(E, C, 'i4', 780, BAD, '$ cat idem/app.conf', [('port=8080', TXT), ('port=8080      <- the line was added twice', BAD)]); return E
def s_idemfix(C, D, dur):
    E = head('Idempotency', 'Describe a state.', C['f1']); E.append(ill(C['f1'] + 0.2, 1400, 172)); _real(E, C, 'f1')
    _term(E, C, 'f1', 360, VIO, 'file: state=directory        lineinfile: line="port=8080"', [('modules that describe the state you want', TXT)])
    _term(E, C, 'f2', 540, GOOD, 'run 1: changed=3        run 2: changed=0', [('$ cat idem2/app.conf', TXT), ('port=8080      <- one line, not two', GOOD)])
    _term(E, C, 'f3', 760, ACC, 'command: touch done.flag      args:  creates: done.flag', [('creates: skip the task if the file already exists', TXT)])
    _term(E, C, 'f4', 940, WARN, 'command: cat app.conf      changed_when: false', [('a read-only task never reports a change', TXT)]); return E
def s_tomcat(C, D, dur):
    E = head('Deploy Tomcat and CloudCart', 'One repeatable playbook.', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172)); _real(E, C, 't1', 'REAL ANSIBLE  ·  real SSH  ·  real Tomcat 10')
    _term(E, C, 't2', 360, VIO, 'unarchive  creates: tomcat/bin/catalina.sh', [('replace  port="8082"  in conf/server.xml     notify: Restart Tomcat', TXT)])
    _term(E, C, 't3', 560, ACC, 'copy  cloudcart-0.2.0.war  ->  webapps/cloudcart.war', [('meta: flush_handlers      (do pending stops before the start)', TXT)])
    _term(E, C, 't4', 760, GOOD, 'start (detached)   creates: tomcat.pid', [('wait_for: port 8082      uri: status_code 200   (the check is part of the deploy)', TXT)])
    E.append(takeaway('Handler: shutdown.sh   removes: tomcat.pid', 980, C['t5'], WARN, 1700)); return E
def s_tomcatrun(C, D, dur):
    E = head('Run it twice', 'Deploy, then repeat.', C['r1']); E.append(ill(C['r1'] + 0.2, 1400, 172)); _real(E, C, 'r1', 'REAL ANSIBLE  ·  real SSH  ·  real Tomcat 10')
    _term(E, C, 'r1', 360, ACC, '$ ansible-playbook tomcat.yml', [('Unpack Tomcat: changed          Set the HTTP port: changed', TXT), ('Deploy the WAR: changed          Start Tomcat: changed', TXT), ('Wait for the port: ok            Check the app answers: ok', GOOD)])
    _term(E, C, 'r2', 600, GOOD, 'node2 : ok=8  changed=4  unreachable=0  failed=0', [('$ curl http://127.0.0.1:8082/cloudcart/', TXT), ('HTTP 200   CloudCart home page', GOOD)])
    _term(E, C, 'r3', 800, GOOD, 'run again:   Unpack Tomcat: skipping', [('node2 : ok=6  changed=0  skipped=1      Tomcat keeps running', GOOD)])
    E.append(Pop(badge('LAB NOTE  ·  no systemd here, so Tomcat starts detached. Real servers: service module', F('b', 26), INK, WARN, padx=22, pady=12), 100, 1000, C['r4'])); return E
def s_tomcatchg(C, D, dur):
    E = head('A change', 'Only what is needed.', C['c1']); E.append(ill(C['c1'] + 0.2, 1400, 172)); _real(E, C, 'c1', 'REAL ANSIBLE  ·  real SSH  ·  real Tomcat 10')
    _term(E, C, 'c1', 360, ACC, '$ ansible-playbook tomcat.yml -e http_port=8083', [('override the port from the command line', TXT)])
    _term(E, C, 'c2', 540, WARN, 'what ran', [('Set the HTTP port: changed', TXT), ('RUNNING HANDLER [Restart Tomcat]: changed        Start Tomcat: changed', TXT), ('node2 : ok=7  changed=3  failed=0', GOOD)])
    _term(E, C, 'c3', 780, GOOD, '$ curl http://127.0.0.1:8083/cloudcart/', [('HTTP 200      on the new port', GOOD)]); return E
def s_diag1(C, D, dur):
    E = head('Failures', 'Unreachable and SSH.', C['d1']); E.append(ill(C['d1'] + 0.2, 1400, 172)); _real(E, C, 'd1')
    _term(E, C, 'd2', 360, BAD, 'wrong port', [('UNREACHABLE!  ssh: connect to host 127.0.0.1 port 2299: Connection refused', BAD)])
    _term(E, C, 'd3', 540, BAD, 'wrong user', [('UNREACHABLE!  deploy@127.0.0.1: Permission denied (publickey,keyboard-interactive)', BAD)])
    _term(E, C, 'd4', 720, WARN, 'wrong group name', [('WARNING: Could not match supplied host pattern, ignoring: webservers', TXT), ('WARNING: No hosts matched, nothing to do', TXT)])
    E.append(takeaway('Start with the first error: the host, the task, the reason.', 940, C['d1'], GOOD, 1700)); return E
def s_diag2(C, D, dur):
    E = head('Failures', 'YAML, variables, modules.', C['e1']); E.append(ill(C['e1'] + 0.2, 1400, 172)); _real(E, C, 'e1')
    _term(E, C, 'e1', 360, BAD, 'YAML:  msg moved out of its task', [('ERROR: conflicting action statements: ansible.builtin.debug, msg', BAD), ('Origin: bad_yaml.yml:5:7', MUTED)])
    _term(E, C, 'e2', 560, BAD, 'variable typo:  {{ app_prt }}', [("'app_prt' is undefined", BAD), ('Origin: bad_var.yml:7:7', MUTED)])
    _term(E, C, 'e3', 760, BAD, 'module typo:  ansible.builtin.copyy', [("couldn't resolve module/action 'ansible.builtin.copyy'", BAD)])
    E.append(takeaway('Every error names the file, the line and the task.', 960, C['e4'], GOOD, 1700)); return E
def s_toolkit(C, D, dur):
    E = head('Debugging toolkit', 'When the message is not enough.', C['k1']); E.append(ill(C['k1'] + 0.2, 1400, 172)); _real(E, C, 'k1')
    _term(E, C, 'k2', 360, VIO, '$ ansible node2 -m ping -vvv', [('SSH: EXEC ssh -C ... -o Port=2202 -o IdentityFile="lab_key" ...', TXT), ('the real SSH command: copy it and run it yourself', MUTED)])
    _term(E, C, 'k3', 560, ACC, '$ ansible-inventory --graph', [('@servers:   @web: node1        @app: node2', TXT), ('--host node2   shows every variable of one host', MUTED)])
    _term(E, C, 'k4', 760, GOOD, '--limit node2        --list-tasks        --check --diff', [('one host only      show the plan      show what would change', TXT)])
    E.append(takeaway('Order: inventory graph, ping, --check, then the real run.', 960, C['k5'], WARN, 1700)); return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five to avoid.', C['u5']); E.append(ill(C['u5'] + 0.2, 1400, 172))
    st = [('command for everything', 'always says changed', BAD, 'u6'), ('Never run it twice', 'the best test', WARN, 'u7'), ('No check after deploy', 'broken looks like success', PINK, 'u8'), ('Chasing the last line', 'start with the first error', VIO, 'u9'), ('Real run, no --check', 'no limit either', ACC, 'u10')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['idempotent', 'changed=0', 'creates', 'removes', 'changed_when', 'wait_for', 'uri', 'UNREACHABLE', 'first error', '-vvv', '--limit', '--check']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.3)); x_ += b_.width + 24
    qs = [('What should the second run report?', 'y3'), ('What does the creates option do?', 'y4'), ('Unreachable versus failed?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC30 objectives 6, 7 and 8 covered', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: the Ansible mastery lab', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, idem=s_idem, idemfix=s_idemfix, tomcat=s_tomcat, tomcatrun=s_tomcatrun, tomcatchg=s_tomcatchg, diag1=s_diag1, diag2=s_diag2, toolkit=s_toolkit, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), idem=('test', BAD), idemfix=('test', GOOD), tomcat=('server', VIO), tomcatrun=('server', GOOD), tomcatchg=('server', WARN), diag1=('test', BAD), diag2=('doc', BAD), toolkit=('board', ACC), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
