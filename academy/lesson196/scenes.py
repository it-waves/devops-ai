import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson196/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5

def s_hook(C, D, dur):
    E = [El(T('Cloud computing, from zero.', 'x', 60), 100, 130, C['h1'])]
    E.append(Pop(glyph('server', 110, BAD, True), 1620, 120, C['h1'] + 0.3))
    E.append(Pop(card(820, 220, BAD, 'Before', [('buy hardware', TXT), ('wait weeks, guess the size', TXT)], 44, 32), 100, 330, C['h1'] + 1.5))
    E.append(Pop(card(820, 220, GOOD, 'Now', [('a few clicks, a few minutes', TXT), ('billed by the second', TXT)], 44, 32), 990, 330, C['h2']))
    E.append(Pop(card(1710, 150, ACC, 'Building blocks', [('compute  ·  storage  ·  network  ·  database', TXT)], 44, 34), 100, 610, C['h3']))
    E.append(Pop(card(820, 150, VIO, 'Real account', [('bucket, server screen, database screen', TXT)], 40, 28), 100, 800, C['h4']))
    E.append(Pop(card(820, 150, WARN, 'Cleanup', [('everything we create, we delete', TXT)], 40, 30), 990, 800, C['h4'] + 3.0))
    return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives 1, 2 and 3.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Service models', 'IaaS, PaaS, managed, SaaS', VIO, 'p2'), ('Regions and zones', 'where it lives, resilience', WARN, 'p3'), ('Building blocks', 'compute, storage, database', GOOD, 'p4')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 290, col, n, [(sb, TXT)], 40, 28), 100 + i * 590, 330, C[cid]))
    E.append(takeaway('Free to try, and deleted before we finish.', 700, C['p5'], GOOD, 1700)); return E
def s_domain(C, D, dur):
    E = head('The cloud domain', 'Where we are.', C['d1']); E.append(ill(C['d1'] + 0.2, 1400, 172))
    st = [('Lesson 196', 'models, regions', 'building blocks', ACC, 'd2'), ('Lesson 197', 'identity, access', 'cloud networks', VIO, 'd3'), ('Lesson 198', 'cost, tags, choice', 'mastery lab', GOOD, 'd4')]
    for i, (n, a_, b_, col, cid) in enumerate(st): E.append(Pop(card(540, 300, col, n, [(a_, TXT), (b_, TXT)], 40, 30), 100 + i * 590, 330, C[cid]))
    E.append(Pop(badge('TODAY  ·  OBJECTIVES 1, 2, 3', F('b', 38), INK, ACC, padx=30, pady=16), 100, 700, C['d2'] + 0.5))
    E.append(takeaway('Cloud fundamentals, in three lessons.', 830, C['d4'] + 2.5, GOOD, 1700)); return E

