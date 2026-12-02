"""Folha do Capitão Scarps aliado (p216.179) → assets/pixel-art/navio/scarps-ally.png, quadros 128×128, 9 colunas:
  linha 0 (0–8)   parado (idle.png, 9 quadros)
  linha 1 (9–14)  correndo (run2.png quadros 3–8: só o ciclo, sem a arrancada)
  linha 2 (18–25) golpe de sabre (attack2.png quadros 1–8)
Os pés de cada quadro descem/sobem para a mesma linha de base (o PixelLab desloca alguns quadros)."""
import os
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, "scripts/art-src/scarps"); F = 128; BASE = 124
def fr(n): im = Image.open(os.path.join(S, n + ".png")).convert("RGBA"); return [im.crop((i * F, 0, i * F + F, F)) for i in range(im.width // F)]
rows = [fr("idle")[0:9], fr("run2")[3:9], fr("attack2")[1:9]]
sh = Image.new("RGBA", (F * 9, F * 3))
for r, L in enumerate(rows):
    for i, f in enumerate(L):
        b = f.getbbox(); dy = BASE - b[3] if b else 0
        sh.alpha_composite(f, (i * F, r * F + dy))
out = os.path.join(ROOT, "assets/pixel-art/navio/scarps-ally.png"); sh.save(out, optimize=True); print(out, sh.size)
