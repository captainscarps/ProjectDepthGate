"""Topo das paredes sem a borda pontilhada (p216.322): nas folhas assets/pixel-art/tiles/walltop-*.png (16 quadros de
32×32, autotile por bits: 1 chão em cima, 2 à direita, 8 à esquerda) os quadros 1–15 tinham uma linha clara na borda
virada para o chão. Agora todos repetem o quadro 0 (miolo). Re-executável. Uso: python3 scripts/limpar_walltop.py"""
import glob, os
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for p in sorted(glob.glob(os.path.join(ROOT, "assets/pixel-art/tiles/walltop-*.png"))):
    im = Image.open(p).convert("RGBA"); n = im.width // 32
    if im.height != 32 or n < 2: continue
    f0 = im.crop((0, 0, 32, 32)); o = Image.new("RGBA", im.size)
    for i in range(n): o.paste(f0, (i * 32, 0))
    o.save(p); print(os.path.basename(p), n)
