import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson216/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _term(E, C, cid, y, col, title, lines, sf=28):
    E.append(Pop(card(1720, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), 100, y, C[cid]))
def _real(E, C, cid, tx='REAL TERRAFORM  ·  local providers'): E.append(Pop(badge(tx, F('b', 30), INK, GOOD, padx=24, pady=12), 100, 300, C[cid] + 0.3))
def s_hook(C, D, dur):
    E = [El(T('Modules and remote state', 'x', 72), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Copy and paste', 'spreads mistakes', BAD), ('Modules', 'write once, reuse', GOOD), ('Remote state + lock', 'safe for a team', VIO)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 40, 32), 100 + i * 590, 280, C['h1'] + 2.5 + i * 3.0))
    E.append(Pop(card(1710, 200, ACC, 'This lesson', [('module inputs and outputs  ·  two environments  ·  remote state  ·  locking', TXT)], 44, 34), 100, 560, C['h3'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives four and five of the Terraform domain.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Modules', 'reuse code, two environments', ACC, 'p2'), ('Remote state', 'one shared source of truth', VIO, 'p3'), ('Locking', 'a real lock in action', WARN, 'p3')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); E.append(takeaway('All real: Terraform runs, an S3 bucket, a state lock.', 740, C['p4'], WARN, 1700)); return E
def s_whymodules(C, D, dur):
    E = head('What a module is', 'A folder of Terraform files you call.', C['w1']); E.append(ill(C['w1'] + 0.2, 1400, 172))
    E.append(Pop(card(830, 300, BAD, 'Copy and paste', [('fix a bug in one copy', TXT), ('the other five keep it', BAD)], 40, 32), 100, 340, C['w2']))
    E.append(Pop(card(830, 300, GOOD, 'A module', [('written once, tested once', TXT), ('used many times', GOOD)], 40, 32), 990, 340, C['w3']))
    E.append(takeaway('Every Terraform folder is already a module: the root module.', 720, C['w3'] + 1.5, ACC, 1700)); return E
def s_module(C, D, dur):
    E = head('Writing and calling a module', 'Inputs in, outputs out.', C['m1']); E.append(ill(C['m1'] + 0.2, 1400, 172)); _real(E, C, 'm1')
    _term(E, C, 'm1', 360, VIO, 'modules/shop/main.tf', [('variable "shop_name" { type = string }          # input', TXT), ('resource "random_pet" "suffix" { length = 2 }', TXT), ('resource "local_file" "welcome" { ... }', TXT), ('output "file_name" { value = local_file.welcome.filename }       # output', GOOD)])
    _term(E, C, 'm3', 640, ACC, 'main.tf  (the root module)', [('module "dev"  { source = "./modules/shop"   shop_name = "cloudcart-dev" }', TXT), ('module "prod" { source = "./modules/shop"   shop_name = "cloudcart-prod" }', TXT)])
    E.append(takeaway('Same code, two environments. Only the inputs differ.', 900, C['m4'], GOOD, 1700)); return E
def s_modrun(C, D, dur):
    E = head('Real demo: two environments', 'One module, called twice.', C['r1']); E.append(ill(C['r1'] + 0.2, 1400, 172)); _real(E, C, 'r1')
    _term(E, C, 'r1', 360, ACC, '$ terraform init', [('Initializing modules...', TXT), ('- dev in modules/shop      - prod in modules/shop', TXT)])
    _term(E, C, 'r2', 560, WARN, '$ terraform plan', [('# module.dev.local_file.welcome will be created', TXT), ('# module.prod.local_file.welcome will be created', TXT), ('Plan: 4 to add, 0 to change, 0 to destroy.', WARN)])
    _term(E, C, 'r3', 800, GOOD, '$ terraform apply   then   terraform output', [('Apply complete! Resources: 4 added, 0 changed, 0 destroyed.', GOOD), ('dev_file = "./cloudcart-dev-model-herring.txt"', TXT), ('prod_file = "./cloudcart-prod-strong-hound.txt"', TXT)]); return E
def s_sources(C, D, dur):
    E = head('Module sources and versions', 'Local, Git, or the Registry.', C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172))
    st = [('Local folder', './modules/shop', ACC, 's1'), ('Git repository', 'a team module repo', VIO, 's1'), ('Terraform Registry', 'thousands, ready made', GOOD, 's1')]
    _row(E, C, st, 540, 220, 3, 340, 40, 30)
    E.append(Pop(card(1720, 150, WARN, 'At work', [('a small set of approved modules: network, cluster, database', TXT)], 40, 32), 100, 620, C['s2']))
    E.append(takeaway('Pin the module version, or tomorrow it can change your plan.', 830, C['s3'], BAD, 1700)); return E
def s_whyremote(C, D, dur):
    E = head('Why remote state', 'A laptop file does not scale.', C['v1']); E.append(ill(C['v1'] + 0.2, 1400, 172))
    E.append(Pop(card(830, 300, BAD, 'State on a laptop', [('teammates cannot see it', TXT), ('the pipeline cannot see it', TXT), ('laptop dies: state lost', BAD)], 40, 32), 100, 340, C['v2']))
    E.append(Pop(card(830, 300, GOOD, 'Remote backend', [('shared, protected storage', TXT), ('on AWS: an S3 bucket', TXT), ('everyone sees the same state', GOOD)], 40, 32), 990, 340, C['v3']))
    E.append(takeaway('One shared source of truth for the whole team.', 720, C['v3'] + 1.5, ACC, 1700)); return E
def s_backend(C, D, dur):
    E = head('The S3 backend', 'State lives in a bucket.', C['b1']); E.append(ill(C['b1'] + 0.2, 1400, 172)); _real(E, C, 'b2', 'REAL TERRAFORM  ·  real AWS S3')
    _term(E, C, 'b1', 360, VIO, 'backend "s3" { ... }', [('bucket       = "lab216-tfstate-xxxxxxxxxxxxxxxx"', TXT), ('key          = "cloudcart/prod/terraform.tfstate"', TXT), ('region       = "us-east-1"        use_lockfile = true', TXT)])
    _term(E, C, 'b2', 610, ACC, '$ terraform init   then   terraform apply', [('Successfully configured the backend "s3"!', GOOD), ('random_pet.suffix: Creation complete after 0s', TXT), ('Apply complete! Resources: 1 added, 0 changed, 0 destroyed.', GOOD)])
    _term(E, C, 'b3', 850, WARN, 'the state is in the bucket, not in the folder', [('state files in this folder: 0', TXT), ('s3://lab216-tfstate-xxxxxxxxxxxxxxxx/cloudcart/prod/   terraform.tfstate   774 bytes', GOOD)])
    return E
def s_console(C, D, dur):
    sh = [dict(img=CAPS + 's01_objects.png', t0=_tt(C, 'k1'), t1=_end(C, 'k1'),
               hl=[(_tt(C, 'k1', 0.05), _end(C, 'k1'), (293, 340, 1530, 382), 'the state file', 'below')], cur=[(_tt(C, 'k1'), 800, 300), (_tt(C, 'k1', 0.5), 400, 358)]),
          dict(img=CAPS + 's02_versions.png', t0=_tt(C, 'k2'), t1=_end(C, 'k3'),
               hl=[(_tt(C, 'k2', 0.05), _tt(C, 'k2', 0.5), (760, 278, 880, 302), 'Show versions', 'right'), (_tt(C, 'k2', 0.5), _end(C, 'k2'), (293, 338, 1000, 420), 'two versions of the state', 'right'),
                   (_tt(C, 'k3', 0.05), _end(C, 'k3'), (293, 420, 1530, 588), 'the lock file', 'below')],
               cur=[(_tt(C, 'k2'), 772, 289), (_tt(C, 'k2', 0.6), 420, 380), (_tt(C, 'k3', 0.3), 450, 500)])]
    return cap_scene(C, sh)
def s_locking(C, D, dur):
    E = head('State locking', 'Real demo: two runs, one state.', C['l1']); E.append(ill(C['l1'] + 0.2, 1400, 172)); _real(E, C, 'l1', 'REAL TERRAFORM  ·  real AWS S3')
    _term(E, C, 'l2', 360, WARN, '$ terraform apply     (terminal 1: a slow apply is running)', [('terraform_data.slow: Still creating... [00m10s elapsed]', TXT)])
    _term(E, C, 'l3', 560, BAD, '$ terraform plan      (terminal 2)', [('Error: Error acquiring the state lock', BAD), ('Operation: OperationTypeApply   Path: lab216-tfstate-xxxxxxxxxxxxxxxx/cloudcart/prod/terraform.tfstate', TXT), ('api error PreconditionFailed: pre-conditions specified did not hold', TXT), ('(the lock file already exists in the bucket)', TXT)])
    E.append(takeaway('Wait or retry. Never force-unlock while someone is applying.', 880, C['l5'], BAD, 1700)); return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five to avoid.', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172))
    st = [('Copy and paste', 'make a module', BAD, 't2'), ('Giant modules', '50 inputs is too many', WARN, 't3'), ('Unpinned version', 'pin every module', PINK, 't4'), ('Open state bucket', 'version, encrypt, restrict', VIO, 't5'), ('Force unlock', 'only if nobody applies', ACC, 't6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['module', 'input', 'output', 'reuse', 'pin versions', 'remote state', 'S3 backend', 'versioning', 'state lock', 'use_lockfile']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.3)); x_ += b_.width + 24
    qs = [('What are the inputs and outputs of a module?', 'y3'), ('Why can a team not use a state file on a laptop?', 'y4'), ('What does a state lock prevent?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC29 objectives 4 and 5 covered', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: environments, drift, import, checks', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, whymodules=s_whymodules, module=s_module, modrun=s_modrun, sources=s_sources, whyremote=s_whyremote, backend=s_backend, console=s_console, locking=s_locking, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), whymodules=('doc', ACC), module=('doc', VIO), modrun=('test', GOOD), sources=('server', VIO), whyremote=('server', WARN), backend=('server', PINK), locking=('test', BAD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
