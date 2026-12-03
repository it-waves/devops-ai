import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson200/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5

def _cards(C, title, sub, st, first, W=540, H=290, n=3, tk=None, tkcid=None):
    E = head(title, sub, C[first]); E.append(ill(C[first] + 0.2, 1400, 172))
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], 38, 28), 100 + (i % n) * (W + 50), 330 + (i // n) * (H + 30), C[cid]))
    if tk: E.append(takeaway(tk, 800, C[tkcid] + 0.8, GOOD, 1700))
    return E
def s_hook(C, D, dur):
    E = [El(T('Servers. Disks. Buckets.', 'x', 60), 100, 130, C['h1'])]
    st = [('EC2 server', 'start in a minute', ACC), ('EBS disk', 'copy in seconds', VIO), ('S3 bucket', 'never runs out', GOOD)]
    for i, (n, sb, col) in enumerate(st): E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 40, 30), 100 + i * 590, 260, C['h1'] + 0.3 + i * 1.2))
    for i, (n, sb) in enumerate([('left running', 'a bill nobody planned'), ('never backed up', 'one mistake, data gone'), ('open to the world', 'public by accident')]):
        E.append(Pop(card(540, 200, BAD, n, [(sb, TXT)], 38, 28), 100 + i * 590, 530, C['h2'] + i * 1.3))
    E.append(Pop(card(1710, 170, GOOD, 'Today', [('launch and manage servers, protect the storage', TXT)], 44, 32), 100, 780, C['h3'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives 3 and 4.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Servers', 'EC2 and the launch wizard', ACC, 'p2'), ('Storage and backup', 'EBS, S3, backup plan', VIO, 'p3'), ('Look only', 'nothing created, nothing billed', GOOD, 'p4')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 290, col, n, [(sb, TXT)], 40, 28), 100 + i * 590, 330, C[cid]))
    return E
def s_ec2(C, D, dur):
    st = [('1  Image (AMI)', 'the operating system', ACC, 'e2'), ('2  Instance type', 'CPU and memory size', VIO, 'e3'), ('3  Key pair', 'how you log in by SSH', WARN, 'e4'), ('4  Network', 'VPC, subnet, security group', GOOD, 'e5')]
    E = head('The server: four choices', 'An EC2 instance.', C['e1']); E.append(ill(C['e1'] + 0.2, 1400, 172))
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(410, 300, col, n, [(sb, TXT)], 38, 30), 100 + i * 440, 330, C[cid]))
    E.append(takeaway('A server is four choices, made on purpose.', 740, C['e5'] + 1.5, GOOD, 1700)); return E
def s_wizard(C, D, dur):
    sh = [dict(img=CAPS + 'n01_wizard_top.png', t0=_tt(C, 'w1'), t1=_end(C, 'w3'),
               hl=[(_tt(C, 'w1', 0.1), _end(C, 'w1'), (1370, 612, 1490, 642), 'Launch instance', 'above'), (_tt(C, 'w2', 0.05), _tt(C, 'w2', 0.5), (68, 225, 682, 254), 'name your server', 'below'), (_tt(C, 'w2', 0.5), _end(C, 'w2'), (72, 484, 845, 598), 'image: Amazon Linux', 'below'),
                   (_tt(C, 'w3', 0.05), _end(C, 'w3'), (1053, 215, 1488, 430), 'summary follows each choice', 'left')],
               cur=[(_tt(C, 'w1'), 800, 300), (_tt(C, 'w1', 0.5), 1430, 626), (_tt(C, 'w2', 0.2), 370, 240), (_tt(C, 'w2', 0.7), 450, 540), (_tt(C, 'w3', 0.3), 1270, 320)]),
          dict(img=CAPS + 'n02_wizard_type_net.png', t0=_tt(C, 'w4'), t1=_end(C, 'w6'),
               hl=[(_tt(C, 'w4', 0.05), _end(C, 'w4'), (68, 102, 750, 174), 't3.micro: 2 vCPU, 1 GiB, free tier', 'below'), (_tt(C, 'w5', 0.05), _end(C, 'w5'), (68, 335, 682, 364), 'key pair: required', 'below'),
                   (_tt(C, 'w6', 0.05), _end(C, 'w6'), (68, 450, 500, 600), 'VPC, subnet, public IP', 'right')],
               cur=[(_tt(C, 'w4'), 800, 300), (_tt(C, 'w4', 0.4), 400, 135), (_tt(C, 'w5', 0.3), 370, 350), (_tt(C, 'w6', 0.3), 250, 520)]),
          dict(img=CAPS + 'n03_wizard_storage.png', t0=_tt(C, 'w7'), t1=_end(C, 'w8'),
               hl=[(_tt(C, 'w7', 0.05), _tt(C, 'w7', 0.55), (68, 108, 682, 150), 'SSH from anywhere', 'below'), (_tt(C, 'w7', 0.55), _end(C, 'w7'), (68, 243, 996, 298), 'warning: limit to your address', 'below'),
                   (_tt(C, 'w8', 0.05), _end(C, 'w8'), (68, 385, 610, 412), '8 GiB, gp3, not encrypted', 'below')],
               cur=[(_tt(C, 'w7'), 800, 300), (_tt(C, 'w7', 0.3), 300, 128), (_tt(C, 'w7', 0.7), 500, 270), (_tt(C, 'w8', 0.3), 340, 398)])]
    return cap_scene(C, sh)
def s_life(C, D, dur):
    st = [('Pending', 'starting up', ACC, 'l2'), ('Running', 'working, billed per second', GOOD, 'l2'), ('Stopped', 'paused, disk kept', WARN, 'l3'), ('Terminated', 'deleted, root disk gone', BAD, 'l4')]
    E = head('Server states', 'Stop is not terminate.', C['l1']); E.append(ill(C['l1'] + 0.2, 1400, 172))
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(410, 300, col, n, [(sb, TXT)], 38, 28), 100 + i * 440, 330, C[cid] + (0.9 if i == 1 else 0)))
    E.append(takeaway('Stop means pause. Terminate means delete.', 740, C['l5'] + 0.3, GOOD, 1700)); return E
