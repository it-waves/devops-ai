import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson205/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5

def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _cap(C, img, ids, boxes, curs):
    hl = [(_tt(C, cid, 0.05), _end(C, cid), box, lab, pos) for cid, box, lab, pos in boxes]
    cur = [(_tt(C, cid, 0.3) if cid != ids[0] else _tt(C, cid), x, y) for cid, x, y in curs]
    return cap_scene(C, [dict(img=CAPS + img, t0=_tt(C, ids[0]), t1=_end(C, ids[1]), hl=hl, cur=cur)], label=RB)
def s_hook(C, D, dur):
    E = [El(T('Where it runs. Where it lives.', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Compute', 'VMs + App Service', ACC), ('Disks', 'managed + encrypted', VIO), ('Data', 'storage + backup', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 32), 100 + i * 590, 280, C['h2'] + i * 2.5))
    E.append(Pop(card(1710, 200, ACC, 'Azure', [('VM, App Service, disks, storage, backup', TXT)], 44, 32), 100, 560, C['h3'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives 3 and 4.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Part 1', 'VMs, App Service', ACC, 'p2'), ('Part 2', 'disks, storage, backup', VIO, 'p3'), ('Free', 'nothing deployed', GOOD, 'p4')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); return E
def s_vmmodel(C, D, dur):
    E = head('Virtual machines', 'Infrastructure as a service.', C['a1']); E.append(ill(C['a1'] + 0.2, 1400, 172))
    st = [('Image', 'the operating system', ACC, 'a2'), ('Size', 'CPU and memory', VIO, 'a2'), ('Disks', 'OS + data', WARN, 'a2'), ('Network', 'VNet + NSG', GOOD, 'a2')]
    _row(E, C, st); E.append(takeaway('Stop billing: Stopped (deallocated), not an OS shutdown.', 740, C['a5'], GOOD, 1700)); return E
def s_vmlive(C, D, dur):
    sh = [dict(img=CAPS + 'c1_vm.png', t0=_tt(C, 'b1'), t1=_end(C, 'b3'),
               hl=[(_tt(C, 'b2', 0.05), _end(C, 'b2'), (340, 546, 893, 629), 'subscription + resource group', 'below'), (_tt(C, 'b3', 0.05), _end(C, 'b3'), (30, 185, 985, 212), 'the tabs of the whole journey', 'below')],
               cur=[(_tt(C, 'b1'), 800, 300), (_tt(C, 'b2', 0.3), 600, 590), (_tt(C, 'b3', 0.3), 500, 198)]),
          dict(img=CAPS + 'c2_vmsize.png', t0=_tt(C, 'b4'), t1=_end(C, 'b8'),
               hl=[(_tt(C, 'b4', 0.05), _end(C, 'b4'), (340, 342, 893, 371), 'image: Ubuntu 24.04 LTS', 'below'), (_tt(C, 'b5', 0.05), _end(C, 'b5'), (340, 430, 440, 510), 'architecture: x64 or Arm64', 'right'), (_tt(C, 'b6', 0.05), _end(C, 'b6'), (340, 538, 893, 567), 'size: vCPUs, memory, price', 'below'), (_tt(C, 'b7', 0.05), _end(C, 'b7'), (340, 598, 820, 650), 'not available here: pick another', 'below')],
               cur=[(_tt(C, 'b4'), 600, 357), (_tt(C, 'b5', 0.3), 390, 495), (_tt(C, 'b6', 0.3), 600, 552), (_tt(C, 'b7', 0.3), 560, 625)])]
    return cap_scene(C, sh, label=RB)
def s_disks(C, D, dur):
    E = head('Managed disks', 'OS disk, data disks, types.', C['d1']); E.append(ill(C['d1'] + 0.2, 1400, 172))
    st = [('OS disk', 'every VM has one', ACC, 'd2'), ('Temp disk', 'fast, not safe', BAD, 'd2'), ('Data disks', 'survive restarts', GOOD, 'd3'), ('Types', 'HDD, SSD, Premium SSD', VIO, 'd4')]
    _row(E, C, st); E.append(takeaway('Encrypted at rest by default.', 740, C['d5'], GOOD, 1700)); return E
def s_disklive(C, D, dur):
    return _cap(C, 'c3_disks.png', ('e1', 'e5'), [('e2', (34, 340, 893, 390), 'OS disk, temp disk, data disks', 'below'), ('e3', (34, 365, 893, 392), 'VM size limits disk types', 'below'), ('e4', (34, 395, 893, 428), 'storage has its own charge', 'below'), ('e5', (34, 450, 893, 635), 'disk encryption at rest', 'below')],
                [('e1', 800, 300), ('e2', 450, 365), ('e3', 450, 380), ('e4', 450, 411), ('e5', 450, 540)])
def s_appsvc(C, D, dur):
    E = head('App Service', 'Platform as a service.', C['f1']); E.append(ill(C['f1'] + 0.2, 1400, 172))
    st = [('Web app', 'your application', ACC, 'f2'), ('Plan', 'region, size, price', VIO, 'f2'), ('Runtime', '.NET, Node, Python, Java', WARN, 'f3'), ('Slots', 'test, then swap', GOOD, 'f4')]
    _row(E, C, st); E.append(takeaway('Just a web app or API? App Service. Full control? A VM.', 740, C['f5'], GOOD, 1700)); return E
def s_storage(C, D, dur):
    E = head('Storage accounts', 'One account, four services.', C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172))
    st = [('Blobs', 'files and objects', ACC, 's2'), ('Files', 'shared drives', VIO, 's2'), ('Queues', 'messages', WARN, 's2'), ('Tables', 'key-value data', GOOD, 's2')]
    _row(E, C, st); E.append(takeaway('Tiers: hot, cool, archive.   Copies: LRS, ZRS, GRS, GZRS.', 740, C['s4'], GOOD, 1700)); return E
def s_backup(C, D, dur):
    E = head('Backup', 'Redundancy is not backup.', C['k1']); E.append(ill(C['k1'] + 0.2, 1400, 172))
    st = [('Vault', 'Recovery Services vault', ACC, 'k2'), ('Policy', 'how often, how long', VIO, 'k3'), ('Restore', 'test it', WARN, 'k4'), ('Copies', 'more than one place', GOOD, 'k5')]
    _row(E, C, st); E.append(takeaway('A backup you never tested is only a hope.', 740, C['k4'], GOOD, 1700)); return E
def s_stordemo(C, D, dur):
    sh = [dict(img=CAPS + 'd1_redund.png', t0=_tt(C, 't1'), t1=_end(C, 't3'),
               hl=[(_tt(C, 't2', 0.02), _tt(C, 't2', 0.3), (300, 175, 1140, 262), 'LRS: lowest cost', 'right'), (_tt(C, 't2', 0.3), _tt(C, 't2', 0.58), (300, 280, 1140, 360), 'GRS: second region', 'right'), (_tt(C, 't2', 0.58), _tt(C, 't2', 0.8), (300, 385, 1140, 462), 'ZRS: across zones', 'right'), (_tt(C, 't2', 0.8), _end(C, 't2'), (300, 488, 1140, 540), 'GZRS: both', 'right'), (_tt(C, 't3', 0.05), _end(C, 't3'), (300, 175, 1140, 262), 'our choice for a lab: LRS', 'right')],
               cur=[(_tt(C, 't1'), 800, 300), (_tt(C, 't2', 0.1), 700, 220), (_tt(C, 't2', 0.4), 700, 320), (_tt(C, 't2', 0.65), 700, 425), (_tt(C, 't2', 0.85), 700, 515), (_tt(C, 't3', 0.3), 700, 220)]),
          dict(img=CAPS + 'd2_review.png', t0=_tt(C, 't4'), t1=_end(C, 't4'),
               hl=[(_tt(C, 't4', 0.05), _tt(C, 't4', 0.35), (295, 420, 1153, 450), 'resource group + location', 'right'), (_tt(C, 't4', 0.35), _tt(C, 't4', 0.6), (295, 605, 1153, 632), 'performance: Standard', 'right'), (_tt(C, 't4', 0.6), _end(C, 't4'), (295, 641, 1153, 669), 'replication: LRS', 'right')],
               cur=[(_tt(C, 't4'), 800, 300), (_tt(C, 't4', 0.2), 700, 435), (_tt(C, 't4', 0.45), 700, 618), (_tt(C, 't4', 0.7), 700, 655), (_tt(C, 't4', 0.95), 540, 743)]),
          dict(img=CAPS + 'd3_deployed.png', t0=_tt(C, 't5'), t1=_end(C, 't5'),
               hl=[(_tt(C, 't5', 0.05), _end(C, 't5'), (355, 225, 830, 345), 'deployment complete', 'right')],
               cur=[(_tt(C, 't5'), 800, 400), (_tt(C, 't5', 0.5), 470, 300)]),
          dict(img=CAPS + 'd4_overview.png', t0=_tt(C, 't6'), t1=_end(C, 't7'),
               hl=[(_tt(C, 't6', 0.05), _tt(C, 't6', 0.4), (946, 330, 1200, 380), 'replication: LRS', 'left'), (_tt(C, 't6', 0.4), _tt(C, 't6', 0.7), (946, 393, 1200, 445), 'general purpose v2', 'left'), (_tt(C, 't6', 0.7), _end(C, 't6'), (946, 457, 1200, 510), 'provisioning: Succeeded', 'left'), (_tt(C, 't7', 0.05), _end(C, 't7'), (354, 455, 730, 510), 'subscription ID hidden here', 'right')],
               cur=[(_tt(C, 't6'), 800, 300), (_tt(C, 't6', 0.2), 1050, 355), (_tt(C, 't6', 0.5), 1050, 420), (_tt(C, 't6', 0.8), 1050, 483), (_tt(C, 't7', 0.3), 540, 483)])]
    return cap_scene(C, sh, label=RB)
def s_contdemo(C, D, dur):
    sh = [dict(img=CAPS + 'd5_newcontainer.png', t0=_tt(C, 'u1'), t1=_end(C, 'u2'),
               hl=[(_tt(C, 'u1', 0.05), _end(C, 'u1'), (20, 650, 315, 745), 'Data storage > Containers', 'right'), (_tt(C, 'u2', 0.05), _tt(C, 'u2', 0.4), (1062, 150, 1546, 210), 'container name', 'left'), (_tt(C, 'u2', 0.4), _end(C, 'u2'), (1062, 250, 1546, 285), 'private by default', 'left')],
               cur=[(_tt(C, 'u1'), 800, 300), (_tt(C, 'u1', 0.6), 170, 700), (_tt(C, 'u2', 0.2), 1300, 192), (_tt(C, 'u2', 0.7), 1300, 268)]),
          dict(img=CAPS + 'd6_containers.png', t0=_tt(C, 'u3'), t1=_end(C, 'u3'),
               hl=[(_tt(C, 'u3', 0.05), _tt(C, 'u3', 0.6), (350, 383, 1547, 423), 'demo-files: private', 'below'), (_tt(C, 'u3', 0.6), _end(C, 'u3'), (350, 342, 1547, 382), '$logs: created by Azure', 'below')],
               cur=[(_tt(C, 'u3'), 800, 300), (_tt(C, 'u3', 0.3), 700, 403), (_tt(C, 'u3', 0.7), 700, 362)]),
          dict(img=CAPS + 'd7_upload.png', t0=_tt(C, 'u4'), t1=_end(C, 'u5'),
               hl=[(_tt(C, 'u4', 0.05), _tt(C, 'u4', 0.5), (880, 155, 1533, 375), 'drop files here', 'left'), (_tt(C, 'u4', 0.5), _end(C, 'u4'), (878, 428, 1535, 458), 'choose the container', 'left'), (_tt(C, 'u5', 0.05), _end(C, 'u5'), (1100, 300, 1315, 335), 'not uploaded in this video', 'left')],
               cur=[(_tt(C, 'u4'), 800, 300), (_tt(C, 'u4', 0.3), 1200, 260), (_tt(C, 'u4', 0.7), 1200, 443), (_tt(C, 'u5', 0.3), 1200, 319)]),
          dict(img=CAPS + 'd8_tier.png', t0=_tt(C, 'u6'), t1=_end(C, 'u6'),
               hl=[(_tt(C, 'u6', 0.05), _end(C, 'u6'), (920, 185, 1525, 245), 'access tier: Hot, Cool, Archive', 'left')],
               cur=[(_tt(C, 'u6'), 800, 300), (_tt(C, 'u6', 0.3), 1200, 230)])]
    return cap_scene(C, sh, label=RB)
def s_appdemo(C, D, dur):
    sh = [dict(img=CAPS + 'd10_runtime.png', t0=_tt(C, 'g1'), t1=_end(C, 'g1'),
               hl=[(_tt(C, 'g1', 0.05), _end(C, 'g1'), (340, 125, 885, 375), 'runtime stack list', 'right')],
               cur=[(_tt(C, 'g1'), 800, 300), (_tt(C, 'g1', 0.4), 600, 260)]),
          dict(img=CAPS + 'd9_plans.png', t0=_tt(C, 'g2'), t1=_end(C, 'g2'),
               hl=[(_tt(C, 'g2', 0.05), _tt(C, 'g2', 0.4), (342, 375, 870, 432), 'Free F1: $0.00', 'right'), (_tt(C, 'g2', 0.4), _tt(C, 'g2', 0.65), (342, 433, 870, 490), 'Basic B1: about $12.41', 'right'), (_tt(C, 'g2', 0.65), _end(C, 'g2'), (342, 493, 870, 700), 'Premium: much more', 'right')],
               cur=[(_tt(C, 'g2'), 800, 300), (_tt(C, 'g2', 0.2), 600, 403), (_tt(C, 'g2', 0.5), 600, 461), (_tt(C, 'g2', 0.75), 600, 560)]),
          dict(img=CAPS + 'd11_webreview.png', t0=_tt(C, 'g3'), t1=_end(C, 'g4'),
               hl=[(_tt(C, 'g3', 0.05), _end(C, 'g3'), (338, 285, 760, 345), 'Free sku: estimated price Free', 'right'), (_tt(C, 'g4', 0.05), _end(C, 'g4'), (34, 583, 700, 700), 'group, name, publish: Code', 'right')],
               cur=[(_tt(C, 'g3'), 800, 300), (_tt(C, 'g3', 0.5), 500, 315), (_tt(C, 'g4', 0.3), 400, 620), (_tt(C, 'g4', 0.9), 75, 740)]),
          dict(img=CAPS + 'd12_webapp.png', t0=_tt(C, 'g5'), t1=_end(C, 'g6'),
               hl=[(_tt(C, 'g5', 0.05), _tt(C, 'g5', 0.4), (354, 385, 700, 435), 'status: Running', 'right'), (_tt(C, 'g5', 0.4), _end(C, 'g5'), (354, 448, 700, 495), 'West US 3, Linux', 'right'), (_tt(C, 'g6', 0.05), _tt(C, 'g6', 0.55), (946, 320, 1500, 372), 'default domain: your address', 'below'), (_tt(C, 'g6', 0.55), _end(C, 'g6'), (946, 412, 1200, 436), 'App Service plan: F1', 'below')],
               cur=[(_tt(C, 'g5'), 800, 300), (_tt(C, 'g5', 0.2), 450, 410), (_tt(C, 'g5', 0.6), 450, 470), (_tt(C, 'g6', 0.2), 1200, 360), (_tt(C, 'g6', 0.7), 1050, 424)])]
    return cap_scene(C, sh, label=RB)
def s_backupdemo(C, D, dur):
    sh = [dict(img=CAPS + 'd13_vaultform.png', t0=_tt(C, 'l1'), t1=_end(C, 'l2'),
               hl=[(_tt(C, 'l1', 0.05), _end(C, 'l1'), (24, 190, 700, 290), 'Create Recovery Services vault', 'below'), (_tt(C, 'l2', 0.05), _end(C, 'l2'), (340, 458, 885, 668), 'group, name, region', 'right')],
               cur=[(_tt(C, 'l1'), 800, 300), (_tt(C, 'l2', 0.2), 600, 474), (_tt(C, 'l2', 0.5), 600, 603), (_tt(C, 'l2', 0.8), 600, 650)]),
          dict(img=CAPS + 'd14_vaultreview.png', t0=_tt(C, 'l3'), t1=_end(C, 'l4'),
               hl=[(_tt(C, 'l3', 0.05), _end(C, 'l3'), (34, 590, 700, 648), 'backup redundancy: Geo-redundant', 'right')],
               cur=[(_tt(C, 'l3'), 800, 300), (_tt(C, 'l3', 0.5), 500, 618), (_tt(C, 'l4', 0.5), 75, 735)])]
    return cap_scene(C, sh, label=RB)
def s_cleanup(C, D, dur):
    E = head('Cleanup', 'Delete what you created.', C['m1']); E.append(ill(C['m1'] + 0.2, 1400, 172))
    st = [('Created', 'storage, web app, vault', ACC, 'm1'), ('One group', 'one delete removes all', GOOD, 'm2'), ('Stop compute', 'deallocate the VM', WARN, 'm3'), ('Check', 'disks, public IPs', VIO, 'm3')]
    _row(E, C, st); E.append(takeaway('Delete the resource group when the lab is over.', 740, C['m2'] + 1.0, GOOD, 1700)); return E
def s_cleandemo(C, D, dur):
    sh = [dict(img=CAPS + 'd15_rgcontents.png', t0=_tt(C, 'n1'), t1=_end(C, 'n1'),
               hl=[(_tt(C, 'n1', 0.1), _end(C, 'n1'), (775, 520, 1497, 725), 'four resources in the group', 'left')],
               cur=[(_tt(C, 'n1'), 800, 300), (_tt(C, 'n1', 0.3), 1000, 550), (_tt(C, 'n1', 0.6), 1000, 660)]),
          dict(img=CAPS + 'd16_deletepane.png', t0=_tt(C, 'n2'), t1=_end(C, 'n2'),
               hl=[(_tt(C, 'n2', 0.1), _end(C, 'n2'), (546, 385, 1547, 578), 'everything that will be deleted', 'above')],
               cur=[(_tt(C, 'n2'), 800, 300), (_tt(C, 'n2', 0.4), 900, 480)]),
          dict(img=CAPS + 'd17_deletetyped.png', t0=_tt(C, 'n3'), t1=_end(C, 'n3'),
               hl=[(_tt(C, 'n3', 0.1), _end(C, 'n3'), (546, 635, 1547, 700), 'type the group name to confirm', 'above')],
               cur=[(_tt(C, 'n3'), 800, 300), (_tt(C, 'n3', 0.5), 900, 680)]),
          dict(img=CAPS + 'd18_deleteconfirm.png', t0=_tt(C, 'n4'), t1=_end(C, 'n4'),
               hl=[(_tt(C, 'n4', 0.1), _end(C, 'n4'), (838, 320, 1255, 585), 'permanent: cannot be undone', 'left')],
               cur=[(_tt(C, 'n4'), 800, 300), (_tt(C, 'n4', 0.6), 1028, 538)]),
          dict(img=CAPS + 'd19_rgdeleted.png', t0=_tt(C, 'n5'), t1=_end(C, 'n6'),
               hl=[(_tt(C, 'n5', 0.1), _end(C, 'n5'), (24, 305, 1546, 365), 'only the pre-existing group remains', 'below'), (_tt(C, 'n6', 0.1), _end(C, 'n6'), (24, 700, 400, 760), 'check after every lab', 'right')],
               cur=[(_tt(C, 'n5'), 800, 300), (_tt(C, 'n5', 0.5), 400, 335), (_tt(C, 'n6', 0.5), 200, 735)])]
    return cap_scene(C, sh, label=RB)
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('OS shutdown', 'compute still billed', BAD, 'x2'), ('Temp disk', 'not for important data', WARN, 'x3'), ('Password for SSH', 'use a key', PINK, 'x4'), ('GRS for a lab', 'paying for extra copies', VIO, 'x5'), ('No restore test', 'a hope, not a backup', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['VM', 'deallocate', 'App Service plan', 'managed disks', 'SSD', 'storage account', 'blob tiers', 'redundancy', 'vault', 'test a restore']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.6)); x_ += b_.width + 24
    qs = [('Which state stops VM compute charges?', 'y3'), ('What does the App Service plan decide?', 'y4'), ('Which redundancy copies data to a second region?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC27 objectives 3 and 4', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next: ingress, DNS, TLS, ACR', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, vmmodel=s_vmmodel, vmlive=s_vmlive, disks=s_disks, disklive=s_disklive, storage=s_storage, stordemo=s_stordemo, contdemo=s_contdemo, appsvc=s_appsvc, appdemo=s_appdemo, backup=s_backup, backupdemo=s_backupdemo, cleanup=s_cleanup, cleandemo=s_cleandemo, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), vmmodel=('gear', VIO), disks=('steps', GOOD), appsvc=('link', ACC), storage=('board', WARN), backup=('tag', GOOD), cleanup=('steps', VIO), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
