import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson207/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5

def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))

def _shot(C, img, a, b, hls=(), curs=(), fa=0.0, fb=None):
    """one capture shot from cue a (fraction fa) to cue b (fraction fb or end).
    hls: (cue, f0, f1, box, label, pos); curs: (cue, frac, x, y)"""
    t0 = _tt(C, a, fa); t1 = _end(C, b) if fb is None else _tt(C, b, fb)
    hl = [(_tt(C, cid, f0), (_end(C, cid) if f1 >= 1 else _tt(C, cid, f1)), box, lab, pos) for cid, f0, f1, box, lab, pos in hls]
    cur = [(t0, 800, 300)] + [(_tt(C, cid, f), x, y) for cid, f, x, y in curs]
    return dict(img=CAPS + img, t0=t0, t1=t1, hl=hl, cur=cur)

def s_hook(C, D, dur):
    E = [El(T('Run it, secure it, build it again', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Monitor', 'is it healthy?', ACC), ('Key Vault', 'keep secrets safe', VIO), ('Identity', 'no passwords', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 32), 100 + i * 590, 280, C['h2'] + i * 2.5))
    E.append(Pop(card(1710, 200, ACC, 'Azure', [('monitoring, Key Vault, managed identities, ARM and Bicep', TXT)], 44, 32), 100, 560, C['h3'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives 7 and 8.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Part 1', 'watch your app', ACC, 'p2'), ('Part 2', 'secrets and identity', VIO, 'p3'), ('Part 3', 'templates as code', GOOD, 'p4')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); E.append(takeaway('Real free resources. Look-only for the paid pages. Delete everything.', 740, C['p5'], GOOD, 1700)); return E
def s_monitor(C, D, dur):
    E = head('Azure Monitor', 'Numbers and records about your resources.', C['a1']); E.append(ill(C['a1'] + 0.2, 1400, 172))
    st = [('Metrics', 'numbers over time, free', ACC, 'a2'), ('Logs', 'event records, KQL', VIO, 'a3'), ('Alerts', 'rule + action group', WARN, 'a4'), ('Diagnostic setting', 'send logs somewhere', GOOD, 'a5')]
    _row(E, C, st); E.append(takeaway('Metrics come free. Logs flow only when you switch them on.', 740, C['a5'] + 1.0, GOOD, 1700)); return E
def s_mondemo(C, D, dur):
    sh = [_shot(C, 'a1_monitor.png', 'b1', 'b2',
                hls=[('b1', 0.05, 0.5, (10, 290, 320, 490), 'Alerts, Metrics, Logs', 'right'), ('b1', 0.5, 1, (354, 410, 1420, 620), 'curated views: apps, containers, VMs', 'below')],
                curs=[('b1', 0.2, 80, 346), ('b1', 0.35, 70, 464), ('b1', 0.8, 700, 520)])]
    return cap_scene(C, sh, label=RB)
def s_kv(C, D, dur):
    E = head('Key Vault', 'Where secrets are kept.', C['c1']); E.append(ill(C['c1'] + 0.2, 1400, 172))
    st = [('Secrets', 'passwords, tokens', ACC, 'c2'), ('Keys', 'for encryption', VIO, 'c2'), ('Certificates', 'TLS and more', WARN, 'c2'), ('RBAC', 'recommended permissions', GOOD, 'c3')]
    _row(E, C, st); E.append(takeaway('Soft delete is your safety net: 90 days to undo a mistake.', 740, C['c4'], GOOD, 1700)); return E
def s_kvdemo(C, D, dur):
    sh = [_shot(C, 'b1_kvbasics.png', 'd1', 'd1',
                hls=[('d1', 0.05, 0.5, (340, 462, 920, 500), 'vault name: unique in the world', 'right'), ('d1', 0.5, 1, (340, 558, 920, 596), 'tier: Standard', 'right')],
                curs=[('d1', 0.2, 600, 480), ('d1', 0.7, 600, 576)]),
          _shot(C, 'b2_kvrecovery.png', 'd2', 'd2',
                hls=[('d2', 0.05, 0.5, (30, 470, 930, 560), 'soft delete: on, 90 days', 'right'), ('d2', 0.5, 1, (30, 586, 930, 664), 'purge protection: optional', 'right')],
                curs=[('d2', 0.2, 500, 515), ('d2', 0.7, 500, 625)]),
          _shot(C, 'b3_kvaccess.png', 'd3', 'd3',
                hls=[('d3', 0.05, 0.55, (30, 466, 520, 498), 'Azure RBAC (recommended)', 'right'), ('d3', 0.55, 1, (30, 500, 520, 528), 'vault access policy (old)', 'right')],
                curs=[('d3', 0.2, 300, 482), ('d3', 0.7, 300, 514)]),
          _shot(C, 'b4_kvreview.png', 'd4', 'd4',
                hls=[('d4', 0.05, 0.6, (30, 375, 900, 600), 'every choice, listed', 'right'), ('d4', 0.6, 1, (250, 706, 360, 748), 'Create', 'right')],
                curs=[('d4', 0.2, 450, 480), ('d4', 0.8, 305, 727)]),
          _shot(C, 'c1_kvoverview.png', 'd5', 'd5',
                hls=[('d5', 0.05, 0.5, (950, 262, 1460, 306), 'the vault URL', 'below'), ('d5', 0.5, 1, (950, 470, 1300, 566), 'soft delete on, purge off', 'left')],
                curs=[('d5', 0.2, 1200, 284), ('d5', 0.7, 1100, 520)]),
          _shot(C, 'c2_iam.png', 'd6', 'd6',
                hls=[('d6', 0.05, 0.5, (20, 292, 330, 322), 'Access control (IAM)', 'right'), ('d6', 0.5, 1, (360, 730, 580, 770), 'Add role assignment', 'above')],
                curs=[('d6', 0.2, 110, 306), ('d6', 0.7, 470, 750)]),
          _shot(C, 'd1_roles.png', 'd7', 'd7',
                hls=[('d7', 0.05, 0.5, (34, 430, 480, 462), 'search for the role', 'right'), ('d7', 0.5, 1, (40, 522, 1400, 548), 'Key Vault Administrator: every data operation', 'below')],
                curs=[('d7', 0.2, 250, 446), ('d7', 0.7, 400, 535)]),
          _shot(C, 'e1_secrets.png', 'd8', 'd8',
                hls=[('d8', 0.05, 0.5, (354, 270, 900, 312), 'no secrets yet', 'below'), ('d8', 0.5, 1, (350, 168, 520, 204), 'Generate/Import', 'below')],
                curs=[('d8', 0.2, 500, 290), ('d8', 0.7, 435, 186)]),
          _shot(C, 'e2_newsecret.png', 'd9', 'd9',
                hls=[('d9', 0.05, 0.35, (356, 246, 1130, 280), 'name: db-password', 'right'), ('d9', 0.35, 0.75, (356, 296, 1130, 326), 'protected value box', 'right'), ('d9', 0.75, 1, (46, 696, 150, 734), 'Create', 'right')],
                curs=[('d9', 0.15, 740, 262), ('d9', 0.5, 740, 311), ('d9', 0.85, 98, 715)]),
          _shot(C, 'e3_secretmade.png', 'd10', 'd10',
                hls=[('d10', 0.05, 0.5, (350, 218, 1540, 254), 'secret created', 'below')],
                curs=[('d10', 0.2, 800, 236), ('d10', 0.45, 420, 356)], fb=0.5),
          _shot(C, 'e4_versions.png', 'd10', 'd10',
                hls=[('d10', 0.55, 1, (360, 316, 1550, 352), 'current version', 'below')],
                curs=[('d10', 0.7, 900, 334)], fa=0.5),
          _shot(C, 'e5_secretver.png', 'd11', 'd11',
                hls=[('d11', 0.05, 0.5, (354, 358, 750, 392), 'secret identifier', 'below'), ('d11', 0.5, 1, (46, 712, 236, 746), 'Show secret value', 'right')],
                curs=[('d11', 0.2, 550, 374), ('d11', 0.7, 140, 729)]),
          _shot(C, 'e6_secretvalue.png', 'd12', 'd12',
                hls=[('d12', 0.05, 0.6, (352, 710, 716, 742), 'a fake value, never a real password', 'above'), ('d12', 0.6, 1, (46, 662, 230, 696), 'Hide secret value', 'right')],
                curs=[('d12', 0.25, 530, 726), ('d12', 0.8, 140, 679)])]
    return cap_scene(C, sh, label=RB)
def s_ident(C, D, dur):
    E = head('Managed identities', 'An identity for your app. No password.', C['e1']); E.append(ill(C['e1'] + 0.2, 1400, 172))
    st = [('No password', 'nothing to store or leak', GOOD, 'e2'), ('System assigned', 'tied to one resource', ACC, 'e3'), ('User assigned', 'separate, shareable', VIO, 'e3'), ('Recipe', 'create, give a role, use it', WARN, 'e4')]
    _row(E, C, st); E.append(takeaway('Give the app an identity, not a password.', 740, C['e4'], GOOD, 1700)); return E
def s_iddemo(C, D, dur):
    sh = [_shot(C, 'f1_idcreate.png', 'f1', 'f1',
                hls=[('f1', 0.05, 1, (338, 508, 884, 546), 'identity name: id-lab207-app', 'right')],
                curs=[('f1', 0.3, 600, 526)]),
          _shot(C, 'f2_identity.png', 'f2', 'f2',
                hls=[('f2', 0.05, 0.6, (950, 262, 1350, 384), 'client ID and object ID: names, not passwords', 'left'), ('f2', 0.6, 1, (30, 366, 330, 408), 'Azure role assignments', 'right')],
                curs=[('f2', 0.25, 1150, 320), ('f2', 0.75, 180, 386)]),
          _shot(C, 'h1_secretsuser.png', 'f3', 'f3',
                hls=[('f3', 0.1, 1, (36, 596, 1520, 626), 'Key Vault Secrets User: read secret contents', 'above')],
                curs=[('f3', 0.4, 600, 611)]),
          _shot(C, 'h2_pickidentity.png', 'f4', 'f4',
                hls=[('f4', 0.05, 0.5, (222, 346, 380, 376), 'assign access to: managed identity', 'below'), ('f4', 0.5, 1, (940, 562, 1500, 620), 'our identity', 'left')],
                curs=[('f4', 0.2, 300, 360), ('f4', 0.75, 1200, 590)]),
          _shot(C, 'h3_reviewassign.png', 'f5', 'f5',
                hls=[('f5', 0.05, 0.7, (30, 250, 1020, 450), 'role, scope, member', 'below'), ('f5', 0.7, 1, (22, 722, 200, 758), 'Review + assign', 'right')],
                curs=[('f5', 0.3, 500, 350), ('f5', 0.85, 110, 740)]),
          _shot(C, 'h4_assigned.png', 'f6', 'f6',
                hls=[('f6', 0.1, 1, (500, 232, 720, 268), 'Role assignments', 'below')],
                curs=[('f6', 0.4, 610, 250)])]
    return cap_scene(C, sh, label=RB)
def s_logs(C, D, dur):
    E = head('Logs and KQL', 'A home for logs, and a way to search them.', C['g1']); E.append(ill(C['g1'] + 0.2, 1400, 172))
    st = [('Workspace', 'Log Analytics, the home', ACC, 'g1'), ('Pay for data', 'keep only what you need', WARN, 'g2'), ('Diagnostic setting', 'name, categories, destination', VIO, 'g3'), ('KQL', 'a pipeline of steps', GOOD, 'g4')]
    _row(E, C, st); E.append(takeaway('No diagnostic setting, no logs.', 740, C['g4'] + 1.0, GOOD, 1700)); return E
def s_logdemo(C, D, dur):
    sh = [_shot(C, 'j1_law.png', 'i1', 'i1',
                hls=[('i1', 0.05, 0.5, (340, 556, 886, 594), 'workspace name', 'right'), ('i1', 0.5, 1, (340, 606, 886, 642), 'region', 'right')],
                curs=[('i1', 0.2, 600, 575), ('i1', 0.7, 600, 624)]),
          _shot(C, 'j2_lawreview.png', 'i2', 'i2',
                hls=[('i2', 0.05, 0.4, (40, 176, 500, 210), 'validation passed', 'right'), ('i2', 0.4, 1, (30, 614, 700, 652), 'pay-as-you-go: by data stored', 'right')],
                curs=[('i2', 0.2, 300, 193), ('i2', 0.7, 300, 633)]),
          _shot(C, 'k1_diag.png', 'i3', 'i3',
                hls=[('i3', 0.05, 0.5, (380, 352, 700, 388), 'none defined yet', 'right'), ('i3', 0.5, 1, (380, 396, 570, 432), 'Add diagnostic setting', 'right')],
                curs=[('i3', 0.2, 500, 370), ('i3', 0.7, 470, 414)]),
          _shot(C, 'k2_diagset.png', 'i4', 'i4',
                hls=[('i4', 0.05, 0.25, (328, 384, 1004, 418), 'setting name', 'right'), ('i4', 0.25, 0.5, (60, 588, 260, 622), 'category: Audit logs', 'right'), ('i4', 0.5, 0.75, (676, 478, 1260, 516), 'send to Log Analytics', 'right'), ('i4', 0.75, 1, (676, 636, 1262, 672), 'our own workspace', 'right')],
                curs=[('i4', 0.15, 660, 400), ('i4', 0.4, 160, 605), ('i4', 0.6, 960, 497), ('i4', 0.85, 960, 654)]),
          _shot(C, 'l2_logs.png', 'i5', 'i5',
                hls=[('i5', 0.05, 0.5, (410, 226, 740, 262), 'table and time range', 'below'), ('i5', 0.5, 1, (1214, 170, 1340, 204), 'Queries hub', 'left')],
                curs=[('i5', 0.2, 570, 244), ('i5', 0.7, 1275, 187)]),
          _shot(C, 'l1_queryhub.png', 'i6', 'i6',
                hls=[('i6', 0.05, 0.5, (400, 470, 700, 700), 'categories', 'right'), ('i6', 0.5, 1, (720, 450, 1060, 650), 'ready-made queries', 'right')],
                curs=[('i6', 0.2, 550, 560), ('i6', 0.7, 890, 540)]),
          _shot(C, 'i1_metrics.png', 'i7', 'i8',
                hls=[('i7', 0.1, 1, (380, 445, 1330, 660), 'Total Service API Hits', 'above'), ('i8', 0.05, 1, (400, 355, 1280, 405), 'scope, namespace, metric, aggregation', 'below')],
                curs=[('i7', 0.4, 900, 560), ('i8', 0.4, 850, 380)]),
          _shot(C, 'i2_alertrule.png', 'i9', 'i9',
                hls=[('i9', 0.05, 0.5, (340, 294, 950, 328), 'the signal', 'right'), ('i9', 0.5, 1, (1030, 404, 1546, 440), 'preview: about $0.10 a month', 'above')],
                curs=[('i9', 0.2, 640, 311), ('i9', 0.7, 1300, 422)]),
          _shot(C, 'i3_actiongroups.png', 'i10', 'i10',
                hls=[('i10', 0.05, 0.5, (548, 178, 740, 214), 'Create action group', 'below'), ('i10', 0.5, 1, (546, 370, 1000, 406), 'none yet', 'below')],
                curs=[('i10', 0.2, 640, 196), ('i10', 0.7, 700, 388)])]
    return cap_scene(C, sh, label=RB)
def s_iac(C, D, dur):
    E = head('ARM and Bicep', 'Write down what you clicked.', C['j1']); E.append(ill(C['j1'] + 0.2, 1400, 172))
    st = [('ARM template', 'JSON: parameters + resources', ACC, 'j2'), ('Bicep', 'same thing, fewer lines', VIO, 'j3'), ('Terraform', 'works on every cloud', WARN, 'j4'), ('Portal helps', 'template before Create', GOOD, 'j5')]
    _row(E, C, st); E.append(takeaway('The same file, deployed twice, gives the same result.', 740, C['j5'], GOOD, 1700)); return E
def s_iacdemo(C, D, dur):
    sh = [_shot(C, 'g1_template.png', 'k1', 'k1',
                hls=[('k1', 0.05, 0.5, (28, 164, 520, 204), 'download or deploy', 'below'), ('k1', 0.5, 1, (330, 410, 1540, 640), 'the template of the identity', 'above')],
                curs=[('k1', 0.2, 270, 184), ('k1', 0.7, 900, 520)]),
          _shot(C, 'g2_params.png', 'k2', 'k2',
                hls=[('k2', 0.05, 1, (120, 272, 236, 306), 'Parameters tab: the values we typed', 'right')],
                curs=[('k2', 0.3, 178, 289)]),
          _shot(C, 'm1_custom.png', 'k3', 'k3',
                hls=[('k3', 0.05, 1, (90, 312, 370, 352), 'Build your own template', 'right')],
                curs=[('k3', 0.4, 230, 332)]),
          _shot(C, 'm2_template.png', 'k4', 'k4',
                hls=[('k4', 0.05, 0.3, (440, 298, 900, 372), 'one parameter: storageName', 'right'), ('k4', 0.3, 0.6, (440, 450, 1020, 480), 'one resource: a storage account', 'below'), ('k4', 0.6, 1, (440, 560, 900, 600), 'plan: Standard_LRS', 'right')],
                curs=[('k4', 0.15, 700, 335), ('k4', 0.45, 800, 465), ('k4', 0.8, 700, 580)])]
    return cap_scene(C, sh, label=RB)
def s_bicep(C, D, dur):
    E = head('Bicep', 'The same template, written shorter.', C['k5']); E.append(ill(C['k5'] + 0.2, 1400, 172))
    arm = [('"type": "Microsoft.Storage/storageAccounts",', TXT), ('"name": "[parameters(\'storageName\')]",', TXT), ('"location": "[resourceGroup().location]",', TXT), ('"sku": { "name": "Standard_LRS" },', TXT), ('"kind": "StorageV2"', TXT)]
    bic = [('param storageName string', TXT), ("resource sa 'Microsoft.Storage/storageAccounts@2023-01-01' = {", TXT), ('  name: storageName', TXT), ('  location: resourceGroup().location', TXT), ("  sku: { name: 'Standard_LRS' }", TXT), ("  kind: 'StorageV2'", TXT)]
    E.append(Pop(card(840, 470, ACC, 'ARM template (JSON)', arm, 40, 27), 100, 330, C['k5'] + 0.5))
    E.append(Pop(card(840, 470, GOOD, 'Bicep', bic, 40, 27), 980, 330, C['k5'] + 3.0))
    E.append(takeaway('Shown as code only. This lesson deploys the JSON version.', 840, C['k5'] + 6.0, WARN, 1700)); return E
def s_deploy(C, D, dur):
    sh = [_shot(C, 'm3_params.png', 'k6', 'k6',
                hls=[('k6', 0.05, 0.5, (340, 446, 886, 482), 'resource group', 'right'), ('k6', 0.5, 1, (340, 612, 886, 650), 'storage name', 'right')],
                curs=[('k6', 0.2, 600, 464), ('k6', 0.7, 600, 631)]),
          _shot(C, 'm4_review.png', 'k7', 'k7',
                hls=[('k7', 0.05, 0.5, (30, 282, 300, 330), '1 resource', 'right'), ('k7', 0.5, 1, (250, 720, 360, 760), 'Create', 'right')],
                curs=[('k7', 0.2, 160, 305), ('k7', 0.8, 305, 740)]),
          _shot(C, 'm5_deployments.png', 'k8', 'k8',
                hls=[('k8', 0.05, 1, (410, 330, 1550, 480), 'four deployments, all succeeded', 'above')],
                curs=[('k8', 0.3, 700, 360), ('k8', 0.7, 700, 450)]),
          _shot(C, 'n1_rg.png', 'k9', 'k9',
                hls=[('k9', 0.05, 1, (400, 465, 1510, 675), 'four resources in one group', 'above')],
                curs=[('k9', 0.3, 600, 487), ('k9', 0.7, 600, 650)])]
    return cap_scene(C, sh, label=RB)
def s_cleanup(C, D, dur):
    E = head('Cleanup', 'Delete what you created.', C['m1']); E.append(ill(C['m1'] + 0.2, 1400, 172))
    st = [('Created', '4 resources, 1 group', ACC, 'm1'), ('One group', 'one delete removes all', GOOD, 'm2'), ('Soft delete', 'the vault name stays reserved', WARN, 'm2'), ('Purge', 'only for your own lab vault', VIO, 'm3')]
    _row(E, C, st); E.append(takeaway('Delete the group, then purge the lab vault.', 740, C['m3'], GOOD, 1700)); return E
def s_cleandemo(C, D, dur):
    sh = [_shot(C, 'n2_delete.png', 'n1', 'n1',
                hls=[('n1', 0.1, 1, (546, 385, 1547, 580), 'everything that will be deleted', 'above')],
                curs=[('n1', 0.4, 900, 480)]),
          _shot(C, 'n3_typed.png', 'n2', 'n2',
                hls=[('n2', 0.05, 0.5, (546, 635, 1547, 700), 'type the group name', 'above')],
                curs=[('n2', 0.3, 900, 680)], fb=0.5),
          _shot(C, 'n4_confirm.png', 'n2', 'n2',
                hls=[('n2', 0.55, 1, (838, 320, 1255, 585), 'permanent: cannot be undone', 'left')],
                curs=[('n2', 0.8, 1028, 538)], fa=0.5),
          _shot(C, 'n5_gone.png', 'n3', 'n3',
                hls=[('n3', 0.1, 1, (24, 305, 1546, 365), 'only the pre-existing group remains', 'below')],
                curs=[('n3', 0.5, 400, 335)]),
          _shot(C, 'o1_kvlist.png', 'n4', 'n4',
                hls=[('n4', 0.05, 0.4, (470, 520, 1090, 600), 'the vault list is empty', 'above'), ('n4', 0.4, 0.55, (160, 168, 370, 206), 'Manage deleted vaults', 'below')],
                curs=[('n4', 0.2, 780, 560), ('n4', 0.45, 265, 187)], fb=0.55),
          _shot(C, 'o2_deleted.png', 'n4', 'n4',
                hls=[('n4', 0.6, 1, (878, 292, 1546, 392), 'soft deleted. Purge date: March 2027', 'left')],
                curs=[('n4', 0.75, 1200, 365)], fa=0.55),
          _shot(C, 'o3_purge.png', 'n5', 'n5',
                hls=[('n5', 0.1, 1, (992, 520, 1360, 710), 'cannot be recovered', 'left')],
                curs=[('n5', 0.5, 1070, 673)]),
          _shot(C, 'n5_gone.png', 'n6', 'n6',
                hls=[('n6', 0.1, 1, (24, 725, 260, 755), 'check after every lab', 'above')],
                curs=[('n6', 0.5, 140, 740)])]
    return cap_scene(C, sh, label=RB)
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('Password in code', 'use a key vault', BAD, 'x2'), ('Too powerful role', 'Secrets User, not Admin', WARN, 'x3'), ('Password for an app', 'use a managed identity', PINK, 'x4'), ('No diagnostic setting', 'logs stay empty', VIO, 'x5'), ('Leftovers', 'soft-deleted vault, alert rule', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['metrics', 'logs', 'diagnostic setting', 'Log Analytics', 'KQL', 'alert + action group', 'Key Vault', 'RBAC', 'soft delete', 'managed identity', 'ARM template', 'Bicep']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.6)); x_ += b_.width + 24
    qs = [('Which Key Vault role lets an app read a secret, and nothing more?', 'y3'), ('What does a diagnostic setting do?', 'y4'), ('Why does a managed identity beat a password?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1500, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=1330), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC27 objectives 7 and 8', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: the Azure mastery lab', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, monitor=s_monitor, mondemo=s_mondemo, kv=s_kv, kvdemo=s_kvdemo, ident=s_ident, iddemo=s_iddemo, logs=s_logs, logdemo=s_logdemo, iac=s_iac, iacdemo=s_iacdemo, bicep=s_bicep, deploy=s_deploy, cleanup=s_cleanup, cleandemo=s_cleandemo, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), monitor=('gear', ACC), kv=('link', VIO), ident=('tag', GOOD), logs=('steps', WARN), iac=('board', GOOD), bicep=('gear', VIO), cleanup=('steps', VIO), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