def s_ebs(C, D, dur):
    E = head('EBS disks and snapshots', 'The disk under the server.', C['v1']); E.append(ill(C['v1'] + 0.2, 1400, 172))
    st = [('One zone', 'outlives a stopped server', ACC, 'v2'), ('Pick the type', 'gp3 default, io2 for fast DBs', VIO, 'v3'), ('Snapshots', 'point in time copies, rebuild anywhere', GOOD, 'v4')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 290, col, n, [(sb, TXT)], 38, 28), 100 + i * 590, 330, C[cid]))
    return E
def s_volumes(C, D, dur):
    sh = [dict(img=CAPS + 'n04_ebs.png', t0=_tt(C, 'o1'), t1=_end(C, 'o3'),
               hl=[(_tt(C, 'o1', 0.05), _end(C, 'o1'), (238, 180, 1035, 238), 'no volumes: nothing billed', 'below'), (_tt(C, 'o2', 0.05), _end(C, 'o2'), (252, 462, 1508, 590), 'snapshot summary', 'above'),
                   (_tt(C, 'o3', 0.05), _end(C, 'o3'), (15, 640, 205, 695), 'Snapshots', 'right')],
               cur=[(_tt(C, 'o1'), 800, 300), (_tt(C, 'o1', 0.4), 640, 225), (_tt(C, 'o2', 0.3), 800, 525), (_tt(C, 'o3', 0.3), 90, 680)])]
    return cap_scene(C, sh)
def s_s3(C, D, dur):
    E = head('S3 buckets', 'Object storage.', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172))
    st = [('Block public', 'keep it on', BAD, 't3'), ('Versioning', 'keeps every older copy', VIO, 't3'), ('Encryption', 'on at rest by default', GOOD, 't3')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 290, col, n, [(sb, TXT)], 40, 28), 100 + i * 590, 330, C[cid] + i * 1.8))
    E.append(takeaway('Delete or overwrite a file, and the old version is still there.', 740, C['t4'] + 0.5, GOOD, 1700)); return E
