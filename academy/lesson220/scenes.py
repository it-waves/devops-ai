import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _term(E, C, cid, y, col, title, lines, sf=28):
    E.append(Pop(card(1720, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), 100, y, C[cid]))
def _real(E, C, cid, tx='REAL ANSIBLE  ·  real SSH to managed hosts'): E.append(Pop(badge(tx, F('b', 30), INK, GOOD, padx=24, pady=12), 100, 300, C[cid] + 0.3))
def s_hook(C, D, dur):
    E = [El(T('Playbooks: many tasks, one file', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Ad hoc', 'one quick task', ACC), ('Playbook', 'tasks, in order, in Git', GOOD), ('Safe to rerun', 'changed: 0', WARN)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 30), 100 + i * 590, 280, C['h1'] + 1.5 + i * 3.0))
    E.append(Pop(card(1710, 200, VIO, 'This lesson', [('plays  ·  variables  ·  templates  ·  handlers  ·  check mode and diff', TXT)], 44, 34), 100, 560, C['h2'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objective three.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Anatomy', 'plays, tasks, handlers', ACC, 'p2'), ('Variables', 'and facts', VIO, 'p2'), ('Templates', 'Jinja2', WARN, 'p2'), ('Run it twice', 'changed, then ok', GOOD, 'p2')]
    _row(E, C, st, 410, 290, 4, 330, 38, 28); E.append(takeaway('Then handlers, and safe testing. All real Ansible over real SSH.', 740, C['p3'], WARN, 1700)); return E
def s_anatomy(C, D, dur):
    E = head('Anatomy of a playbook', 'A YAML file of plays.', C['a1']); E.append(ill(C['a1'] + 0.2, 1400, 172)); _real(E, C, 'a1')
    _term(E, C, 'a2', 360, VIO, 'site.yml', [('- name: Configure CloudCart', TXT), ('  hosts: servers', TXT), ('  vars:   app_name: cloudcart    app_port: 8080', TXT)])
    _term(E, C, 'a3', 620, ACC, '  tasks:', [('- name: Create the app folder', TXT), ('  ansible.builtin.file:   path: "{{ app_dir }}"   state: directory', TXT)])
    _term(E, C, 'a4', 840, GOOD, 'then:   template task   ·   debug task   ·   handlers:', [('a name, a module, and its arguments', TXT)])
    E.append(takeaway('YAML: two spaces per level. Never tabs.', 1010, C['a5'], BAD, 1700)); return E
def s_variables(C, D, dur):
    E = head('Variables and facts', 'Double curly braces.', C['v1']); E.append(ill(C['v1'] + 0.2, 1400, 172)); _real(E, C, 'v1')
    _term(E, C, 'v1', 360, VIO, 'app_dir: "/home/{{ ansible_user }}/{{ app_name }}"', [('node1:   /home/node1/cloudcart', GOOD), ('node2:   /home/node2/cloudcart', GOOD)])
    _term(E, C, 'v2', 590, ACC, 'where variables come from  (weakest to strongest, simplified)', [('play vars   ·   inventory   ·   group_vars   ·   facts   ·   -e on the command line', TXT)])
    _term(E, C, 'v3', 800, WARN, 'TASK [Gathering Facts]', [('ok: [node1]     ok: [node2]      <- facts are ready to use', TXT)])
    E.append(takeaway('Defaults in the play. Group values in group_vars. -e for a quick override.', 970, C['v4'], GOOD, 1700)); return E
def s_templates(C, D, dur):
    E = head('Templates with Jinja2', 'One file, the right values for every host.', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172)); _real(E, C, 't1')
    _term(E, C, 't2', 360, VIO, 'templates/app.conf.j2', [('app={{ app_name }}    env={{ env }}    port={{ app_port }}', TXT), ('os={{ ansible_distribution }} {{ ansible_distribution_version }}', TXT)])
    _term(E, C, 't3', 590, GOOD, '$ ansible node1 -m command -a "cat cloudcart/app.conf"', [('# managed by Ansible for node1', TXT), ('app=cloudcart   env=lab   port=8080   os=Ubuntu 24.04', GOOD)])
    E.append(takeaway('One template. Every server gets its own values.', 830, C['t4'], ACC, 1700)); return E
def s_run1(C, D, dur):
    E = head('The first run', 'Read the recap first.', C['r1']); E.append(ill(C['r1'] + 0.2, 1400, 172)); _real(E, C, 'r1')
    _term(E, C, 'r1', 360, ACC, '$ ansible-playbook site.yml', [('PLAY [Configure CloudCart]', TXT)])
    _term(E, C, 'r2', 530, WARN, 'task by task', [('Gathering Facts: ok        Create the app folder: changed', TXT), ('Render the config: changed        Show where the config is: ok', TXT)])
    _term(E, C, 'r3', 740, GOOD, 'PLAY RECAP', [('node1 : ok=5  changed=3  unreachable=0  failed=0', GOOD), ('node2 : ok=5  changed=3  unreachable=0  failed=0', GOOD)]); return E
def s_run2(C, D, dur):
    E = head('The second run', 'Nothing left to change.', C['q1']); E.append(ill(C['q1'] + 0.2, 1400, 172)); _real(E, C, 'q1')
    _term(E, C, 'q2', 360, GOOD, '$ ansible-playbook site.yml      (the same file, again)', [('Create the app folder: ok        Render the config: ok', GOOD), ('node1 : ok=4  changed=0  unreachable=0  failed=0', GOOD), ('node2 : ok=4  changed=0  unreachable=0  failed=0', GOOD)])
    E.append(takeaway('changed=0 proves it is safe to run again, and again.', 640, C['q3'], GOOD, 1700)); return E
def s_handlers(C, D, dur):
    E = head('Handlers', 'Run only after a change.', C['k4']); E.append(ill(C['k4'] + 0.2, 1400, 172)); _real(E, C, 'k4')
    _term(E, C, 'k5', 360, VIO, 'notify: Record reload     ...     handlers:  - name: Record reload', [('runs once, at the end of the play, only if notified by a change', TXT)])
    _term(E, C, 'k6', 560, WARN, 'run 1: RUNNING HANDLER [Record reload]    changed', [('run 2: no handler line at all', GOOD)])
    _term(E, C, 'k7', 760, ACC, '$ ansible-playbook site.yml -e app_port=9090', [('Render the config: changed        RUNNING HANDLER: changed', TXT), ('$ cat cloudcart/reload.log      reloaded   reloaded', GOOD)])
    E.append(takeaway('Lab handler writes a log line. On a real server: the service module, state restarted.', 990, C['k8'], WARN, 1700)); return E
def s_safe(C, D, dur):
    E = head('Test before you run', 'Syntax, list, check and diff.', C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172)); _real(E, C, 's1')
    _term(E, C, 's2', 360, ACC, '$ ansible-playbook site.yml --syntax-check', [('playbook: site.yml', GOOD)])
    _term(E, C, 's3', 540, VIO, '$ ansible-playbook site.yml --list-tasks', [('Create the app folder   ·   Render the config from a template   ·   Show where the config is', TXT)])
    _term(E, C, 's4', 720, WARN, '$ ansible-playbook site.yml --check --diff', [('-    "state": "absent"       +    "state": "directory"', TXT), ('+app=cloudcart   +env=lab   +port=8080       nothing was changed', GOOD)]); return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five to avoid.', C['u5']); E.append(ill(C['u5'] + 0.2, 1400, 172))
    st = [('Bad indentation', 'two spaces, no tabs', BAD, 'u6'), ('Tasks with no name', 'output tells you nothing', WARN, 'u7'), ('shell for everything', 'always says changed', PINK, 'u8'), ('Handler name mismatch', 'must match notify exactly', VIO, 'u9'), ('No --check first', 'on production runs', ACC, 'u10')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['playbook', 'play', 'hosts', 'vars', 'tasks', 'templates', 'Jinja2', 'handlers', 'notify', 'changed=0', '--check', '--diff']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.3)); x_ += b_.width + 24
    qs = [('What does changed=0 tell you?', 'y3'), ('When does a handler run?', 'y4'), ('Which option shows changes without making them?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC30 objective 3 covered', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: roles, collections, Vault', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, anatomy=s_anatomy, variables=s_variables, templates=s_templates, run1=s_run1, run2=s_run2, handlers=s_handlers, safe=s_safe, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), anatomy=('doc', VIO), variables=('doc', ACC), templates=('doc', WARN), run1=('test', ACC), run2=('test', GOOD), handlers=('server', WARN), safe=('test', VIO), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
