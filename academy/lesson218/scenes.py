import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson218/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _term(E, C, cid, y, col, title, lines, sf=28):
    E.append(Pop(card(1720, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), 100, y, C[cid]))
def _real(E, C, cid, tx='REAL TERRAFORM  ·  real AWS S3'): E.append(Pop(badge(tx, F('b', 30), INK, GOOD, padx=24, pady=12), 100, 300, C[cid] + 0.3))
def _sc(E, C, cid, y, n, col=WARN):
    E.append(Pop(card(1720, 96, col, f'$ ./check.sh        Score: {n} of 5', [], 34), 100, y, C[cid]))
def s_hook(C, D, dur):
    E = [El(T('The Terraform mastery lab', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Broken', 'five faults', BAD), ('Real AWS', 'create it for real', ACC), ('Prove it', 'score + notes + destroy', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 32), 100 + i * 590, 280, C['h2'] + i * 1.2))
    E.append(Pop(card(1710, 200, VIO, 'Domain: Terraform', [('Fix it, create it, and prove it is gone', TXT)], 44, 34), 100, 560, C['h3'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'The last lesson of the domain.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Find the lab', 'repository, four files', ACC, 'p2'), ('Fix five faults', 'one score: N of 5', VIO, 'p3'), ('Prove it', 'evidence and destroy', GOOD, 'p3')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); E.append(takeaway('Status: VERIFIED on real AWS. Explained later.', 740, C['p4'], GOOD, 1700)); return E
def s_scenario(C, D, dur):
    E = head('The five faults', 'Each one comes from a lesson in this domain.', C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172))
    st = [('1  Formatting', 'terraform fmt -check fails', ACC, 's2'), ('2  Bad reference', 'var.env_name does not exist', BAD, 's3'), ('3  No versioning', 'old versions are lost', WARN, 's4'), ('4  No Owner tag', 'nobody to charge', VIO, 's5'), ('5  The secret', 'default, not sensitive', PINK, 's6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 260, C[cid]))
    return E
def s_getlab(C, D, dur):
    E = head('Where to find the lab', 'One folder, four files.', C['g1']); E.append(ill(C['g1'] + 0.2, 1400, 172))
    E.append(Pop(card(1720, 150, ACC, 'Repository', [('github.com/it-waves/devops-ai   ›   branch: work   ›   academy   ›   lab   ›   lab218', TXT)], 36, 30), 100, 330, C['g2']))
    st = [('README.md', 'steps and hints', ACC, 'g3'), ('main.tf', 'the five faults', WARN, 'g3'), ('check.sh', 'scores you, N of 5', GOOD, 'g3'), ('clean.sh', 'destroys, then proves it', BAD, 'g3')]
    _row(E, C, st, 410, 210, 4, 510, 38, 28)
    E.append(Pop(card(1720, 190, VIO, 'Download the files (Terraform, AWS CLI, a sandbox account)', [('curl -sO https://raw.githubusercontent.com/it-waves/devops-ai/work/academy/lab/lab218/{main.tf,check.sh,clean.sh}', TXT), ('chmod +x check.sh clean.sh', TXT)], 34, 24), 100, 760, C['g4']))
    E.append(takeaway('Free. One bucket. Every name starts with lab218.', 975, C['g5'], GOOD, 1700)); return E
def s_runsetup(C, D, dur):
    E = head('Run it: init and score', 'Real Terraform, real AWS.', C['u1']); E.append(ill(C['u1'] + 0.2, 1400, 172)); _real(E, C, 'u1')
    _term(E, C, 'u1', 400, ACC, '$ terraform init', [('Installed hashicorp/aws and hashicorp/random', TXT), ('Terraform has been successfully initialized!', GOOD)])
    _term(E, C, 'u2', 610, BAD, '$ ./check.sh', [('FAIL  1 formatting', BAD), ('FAIL  2 validate', BAD), ('FAIL  3 bucket versioning', BAD), ('FAIL  4 owner tag', BAD), ('FAIL  5 secret handled', BAD), ('Score: 0 of 5', WARN)])
    E.append(takeaway('The check gives the goal, not the answer.', 920, C['u3'], WARN, 1700)); return E
def s_fix1(C, D, dur):
    E = head('Fix 1: formatting', 'One command fixes it.', C['a1']); E.append(ill(C['a1'] + 0.2, 1400, 172)); _real(E, C, 'a1')
    _term(E, C, 'a2', 360, BAD, '$ terraform fmt -check', [('main.tf        <- this file is not formatted', BAD)])
    _term(E, C, 'a3', 540, VIO, '$ terraform fmt', [('main.tf        <- rewritten in the standard style', GOOD)])
    _sc(E, C, 'a4', 720, 1)
    E.append(takeaway('Change one thing. Then run ./check.sh', 860, C['a4'], WARN, 1700)); return E
def s_fix2(C, D, dur):
    E = head('Fix 2: validate and apply', 'The error names the line.', C['b1']); E.append(ill(C['b1'] + 0.2, 1400, 172)); _real(E, C, 'b1')
    _term(E, C, 'b2', 360, BAD, '$ terraform validate', [('Error: Reference to undeclared input variable', BAD), ('on main.tf line 23:   ${var.env_name}', TXT)])
    _term(E, C, 'b3', 580, GOOD, 'fix:   var.env_name   becomes   var.env', [('Success! The configuration is valid.', GOOD)])
    _term(E, C, 'b4', 760, ACC, '$ terraform apply', [('Apply complete! Resources: 2 added, 0 changed, 0 destroyed.', GOOD)])
    E.append(takeaway('Still 2 of 5. Creating the bucket is not a fix.', 940, C['b5'], WARN, 1700)); return E
def s_fix3(C, D, dur):
    E = head('Fix 3: versioning', 'A separate resource.', C['c1']); E.append(ill(C['c1'] + 0.2, 1400, 172)); _real(E, C, 'c1')
    _term(E, C, 'c2', 360, VIO, 'resource "aws_s3_bucket_versioning" "assets" {', [('  bucket = aws_s3_bucket.assets.id', TXT), ('  versioning_configuration { status = "Enabled" }      }', TXT)])
    _term(E, C, 'c3', 600, ACC, '$ terraform apply', [('Apply complete! Resources: 1 added, 0 changed, 0 destroyed.', GOOD)])
    _sc(E, C, 'c4', 800, 3); E.append(takeaway('The check asks AWS itself.', 940, C['c4'], GOOD, 1700)); return E
def s_fix4(C, D, dur):
    E = head('Fix 4: the Owner tag', 'A map on the bucket.', C['d1']); E.append(ill(C['d1'] + 0.2, 1400, 172)); _real(E, C, 'd1')
    _term(E, C, 'd2', 360, VIO, 'tags = { Environment = var.env, App = "cloudcart", Owner = "platform" }', [('terraform fmt keeps it tidy', MUTED)])
    _term(E, C, 'd3', 560, ACC, '$ terraform apply', [('Apply complete! Resources: 0 added, 1 changed, 0 destroyed.', GOOD), ('changed in place: nothing is replaced', TXT)])
    _sc(E, C, 'd3', 760, 4); return E
def s_fix5(C, D, dur):
    E = head('Fix 5: the secret', 'Sensitive, and no default.', C['f1']); E.append(ill(C['f1'] + 0.2, 1400, 172)); _real(E, C, 'f1')
    _term(E, C, 'f1', 360, BAD, 'before:   variable "db_password" { default = "changeme" }', [('in Git, and in every plan', BAD)])
    _term(E, C, 'f2', 540, GOOD, 'after:   variable "db_password" { type = string   sensitive = true }', [('$ export TF_VAR_db_password=...      # from the environment', TXT)])
    _sc(E, C, 'f3', 740, 5, GOOD); E.append(takeaway('5 of 5. The goal is met.', 880, C['f3'], GOOD, 1700)); return E
def s_console(C, D, dur):
    sh = [dict(img=CAPS + 'e01_versioning.png', t0=_tt(C, 'k1'), t1=_end(C, 'k1'),
               hl=[(_tt(C, 'k1', 0.05), _end(C, 'k1'), (293, 160, 700, 198), 'Versioning: Enabled', 'below')], cur=[(_tt(C, 'k1'), 800, 300), (_tt(C, 'k1', 0.5), 400, 180)]),
          dict(img=CAPS + 'e02_tags.png', t0=_tt(C, 'k2'), t1=_end(C, 'k2'),
               hl=[(_tt(C, 'k2', 0.05), _end(C, 'k2'), (293, 362, 1530, 466), 'App  ·  Environment  ·  Owner', 'below')], cur=[(_tt(C, 'k2'), 800, 300), (_tt(C, 'k2', 0.5), 500, 450)])]
    return cap_scene(C, sh)
def s_evidence(C, D, dur):
    E = head('Mastery evidence', 'Something another person can check.', C['e1']); E.append(ill(C['e1'] + 0.2, 1400, 172))
    E.append(Pop(card(1720, 190, ACC, 'Notes: three lines for each fault', [('what was wrong   ·   how you found it   ·   how you fixed it', TXT)], 38, 32), 100, 330, C['e2']))
    st = [('Results', 'final check: 5 of 5', GOOD, 'e3'), ('Troubleshooting', 'what confused you, what cleared it', WARN, 'e4'), ('Cleanup', 'clean.sh: CLEAN', VIO, 'e5')]
    _row(E, C, st, 540, 250, 3, 570, 42, 28); E.append(takeaway('Results + troubleshooting + cleanup = Mastery evidence', 860, C['e5'], GOOD, 1700)); return E
def s_clean(C, D, dur):
    E = head('Cleanup', 'Destroy, then prove it.', C['z1']); E.append(ill(C['z1'] + 0.2, 1400, 172)); _real(E, C, 'z1')
    _term(E, C, 'z1', 400, WARN, '$ ./clean.sh', [('Destroy complete! Resources: 3 destroyed.', GOOD), ('(versioning, bucket, random ID)', MUTED)])
    _term(E, C, 'z2', 640, GOOD, 'AWS is asked directly: does the bucket exist?', [('CLEAN: bucket lab218-cloudcart-dev-ca1a371b is gone', GOOD)])
    E.append(takeaway('Whatever you create, you delete, and you prove it.', 880, C['z3'], GOOD, 1700)); return E
def s_status(C, D, dur):
    E = head('Lab status', 'Read this before you run the lab.', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172))
    E.append(Pop(badge('VERIFIED on real AWS', F('b', 40), INK, GOOD, padx=30, pady=16), 100, 330, C['t1'] + 0.3))
    E.append(Pop(card(830, 300, ACC, 'What was tested', [('0 to 5, then destroy', TXT), ('real Terraform, real AWS', TXT), ('a user limited to lab buckets', MUTED)], 38, 30), 100, 450, C['t2']))
    E.append(Pop(card(830, 300, VIO, 'What was checked', [('bucket and tags, in the console', TXT), ('bucket gone after destroy', TXT), ('provider versions may differ', MUTED)], 38, 30), 990, 450, C['t3']))
    E.append(takeaway('If a check disagrees with the console, trust the console.', 790, C['t4'], WARN, 1700)); return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet in this lab.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('Many changes at once', 'change one, test one', BAD, 'x2'), ('Editing the check', 'fix the code', WARN, 'x3'), ('Password in tfvars', 'use the environment', PINK, 'x4'), ('A production account', 'use a sandbox', VIO, 'x5'), ('Skipping clean.sh', 'prove it is gone', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Domain summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['infrastructure as code', 'plan, then apply', 'state', 'modules', 'variables', 'sensitive values', 'drift', 'import', 'CI checks', 'mastery lab']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.5)); x_ += b_.width + 24
    qs = [('Which command fixes formatting for you?', 'y3'), ('Why is versioning a separate resource?', 'y4'), ('What three things make your Mastery evidence?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC29 complete: all objectives + mastery', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next domain: Ansible', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, scenario=s_scenario, getlab=s_getlab, runsetup=s_runsetup, fix1=s_fix1, fix2=s_fix2, fix3=s_fix3, fix4=s_fix4, fix5=s_fix5, console=s_console, evidence=s_evidence, clean=s_clean, status=s_status, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), scenario=('server', ACC), getlab=('doc', ACC), runsetup=('test', GOOD), fix1=('doc', ACC), fix2=('test', BAD), fix3=('server', WARN), fix4=('doc', VIO), fix5=('doc', PINK), evidence=('board', GOOD), clean=('doc', BAD), status=('doc', GOOD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
