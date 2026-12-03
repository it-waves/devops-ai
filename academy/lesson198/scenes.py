import sys as _s; _s.path.insert(0, '/home/claude/academy/common')
from capkit import cap_scene
CAPS = '/home/claude/academy/lesson198/caps/'
def _tt(C, cid, f=0.0): return C[cid] + f * (C[cid + '.e'] - C[cid])
def _end(C, cid): return C[cid + '.e'] + 0.5

def s_hook(C, D, dur):
    E = [El(T('Why did the bill arrive?', 'x', 60), 100, 130, C['h1'])]
    E.append(Pop(glyph('server', 110, BAD, True), 1620, 120, C['h1'] + 0.3))
    E.append(Pop(card(820, 220, BAD, 'Forgotten server', [('running all month, doing nothing', TXT), ('an idle server still costs', TXT)], 44, 32), 100, 330, C['h1'] + 1.5))
    E.append(Pop(card(820, 220, GOOD, 'Preventable', [('see the cost before you build', TXT), ('label, watch, and clean up', TXT)], 44, 32), 990, 330, C['h2']))
    E.append(Pop(card(1710, 190, ACC, 'Today', [('calculator  ·  free tier  ·  tags  ·  budgets  ·  cleanup', TXT)], 44, 32), 100, 610, C['h3']))
    E.append(Pop(card(1710, 140, VIO, 'Mastery lab', [('a scenario you can run, check, and score', TXT)], 40, 32), 100, 830, C['h4']))
    return E
def s_plan(C, D, dur):
    E = head('What to expect', 'Objectives 6, 7 and 8.', C['p1']); E.append(ill(C['p1'] + 0.2, 1400, 172))
    st = [('Control cost', 'calculator, free tier, tags, budgets', ACC, 'p2'), ('Choose a service', 'match the need to the category', VIO, 'p3'), ('Mastery lab', 'run, check, score, clean', GOOD, 'p4')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 290, col, n, [(sb, TXT)], 40, 28), 100 + i * 590, 330, C[cid]))
    E.append(takeaway('Real pages. Lab resources deleted at the end.', 700, C['p4'] + 1.0, GOOD, 1700)); return E
def s_cost(C, D, dur):
    E = head('Where the money goes', 'Four meters.', C['c1']); E.append(ill(C['c1'] + 0.2, 1400, 172))
    st = [('Compute', 'per hour running', 'idle still costs', ACC, 'c2'), ('Storage', 'per GB per month', 'even if unread', VIO, 'c3'), ('Transfer', 'out to the internet', 'in is usually free', WARN, 'c4'), ('Requests', 'per call', 'tiny, then large', PINK, 'c5')]
    for i, (n, a_, b_, col, cid) in enumerate(st): E.append(Pop(card(410, 330, col, n, [(a_, TXT), (b_, TXT)], 44, 30), 100 + i * 440, 330, C[cid]))
    E.append(takeaway('Before you build: how long, how much, how far, how often?', 740, C['c6'] + 1.0, GOOD, 1700)); return E