_ROWS = ['Your data and access rules', 'Application', 'Runtime', 'Operating system', 'Virtualization', 'Servers and storage', 'Network and data center']
_MODEL = {'On premises': 'yyyyyyy', 'IaaS': 'yyyynnn', 'PaaS': 'yynnnnn', 'SaaS': 'ynnnnnn'}
_X0, _CW, _STEP, _Y0, _RH = 560, 300, 320, 392, 70
def _col(name):
    im = Image.new('RGBA', (_CW, len(_ROWS) * _RH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, ch in enumerate(_MODEL[name]):
        y = i * _RH; col = WARN if ch == 'y' else GOOD; lab = 'you' if ch == 'y' else 'provider'
        d.rounded_rectangle([0, y, _CW - 1, y + _RH - 8], radius=12, fill=tuple(col[:3]) + (235,)); f = F('b', 30); w = f.getlength(lab)
        d.text(((_CW - w) / 2, y + (_RH - 8 - 36) / 2), lab, font=f, fill=INK)
    return im
def s_models(C, D, dur):
    E = head('Who manages what?', 'Four service models, one trade.', C['m1']); E.append(ill(C['m1'] + 0.2, 1400, 172))
    t_out = C['m8'] - 0.1
    lab = Image.new('RGBA', (440, len(_ROWS) * _RH), (0, 0, 0, 0)); dl = ImageDraw.Draw(lab)
    for i, r_ in enumerate(_ROWS): dl.text((0, i * _RH + 14), r_, font=F('m', 30), fill=TXT)
    E.append(El(lab, 100, _Y0, C['m1'] + 1.0, t_out, anim='fade'))
    cues = {'On premises': 'm2', 'IaaS': 'm3', 'PaaS': 'm4', 'SaaS': 'm5'}
    for i, (nm, cid) in enumerate(cues.items()):
        x = _X0 + i * _STEP
        E.append(Pop(badge(nm, F('b', 32), INK, [BAD, VIO, PINK, GOOD][i], padx=20, pady=10), x, _Y0 - 62, C[cid], t_out))
        E.append(El(_col(nm), x, _Y0, C[cid] + 0.5, t_out, anim='fade'))
    E.append(Pop(card(1210, 90, WARN, 'managed service', [('provider runs the engine, you design the data', TXT)], 34, 28), 560, _Y0 + len(_ROWS) * _RH + 14, C['m6'], t_out))
    E.append(Pop(badge('more provider  =  less work, less control', F('b', 34), INK, ACC, padx=26, pady=12), 100, _Y0 + len(_ROWS) * _RH + 22, C['m7'], t_out))
    E.append(Pop(card(830, 330, ACC, 'Provider: security OF the cloud', [('buildings, power, cooling', TXT), ('hardware and network', TXT), ('software that runs the hosts', TXT)], 40, 32), 100, 300, C['m8']))
    E.append(Pop(card(830, 330, WARN, 'You: security IN the cloud', [('your data', TXT), ('who can access it', TXT), ('your configuration', TXT)], 40, 32), 990, 300, C['m9']))
    E.append(Pop(card(1720, 130, BAD, 'Most breaches', [('a customer misconfiguration, not a provider failure', TXT)], 40, 34), 100, 700, C['m10']))
    E.append(takeaway('Shared responsibility: the line moves, your data stays yours.', 890, C['m10'] + 4.0, GOOD, 1700)); return E

def s_regions(C, D, dur):
    E = head('Regions and zones', 'Where your things live.', C['r1']); E.append(ill(C['r1'] + 0.2, 1400, 172))
    E.append(Pop(card(1720, 520, ACC, 'Region  ·  Virginia (us-east-1)', [], 44), 100, 310, C['r2']))
    for i, (z, col) in enumerate([('Zone A', GOOD), ('Zone B', GOOD), ('Zone C', GOOD)]):
        x = 150 + i * 560
        E.append(Pop(card(500, 370, col, z, [('own power', TXT), ('own cooling', TXT), ('own network', TXT)], 40, 30), x, 400, C['r3'] + i * 1.0))
    E.append(El(badge('app copy', F('b', 30), INK, VIO, padx=20, pady=10), 150 + 40, 705, C['r4'] + 0.3, anim='fade'))
    E.append(El(badge('app copy', F('b', 30), INK, VIO, padx=20, pady=10), 150 + 560 * 2 + 40, 705, C['r4'] + 0.3, anim='fade'))
    E.append(Pop(card(500, 370, BAD, 'Zone B  FAILS', [('power cut', TXT), ('copies in A and C keep serving', TXT)], 40, 28), 150 + 560, 400, C['r4'] + 2.0))
    E.append(Pop(card(1720, 110, WARN, 'Rule of thumb', [('must stay up: two zones  ·  must survive a region: two regions', TXT)], 36, 30), 100, 880, C['r5']))
    return E

def s_zones(C, D, dur):
    sh = [dict(img=CAPS + 'c01_regions.png', t0=_tt(C, 'a1', -0.0), t1=_end(C, 'a4'),
               cam=[(_tt(C, 'a1'), 784, 389, 1.0), (_tt(C, 'a2', 0.5), 784, 389, 1.0), (_tt(C, 'a3', 0.0), 1078, 330, 1.6), (_tt(C, 'a4', 0.0), 1078, 330, 1.6)],
               hl=[(_tt(C, 'a1', 0.5), _tt(C, 'a1', 1.0), (0, 0, 1568, 48), 'AWS console', 'below'), (_tt(C, 'a2', 0.3), _end(C, 'a2'), (1288, 12, 1442, 38), 'Region selector', 'below'),
                   (_tt(C, 'a3', 0.05), _tt(C, 'a3', 0.5), (1163, 114, 1420, 236), 'name + code', 'left'), (_tt(C, 'a3', 0.55), _end(C, 'a3'), (1163, 500, 1420, 625), 'Europe: eu-central-1', 'left'),
                   (_tt(C, 'a4', 0.1), _end(C, 'a4'), (1163, 136, 1420, 162), 'your place: N. Virginia', 'left')],
               cur=[(_tt(C, 'a1'), 600, 400), (_tt(C, 'a2', 0.1), 1300, 60), (_tt(C, 'a2', 0.45), 1332, 25), (_tt(C, 'a3'), 1290, 150)], clk=[_tt(C, 'a2', 0.5)]),
          dict(img=CAPS + 'c02_zones.png', t0=_tt(C, 'a5', 0.0), t1=_end(C, 'a6'),
               cam=[(_tt(C, 'a5'), 784, 389, 1.0), (_tt(C, 'a5', 0.6), 784, 330, 1.0), (_tt(C, 'a6', 0.0), 700, 260, 2.0), (_tt(C, 'a6', 0.7), 760, 250, 2.2)],
               hl=[(_tt(C, 'a5', 0.2), _tt(C, 'a5', 0.9), (230, 90, 520, 124), 'Subnets (VPC console)', 'below'), (_tt(C, 'a6', 0.0), _tt(C, 'a6', 0.45), (555, 184, 745, 322), 'six zones', 'below'),
                   (_tt(C, 'a6', 0.5), _end(C, 'a6'), (555, 184, 745, 205), 'zone ID: use1-az5', 'below')],
               cur=[(_tt(C, 'a5'), 900, 200), (_tt(C, 'a5', 0.9), 650, 250), (_tt(C, 'a6', 0.4), 640, 260)])]
    return cap_scene(C, sh)

_BL = [('Compute', 'machines that run code', 'EC2  ·  Virtual Machines', 'server', ACC, 'b2'), ('Object storage', 'whole files, web address', 'S3  ·  Blob Storage', 'doc', GOOD, 'b3'), ('Block storage', 'a disk for one server', 'EBS  ·  Managed Disks', 'grid', VIO, 'b3'),
       ('Networking', 'private network, rules', 'VPC  ·  Virtual Network', 'link', WARN, 'b4'), ('Database', 'structured data, managed', 'RDS  ·  Azure SQL', 'db', PINK, 'b5')]
def s_blocks(C, D, dur):
    E = head('The building blocks', 'Same ideas, different names.', C['b1']); E.append(ill(C['b1'] + 0.2, 1400, 172))
    E.append(El(T('AWS  ·  Azure', 'b', 34, MUTED), 1180, 280, C['b1'] + 0.8))
    for i, (n, a_, ex, g, col, cid) in enumerate(_BL):
        y = 330 + i * 125 + (0 if i < 2 else 0)
        off = 0.0 if n != 'Block storage' else 1.2
        E.append(Pop(card(1720, 108, col, n, [(a_, TXT)], 36, 30), 100, y, C[cid] + off)); E.append(El(T(ex, 'b', 32, col), 1180, y + 42, C[cid] + off + 0.3, anim='fade'))
        E.append(Pop(glyph(g, 70, col, True), 1750, y + 20, C[cid] + off + 0.2))
    E.append(takeaway('Learn the idea once. Read any cloud.', 960, C['b6'], GOOD, 1700)); return E

def s_store(C, D, dur):
    sh = [dict(img=CAPS + 'c03_list.png', t0=_tt(C, 's1'), t1=_end(C, 's2'),
               cam=[(_tt(C, 's1'), 784, 389, 1.0), (_tt(C, 's1', 0.5), 700, 300, 1.5), (_tt(C, 's2', 0.0), 800, 250, 1.5)],
               hl=[(_tt(C, 's1', 0.2), _tt(C, 's1', 0.55), (292, 290, 1098, 385), 'general purpose buckets', 'below'), (_tt(C, 's2', 0.0), _end(C, 's2'), (995, 197, 1099, 226), 'Create bucket', 'below')],
               cur=[(_tt(C, 's1'), 500, 500), (_tt(C, 's1', 0.6), 700, 340), (_tt(C, 's2', 0.2), 1046, 211)], clk=[_tt(C, 's2', 0.6)]),
          dict(img=CAPS + 'c04_s3form.png', t0=_end(C, 's2') - 0.4, t1=_tt(C, 's3', 0.0),
               cam=[(_end(C, 's2') - 0.4, 784, 389, 1.0), (_end(C, 's2') + 1.5, 560, 330, 1.6)], hl=[(_end(C, 's2') - 0.2, _end(C, 's2') + 1.4, (69, 416, 1008, 446), 'unique worldwide', 'below')], cur=[(_end(C, 's2') - 0.4, 700, 300), (_end(C, 's2') + 0.4, 540, 430)]),
          dict(img=CAPS + 'c05_s3block.png', t0=_tt(C, 's3', 0.0), t1=_end(C, 's3'),
               cam=[(_tt(C, 's3'), 784, 389, 1.0), (_tt(C, 's3', 0.3), 600, 420, 1.5)], hl=[(_tt(C, 's3', 0.25), _end(C, 's3'), (69, 386, 300, 408), 'Block all public access', 'right')], cur=[(_tt(C, 's3'), 900, 600), (_tt(C, 's3', 0.4), 76, 397)]),
          dict(img=CAPS + 'c06_bucket.png', t0=_tt(C, 's4', 0.0), t1=_end(C, 's4'),
               cam=[(_tt(C, 's4'), 784, 300, 1.0), (_tt(C, 's4', 0.4), 600, 220, 1.4)], hl=[(_tt(C, 's4', 0.2), _end(C, 's4'), (57, 92, 1512, 128), 'bucket created', 'below'), (_tt(C, 's4', 0.5), _end(C, 's4'), (75, 380, 825, 460), 'empty', 'below')]),
          dict(img=CAPS + 'c07_upload.png', t0=_tt(C, 's5', 0.0), t1=_end(C, 's5'),
               cam=[(_tt(C, 's5'), 784, 389, 1.0), (_tt(C, 's5', 0.3), 700, 380, 1.4), (_tt(C, 's5', 0.75), 1200, 640, 1.5)],
               hl=[(_tt(C, 's5', 0.15), _tt(C, 's5', 0.6), (69, 380, 1487, 402), 'hello-cloud.txt', 'below'), (_tt(C, 's5', 0.65), _end(C, 's5'), (1443, 726, 1506, 749), 'Upload', 'left')],
               cur=[(_tt(C, 's5'), 800, 300), (_tt(C, 's5', 0.4), 300, 391), (_tt(C, 's5', 0.7), 1474, 737)], clk=[_tt(C, 's5', 0.85)]),
          dict(img=CAPS + 'c08_uploaded.png', t0=_tt(C, 's6', 0.0), t1=_tt(C, 's6', 0.33),
               cam=[(_tt(C, 's6'), 784, 389, 1.0), (_tt(C, 's6', 0.2), 700, 340, 1.4)], hl=[(_tt(C, 's6', 0.05), _tt(C, 's6', 0.33), (56, 92, 1512, 148), 'Upload succeeded', 'below')]),
          dict(img=CAPS + 'c09_object.png', t0=_tt(C, 's6', 0.33), t1=_end(C, 's7'),
               cam=[(_tt(C, 's6', 0.33), 784, 330, 1.0), (_tt(C, 's6', 0.5), 800, 300, 1.7), (_tt(C, 's7', 0.2), 800, 300, 1.7)],
               hl=[(_tt(C, 's6', 0.4), _tt(C, 's6', 0.7), (75, 320, 1493, 342), 'object', 'below'), (_tt(C, 's6', 0.7), _end(C, 's6'), (1228, 322, 1300, 340), 'storage class', 'below'), (_tt(C, 's7', 0.1), _end(C, 's7'), (75, 320, 1493, 342), 'whole objects, not bytes', 'below')]),
          dict(img=CAPS + 'c10_deleteobj.png', t0=_tt(C, 's8', 0.0), t1=_end(C, 's8'),
               cam=[(_tt(C, 's8'), 784, 389, 1.0), (_tt(C, 's8', 0.4), 780, 400, 1.5)], hl=[(_tt(C, 's8', 0.3), _end(C, 's8'), (75, 492, 1493, 519), 'type to confirm', 'below')]),
          dict(img=CAPS + 'c11_deletebucket.png', t0=_tt(C, 's9', 0.0), t1=_end(C, 's9'),
               cam=[(_tt(C, 's9'), 784, 330, 1.0), (_tt(C, 's9', 0.4), 780, 340, 1.5)], hl=[(_tt(C, 's9', 0.2), _end(C, 's9'), (75, 368, 1493, 395), 'type the bucket name', 'below')]),
          dict(img=CAPS + 'c12_deleted.png', t0=_tt(C, 's10', 0.0), t1=_end(C, 's10'),
               cam=[(_tt(C, 's10'), 784, 300, 1.0), (_tt(C, 's10', 0.4), 600, 280, 1.4)], hl=[(_tt(C, 's10', 0.15), _end(C, 's10'), (57, 92, 1512, 128), 'deleted', 'below'), (_tt(C, 's10', 0.45), _end(C, 's10'), (75, 360, 1000, 405), 'back to the original two', 'below')])]
    return cap_scene(C, sh)

def s_compute(C, D, dur):
    sh = [dict(img=CAPS + 'c13_ec2top.png', t0=_tt(C, 'e1'), t1=_end(C, 'e2'),
               cam=[(_tt(C, 'e1'), 784, 389, 1.0), (_tt(C, 'e2', 0.0), 500, 300, 1.4), (_tt(C, 'e2', 0.5), 400, 520, 1.5)],
               hl=[(_tt(C, 'e1', 0.3), _end(C, 'e1'), (51, 95, 860, 142), 'EC2: launch an instance', 'below'), (_tt(C, 'e2', 0.05), _tt(C, 'e2', 0.4), (69, 205, 680, 255), 'a name', 'below'), (_tt(C, 'e2', 0.45), _end(C, 'e2'), (73, 484, 680, 597), 'the AMI (operating system)', 'above')],
               cur=[(_tt(C, 'e1'), 800, 300), (_tt(C, 'e2', 0.1), 380, 239), (_tt(C, 'e2', 0.5), 380, 540)]),
          dict(img=CAPS + 'c14_ec2type.png', t0=_tt(C, 'e3'), t1=_end(C, 'e4'),
               cam=[(_tt(C, 'e3'), 784, 389, 1.0), (_tt(C, 'e3', 0.15), 420, 150, 1.8), (_tt(C, 'e4', 0.0), 420, 520, 1.5)],
               hl=[(_tt(C, 'e3', 0.15), _tt(C, 'e3', 0.5), (69, 104, 750, 173), 't3.micro: 2 vCPU, 1 GiB', 'below'), (_tt(C, 'e3', 0.55), _end(C, 'e3'), (620, 108, 722, 126), 'free tier eligible', 'below'),
                   (_tt(C, 'e4', 0.05), _tt(C, 'e4', 0.55), (69, 447, 380, 545), 'network and subnet', 'right'), (_tt(C, 'e4', 0.6), _end(C, 'e4'), (69, 628, 680, 700), 'firewall (security group)', 'above')],
               cur=[(_tt(C, 'e3'), 800, 300), (_tt(C, 'e3', 0.2), 400, 140), (_tt(C, 'e4', 0.2), 230, 500)]),
          dict(img=CAPS + 'c15_ec2storage.png', t0=_tt(C, 'e5'), t1=_end(C, 'e6'),
               cam=[(_tt(C, 'e5'), 784, 389, 1.0), (_tt(C, 'e5', 0.2), 420, 330, 1.7), (_tt(C, 'e6', 0.1), 520, 520, 1.4)],
               hl=[(_tt(C, 'e5', 0.2), _tt(C, 'e5', 0.75), (69, 276, 610, 302), 'block storage: EBS volume, 8 GiB gp3', 'below'), (_tt(C, 'e6', 0.1), _tt(C, 'e6', 0.5), (537, 544, 995, 578), 'file storage (shared)', 'above'), (_tt(C, 'e6', 0.55), _end(C, 'e6'), (1060, 628, 1130, 660), 'Cancel: nothing created', 'above')],
               cur=[(_tt(C, 'e5'), 800, 300), (_tt(C, 'e5', 0.3), 130, 289), (_tt(C, 'e6', 0.5), 700, 560), (_tt(C, 'e6', 0.9), 1085, 644)])]
    return cap_scene(C, sh)

def s_dbase(C, D, dur):
    sh = [dict(img=CAPS + 'c16_rds.png', t0=_tt(C, 'g1'), t1=_end(C, 'g1'),
               cam=[(_tt(C, 'g1'), 784, 389, 1.0), (_tt(C, 'g1', 0.3), 784, 300, 1.35)], hl=[(_tt(C, 'g1', 0.2), _end(C, 'g1'), (69, 205, 1486, 438), 'engine: you choose, the provider runs it', 'below')]),
          dict(img=CAPS + 'c17_rds_templates.png', t0=_tt(C, 'g2', 0.45), t1=_end(C, 'g3'),
               cam=[(_tt(C, 'g2', 0.45), 784, 389, 1.0), (_tt(C, 'g3', 0.0), 784, 560, 1.45)],
               hl=[(_tt(C, 'g2', 0.5), _tt(C, 'g2', 0.95), (1148, 205, 1486, 316), 'Postgres', 'below'), (_tt(C, 'g3', 0.05), _tt(C, 'g3', 0.45), (69, 678, 533, 742), 'Production: standby in a 2nd zone', 'above'), (_tt(C, 'g3', 0.5), _end(C, 'g3'), (1022, 678, 1486, 742), 'Free tier: for learning', 'above')],
               cur=[(_tt(C, 'g2', 0.45), 900, 400), (_tt(C, 'g2', 0.6), 1159, 221), (_tt(C, 'g3', 0.1), 280, 710), (_tt(C, 'g3', 0.55), 1200, 710)], clk=[_tt(C, 'g2', 0.65)])]
    return cap_scene(C, sh)

def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('region by habit', 'distance, law, price', BAD, 'x2'), ('one zone only', 'single point of failure', WARN, 'x3'), ('left running', 'delete what you do not need', PINK, 'x4'), ('public bucket', 'keep block public access', VIO, 'x5'), ('"provider handles it"', 'data and access are yours', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    E.append(takeaway('Choose. Spread. Delete. Lock down.', 830, C['x6'] + 2.5, GOOD, 1700)); return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['f11'])]
    sk = ['IaaS', 'PaaS', 'managed', 'SaaS', 'shared responsibility', 'region', 'zone', 'compute', 'object storage', 'block storage', 'database']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['f11'] + 1.0 + i * 1.3)); x_ += b_.width + 24
    qs = [('Name the service models and an example of each.', 'f13'), ('Region or availability zone: which is bigger?', 'f14'), ('Which is a disk for a server?', 'f15')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['f16'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['f16'] + 0.2))
    E.append(El(T('MC25, objectives 1, 2 and 3', 'b', 28, TXT, maxw=960), 220, 818, C['f16'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['f17']))
    E.append(El(T('Next: lesson 197, identity and networks', 'x', 46, ACC, maxw=1700), 100, 1000, C['f18'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['f19']))
    return E
FN = dict(hook=s_hook, plan=s_plan, domain=s_domain, models=s_models, regions=s_regions, zones=s_zones, blocks=s_blocks, store=s_store, compute=s_compute, dbase=s_dbase, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), domain=('board', VIO), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
