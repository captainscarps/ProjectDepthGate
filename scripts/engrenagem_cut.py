"""Recorta as peças das folhas de sprites do cenário Steampunk (scripts/art-src/engrenagem/folha-*.png).
As folhas têm fundo branco/cinza claro com alfa irregular: o fundo é o que liga à borda e é quase branco.
peca(folha, i) → RGBA recortado (i = índice da caixa, em ordem de varredura de componentes)."""
import os, numpy as np, cv2
from PIL import Image
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art-src", "engrenagem")
FOLHAS = {"A": "folha-cidade.png", "B": "folha-fabrica.png", "C": "folha-dentro.png"}
_cache = {}

def _prep(k):
    if k in _cache: return _cache[k]
    a = np.array(Image.open(os.path.join(A, FOLHAS[k])).convert("RGBA")).astype(np.float32)
    al = a[..., 3:4] / 255.
    if k == "C": rgb = a[..., :3] * (al > .55) + 246 * (al <= .55)
    else: rgb = a[..., :3] * al + 255 * (1 - al)
    rgb = rgb.astype(np.uint8); L = rgb.astype(int)
    d = np.abs(L - np.array([244, 242, 240])).max(-1); sat = L.max(-1) - L.min(-1)
    fg = ((d > 28) | (sat > 22)).astype(np.uint8); bg = 1 - fg
    n, lab = cv2.connectedComponents(bg, connectivity=4)
    border = np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])
    mask = (~(np.isin(lab, border) & (bg > 0))).astype(np.uint8)
    # buracos de fundo presos dentro das peças (entre canos, sob a máquina): brancos grandes também saem
    nb, lb, sb, _ = cv2.connectedComponentsWithStats(((d < 34) & (sat < 16) & (mask > 0)).astype(np.uint8), connectivity=4)
    for j in range(1, nb):
        if sb[j, 4] >= 60: mask[lb == j] = 0
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n2, lab2, st, _ = cv2.connectedComponentsWithStats(mask, 8)
    boxes = [(int(x), int(y), int(w), int(h), i) for i, (x, y, w, h, ar) in enumerate(st) if i > 0 and ar >= 120]
    _cache[k] = (rgb, mask, lab2, boxes); return _cache[k]

def peca(k, i, so_componente=False, box=None):
    rgb, mask, lab, boxes = _prep(k)
    if box is None: x, y, w, h, li = boxes[i]
    else: x, y, w, h = box; li = None
    m = (lab[y:y + h, x:x + w] == li) if (so_componente and li) else (mask[y:y + h, x:x + w] > 0)
    m = m.astype(np.uint8)
    if k in ("A", "B"): m = cv2.erode(m, np.ones((3, 3), np.uint8))           # tira a franja branca do recorte
    c = rgb[y:y + h, x:x + w].copy()
    # cor das bordas sem branco: os pixels de borda (mais claros que o vizinho de dentro) recebem a cor de dentro
    inner = cv2.erode(m, np.ones((3, 3), np.uint8)); edge = (m > 0) & (inner == 0)
    if edge.any():
        filled = cv2.inpaint(c, ((inner == 0)).astype(np.uint8), 2, cv2.INPAINT_TELEA)
        lum = c.astype(int).sum(-1); fl = filled.astype(int).sum(-1)
        rep = edge & (lum > fl + 60)
        c[rep] = filled[rep]
    # fundo transparente com a cor do vizinho (sem branco vazando ao redimensionar)
    c = np.where(m[..., None] > 0, c, cv2.inpaint(c, (m == 0).astype(np.uint8), 3, cv2.INPAINT_TELEA))
    out = np.dstack([c, (m * 255).astype(np.uint8)])
    return Image.fromarray(out, "RGBA")
