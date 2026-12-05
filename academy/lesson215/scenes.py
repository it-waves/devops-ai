import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _term(E, C, cid, y, col, title, lines, sf=28):
    E.append(Pop(card(1720, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), 100, y, C[cid]))
def _real(E, C, cid): E.append(Pop(badge('REAL TERRAFORM  ·  local providers', F('b', 30), INK, GOOD, padx=24, pady=12), 100, 300, C[cid] + 0.3))
def s_hook(C, D, dur):
    E = [El(T('Terraform workflow', 'x', 72), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Careless run', 'can delete a database', BAD), ('Reviewed plan', 'no surprises', GOOD), ('State file', "Terraform's memory", VIO)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 40, 32), 100 + i * 590, 280, C['h1'] + 2.5 + i * 3.0))
    E.append(Pop(card(1710, 200, ACC, 'This lesson', [('init  ·  plan  ·  apply  ·  destroy  ·  the state file', TXT)], 44, 34), 100, 560, C['h3'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objective three of the Terraform domain.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('The workflow', 'init, plan, apply, destroy', ACC, 'p2'), ('The state', 'list, show, look inside', VIO, 'p2'), ('Change and drift', 'read a plan, fix reality', WARN, 'p3')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); E.append(takeaway('Every demo is real Terraform. No cloud account touched.', 740, C['p4'], GOOD, 1700)); return E
def s_workflow(C, D, dur):
    E = head('The five-step workflow', 'Plan is the safety step.', C['w1']); E.append(ill(C['w1'] + 0.2, 1400, 172))
    st = [('1  Write', 'the code', ACC), ('2  init', 'prepare, download', VIO), ('3  plan', 'preview the change', WARN), ('4  apply', 'make the change', GOOD), ('5  destroy', 'remove it all', BAD)]
    for i, (n, sb, col) in enumerate(st): E.append(Pop(card(320, 220, col, n, [(sb, TXT)], 40, 28), 100 + i * 345, 340, C['w2'] + i * 1.8))
    E.append(Pop(card(1720, 150, WARN, 'In a team', [('a reviewer reads the plan: it is the proof of what a change will do', TXT)], 40, 32), 100, 620, C['w3']))
    E.append(takeaway('Plan, read, understand. Then apply.', 830, C['w4'], GOOD, 1700)); return E
def s_init(C, D, dur):
    E = head('terraform init', 'Safe, and always the first step.', C['i1']); E.append(ill(C['i1'] + 0.2, 1400, 172)); _real(E, C, 'i1')
    _term(E, C, 'i2', 360, ACC, '$ terraform init', [('Installing hashicorp/random v3.9.1  (signed by HashiCorp)', TXT), ('Installing hashicorp/local v2.9.1  (signed by HashiCorp)', TXT), ('Terraform has been successfully initialized!', GOOD)])
    st = [('.terraform/', 'downloaded providers', VIO, 'i2'), ('.terraform.lock.hcl', 'pinned versions', WARN, 'i2'), ('Changes nothing', 'always safe to run', GOOD, 'i3')]
    _row(E, C, st, 540, 190, 3, 660, 38, 28); return E
def s_apply(C, D, dur):
    E = head('Plan, apply, apply again', 'Save the plan, apply the saved plan.', C['a1']); E.append(ill(C['a1'] + 0.2, 1400, 172)); _real(E, C, 'a1')
    _term(E, C, 'a1', 360, WARN, '$ terraform plan -out=tfplan', [('Plan: 2 to add, 0 to change, 0 to destroy.', WARN), ('Saved the plan to: tfplan', TXT)])
    _term(E, C, 'a2', 560, GOOD, '$ terraform apply tfplan', [('random_pet.suffix: Creation complete after 0s [id=quiet-longhorn]', TXT), ('local_file.welcome: Creation complete after 0s', TXT), ('Apply complete! Resources: 2 added, 0 changed, 0 destroyed.', GOOD)])
    _term(E, C, 'a4', 810, VIO, '$ terraform apply      (second time)', [('No changes. Your infrastructure matches the configuration.', GOOD)])
    E.append(takeaway('Idempotent: run it twice, the second run changes nothing.', 990, C['a4'] + 1.5, GOOD, 1700)); return E
def s_state(C, D, dur):
    E = head('The state file', "Terraform's memory.", C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172)); _real(E, C, 's1')
    _term(E, C, 's2', 360, ACC, '$ terraform state list   /   state show random_pet.suffix', [('local_file.welcome', TXT), ('random_pet.suffix', TXT), ('id = "quiet-longhorn"      length = 2      separator = "-"', TXT)])
    _term(E, C, 's3', 620, VIO, 'terraform.tfstate  (plain JSON)', [('version: 4    terraform_version: 1.17.3    serial: 3', TXT), ('lineage: 90fc86fd-...    outputs    resources', TXT)])
    st = [('Never edit', 'by hand', BAD, 's4'), ('Never commit', 'may hold secrets', WARN, 's4'), ('Never lose', 'it forgets what it built', PINK, 's4')]
    _row(E, C, st, 540, 170, 3, 850, 38, 28); return E
def s_changes(C, D, dur):
    E = head('Reading a plan: replace', 'Symbols tell the story.', C['c1']); E.append(ill(C['c1'] + 0.2, 1400, 172)); _real(E, C, 'c1')
    st = [('+', 'create', GOOD), ('-', 'destroy', BAD), ('~', 'change in place', WARN), ('-/+', 'replace', PINK)]
    for i, (n, sb, col) in enumerate(st): E.append(Pop(card(400, 170, col, n, [(sb, TXT)], 54, 30), 100 + i * 430, 360, C['c2'] + i * 1.5))
    _term(E, C, 'c3', 570, WARN, '$ terraform plan -var shop_name=shopx', [('# local_file.welcome must be replaced', WARN), ('~ filename = "./cloudcart-quiet-longhorn.txt" -> "./shopx-quiet-longhorn.txt"   # forces replacement', TXT), ('Plan: 1 to add, 0 to change, 1 to destroy.', WARN)])
    E.append(takeaway('Replace = delete the old one. On a database, that is data loss.', 880, C['c3'] + 2, BAD, 1700)); return E
def s_drift(C, D, dur):
    E = head('Deleted outside Terraform', 'Code, state, reality.', C['d1']); E.append(ill(C['d1'] + 0.2, 1400, 172)); _real(E, C, 'd1')
    _term(E, C, 'd1', 360, BAD, '$ rm cloudcart-quiet-longhorn.txt      (a hand-made change)', [('the file is gone from disk, but still in the state', TXT)])
    _term(E, C, 'd2', 540, WARN, '$ terraform plan', [('# local_file.welcome will be created', TXT), ('Plan: 1 to add, 0 to change, 0 to destroy.', WARN)])
    _term(E, C, 'd3', 760, GOOD, '$ terraform apply', [('local_file.welcome: Creation complete after 0s', TXT), ('Apply complete! Resources: 1 added, 0 changed, 0 destroyed.', GOOD)])
    E.append(takeaway('Changes made outside the code are called drift.', 960, C['d3'] + 1.5, WARN, 1700)); return E
def s_destroy(C, D, dur):
    E = head('terraform destroy', 'Remove everything in the state.', C['z1']); E.append(ill(C['z1'] + 0.2, 1400, 172)); _real(E, C, 'z1')
    _term(E, C, 'z2', 360, WARN, '$ terraform destroy', [('local_file.welcome: Destruction complete after 0s', TXT), ('random_pet.suffix: Destruction complete after 0s', TXT), ('Destroy complete! Resources: 2 destroyed.', GOOD)])
    E.append(takeaway('Lab: always destroy. Production: a very serious command.', 700, C['z3'], BAD, 1700)); return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five to avoid.', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172))
    st = [('Apply unread', 'read the plan', BAD, 't2'), ('State in Git', 'may hold secrets', WARN, 't3'), ('Hand-edit state', 'use state commands', PINK, 't4'), ('Console edits', 'drift surprises you', VIO, 't5'), ('Blind auto-approve', 'only reviewed plans', ACC, 't6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['write', 'init', 'plan', 'save the plan', 'apply', 'idempotent', 'state', 'state list', 'replace', 'drift', 'destroy']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.3)); x_ += b_.width + 24
    qs = [('Why save a plan before applying it?', 'y3'), ('What is in the state file, and why never commit it?', 'y4'), ('What does a replace in a plan mean for your data?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC29 objective 3 covered', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: modules and remote state', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, workflow=s_workflow, init=s_init, apply=s_apply, state=s_state, changes=s_changes, drift=s_drift, destroy=s_destroy, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), workflow=('board', VIO), init=('server', VIO), apply=('test', GOOD), state=('doc', ACC), changes=('doc', WARN), drift=('test', BAD), destroy=('doc', BAD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
