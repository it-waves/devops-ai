import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _term(E, C, cid, y, col, title, lines, sf=28):
    E.append(Pop(card(1720, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), 100, y, C[cid]))
def _real(E, C, cid): E.append(Pop(badge('REAL TERRAFORM  ·  local providers', F('b', 30), INK, GOOD, padx=24, pady=12), 100, 300, C[cid] + 0.3))
def _local(E, C, cid): E.append(Pop(badge('LOCAL DEMO  ·  emulator, not AWS', F('b', 30), INK, PINK, padx=24, pady=12), 100, 300, C[cid] + 0.3))
def s_hook(C, D, dur):
    E = [El(T('Terraform', 'x', 72), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Click, click, click', 'slow, and easy to get wrong', BAD), ('One text file', 'describe it once', ACC), ('One command', 'build, change, delete', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 40, 32), 100 + i * 590, 280, C['h1'] + 2.5 + i * 3.0))
    E.append(Pop(card(1710, 200, VIO, 'This lesson: how Terraform thinks', [('declarative  ·  providers  ·  resources  ·  graph  ·  variables  ·  fmt and validate', TXT)], 44, 34), 100, 560, C['h3'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'The first lesson of the Terraform domain.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('The idea', 'declarative, providers, resources', ACC, 'p2'), ('Real demo', 'init, plan, apply, graph', GOOD, 'p3'), ('Flexible code', 'variables, fmt, validate', VIO, 'p3')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); E.append(takeaway('Every demo is real Terraform. AWS part: local emulator.', 740, C['p4'], WARN, 1700)); return E
def s_declarative(C, D, dur):
    E = head('Declarative infrastructure as code', 'Describe the result, not the steps.', C['d1']); E.append(ill(C['d1'] + 0.2, 1400, 172))
    E.append(Pop(card(830, 330, BAD, 'Recipe (imperative)', [('1  create bucket', TXT), ('2  turn on versioning', TXT), ('3  ...run again: build twice?', BAD)], 40, 32), 100, 340, C['d1'] + 0.5))
    E.append(Pop(card(830, 330, GOOD, 'Picture of the result', [('one bucket', TXT), ('versioning: on', TXT), ('run again: nothing to do', GOOD)], 40, 32), 990, 340, C['d2']))
    E.append(Pop(card(1720, 150, VIO, 'Why it matters', [('repeatable  ·  reviewable in Git  ·  rebuild anywhere', TXT)], 40, 32), 100, 710, C['d3']))
    E.append(takeaway('Infrastructure as code = infrastructure you can read, review and rebuild', 900, C['d4'], GOOD, 1700)); return E
def s_providers(C, D, dur):
    E = head('Providers', 'Plugins that translate for each service.', C['v1']); E.append(ill(C['v1'] + 0.2, 1400, 172))
    E.append(Pop(card(540, 200, ACC, 'Terraform', [('knows no cloud itself', TXT)], 44, 30), 100, 340, C['v1'] + 0.5))
    st = [('aws', 'AWS', WARN), ('azurerm', 'Azure', VIO), ('kubernetes', 'clusters', PINK), ('local, random', 'this lesson', GOOD)]
    for i, (n, sb, col) in enumerate(st): E.append(Pop(card(400, 200, col, n, [(sb, TXT)], 38, 30), 700 + (i % 3) * 360 if False else 100 + i * 430, 570, C['v2'] + i * 1.2))
    _term(E, C, 'v3', 800, VIO, 'terraform { required_providers { ... } }', [('local  = { source = "hashicorp/local" }', TXT), ('random = { source = "hashicorp/random" }      init downloads them', TXT)])
    E.append(takeaway('At work: SSO or access key, never keys in code', 960, C['v4'], WARN, 1700)); return E
def s_resources(C, D, dur):
    E = head('Resources and references', 'The building blocks.', C['r1']); E.append(ill(C['r1'] + 0.2, 1400, 172))
    _term(E, C, 'r2', 330, ACC, 'resource  "type"  "name"  { settings }', [('resource "random_pet" "suffix" {', TXT), ('  length = 2', TXT), ('}', TXT)])
    _term(E, C, 'r3', 640, VIO, 'a second resource', [('resource "local_file" "welcome" {', TXT), ('  filename = "${path.module}/${var.shop_name}-${random_pet.suffix.id}.txt"', WARN), ('  content  = local.greeting', TXT), ('}', TXT)])
    E.append(takeaway('random_pet.suffix.id is a reference: one resource reads another', 940, C['r4'], WARN, 1700)); return E
def s_first(C, D, dur):
    E = head('Real demo: init, validate, plan', 'Excerpts of the real output.', C['f1']); E.append(ill(C['f1'] + 0.2, 1400, 172)); _real(E, C, 'f1')
    _term(E, C, 'f2', 360, ACC, '$ terraform init', [('Installing hashicorp/random v3.9.1  (signed by HashiCorp)', TXT), ('Installing hashicorp/local v2.9.1  (signed by HashiCorp)', TXT), ('Terraform has been successfully initialized!', GOOD)])
    _term(E, C, 'f3', 600, GOOD, '$ terraform validate', [('Success! The configuration is valid.', GOOD)])
    _term(E, C, 'f4', 760, WARN, '$ terraform plan', [('+ random_pet.suffix     id = (known after apply)', TXT), ('+ local_file.welcome    content = "Welcome to cloudcart"', TXT), ('Plan: 2 to add, 0 to change, 0 to destroy.', WARN)]); return E
def s_graph(C, D, dur):
    E = head('Dependency graph and apply', 'Terraform works out the order.', C['g1']); E.append(ill(C['g1'] + 0.2, 1400, 172)); _real(E, C, 'g1')
    _term(E, C, 'g2', 360, VIO, '$ terraform graph', [('"local_file.welcome" -> "random_pet.suffix";', TXT)])
    _term(E, C, 'g3', 540, WARN, '$ terraform apply', [('random_pet.suffix: Creation complete after 0s [id=helped-spaniel]', TXT), ('local_file.welcome: Creation complete after 0s', TXT), ('Apply complete! Resources: 2 added, 0 changed, 0 destroyed.', GOOD)])
    E.append(takeaway('A reference creates a dependency. No reference: built in parallel.', 830, C['g4'], GOOD, 1700)); return E
def s_awsdemo(C, D, dur):
    E = head('The AWS provider', 'Same workflow, local emulator.', C['a1']); E.append(ill(C['a1'] + 0.2, 1400, 172)); _local(E, C, 'a1')
    _term(E, C, 'a2', 360, ACC, 'main.tf  and  terraform init / validate / graph', [('resource "aws_s3_bucket" "assets" { bucket = "cloudcart-assets-demo" }', TXT), ('Installing hashicorp/aws v6.75.0     Success! The configuration is valid.', TXT), ('"aws_s3_bucket_versioning.assets" -> "aws_s3_bucket.assets";', TXT)])
    _term(E, C, 'a3', 650, GOOD, '$ terraform apply   then   terraform state list', [('Apply complete! Resources: 2 added, 0 changed, 0 destroyed.', GOOD), ('aws_s3_bucket.assets', TXT), ('aws_s3_bucket_versioning.assets', TXT)])
    E.append(takeaway('At work: same commands, your real account, real cost. Plan first.', 940, C['a4'], WARN, 1700)); return E
def s_vars(C, D, dur):
    E = head('Variables, locals, outputs', 'Inputs, calculations, results.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172)); _real(E, C, 'x1')
    st = [('variable', 'an input: var.shop_name', ACC, 'x2'), ('locals', 'a named calculation', VIO, 'x3'), ('output', 'a result you can read', GOOD, 'x3')]
    _row(E, C, st, 540, 190, 3, 360, 40, 28)
    _term(E, C, 'x4', 580, GOOD, '$ terraform output', [('welcome_file = "./cloudcart-helped-spaniel.txt"', TXT)])
    _term(E, C, 'x5', 740, WARN, '$ terraform plan -var shop_name=shopx', [('# local_file.welcome must be replaced', WARN), ('~ content  = "Welcome to cloudcart" -> "Welcome to shopx"   # forces replacement', TXT), ('~ filename = "./cloudcart-helped-spaniel.txt" -> "./shopx-helped-spaniel.txt"', TXT)]); return E
def s_fmtval(C, D, dur):
    E = head('Format and validate', 'Tidy it, then proof-read it.', C['m1']); E.append(ill(C['m1'] + 0.2, 1400, 172)); _real(E, C, 'm1')
    _term(E, C, 'm2', 360, VIO, '$ terraform fmt -check -diff', [('-type = string', BAD), ('-    default   = "cloudcart"', BAD), ('+  type    = string', GOOD), ('+  default = "cloudcart"', GOOD)])
    _term(E, C, 'm3', 660, BAD, '$ terraform validate      (typo: var.shop_nam)', [('Error: Reference to undeclared input variable', BAD), ('An input variable with the name "shop_nam" has not been declared.', TXT), ('Did you mean "shop_name"?', GOOD)]); return E
def s_clean(C, D, dur):
    E = head('Destroy and cleanup', 'Delete what you create.', C['z1']); E.append(ill(C['z1'] + 0.2, 1400, 172)); _real(E, C, 'z1')
    _term(E, C, 'z2', 360, WARN, '$ terraform destroy', [('local_file.welcome: Destruction complete after 0s', TXT), ('random_pet.suffix: Destruction complete after 0s', TXT), ('Destroy complete! Resources: 2 destroyed.', GOOD)])
    E.append(takeaway('Reverse order: the file first, then the pet. Build, check, delete.', 700, C['z3'], GOOD, 1700)); return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five to avoid.', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172))
    st = [('Apply blind', 'always plan first', BAD, 't2'), ('Console edits', 'Terraform will disagree', WARN, 't3'), ('Keys in code', 'use SSO or env vars', PINK, 't4'), ('No init', 'after a new provider', VIO, 't5'), ('No destroy', 'labs left running', ACC, 't6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['declarative', 'providers', 'resources', 'references', 'dependency graph', 'variables', 'locals', 'outputs', 'fmt', 'validate', 'plan', 'apply', 'destroy']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.3)); x_ += b_.width + 24
    qs = [('What does declarative mean?', 'y3'), ('How does Terraform know which resource to build first?', 'y4'), ('Why do you run plan before apply?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC29 objectives 1 and 2 covered', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: init, plan, apply, destroy and state', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, declarative=s_declarative, providers=s_providers, resources=s_resources, first=s_first, graph=s_graph, awsdemo=s_awsdemo, vars=s_vars, fmtval=s_fmtval, clean=s_clean, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), declarative=('doc', ACC), providers=('server', VIO), resources=('doc', WARN), first=('test', GOOD), graph=('board', VIO), awsdemo=('server', PINK), vars=('doc', ACC), fmtval=('test', WARN), clean=('doc', BAD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