def s_calc(C, D, dur):
    sh = [dict(img=CAPS + 'k01_calc_home.png', t0=_tt(C, 'a1'), t1=_end(C, 'a2'),
               hl=[(_tt(C, 'a1', 0.3), _end(C, 'a1'), (266, 90, 655, 130), 'AWS Pricing Calculator', 'right'), (_tt(C, 'a2', 0.1), _end(C, 'a2'), (1062, 365, 1183, 391), 'Create estimate', 'left')],
               cur=[(_tt(C, 'a1'), 800, 400), (_tt(C, 'a1', 0.4), 500, 160), (_tt(C, 'a2', 0.3), 1120, 378)], clk=[_tt(C, 'a2', 0.8)]),
          dict(img=CAPS + 'k02_calc_ec2.png', t0=_tt(C, 'a3'), t1=_end(C, 'a4'),
               hl=[(_tt(C, 'a3', 0.05), _tt(C, 'a3', 0.4), (893, 201, 1490, 228), 'region', 'below'), (_tt(C, 'a3', 0.4), _tt(C, 'a3', 0.7), (295, 429, 1474, 453), 'operating system', 'below'), (_tt(C, 'a3', 0.7), _end(C, 'a3'), (295, 578, 1474, 603), 'number of instances', 'above'),
                   (_tt(C, 'a4', 0.1), _end(C, 'a4'), (30, 660, 200, 696), 'monthly cost: 1.53 USD', 'above')],
               cur=[(_tt(C, 'a3'), 800, 300), (_tt(C, 'a3', 0.2), 1100, 214), (_tt(C, 'a3', 0.5), 700, 441), (_tt(C, 'a3', 0.8), 700, 590), (_tt(C, 'a4', 0.3), 110, 684)]),
          dict(img=CAPS + 'k03_calc_types.png', t0=_tt(C, 'a5'), t1=_end(C, 'a6'),
               hl=[(_tt(C, 'a5', 0.05), _tt(C, 'a5', 0.5), (1020, 436, 1200, 458), 'price per hour', 'above'), (_tt(C, 'a5', 0.5), _end(C, 'a5'), (295, 482, 1474, 512), 't4g.nano: 0.0042', 'below'),
                   (_tt(C, 'a6', 0.1), _end(C, 'a6'), (311, 282, 1458, 330), 'change a choice, the price moves', 'below')],
               cur=[(_tt(C, 'a5'), 800, 300), (_tt(C, 'a5', 0.3), 1100, 446), (_tt(C, 'a5', 0.6), 700, 497), (_tt(C, 'a6', 0.3), 800, 305)])]
    return cap_scene(C, sh)
def s_free(C, D, dur):
    sh = [dict(img=CAPS + 'k04_freetier.png', t0=_tt(C, 'f1'), t1=_end(C, 'f4'),
               hl=[(_tt(C, 'f2', 0.05), _end(C, 'f2'), (25, 640, 235, 658), 'Free Tier', 'right'), (_tt(C, 'f3', 0.05), _end(C, 'f3'), (290, 218, 1230, 262), 'offers in use, none at the limit', 'below'),
                   (_tt(C, 'f4', 0.05), _tt(C, 'f4', 0.5), (535, 400, 785, 640), 'free limit', 'below'), (_tt(C, 'f4', 0.5), _end(C, 'f4'), (790, 400, 1120, 640), 'usage and forecast', 'below')],
               cur=[(_tt(C, 'f1'), 800, 300), (_tt(C, 'f2', 0.3), 130, 649), (_tt(C, 'f3', 0.3), 600, 240), (_tt(C, 'f4', 0.2), 660, 470), (_tt(C, 'f4', 0.6), 900, 470)])]
    return cap_scene(C, sh)
def s_tags(C, D, dur):
    E = head('Tags', 'A label: key and value.', C['t1']); E.append(ill(C['t1'] + 0.2, 1400, 172))
    st = [('Project', 'shop', ACC), ('Owner', 'sam', VIO), ('Environment', 'dev', GOOD)]
    for i, (k, v, col) in enumerate(st): E.append(Pop(card(540, 200, col, k, [('= ' + v, TXT)], 46, 40), 100 + i * 590, 330, C['t2'] + i * 0.8))
    E.append(Pop(card(840, 250, WARN, 'Why', [('group the bill by project, owner, environment', TXT), ('whose cost is this?', TXT)], 42, 30), 100, 590, C['t3']))
    E.append(Pop(card(840, 250, PINK, 'Cleanup', [('list every resource tagged dev', TXT), ('review, then delete together', TXT)], 42, 30), 980, 590, C['t4']))
    E.append(takeaway('Same keys, same spelling. Owner and owner are two tags.', 900, C['t5'] + 0.5, BAD, 1700)); return E
