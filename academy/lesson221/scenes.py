import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _term(E, C, cid, y, col, title, lines, sf=28):
    E.append(Pop(card(1720, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), 100, y, C[cid]))
def _real(E, C, cid, tx='REAL ANSIBLE  ·  real SSH to managed hosts'): E.append(Pop(badge(tx, F('b', 30), INK, GOOD, padx=24, pady=12), 100, 300, C[cid] + 0.3))
def s_hook(C, D, dur):
    E = [El(T('Roles, collections, privilege, Vault', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Too big', 'one giant playbook', WARN), ('Not reusable', 'copied everywhere', ACC), ('Plain-text secrets', 'in Git', BAD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 30), 100 + i * 590, 280, C['h1'] + 1.5 + i * 3.0))
    E.append(Pop(card(1710, 200, VIO, 'This lesson', [('roles  ·  collections  ·  become  ·  Ansible Vault', TXT)], 44, 34), 100, 560, C['h2'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives four and five.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Roles', 'reuse and organize', ACC, 'p2'), ('Collections', 'share modules', VIO, 'p2'), ('become', 'privilege escalation', WARN, 'p3'), ('Vault', 'encrypt secrets', GOOD, 'p3')]
    _row(E, C, st, 410, 290, 4, 330, 38, 28); E.append(takeaway('All real Ansible, over real SSH, on the same two hosts.', 740, C['p3'], WARN, 1700)); return E
def s_roles(C, D, dur):
    E = head('Roles', 'A playbook in standard folders.', C['o1']); E.append(ill(C['o1'] + 0.2, 1400, 172)); _real(E, C, 'o1')
    _term(E, C, 'o2', 360, ACC, '$ ansible-galaxy role init roles/cloudcart', [('- Role roles/cloudcart was created successfully', GOOD)])
    _term(E, C, 'o3', 540, VIO, 'roles/cloudcart/', [('tasks/main.yml    handlers/main.yml    defaults/main.yml', TXT), ('templates/    files/    vars/    meta/', TXT)])
    _term(E, C, 'o5', 760, GOOD, 'site.yml  (the whole playbook)', [('hosts: servers', TXT), ('roles:   - cloudcart', TXT)])
    E.append(takeaway('Defaults are the weakest variables: easy to override.', 980, C['o6'], WARN, 1700)); return E
def s_rolerun(C, D, dur):
    E = head('Running a role', 'Task names show the role.', C['r1']); E.append(ill(C['r1'] + 0.2, 1400, 172)); _real(E, C, 'r1')
    _term(E, C, 'r1', 360, ACC, '$ ansible-playbook site.yml', [('cloudcart : Create the app folder: ok', TXT), ('cloudcart : Render the config: changed', TXT), ('RUNNING HANDLER [cloudcart : Record reload]: changed', TXT)])
    _term(E, C, 'r2', 600, GOOD, 'run it again', [('node1 : ok=3  changed=0        node2 : ok=3  changed=0', GOOD)])
    _term(E, C, 'r3', 780, WARN, 'roles:  - role: cloudcart    vars:  app_port: 9090', [('changed=2 on each host: the config and the handler', TXT)])
    E.append(takeaway('$ cat cloudcart/app.conf     port=9090', 990, C['r4'], GOOD, 1700)); return E
def s_collections(C, D, dur):
    E = head('Collections', 'Namespace dot collection.', C['c1']); E.append(ill(C['c1'] + 0.2, 1400, 172))
    _term(E, C, 'c1', 360, VIO, 'a collection = modules + roles + plugins, under one name', [('namespace.collection        example:   devops.cloudcart', TXT)])
    _term(E, C, 'c2', 540, ACC, 'always use the full module name', [('ansible.builtin.file      ansible.builtin.copy      ansible.builtin.template', TXT)])
    _term(E, C, 'c3', 720, WARN, 'requirements.yml', [('collections:    - name: community.general', TXT), ('$ ansible-galaxy collection install -r requirements.yml', TXT)])
    E.append(Pop(badge('NOT RUN HERE  ·  Galaxy is not reachable from this workspace', F('b', 28), INK, BAD, padx=22, pady=12), 100, 960, C['c4'])); return E
def s_colldemo(C, D, dur):
    E = head('A real collection', 'Built and installed from a file.', C['d1']); E.append(ill(C['d1'] + 0.2, 1400, 172)); _real(E, C, 'd1', 'REAL ANSIBLE  ·  local collection, no internet')
    _term(E, C, 'd1', 380, VIO, '$ ansible-galaxy collection install devops-cloudcart-1.0.0.tar.gz', [('devops.cloudcart:1.0.0 was installed successfully', GOOD)])
    _term(E, C, 'd2', 560, ACC, '$ ansible-galaxy collection list', [('devops.cloudcart     1.0.0', GOOD)])
    _term(E, C, 'd3', 740, GOOD, '$ ansible node1 -m devops.cloudcart.hello -a "name=students"', [('node1 | SUCCESS', GOOD), ('"msg": "hello students from devops.cloudcart"', GOOD)])
    E.append(takeaway('Build once. Install anywhere. Call it by its full name.', 970, C['d4'], WARN, 1700)); return E
def s_become(C, D, dur):
    E = head('Privilege escalation', 'become: true', C['b1']); E.append(ill(C['b1'] + 0.2, 1400, 172)); _real(E, C, 'b1')
    _term(E, C, 'b2', 360, VIO, 'become: true      become_user: root      become_method: sudo', [('on one task, or on the whole play', TXT)])
    _term(E, C, 'b3', 520, GOOD, 'node1:   without become -> node1      with become -> root', [('ok: [node1]    "msg": "node1 -> root"', GOOD)])
    _term(E, C, 'b4', 680, BAD, 'node2:   fatal: FAILED!', [('"msg": "Task failed: Missing sudo password"', BAD)])
    _term(E, C, 'b5', 840, WARN, 'fix:   allow sudo on the host   or   ansible-playbook -K', [('after the fix: node2 -> root,   /etc/cloudcart.motd  root root', GOOD)]); return E
def s_vault1(C, D, dur):
    E = head('Ansible Vault', 'Encrypt a file.', C['v1']); E.append(ill(C['v1'] + 0.2, 1400, 172)); _real(E, C, 'v1')
    _term(E, C, 'v2', 360, WARN, '$ ansible-vault encrypt secrets.yml --vault-password-file .vault_pass', [('$ cat secrets.yml', TXT), ('$ANSIBLE_VAULT;1.1;AES256', GOOD), ('66373938343965663137366538623939656661316533636363386162', MUTED)])
    _term(E, C, 'v3', 640, GOOD, '$ ansible-vault view secrets.yml --vault-password-file .vault_pass', [('db_password: S3cretLabValue      (fake lab value)', GOOD)])
    _term(E, C, 'v4', 820, ACC, 'also:   create   edit   rekey   encrypt_string', [('encrypt_string:   db_password: !vault |', TXT)])
    return E
def s_vault2(C, D, dur):
    E = head('Ansible Vault', 'Use it in a playbook.', C['w1']); E.append(ill(C['w1'] + 0.2, 1400, 172)); _real(E, C, 'w1')
    _term(E, C, 'w1', 360, VIO, 'vars_files: - secrets.yml      no_log: true      mode: "0600"', [('the task never prints the secret', TXT)])
    _term(E, C, 'w2', 540, BAD, 'no password', [('Attempting to decrypt but no vault secrets found.', BAD)])
    _term(E, C, 'w3', 720, BAD, 'wrong password', [('Decryption failed (no vault secrets were found that could decrypt).', BAD)])
    _term(E, C, 'w4', 900, GOOD, 'right password', [('"msg": "secret deployed, 14 characters"     -rw------- node1', GOOD)])
    return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five to avoid.', C['u5']); E.append(ill(C['u5'] + 0.2, 1400, 172))
    st = [('Vault password in Git', 'keep .vault_pass out', BAD, 'u6'), ('No no_log', 'secret shows in output', WARN, 'u7'), ('become everywhere', 'only where needed', PINK, 'u8'), ('Short module names', 'use the full name', VIO, 'u9'), ('One giant playbook', 'use roles', ACC, 'u10')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['role', 'defaults', 'collection', 'ansible.builtin', 'become', 'sudo', 'Vault', 'AES256', 'no_log', '.vault_pass']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.5)); x_ += b_.width + 24
    qs = [('Which folder holds a role\'s overridable variables?', 'y3'), ('What does Missing sudo password mean?', 'y4'), ('What if you run a vaulted playbook with no password?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC30 objectives 4 and 5 covered', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: idempotency, Tomcat deploy, failures', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, roles=s_roles, rolerun=s_rolerun, collections=s_collections, colldemo=s_colldemo, become=s_become, vault1=s_vault1, vault2=s_vault2, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), roles=('doc', VIO), rolerun=('test', ACC), collections=('doc', WARN), colldemo=('test', GOOD), become=('server', WARN), vault1=('doc', BAD), vault2=('test', GOOD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
