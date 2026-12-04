import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
def _row(E, C, st, W=410, H=300, n=4, y0=330, tf=38, sf=30):
    for i, (nm, sb, col, cid) in enumerate(st): E.append(Pop(card(W, H, col, nm, [(sb, TXT)], tf, sf), 100 + (i % n) * (W + 30), y0 + (i // n) * (H + 30), C[cid]))
def _term(E, C, cid, y, col, title, lines, sf=28):
    E.append(Pop(card(1720, 96 + 40 * len(lines), col, title, [(l, c_) for l, c_ in lines], 30, sf), 100, y, C[cid]))
def _local(E, C, cid): E.append(Pop(badge('LOCAL DEMO  ·  emulator, not AWS', F('b', 30), INK, PINK, padx=24, pady=12), 100, 320, C[cid] + 0.3))
def _fix(E, C, nm, col, sym, where, cmd, c1, c2, c3, c4, sub):
    E.extend(head(nm, sub, C[c1])); E.append(ill(C[c1] + 0.2, 1400, 172))
    E.append(Pop(card(830, 250, BAD, 'Symptom', [(l, TXT) for l in sym], 38, 30), 100, 340, C[c1] + 0.5))
    E.append(Pop(card(830, 250, VIO, 'Where to look', [(l, TXT) for l in where], 38, 30), 990, 340, C[c2]))
    E.append(Pop(card(1720, 78 + 40 * len(cmd), GOOD, 'The fix (CLI, in CloudShell)', [(l, TXT) for l in cmd], 38, 26), 100, 630, C[c3]))
    E.append(takeaway('Change one thing. Then run ./check.sh', 630 + 78 + 40 * len(cmd) + 30, C[c4], WARN, 1700))
def s_hook(C, D, dur):
    E = [El(T('The mastery lab', 'x', 60), 100, 130, C['h1'])]
    for i, (n, sb, col) in enumerate([('Broken', 'five faults', BAD), ('Exposed', 'what the world can reach', WARN), ('Prove it', 'score + notes + cleanup', GOOD)]):
        E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 32), 100 + i * 590, 280, C['h2'] + i * 1.2))
    E.append(Pop(card(1710, 200, VIO, 'Domain: Cloud Networking and Security', [('Fix it, and prove that you fixed it', TXT)], 44, 34), 100, 560, C['h3'])); return E
def s_plan(C, D, dur):
    E = head('What to expect', 'The last lesson of the domain.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Find the lab', 'repository, four files', ACC, 'p2'), ('Fix five faults', 'one score: N of 5', VIO, 'p3'), ('Prove it', 'evidence and cleanup', GOOD, 'p3')]
    _row(E, C, st, 540, 290, 3, 330, 40, 28); E.append(takeaway('Status: UNVERIFIED on real AWS. Explained later.', 740, C['p4'], WARN, 1700)); return E
