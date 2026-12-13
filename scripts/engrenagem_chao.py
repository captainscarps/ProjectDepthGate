"""Chão desenhado (sem pacote externo) no estilo das cenas da Cidade das Engrenagens: calçamento de pedras arredondadas
em fileiras, rejunte escuro com musgo, e grama com tufos e florinhas. Desenha em meia resolução e amplia 2× (o pixel das
cenas tem ~2 px)."""
import random, numpy as np, cv2
from PIL import Image

PED = np.array([(112, 84, 78), (132, 98, 86), (152, 112, 96), (170, 126, 106), (188, 140, 116), (204, 154, 126)], np.float32)
PED = (PED * .6 + PED.mean(1, keepdims=True) * .4 + np.array([0, 0, 8])) * .9
REJ = np.array((58, 40, 38), np.float32)
GRA = np.array([(22, 50, 36), (40, 74, 42), (60, 96, 44), (82, 116, 48), (104, 136, 54), (124, 152, 64)], np.float32)
FLOR = [(236, 214, 92), (240, 236, 220), (226, 120, 140)]


def pedras(w, h, seed):
    """calçamento: w, h em px finais"""
    r = random.Random(seed); hw, hh = w // 2 + 2, h // 2 + 2
    img = np.zeros((hh, hw, 3), np.float32); img[:] = REJ
    y = -r.randint(0, 6)
    while y < hh:
        rh = r.randint(6, 8); x = -r.randint(0, 12)
        while x < hw:
            sw = r.randint(7, 12)
            x0, y0, x1, y1 = x + 1, y + 1, x + sw - 1, y + rh - 1
            k = min(5, max(0, int(r.gauss(2.6, 1.1)))); base = PED[k] * r.uniform(.93, 1.06) + np.array([r.uniform(-6, 6), 0, r.uniform(-6, 6)])
            st = np.zeros((hh, hw), np.uint8)
            cv2.rectangle(st, (x0 + 1, y0), (x1 - 1, y1), 1, -1); cv2.rectangle(st, (x0, y0 + 1), (x1, y1 - 1), 1, -1)
            m = st > 0; img[m] = base
            # luz em cima/esquerda, sombra embaixo/direita
            ys, xs = np.nonzero(m)
            if len(ys):
                top = ys <= y0 + 1; img[ys[top], xs[top]] = np.minimum(255, base * 1.16)
                left = (xs <= x0) & ~top; img[ys[left], xs[left]] = np.minimum(255, base * 1.08)
                bot = ys >= y1 - 1; img[ys[bot], xs[bot]] = base * .74
                rt = (xs >= x1) & ~bot; img[ys[rt], xs[rt]] = base * .82
                if r.random() < .25:                                   # mancha / rachadura
                    px_, py_ = r.randint(x0 + 2, max(x0 + 2, x1 - 3)), r.randint(y0 + 2, max(y0 + 2, y1 - 3))
                    if 0 <= py_ < hh and 0 <= px_ < hw: img[py_, px_] = base * .8
            x += sw
        y += rh
    # musgo no rejunte
    rej = (np.abs(img - REJ).sum(-1) < 1)
    ys, xs = np.nonzero(rej)
    for i in r.sample(range(len(ys)), min(len(ys), hw * hh // 40)):
        img[ys[i], xs[i]] = GRA[r.randint(2, 4)]
    # sujeira em manchas grandes
    n = cv2.GaussianBlur(np.random.RandomState(seed).rand(hh // 8 + 2, hw // 8 + 2).astype(np.float32), (3, 3), 0)
    n = cv2.resize(n, (hw, hh), interpolation=cv2.INTER_CUBIC)
    img *= (.86 + .2 * n)[..., None]
    out = cv2.resize(img.clip(0, 255).astype(np.uint8), (hw * 2, hh * 2), interpolation=cv2.INTER_NEAREST)[:h, :w]
    return out


def grama(w, h, seed):
    r = random.Random(seed); rs = np.random.RandomState(seed); hw, hh = w // 2 + 2, h // 2 + 2
    n = sum(cv2.resize(rs.rand(hh // c + 2, hw // c + 2).astype(np.float32), (hw, hh), interpolation=cv2.INTER_CUBIC) * a for c, a in ((14, .55), (5, .3), (2, .15)))
    n = (n - n.min()) / (np.ptp(n) + 1e-6)
    k = np.clip((n * 3.4 + 1.2 + rs.rand(hh, hw) * .9).astype(int), 0, 5)
    img = GRA[np.clip(k, 1, 4)].copy()
    for _ in range(hw * hh // 22):                                      # tufos
        x, y = r.randrange(hw), r.randrange(1, hh)
        c = GRA[5] if r.random() < .6 else GRA[4]
        img[y, x] = c; img[y - 1, x] = c * .95
        if x + 1 < hw: img[y, x + 1] = GRA[1]
    for _ in range(hw * hh // 900):                                     # florinhas
        x, y = r.randrange(1, hw - 1), r.randrange(1, hh - 1); c = r.choice(FLOR)
        img[y, x] = c; img[y - 1, x] = img[y + 1, x] = img[y, x - 1] = img[y, x + 1] = np.array(c) * .8
    return cv2.resize(img.clip(0, 255).astype(np.uint8), (hw * 2, hh * 2), interpolation=cv2.INTER_NEAREST)[:h, :w]


def misturar(ped, gra, mask_ped, seed):
    """mask_ped: float 0..1 em px finais (1 = calçada). Borda irregular, contorno escuro e tufos de grama por cima."""
    rs = np.random.RandomState(seed); h, w = mask_ped.shape
    nz = cv2.resize(rs.rand(h // 12 + 2, w // 12 + 2).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    m = cv2.GaussianBlur(mask_ped.astype(np.float32), (0, 0), 9) + (nz - .5) * .45
    m = (m > .5).astype(np.uint8)
    m2 = cv2.resize(cv2.resize(m, (w // 2, h // 2), interpolation=cv2.INTER_NEAREST), (w, h), interpolation=cv2.INTER_NEAREST)
    out = np.where(m2[..., None] > 0, ped, gra).astype(np.float32)
    ed = cv2.dilate(m2, np.ones((5, 5), np.uint8)) - m2                     # sombra da grama sobre a pedra
    out[ed > 0] *= .62
    return out.clip(0, 255).astype(np.uint8)
