"""Folhas das Sereias das Profundezas → assets/pixel-art/bosses/boss-sereia-a.png (Ligeia) e boss-sereia-b.png (Partênope).
p216.210: cada irmã tem o próprio desenho (scripts/art-src/sereias2/<ligeia|partenope>/, scripts/gerar_sereias2.py);
antes a Partênope era a Ligeia recolorida. Quadros 128×128, 9 colunas, uma linha por animação (layout de sempre):
  0 idle (0–8) · 1 swim (9–17) · 2 claw (18–26) · 3 scream (27–35) · 4 hurt (36–40) · 5 death (45–53)
O quadro 0 de cada tira é a pose base (entra como 1º quadro, como antes). Olham para a direita."""
import os
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 128
ROWS = ["idle", "swim", "claw", "scream", "hurt", "death"]
out = os.path.join(ROOT, "assets/pixel-art/bosses")
for k, dst in (("ligeia", "boss-sereia-a.png"), ("partenope", "boss-sereia-b.png")):
    S = os.path.join(ROOT, "scripts/art-src/sereias2", k); sheet = Image.new("RGBA", (F * 9, F * len(ROWS)))
    for r, n in enumerate(ROWS):
        im = Image.open(os.path.join(S, n + ".png")).convert("RGBA")
        for i in range(min(9, im.width // F)):
            a = np.array(im.crop((i * F, 0, i * F + F, F))); a[..., 3] = np.where(a[..., 3] > 110, 255, 0)
            sheet.alpha_composite(Image.fromarray(a), (i * F, r * F))
    sheet.save(os.path.join(out, dst), optimize=True); print(k, sheet.size)