def s_scenario(C, D, dur):
    E = head('The five faults', 'Each one comes from a lesson in this domain.', C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172))
    st = [('1  Routing', 'no route to the gateway (L209)', ACC, 's2'), ('2  Firewall', 'SSH open to the world (L209, L212)', BAD, 's3'), ('3  Exposure', 'no Block Public Access (L212)', WARN, 's4'), ('4  Permissions', 's3:* on * (L211)', VIO, 's5'), ('5  Private access', 'no S3 gateway endpoint (L210)', PINK, 's6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 44, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 260, C[cid]))
    return E
def s_getlab(C, D, dur):
    E = head('Where to find the lab', 'One folder, four files.', C['g1']); E.append(ill(C['g1'] + 0.2, 1400, 172))
    E.append(Pop(card(1720, 150, ACC, 'Repository', [('github.com/it-waves/devops-ai   ›   branch: work   ›   academy   ›   lab   ›   lab213', TXT)], 36, 30), 100, 330, C['g2']))
    st = [('README.md', 'steps and hints', ACC, 'g3'), ('setup.sh', 'builds the broken network', WARN, 'g3'), ('check.sh', 'scores you, N of 5', GOOD, 'g3'), ('clean.sh', 'deletes everything', BAD, 'g3')]
    _row(E, C, st, 410, 210, 4, 510, 38, 28)
    E.append(Pop(card(1720, 190, VIO, 'Run it in AWS CloudShell (the terminal icon in the console)', [('curl -sO https://raw.githubusercontent.com/it-waves/devops-ai/work/academy/lab/lab213/{setup.sh,check.sh,clean.sh}', TXT), ('chmod +x setup.sh check.sh clean.sh', TXT)], 34, 24), 100, 760, C['g4']))
    E.append(takeaway('Free. No server launched. Every name starts with lab213.', 975, C['g5'], GOOD, 1700)); return E
def s_runsetup(C, D, dur):
    E = head('Run it: setup and score', 'Local demo, real scripts.', C['u1']); E.append(ill(C['u1'] + 0.2, 1400, 172)); _local(E, C, 'u1')
    _term(E, C, 'u2', 400, WARN, '$ ./setup.sh', [('created VPC, subnet, internet gateway (attached), route table (no internet route)', TXT), ('created security group lab213-web-sg: SSH open to the world', TXT), ('created bucket lab213-93868055 (Block Public Access is OFF)', TXT), ('created IAM role lab213-app (policy allows s3:* on *)', TXT)])
    _term(E, C, 'u3', 672, BAD, '$ ./check.sh', [('[FAIL] 1 route table rt-lab213-public needs 0.0.0.0/0 to the internet gateway', BAD), ('[FAIL] 2 lab213-web-sg must allow 443 and must not allow 22 from 0.0.0.0/0', BAD), ('[FAIL] 3 turn on all four Block Public Access settings for the lab213- bucket', BAD), ('[FAIL] 4 role lab213-app must allow only s3:GetObject on arn:aws:s3:::BUCKET/*', BAD), ('[FAIL] 5 vpc-lab213 needs an S3 gateway endpoint on its route table', BAD), ('RESULT: 0 of 5', WARN)])
    return E
def s_fix1(C, D, dur):
    E = []; _fix(E, C, 'Fix 1: routing', ACC, ['Subnet traffic cannot', 'reach the internet', '(it would time out)'], ['VPC > Route tables', 'rt-lab213-public > Routes', 'gateway is attached'], ['aws ec2 create-route --route-table-id RT --destination-cidr-block 0.0.0.0/0 --gateway-id IGW'], 'a1', 'a2', 'a3', 'a4', 'Gateway, attachment, default route.'); return E
def s_fix2(C, D, dur):
    E = []; _fix(E, C, 'Fix 2: firewall', BAD, ['SSH open to 0.0.0.0/0', 'no secure web rule'], ['EC2 > Security groups', 'lab213-web-sg > Inbound rules', 'read every source'], ['aws ec2 revoke-security-group-ingress --group-id SG --protocol tcp --port 22 --cidr 0.0.0.0/0', 'aws ec2 authorize-security-group-ingress --group-id SG --protocol tcp --port 443 --cidr 0.0.0.0/0'], 'b1', 'b2', 'b3', 'b4', 'Fix exactly what the goal asks.'); return E
def s_fix3(C, D, dur):
    E = []; _fix(E, C, 'Fix 3: exposure', WARN, ['Bucket has no', 'Block Public Access'], ['S3 > the lab213- bucket', 'Permissions tab', 'Block public access'], ['aws s3api put-public-access-block --bucket BUCKET --public-access-block-configuration \\', '  BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true'], 'c1', 'c2', 'c3', 'c4', 'All four settings on.'); return E
def s_fix4(C, D, dur):
    E = []; _fix(E, C, 'Fix 4: permissions', VIO, ['Role may do s3:*', 'on every resource', '(a star twice)'], ['IAM > Roles > lab213-app', 'its inline policy', 'test in the policy simulator'], ['aws iam put-role-policy --role-name lab213-app --policy-name app-access --policy-document file://policy.json', '# policy.json: Action s3:GetObject, Resource arn:aws:s3:::BUCKET/*'], 'd1', 'd2', 'd3', 'd4', 'One action, one resource.'); return E
def s_fix5(C, D, dur):
    E = []; _fix(E, C, 'Fix 5: private access', PINK, ['No gateway endpoint:', 'S3 traffic leaves', 'by the public internet'], ['VPC > Endpoints', 'type Gateway, service S3', 'attach rt-lab213-public'], ['aws ec2 create-vpc-endpoint --vpc-id VPC --service-name com.amazonaws.us-east-1.s3 --route-table-ids RT'], 'f1', 'f2', 'f3', 'f4', 'Free, and private.'); return E
def s_rerun(C, D, dur):
    E = head('Watch the score move', 'Local demo, real scripts.', C['r1']); E.append(ill(C['r1'] + 0.2, 1400, 172)); _local(E, C, 'r1')
    _term(E, C, 'r2', 400, WARN, '$ ./check.sh      (after fault 1)', [('[PASS] 1 route table sends 0.0.0.0/0 to the internet gateway     [FAIL] 2  3  4  5', TXT), ('RESULT: 1 of 5', WARN)])
    _term(E, C, 'r3', 610, VIO, '$ ./check.sh      (after faults 2, 3 and 4)', [('[PASS] 1  2  3  4      [FAIL] 5 vpc-lab213 needs an S3 gateway endpoint on its route table', TXT), ('RESULT: 4 of 5', WARN)])
    _term(E, C, 'r4', 820, GOOD, '$ ./check.sh      (after fault 5)', [('[PASS] 1  2  3  4  5 S3 gateway endpoint exists in vpc-lab213', GOOD), ('RESULT: 5 of 5', GOOD)]); return E
def s_evidence(C, D, dur):
    E = head('Mastery evidence', 'Something another person can check.', C['e1']); E.append(ill(C['e1'] + 0.2, 1400, 172))
    E.append(Pop(card(1720, 190, ACC, 'Notes: three lines for each fault', [('what was wrong   ·   how you found it   ·   how you fixed it', TXT)], 38, 32), 100, 330, C['e2']))
    st = [('Results', 'final check: 5 of 5', GOOD, 'e3'), ('Troubleshooting', 'what confused you, what cleared it', WARN, 'e4'), ('Cleanup', 'check --clean: nothing left', VIO, 'e5')]
    _row(E, C, st, 540, 250, 3, 570, 42, 28); E.append(takeaway('Results + troubleshooting + cleanup = Mastery evidence', 860, C['e5'], GOOD, 1700)); return E
def s_clean(C, D, dur):
    E = head('Cleanup', 'Delete in order, then prove it.', C['z1']); E.append(ill(C['z1'] + 0.2, 1400, 172)); _local(E, C, 'z1')
    _term(E, C, 'z1', 400, WARN, '$ ./clean.sh', [('deleted bucket lab213-93868055', TXT), ('deleted IAM role lab213-app', TXT), ('deleted security group', TXT), ('deleted internet gateway   ·   deleted route table   ·   deleted subnet', TXT), ('deleted VPC', TXT)])
    _term(E, C, 'z2', 730, GOOD, '$ ./check.sh --clean', [('Lab resources left over: 0', GOOD), ('CLEAN: nothing left.', GOOD)])
    E.append(takeaway('Whatever you create, you delete, and you prove it.', 950, C['z3'], GOOD, 1700)); return E
def s_status(C, D, dur):
    E = head('Honest lab status', 'Read this before you run the lab.', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172))
    E.append(Pop(badge('UNVERIFIED on real AWS', F('b', 40), INK, WARN, padx=30, pady=16), 100, 330, C['t1'] + 0.3))
    E.append(Pop(card(830, 300, ACC, 'What was tested', [('script logic: 0 to 5, then clean', TXT), ('on a local emulator only', TXT), ('(an emulator is not proof)', MUTED)], 38, 30), 100, 450, C['t2']))
    E.append(Pop(card(830, 300, VIO, 'What was shown for real', [('every fix, in the real console', TXT), ('lessons 209 to 212', TXT), ('CloudShell was blocked today', MUTED)], 38, 30), 990, 450, C['t3']))
    E.append(takeaway('Run it in your account. If a check disagrees with the console, trust the console.', 790, C['t4'], WARN, 1700)); return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet in this lab.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('Many changes at once', 'change one, test one', BAD, 'x2'), ('Fixing the check', 'fix the network', WARN, 'x3'), ('Opening a port to all', 'to hide the error', PINK, 'x4'), ('Wrong region', 'CloudShell region matters', VIO, 'x5'), ('Skipping check --clean', 'prove it is gone', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    return E
def s_recap(C, D, dur):
    E = [El(T('Domain summary', 'x', 72), 100, 130, C['y1'])]
    sk = ['traffic map', 'subnets', 'route tables', 'security groups', 'TLS', 'load balancing', 'private endpoints', 'least privilege', 'secrets', 'diagnose', 'exposure review', 'mastery lab']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['y1'] + 1.0 + i * 1.5)); x_ += b_.width + 24
    qs = [('Which fault was a missed improvement, not a failure?', 'y3'), ('What three things make your Mastery evidence?', 'y4'), ('Why run the check after every single change?', 'y5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['y6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['y6'] + 0.2))
    E.append(El(T('MC28 complete: all 8 objectives + mastery', 'b', 28, TXT, maxw=960), 220, 818, C['y6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['y7']))
    E.append(El(T('Next domain: Terraform', 'x', 46, ACC, maxw=1700), 100, 1000, C['y8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['y9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, scenario=s_scenario, getlab=s_getlab, runsetup=s_runsetup, fix1=s_fix1, fix2=s_fix2, fix3=s_fix3, fix4=s_fix4, fix5=s_fix5, rerun=s_rerun, evidence=s_evidence, clean=s_clean, status=s_status, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), scenario=('server', ACC), getlab=('doc', ACC), runsetup=('test', PINK), fix1=('server', ACC), fix2=('test', BAD), fix3=('doc', WARN), fix4=('doc', VIO), fix5=('server', PINK), rerun=('test', GOOD), evidence=('board', GOOD), clean=('doc', BAD), status=('doc', WARN), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
