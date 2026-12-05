import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _term(E, C, cid, y, col, title, lines, sf=28):
    E.append(Pop(card(1720, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), 100, y, C[cid]))
def _real(E, C, cid, tx='REAL ANSIBLE  ·  real SSH to managed hosts'): E.append(Pop(badge(tx, F('b', 30), INK, GOOD, padx=24, pady=12), 100, 300, C[cid] + 0.3))
def s_hook(C, D, dur):
    E = [El(T('Ansible: control many servers from one place', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('10 servers', 'same commands, again and again', BAD), ('One change', 'edit every server by hand?', WARN), ('Ansible', 'one place, over SSH', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 30), 100 + i * 590, 280, C['h1'] + 1.5 + i * 3.0))
    E.append(Pop(card(1710, 200, VIO, 'This lesson', [('control node  ·  inventory  ·  SSH  ·  ad hoc commands  ·  modules  ·  facts', TXT)], 44, 34), 100, 560, C['h3'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives one and two.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('The pieces', 'control node, managed hosts', ACC, 'p2'), ('Inventory + SSH', 'hosts, groups, keys', VIO, 'p2'), ('Ad hoc commands', 'ping, command, shell', WARN, 'p3'), ('Modules', 'file, copy, facts', GOOD, 'p3')]
    _row(E, C, st, 410, 290, 4, 330, 38, 28); E.append(takeaway('All real Ansible, over real SSH. The hosts are local accounts, not cloud servers.', 740, C['p4'], WARN, 1700)); return E
def s_concepts(C, D, dur):
    E = head('Control node and managed hosts', 'Agentless: SSH and Python.', C['c1']); E.append(ill(C['c1'] + 0.2, 1400, 172))
    E.append(Pop(card(540, 330, ACC, 'Control node', [('where Ansible is installed', TXT), ('you type commands here', TXT), ('laptop or admin server', MUTED)], 40, 28), 100, 330, C['c1']))
    E.append(Pop(card(540, 330, VIO, 'Managed hosts', [('web, app, database', TXT), ('no agent to install', TXT), ('needs SSH and Python', MUTED)], 40, 28), 690, 330, C['c2']))
    E.append(Pop(card(540, 330, WARN, 'Inventory + modules', [('inventory: the host list', TXT), ('module: a small program', TXT), ('copied, run, removed', MUTED)], 40, 28), 1280, 330, C['c3']))
    E.append(takeaway('You write what you want. Ansible runs modules over SSH and reports what changed.', 720, C['c4'], GOOD, 1700)); return E
def s_inventory(C, D, dur):
    E = head('The inventory', 'Hosts, groups and variables.', C['i1']); E.append(ill(C['i1'] + 0.2, 1400, 172)); _real(E, C, 'i1')
    _term(E, C, 'i1', 360, VIO, 'inventory.ini', [('[web]', TXT), ('node1  ansible_host=127.0.0.1  ansible_port=2201  ansible_user=node1', TXT), ('[app]', TXT), ('node2  ansible_host=127.0.0.1  ansible_port=2202  ansible_user=node2', TXT)])
    _term(E, C, 'i3', 650, WARN, 'groups of groups, and group variables', [('[servers:children]    web    app', TXT), ('[servers:vars]    ansible_ssh_private_key_file=~/.ssh/lab_key    env=lab', TXT)])
    _term(E, C, 'i4', 840, GOOD, '$ ansible-inventory --graph', [('@servers:   @web: node1      @app: node2', GOOD)])
    E.append(takeaway('Start with INI. YAML works too.', 1010, C['i5'], ACC, 1700)); return E
def s_ssh(C, D, dur):
    E = head('The SSH connection', 'If SSH works, Ansible works.', C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172)); _real(E, C, 's1')
    _term(E, C, 's2', 360, VIO, '$ ssh-keygen -t ed25519', [('then copy the public key to ~/.ssh/authorized_keys on each host', TXT)])
    _term(E, C, 's3', 560, GOOD, '$ ssh -i ~/.ssh/lab_key -p 2201 node1@127.0.0.1 "whoami; pwd"', [('node1', GOOD), ('/home/node1', GOOD)])
    E.append(takeaway('Always test SSH by hand first. No password asked.', 770, C['s4'], WARN, 1700))
    E.append(takeaway('Lab only: host_key_checking = False in ansible.cfg. Keep it ON for real servers.', 880, C['s5'], BAD, 1700)); return E
def s_adhoc(C, D, dur):
    E = head('Your first ad hoc commands', 'One task, run now.', C['a1']); E.append(ill(C['a1'] + 0.2, 1400, 172)); _real(E, C, 'a1')
    _term(E, C, 'a1', 360, VIO, 'ansible   PATTERN   -m MODULE   -a "ARGUMENTS"', [('pattern:  all   ·   a group (web)   ·   one host (node1)', TXT)])
    _term(E, C, 'a3', 560, GOOD, '$ ansible all -m ping', [('node1 | SUCCESS =>  "changed": false,  "ping": "pong"', GOOD), ('node2 | SUCCESS =>  "changed": false,  "ping": "pong"', GOOD)])
    _term(E, C, 'a4', 780, ACC, '$ ansible servers -m command -a "whoami"', [('node1 | CHANGED | rc=0 >>   node1', TXT), ('node2 | CHANGED | rc=0 >>   node2', TXT)]); return E
def s_modules(C, D, dur):
    E = head('Modules and changed false', 'Describe a state. Ansible makes it true.', C['m1']); E.append(ill(C['m1'] + 0.2, 1400, 172)); _real(E, C, 'm1')
    _term(E, C, 'm1', 360, WARN, '$ ansible all -m file -a "path=~/labdir state=directory"     first run', [('node1 | CHANGED =>  "changed": true   "state": "directory"', WARN), ('node2 | CHANGED =>  "changed": true   "state": "directory"', WARN)])
    _term(E, C, 'm2', 590, GOOD, 'the same command again     second run', [('node1 | SUCCESS =>  "changed": false', GOOD), ('node2 | SUCCESS =>  "changed": false', GOOD)])
    _term(E, C, 'm3', 810, ACC, '$ ansible all -m copy -a "content=... dest=~/labdir/hello.txt"', [('first run: CHANGED  ·  second run: SUCCESS, changed false', TXT)])
    E.append(takeaway('Not a command. A state: it exists, with this content.', 990, C['m4'], GOOD, 1700)); return E
def s_facts(C, D, dur):
    E = head('Facts', 'What Ansible learns about each host.', C['f1']); E.append(ill(C['f1'] + 0.2, 1400, 172)); _real(E, C, 'f1')
    _term(E, C, 'f2', 360, VIO, '$ ansible node1 -m setup -a "filter=ansible_distribution*"', [('"ansible_distribution": "Ubuntu"', GOOD), ('"ansible_distribution_version": "24.04"', GOOD), ('"ansible_distribution_release": "noble"', GOOD)])
    E.append(takeaway('In a playbook, facts are variables: ansible_distribution.', 650, C['f3'], ACC, 1700)); return E
def s_cmdshell(C, D, dur):
    E = head('command versus shell', 'Pipes only work in shell.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172)); _real(E, C, 'x1')
    _term(E, C, 'x2', 360, BAD, '$ ansible node1 -m command -a "echo hi | tr a-z A-Z"', [('node1 | CHANGED | rc=0 >>   hi | tr a-z A-Z        <- the pipe was not used', BAD)])
    _term(E, C, 'x3', 560, GOOD, '$ ansible node1 -m shell -a "echo hi | tr a-z A-Z"', [('node1 | CHANGED | rc=0 >>   HI', GOOD)])
    E.append(takeaway('Default to command. Prefer a real module. Both command and shell say CHANGED every time.', 770, C['x4'], WARN, 1700)); return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five to avoid.', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172))
    st = [('SSH not tested', 'test by hand first', BAD, 't2'), ('shell for everything', 'use a module', WARN, 't3'), ('Wrong pattern', 'no hosts matched: nothing runs', PINK, 't4'), ('Keys in Git', 'never in the inventory', VIO, 't5'), ('Host key checks off', 'only in a lab', ACC, 't6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['control node', 'managed hosts', 'SSH + Python', 'inventory', 'groups', 'ad hoc', 'modules', 'ping', 'file', 'copy', 'facts', 'changed false']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.3)); x_ += b_.width + 24
    qs = [('What do you need on a managed host?', 'y3'), ('What does changed false mean?', 'y4'), ('When do you use shell instead of command?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC30 objectives 1 and 2 covered', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: playbooks', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, concepts=s_concepts, inventory=s_inventory, ssh=s_ssh, adhoc=s_adhoc, modules=s_modules, facts=s_facts, cmdshell=s_cmdshell, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), concepts=('server', ACC), inventory=('doc', VIO), ssh=('test', GOOD), adhoc=('doc', ACC), modules=('server', WARN), facts=('doc', VIO), cmdshell=('test', BAD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
