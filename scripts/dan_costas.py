"""Dan andando de costas (p216.315): a IA vira o Dan de frente em qualquer animação de costas (a mochila e a capa
enganam o modelo), então as folhas dirs-north/ne-walk/run saem da pose de costas com movimento feito aqui:
balanço do corpo, pés alternando (a capa cobre as pernas) e a barra da capa ondulando. 9 quadros (0 = parado)."""
import os, math
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/dan"); F = 192
for d in ("north", "ne"):
    base = np.array(Image.open(os.path.join(D, f"rot-{d}.png")).convert("RGBA"))
    ys, xs = np.nonzero(base[..., 3] > 0); top, bot, l, r = ys.min(), ys.max(), xs.min(), xs.max(); cx = int(np.median(xs[ys > bot - 18]))
    for kind, amp in (("walk", 1.0), ("run", 1.7)):
        out = Image.new("RGBA", (F * 9, F)); out.paste(Image.fromarray(base), (0, 0))
        for k in range(8):
            ph = k / 8 * 2 * math.pi
            fr = np.zeros_like(base)
            body = base.copy(); feet = bot - 16
            # corpo sobe e desce duas vezes por ciclo
            dy = -round(abs(math.sin(ph)) * 2 * amp)
            up = np.zeros_like(body); up[max(0, dy):F + min(0, dy)] = body[max(0, -dy):F - max(0, dy)] if dy <= 0 else body[:F - dy]
            if dy < 0: up = np.zeros_like(body); up[:F + dy] = body[-dy:]
            # capa: a parte de baixo do corpo ondula de lado
            for y in range(top + (bot - top) // 2, feet):
                t = (y - (top + (bot - top) // 2)) / max(1, feet - (top + (bot - top) // 2))
                sx = round(math.sin(ph + t * 1.5) * 2 * amp * t)
                if sx: up[y] = np.roll(up[y], sx, axis=0)
            fr[:feet] = up[:feet]
            # pés: metade esquerda e direita sobem alternando
            for side, sgn in ((slice(0, cx), 1), (slice(cx, F), -1)):
                lift = max(0, round(math.sin(ph) * sgn * 3 * amp))
                seg = base[feet:bot + 1, side]
                y0 = feet - lift
                reg = fr[y0:y0 + seg.shape[0], side]; m = seg[..., 3] > 0; reg[m] = seg[m]
            out.paste(Image.fromarray(fr), ((k + 1) * F, 0))
        out.save(os.path.join(D, f"dirs-{d}-{kind}.png")); print(d, kind)