def s_budgets(C, D, dur):
    sh = [dict(img=CAPS + 'k06_budgets.png', t0=_tt(C, 'b1'), t1=_end(C, 'b3'),
               hl=[(_tt(C, 'b2', 0.05), _end(C, 'b2'), (293, 395, 1545, 425), 'a zero spend budget', 'below'), (_tt(C, 'b3', 0.1), _end(C, 'b3'), (1424, 288, 1530, 314), 'Create budget', 'left')],
               cur=[(_tt(C, 'b1'), 800, 300), (_tt(C, 'b2', 0.3), 420, 410), (_tt(C, 'b3', 0.4), 1477, 301)], clk=[_tt(C, 'b3', 0.85)]),
          dict(img=CAPS + 'k05_budget_create.png', t0=_tt(C, 'b4'), t1=_end(C, 'b5'),
               hl=[(_tt(C, 'b4', 0.05), _tt(C, 'b4', 0.45), (1106, 550, 1487, 618), 'zero spend: any cost', 'above'), (_tt(C, 'b4', 0.45), _end(C, 'b4'), (323, 627, 704, 695), 'monthly: your amount', 'above'),
                   (_tt(C, 'b5', 0.1), _end(C, 'b5'), (50, 160, 600, 205), 'it only warns, you act', 'below')],
               cur=[(_tt(C, 'b4'), 800, 300), (_tt(C, 'b4', 0.3), 1300, 584), (_tt(C, 'b4', 0.7), 500, 660), (_tt(C, 'b5', 0.3), 800, 400)])]
    return cap_scene(C, sh)
