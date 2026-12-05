import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson217/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _term(E, C, cid, y, col, title, lines, sf=28):
    E.append(Pop(card(1720, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), 100, y, C[cid]))
def _real(E, C, cid, tx='REAL TERRAFORM  ·  local providers'): E.append(Pop(badge(tx, F('b', 30), INK, GOOD, padx=24, pady=12), 100, 300, C[cid] + 0.3))
AWSB = 'REAL TERRAFORM  ·  real AWS S3'
def s_hook(C, D, dur):
    E = [El(T('Environments, drift and checks', 'x', 72), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Dev, test, prod', 'same code, new values', ACC), ('Secrets', 'never in Git', BAD), ('Drift', 'changed by hand', WARN)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 40, 32), 100 + i * 590, 280, C['h1'] + 1.5 + i * 3.0))
    E.append(Pop(card(1710, 200, VIO, 'This lesson', [('variable files  ·  workspaces  ·  sensitive values  ·  drift  ·  import  ·  CI checks', TXT)], 44, 34), 100, 560, C['h3'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives six, seven and eight.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Environments', 'variable files, workspaces', ACC, 'p2'), ('Secrets', 'sensitive, and the state', BAD, 'p2'), ('Drift and import', 'real AWS demo', WARN, 'p3'), ('CI checks', 'fmt, validate, plan', GOOD, 'p3')]
    _row(E, C, st, 410, 290, 4, 330, 38, 28); E.append(takeaway('All real Terraform. Drift and import run on real AWS.', 740, C['p4'], WARN, 1700)); return E
def s_envs(C, D, dur):
    E = head('Environments: variable files', 'One config, one file per environment.', C['e1']); E.append(ill(C['e1'] + 0.2, 1400, 172)); _real(E, C, 'e1')
    _term(E, C, 'e1', 360, VIO, 'dev.tfvars              prod.tfvars', [('env      = "dev"        env      = "prod"', TXT), ('replicas = 1            replicas = 3', TXT)])
    _term(E, C, 'e2', 600, ACC, '$ terraform apply -var-file=dev.tfvars', [('# local_file.config will be created', TXT), ('Apply complete! Resources: 1 added, 0 changed, 0 destroyed.', GOOD), ('$ cat app-dev.conf      env=dev   replicas=1', TXT)])
    E.append(takeaway('Same code. Only the values change.', 880, C['e3'], GOOD, 1700)); return E
def s_workspaces(C, D, dur):
    E = head('Environments: workspaces', 'A separate state per workspace.', C['w1']); E.append(ill(C['w1'] + 0.2, 1400, 172)); _real(E, C, 'w1')
    _term(E, C, 'w1', 360, ACC, '$ terraform workspace new dev        $ terraform workspace new prod', [('Created and switched to workspace "dev"!', GOOD), ('Created and switched to workspace "prod"!', GOOD)])
    _term(E, C, 'w2', 600, VIO, '$ terraform workspace list        $ ls terraform.tfstate.d', [('  default      dev      * prod', TXT), ('dev    prod        <- one state each', GOOD)])
    E.append(takeaway('Small and similar: workspaces. Big and different: separate folders.', 840, C['w3'], WARN, 1700)); return E
def s_secrets(C, D, dur):
    E = head('Sensitive values and state', 'Hidden on screen. Not hidden in state.', C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172)); _real(E, C, 's1')
    _term(E, C, 's1', 360, VIO, 'variable "db_password" { type = string   sensitive = true }', [('export TF_VAR_db_password=...        # from the environment, not from a file', TXT)])
    _term(E, C, 's2', 540, ACC, '$ terraform apply      then      terraform output', [('+ input  = (sensitive value)', TXT), ('db_password = <sensitive>', GOOD)])
    _term(E, C, 's3', 740, BAD, '$ grep -c password terraform.tfstate', [('3        <- the secret is in the state, in plain text', BAD)])
    E.append(takeaway('Protect the state itself: private, encrypted, limited access.', 930, C['s4'], WARN, 1700)); return E
def s_drift(C, D, dur):
    E = head('Drift on real AWS', 'Someone changed it by hand.', C['d1']); E.append(ill(C['d1'] + 0.2, 1400, 172)); _real(E, C, 'd1', AWSB)
    _term(E, C, 'd1', 345, VIO, 'resource "aws_s3_bucket" "app"   tags = { Environment = "dev" }', [('bucket lab217-app-xxxxxxxx   created by Terraform', GOOD)])
    _term(E, C, 'd2', 505, BAD, '$ aws s3api put-bucket-tagging ...      # by hand', [('Environment = prod', BAD)])
    _term(E, C, 'd3', 665, WARN, '$ terraform plan', [('~ "Environment" = "prod" -> "dev"', WARN), ('Plan: 0 to add, 1 to change, 0 to destroy.', WARN)])
    _term(E, C, 'd4', 865, GOOD, '$ terraform apply      then      terraform plan', [('Apply complete! Resources: 0 added, 1 changed, 0 destroyed.', GOOD), ('No changes. Your infrastructure matches the configuration.', GOOD)])
    return E
def s_import(C, D, dur):
    E = head('Import an existing resource', 'Bring it under Terraform.', C['i1']); E.append(ill(C['i1'] + 0.2, 1400, 172)); _real(E, C, 'i1', AWSB)
    _term(E, C, 'i1', 360, BAD, 'created by hand:  lab217-legacy-xxxxxxxx', [('not in any Terraform state', BAD)])
    _term(E, C, 'i2', 520, VIO, 'import { to = aws_s3_bucket.legacy    id = "lab217-legacy-xxxxxxxx" }', [('$ terraform plan', TXT), ('Plan: 1 to import, 0 to add, 0 to change, 0 to destroy.', WARN)])
    _term(E, C, 'i3', 720, GOOD, '$ terraform apply      then      terraform state list', [('Apply complete! Resources: 1 imported, 0 added, 0 changed, 0 destroyed.', GOOD), ('aws_s3_bucket.app     aws_s3_bucket.legacy', TXT)])
    E.append(takeaway('After an import, plan again until it is clean.', 950, C['i4'], WARN, 1700)); return E
def s_console(C, D, dur):
    sh = [dict(img=CAPS + 'c02_tags.png', t0=_tt(C, 'k1'), t1=_end(C, 'k1'),
               hl=[(_tt(C, 'k1', 0.05), _end(C, 'k1'), (293, 362, 1530, 400), 'Environment = dev', 'below')], cur=[(_tt(C, 'k1'), 800, 300), (_tt(C, 'k1', 0.5), 400, 380)]),
          dict(img=CAPS + 'c01_buckets.png', t0=_tt(C, 'k2'), t1=_end(C, 'k2'),
               hl=[(_tt(C, 'k2', 0.05), _end(C, 'k2'), (293, 316, 1100, 364), 'two lab buckets', 'below')], cur=[(_tt(C, 'k2'), 800, 300), (_tt(C, 'k2', 0.5), 400, 340)])]
    return cap_scene(C, sh)
def s_ci(C, D, dur):
    E = head('Checks in a pipeline', 'Catch mistakes before apply.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172)); _real(E, C, 'x1')
    _term(E, C, 'x1', 360, WARN, '$ terraform fmt -check -recursive', [('main.tf', TXT), ('exit code: 3      <- not formatted, the job fails', BAD)])
    _term(E, C, 'x2', 580, BAD, '$ terraform validate', [('Error: Reference to undeclared input variable', BAD), ('An input variable with the name "nme" has not been declared. Did you mean "name"?', TXT)])
    _term(E, C, 'x3', 800, GOOD, 'pull request job  (.github/workflows/terraform.yml)', [('fmt -check   then   validate   then   plan', TXT), ('apply only after review', GOOD)])
    return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five to avoid.', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172))
    st = [('Secret in Git', 'never in tfvars', BAD, 't2'), ('Sensitive is not encrypted', 'state holds it', WARN, 't3'), ('Workspace as security', 'same credentials', PINK, 't4'), ('Fix drift by hand', 'fix it in code', VIO, 't5'), ('Import, no plan', 'always plan after', ACC, 't6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['variable files', 'workspaces', 'sensitive', 'state is plain text', 'plan finds drift', 'apply fixes it', 'import block', 'fmt -check', 'validate', 'CI pipeline']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.3)); x_ += b_.width + 24
    qs = [('Is a sensitive variable encrypted in the state?', 'y3'), ('Which command shows drift?', 'y4'), ('What two checks fail a bad pull request early?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC29 objectives 6, 7 and 8 covered', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: the mastery lab', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = {'import': s_import}; FN.update(dict(hook=s_hook, plan=s_plan, envs=s_envs, workspaces=s_workspaces, secrets=s_secrets, drift=s_drift, console=s_console, ci=s_ci, mist=s_mist, recap=s_recap))
_GL = dict(plan=('board', ACC), envs=('doc', VIO), workspaces=('doc', ACC), secrets=('doc', BAD), drift=('test', WARN), **{'import': ('server', PINK)}, ci=('test', GOOD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