def s_s3live(C, D, dur):
    sh = [dict(img=CAPS + 'n06_s3_versioning.png', t0=_tt(C, 'u1'), t1=_end(C, 'u2'),
               hl=[(_tt(C, 'u1', 0.05), _end(C, 'u1'), (68, 205, 740, 245), 'Block all public access: on', 'below'), (_tt(C, 'u2', 0.05), _end(C, 'u2'), (68, 455, 1490, 600), 'versioning: disabled, choose Enable', 'above')],
               cur=[(_tt(C, 'u1'), 800, 300), (_tt(C, 'u1', 0.4), 220, 215), (_tt(C, 'u2', 0.3), 110, 558), (_tt(C, 'u2', 0.8), 105, 580)]),
          dict(img=CAPS + 'n05_s3_encrypt.png', t0=_tt(C, 'u3'), t1=_end(C, 'u4'),
               hl=[(_tt(C, 'u3', 0.05), _tt(C, 'u3', 0.5), (68, 428, 830, 448), 'SSE-S3: on by default', 'below'), (_tt(C, 'u3', 0.5), _end(C, 'u3'), (68, 448, 830, 490), 'SSE-KMS: more control, audit', 'below')],
               cur=[(_tt(C, 'u3'), 800, 300), (_tt(C, 'u3', 0.3), 90, 437), (_tt(C, 'u3', 0.7), 90, 458), (_tt(C, 'u4', 0.3), 800, 600)])]
    return cap_scene(C, sh)
def s_backup(C, D, dur):
    E = head('Backup strategy', 'A backup you never tested is a hope.', C['k1']); E.append(ill(C['k1'] + 0.2, 1400, 172))
    st = [('3  copies', 'of the data', ACC, 'k2'), ('2  kinds', 'of storage', VIO, 'k2'), ('1  elsewhere', 'another place or region', GOOD, 'k2')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 40, 30), 100 + i * 590, 330, C[cid] + 0.4 + i * 1.5))
    for i, (n, sb, col) in enumerate([('Rule', 'when to back up', ACC), ('Retention', 'how long to keep', WARN), ('Target', 'what to protect', GOOD)]):
        E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 38, 28), 100 + i * 590, 600, C['k4'] + i * 1.2))
    return E
def s_bkplan(C, D, dur):
    sh = [dict(img=CAPS + 'n07_backup_plan.png', t0=_tt(C, 'q1'), t1=_end(C, 'q4'),
               hl=[(_tt(C, 'q1', 0.05), _end(C, 'q1'), (50, 95, 330, 130), 'Create backup plan', 'below'), (_tt(C, 'q2', 0.05), _end(C, 'q2'), (75, 205, 1493, 257), 'template, new plan, or JSON', 'below'),
                   (_tt(C, 'q3', 0.05), _end(C, 'q3'), (75, 310, 1015, 338), 'templates: daily, weekly, monthly', 'below'), (_tt(C, 'q4', 0.05), _end(C, 'q4'), (75, 375, 1015, 405), 'plan name', 'below')],
               cur=[(_tt(C, 'q1'), 800, 300), (_tt(C, 'q2', 0.3), 700, 232), (_tt(C, 'q3', 0.3), 500, 324), (_tt(C, 'q4', 0.3), 500, 390)])]
    return cap_scene(C, sh)
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('server left running', 'stop or terminate', BAD, 'x2'), ('SSH open to all', 'only your address', WARN, 'x3'), ('lost key pair', 'cannot be re-downloaded', PINK, 'x4'), ('public bucket', 'keep block on', VIO, 'x5'), ('untested restore', 'restore once to be sure', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    E.append(takeaway('Stop it. Lock it. Restore it once.', 830, C['x6'] + 2.5, GOOD, 1700)); return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['r1'])]
    sk = ['AMI', 'instance type', 'key pair', 'stop vs terminate', 'EBS gp3', 'snapshot', 'S3 object', 'versioning', 'encryption', 'AWS Backup']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['r1'] + 1.0 + i * 1.5)); x_ += b_.width + 24
    qs = [('Stop versus terminate?', 'r3'), ('Why turn on S3 versioning?', 'r4'), ('Three parts of a backup plan?', 'r5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['r6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['r6'] + 0.2))
    E.append(El(T('MC26, objectives 3 and 4', 'b', 28, TXT, maxw=960), 220, 818, C['r6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['r7']))
    E.append(El(T('Next: load balancers, DNS, containers', 'x', 46, ACC, maxw=1700), 100, 1000, C['r8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['r9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, ec2=s_ec2, wizard=s_wizard, life=s_life, ebs=s_ebs, volumes=s_volumes, s3=s_s3, s3live=s_s3live, backup=s_backup, bkplan=s_bkplan, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), ec2=('server', VIO), life=('loop', WARN), ebs=('db', ACC), s3=('grid', GOOD), backup=('eye', VIO), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