def s_clean(C, D, dur):
    E = head('Cleanup', 'Know what keeps charging.', C['u1']); E.append(ill(C['u1'] + 0.2, 1400, 172))
    st = [('Servers', 'stop or terminate', ACC, 'u2'), ('Leftover storage', 'volumes, snapshots, images', VIO, 'u2'), ('Hourly services', 'load balancer, nat gateway, database', WARN, 'u3'), ('Forgotten access', 'open rules, demo users', BAD, 'u4')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(820, 200, col, n, [(sb, TXT)], 42, 30), 100 + (i % 2) * 890, 330 + (i // 2) * 230, C[cid] + (0.8 if i == 1 else 0)))
    E.append(takeaway('List by tag. Delete. Check again: nothing left.', 830, C['u5'] + 0.5, GOOD, 1700)); return E
def s_choose(C, D, dur):
    E = head('Choosing a service', 'Match the need to the category.', C['s1']); E.append(ill(C['s1'] + 0.2, 1400, 172))
    st = [('Run my own code', 'virtual server: EC2', ACC, 's2'), ('Store files cheaply', 'object storage: S3', VIO, 's3'), ('Tables, no patching', 'managed database', GOOD, 's4'), ('Runs only on events', 'serverless function', WARN, 's5'), ('Who may do what', 'IAM', PINK, 's6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 230, col, n, [(sb, TXT)], 38, 32), 100 + (i % 3) * 590, 330 + (i // 3) * 260, C[cid]))
    return E
def s_lab(C, D, dur):
    E = head('Mastery lab', 'Run it. Check it. Clean it.', C['l1']); E.append(ill(C['l1'] + 0.2, 1400, 172))
    E.append(Pop(card(820, 190, ACC, 'Where', [('github.com/it-waves/devops-ai', TXT), ('academy / lab / lab198', TXT)], 40, 34), 100, 330, C['l2']))
    E.append(Pop(card(820, 275, VIO, 'Files', [('setup.sh   creates the starting mess', TXT), ('check.sh   scores you, N of 5', TXT), ('clean.sh   removes everything', TXT), ('README.md  the steps', TXT)], 40, 30), 100, 550, C['l3']))
    E.append(Pop(card(820, 190, WARN, 'Your five fixes', [('tags · public block · open SSH', TXT), ('read-only user · budget lab198-budget', TXT)], 40, 28), 100, 850, C['l5']))
    E.append(Pop(card(860, 330, BAD, './check.sh  (fresh)', [('[FAIL] 1 bucket needs the tags', BAD), ('[PASS] 2 bucket blocks public access', GOOD), ('[FAIL] 3 SSH open to 0.0.0.0/0', BAD), ('[FAIL] 4 user not read-only', BAD), ('[FAIL] 5 no budget', BAD), ('RESULT: 1 of 5', WARN)], 38, 26), 960, 330, C['l4'] + 1.0))
    E.append(Pop(card(860, 150, GOOD, './check.sh  (after fixes)', [('RESULT: 5 of 5', GOOD)], 38, 40), 960, 690, C['l6']))
    E.append(Pop(card(860, 190, GOOD, './clean.sh  then  ./check.sh --clean', [('Lab resources left over: 0', GOOD), ('CLEAN: nothing left to bill.', TXT)], 36, 32), 960, 860, C['l7']))
    return E
def s_mist(C, D, dur):
    E = head('Beginner mistakes', 'Five you will meet.', C['x1']); E.append(ill(C['x1'] + 0.2, 1400, 172))
    st = [('no price check', 'use the calculator', BAD, 'x2'), ('left running', 'stop or delete', WARN, 'x3'), ('no tags', 'label everything', PINK, 'x4'), ('no budget', 'set the alarm early', VIO, 'x5'), ('free is unlimited', 'check Free Tier', ACC, 'x6')]
    for i, (n, sb, col, cid) in enumerate(st): E.append(Pop(card(540, 200, col, n, [(sb, TXT)], 34, 28), 100 + (i % 3) * 590, 330 + (i // 3) * 230, C[cid]))
    E.append(takeaway('Estimate. Tag. Watch. Clean.', 830, C['x6'] + 2.5, GOOD, 1700)); return E
def s_recap(C, D, dur):
    E = [El(T('Summary', 'x', 72), 100, 130, C['r1'])]
    sk = ['compute', 'storage', 'transfer', 'requests', 'pricing calculator', 'free tier', 'tags', 'budget', 'cleanup', 'choose by need']
    x_ = 100; y_ = 240
    for i, t_ in enumerate(sk):
        b_ = badge(t_, F('b', 30), INK, [ACC, BAD, WARN, VIO, PINK, GOOD][i % 6], padx=22, pady=12)
        if x_ + b_.width > 1800: x_ = 100; y_ += 70
        E.append(Pop(b_, x_, y_, C['r1'] + 1.0 + i * 1.2)); x_ += b_.width + 24
    qs = [('Two things that keep charging if forgotten?', 'r3'), ('Why use tags?', 'r4'), ('Does a budget stop spending?', 'r5')]
    for i, (q, cid) in enumerate(qs):
        E.append(Pop(card(1100, 90, [ACC, VIO, GOOD][i], f'{i + 1}', [], 36), 100, 430 + i * 110, C[cid])); E.append(El(T(q, 'm', 30, maxw=930), 190, 462 + i * 110, C[cid] + 0.1, anim='fade'))
    E.append(Pop(card(1100, 100, GOOD, '', [], 4), 100, 780, C['r6'])); E.append(Pop(icon('check', 56, TXT, GOOD), 130, 802, C['r6'] + 0.2))
    E.append(El(T('MC25, objectives 6, 7 and 8: domain complete', 'b', 28, TXT, maxw=960), 220, 818, C['r6'] + 0.3, anim='wipe', d=1.6))
    pb = badge('PAUSE  ·  answer aloud', F('b', 34), INK, PINK, padx=26, pady=14); E.append(Pop(pb, 100, 910, C['r7']))
    E.append(El(T('Next: AWS Cloud Engineering', 'x', 46, ACC, maxw=1700), 100, 1000, C['r8'])); E.append(Pop(badge('LIKE  ·  SHARE  ·  SUBSCRIBE', F('b', 34), INK, GOOD, padx=26, pady=14), 1300, 910, C['r9']))
    return E
FN = dict(hook=s_hook, plan=s_plan, cost=s_cost, calc=s_calc, free=s_free, tags=s_tags, budgets=s_budgets, clean=s_clean, choose=s_choose, lab=s_lab, mist=s_mist, recap=s_recap)
_GL = dict(plan=('board', ACC), cost=('tag', ACC), tags=('tag', VIO), clean=('gear', GOOD), choose=('swap', VIO), lab=('test', GOOD), mist=('test', BAD))
def _wrap(name, fn):
    first = dict(SCENES)[name][0][0]
    def w(C, D, dur):
        E = fn(C, D, dur); g, col = _GL[name]; E.append(Pop(glyph(g, 120, col, True), 1230, 105, C[first] + 0.3)); return E
    return w
for _n in _GL: FN[_n] = _wrap(_n, FN[_n])
