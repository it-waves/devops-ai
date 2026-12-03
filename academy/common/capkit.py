"""Capture player: animated walk-through of real console screenshots (pan/zoom camera, light 10% dim highlight, labels, cursor, click ripple).
usage in a lesson's scenes.py:  E += cap_scene(C, [shot, ...])  where
shot = dict(img=path, t0=, t1=, cam=[(t, cx, cy, zoom)], hl=[(t0, t1, (x0,y0,x1,y1), label, pos)], cur=[(t, x, y)], clk=[t])
coordinates are in source-screenshot pixels (1568x778)."""
import sys, math
sys.path.insert(0, '/home/claude/academy/common')
from kit import *
import numpy as np, cv2
from PIL import Image, ImageDraw

AX, AY, AW, AH = 60, 126, 1800, 893
SW_, SH_ = 1568, 778
_IMG = {}
def _load(p):
    if p not in _IMG: _IMG[p] = np.asarray(Image.open(p).convert('RGB'))
    return _IMG[p]
def _e(p): p = max(0.0, min(1.0, p)); return p * p * (3 - 2 * p)
def _interp(kf, t):
    if t <= kf[0][0]: return kf[0][1:]
    for a, b in zip(kf, kf[1:]):
        if a[0] <= t <= b[0]:
            p = _e((t - a[0]) / max(1e-6, b[0] - a[0])); return tuple(x + (y - x) * p for x, y in zip(a[1:], b[1:]))
    return kf[-1][1:]
_LAB = {}
def _label(text):
    if text not in _LAB: _LAB[text] = badge(text, F('b', 30), INK, EN.ACC, padx=18, pady=9, r=14)
    return _LAB[text]
_ARROW = [(0, 0), (0, 26), (7, 20), (12, 32), (17, 30), (12, 19), (21, 19)]

def _render(sh, t):
    cx, cy, z = _interp(sh['cam'], t) if sh.get('cam') else (SW_ / 2, SH_ / 2, 1.0)
    vw, vh = SW_ / z, SH_ / z
    x0 = min(max(cx - vw / 2, 0), SW_ - vw); y0 = min(max(cy - vh / 2, 0), SH_ - vh); s = AW / vw
    M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
    out = cv2.warpAffine(_load(sh['img']), M, (AW, AH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    P = lambda x, y: ((x - x0) * s, (y - y0) * s)
    act = []
    for (a, b, box, label, pos) in sh.get('hl', []):
        al = min(1.0, (t - a) / 0.3, (b + 0.3 - t) / 0.3)
        if al > 0: act.append((al, box, label, pos))
    if act:
        mi = np.zeros((AH, AW), np.float32)
        for al, box, _, _ in act:
            (xa, ya), (xb, yb) = P(box[0], box[1]), P(box[2], box[3]); cv2.rectangle(mi, (int(xa) - 7, int(ya) - 7), (int(xb) + 7, int(yb) + 7), float(al), -1)
        mi = cv2.GaussianBlur(mi, (0, 0), 3)
        out = out * (1 - 0.10 * max(a for a, _, _, _ in act) * (1 - np.clip(mi, 0, 1)))[..., None]
    im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(im)
    for al, box, label, pos in act:
        (xa, ya), (xb, yb) = P(box[0], box[1]), P(box[2], box[3]); col = tuple(EN.ACC[:3]) + (int(255 * al),)
        pad = 6; pulse = 1 + 0.5 * math.sin(t * 5)
        d.rounded_rectangle([xa - pad - pulse, ya - pad - pulse, xb + pad + pulse, yb + pad + pulse], radius=10, outline=col, width=5)
        if label:
            lb = _label(label); lw, lh = lb.size
            if pos == 'below': lx, ly = xa, yb + 14
            elif pos == 'right': lx, ly = xb + 16, (ya + yb) / 2 - lh / 2
            elif pos == 'left': lx, ly = xa - lw - 16, (ya + yb) / 2 - lh / 2
            else: lx, ly = xa, ya - lh - 14
            if ly < 6: ly = yb + 14
            lx = max(8, min(AW - lw - 8, lx)); ly = max(6, min(AH - lh - 6, ly))
            if al < 1: lb = Image.blend(Image.new('RGBA', lb.size, (0, 0, 0, 0)), lb, float(al))
            im.alpha_composite(lb, (int(lx), int(ly)))
    for ct in sh.get('clk', []):
        q = t - ct
        if 0 <= q < 0.6 and sh.get('cur'):
            cxy = _interp([(a, x, y) for a, x, y in sh['cur']], ct); px, py = P(*cxy); r = 10 + 60 * _e(q / 0.6); a = int(220 * (1 - q / 0.6))
            d.ellipse([px - r, py - r, px + r, py + r], outline=(255, 214, 90, a), width=5)
    if sh.get('cur'):
        x, y = P(*_interp(sh['cur'], t)); pts = [(x + 1.25 * u, y + 1.25 * v) for u, v in _ARROW]
        d.polygon([(px_ + 2, py_ + 3) for px_, py_ in pts], fill=(0, 0, 0, 90)); d.polygon(pts, fill=(255, 255, 255, 255), outline=(10, 10, 10, 255))
    return im

def _auto_cam(sh):
    kf = [(sh['t0'], SW_ / 2, SH_ / 2, 1.0)]
    for (a, b, box, label, pos) in sorted(sh.get('hl', []), key=lambda h: h[0]):
        bw, bh = max(60, box[2] - box[0]), max(30, box[3] - box[1]); z = max(1.0, min(1.6, 0.58 * SW_ / bw, 0.62 * SH_ / bh))
        cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
        if label and pos == 'below': cy += 18
        if kf[-1][0] < a - 1.0: kf.append((a - 1.0, *kf[-1][1:]))
        kf.append((max(kf[-1][0] + 0.05, a - 0.15), cx, cy, z))
    return kf
def cap_scene(C, shots, label='REAL CAPTURE  ·  AWS console  ·  account details hidden', t_end=None):
    shots = sorted(shots, key=lambda s: s['t0']); first = shots[0]['t0']; FADE = 0.4
    for sh in shots:
        if not sh.get('manual'): sh['cam'] = _auto_cam(sh)
    def keyfn(t): return None if t < first else round(t, 3)
    def fn(base, t, k):
        i = max(j for j, s in enumerate(shots) if s['t0'] <= t); cur = shots[i]; im = _render(cur, t)
        if i > 0 and t < cur['t0'] + FADE:
            prev = _render(shots[i - 1], t); p = _e((t - cur['t0']) / FADE); im = Image.blend(prev, im, p)
        a = min(1.0, (t - first) / 0.45)
        sh_ = Image.new('RGBA', (AW + 28, AH + 28), (0, 0, 0, 0)); ImageDraw.Draw(sh_).rounded_rectangle([0, 0, AW + 27, AH + 27], radius=18, fill=(10, 26, 30, int(235 * a)), outline=(70, 130, 130, int(255 * a)), width=2)
        base.alpha_composite(sh_, (AX - 14, AY - 14))
        if a < 1: im = Image.blend(Image.new('RGBA', im.size, (10, 26, 30, 255)), im, a)
        base.alpha_composite(im, (AX, AY))
    return [Dyn(keyfn, fn), real(first, label, 60, 74)]
