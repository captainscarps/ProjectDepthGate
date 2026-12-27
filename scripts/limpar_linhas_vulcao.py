"""Tira a linha escura de 1 px que aparecia a cada 28 px no chão do Vulcão (emenda do ladrilho de origem, assada em
assets/pixel-art/newmaps/vcb-*.png). Rode depois de scripts/build_volcano_map.py. Pode repetir: sem a linha, não muda nada."""
import glob, os, re
import numpy as np
from PIL import Image
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets/pixel-art/newmaps")
F = {tuple(map(int, re.findall(r"vcb-(\d+)-(\d+)", f)[0])): f for f in glob.glob(D + "/vcb-*-*.png")}
C = 512; nc, nr = max(c for c, _ in F) + 1, max(r for _, r in F) + 1
im = {k: Image.open(f) for k, f in F.items()}
full = np.zeros((nr * C, nc * C, 4), np.float32)
for (c, r), a in im.items(): full[r * C:r * C + a.height, c * C:c * C + a.width] = np.asarray(a.convert("RGBA"))
tot = 0
for y in range(27, full.shape[0] - 1, 28):
    up, md, dn = full[y - 1, :, :3], full[y, :, :3], full[y + 1, :, :3]
    m = (up + dn) / 2; L = md.sum(1) / np.maximum(1, m.sum(1)); liso = np.abs(up.sum(1) - dn.sum(1)) < 36
    k = (L > .5) & (L < .97) & liso & (m.sum(1) > 60)
    if k.sum() < 150: continue
    f = np.median(L[k]);                                       # quanto a linha escurece
    if (np.abs(L[k] - f) < .06).mean() < .5: continue          # não é a emenda
    alvo = np.abs(L - f) < .09
    full[y][alvo & liso, :3] = m[alvo & liso]; full[y][alvo & ~liso, :3] = np.minimum(255, md[alvo & ~liso] / f); tot += int(alvo.sum())
for (c, r), a in im.items():
    b = full[r * C:r * C + a.height, c * C:c * C + a.width].round().clip(0, 255).astype(np.uint8)
    if not np.array_equal(b, np.asarray(a.convert("RGBA"))): Image.fromarray(b).convert(a.mode if a.mode in ("RGB", "RGBA") else "RGBA").save(F[(c, r)])
print("pixels corrigidos:", tot)
