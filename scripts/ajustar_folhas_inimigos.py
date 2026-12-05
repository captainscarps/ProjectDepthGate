#!/usr/bin/env python3
"""Ajuste das folhas de inimigos (p216.243) — assets/pixel-art/enemies/v2/*.png (8 colunas de 128 px).
1) LADO: o jogo considera que toda folha olha para a DIREITA (vira só quando anda/olha para a esquerda). Algumas saíram
   do PixelLab olhando para a esquerda — inteiras ou só em parte (andar diferente do golpe) — e o inimigo andava ou
   atacava de costas. Os quadros listados em ESPELHAR são espelhados.
2) PÉS: em várias folhas o golpe/preparo/parado foi desenhado mais alto ou mais baixo que o andar; o inimigo "pulava"
   ao atacar. Cada quadro 8–31 (parado, preparo, golpe, dano) é deslocado na vertical para os pés ficarem na mesma
   linha do andar (mediana dos quadros 0–7). A morte (32–39) não muda.
Roda uma vez só (marca em scripts/art-src/inimigos-ajustes.json). Uso: python3 scripts/ajustar_folhas_inimigos.py"""
import os, json
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "assets/pixel-art/enemies/v2"); MARK = os.path.join(ROOT, "scripts/art-src/inimigos-ajustes.json")
TUDO = list(range(40)); SEM_GOLPE = list(range(16)) + list(range(24, 40))
ESPELHAR = {
    "nf-skeleton-legion": TUDO,          # Legionário: escudo e espada virados para a esquerda em tudo
    "mk3e-orc-warrior": TUDO,            # Orc Guerreiro: escudo à frente para a esquerda, golpe para a esquerda
    "mk3e-orc-warrior-ama": TUDO,        # idem (Amazônia)
    "nf-skeleton-sharp": SEM_GOLPE,      # Atirador: anda com a besta para a esquerda, mas atira para a direita
    "mb-ash-spirit": SEM_GOLPE,          # Espírito de Cinzas: anda para a esquerda, sopra para a direita
    "mb-basalt-colossus": SEM_GOLPE,     # Colosso de Basalto: anda para a esquerda, soca para a direita
    "mb-meteoro": list(range(16, 20)),   # Meteoro: só o preparo arremessava para a esquerda
}
# p216.244: segunda rodada (só estes; a marca evita repetir os de cima)
ESPELHAR2 = {"nf-anubis": list(range(20)) + list(range(24, 40))}   # Anúbis (chefe do Deserto): só o golpe olhava para a direita
done = json.load(open(MARK)) if os.path.exists(MARK) else {}
def feet(c):
    ys = np.nonzero(c[..., 3] > 60)[0]; return int(ys.max()) if len(ys) else None
for f in sorted(os.listdir(D)):
    k = f[:-4]
    if done.get(k) and not (k in ESPELHAR2 and not done.get(k + ':2')): continue
    if done.get(k): ESPELHAR[k] = ESPELHAR2[k]
    a = np.array(Image.open(os.path.join(D, f)).convert("RGBA")); H, W = a.shape[:2]; cols = W // 128
    cell = lambda i: (slice((i // cols) * 128, (i // cols) * 128 + 128), slice((i % cols) * 128, (i % cols) * 128 + 128))
    n = (H // 128) * cols; log = []
    for i in ESPELHAR.get(k, []):
        if i < n: a[cell(i)] = a[cell(i)][:, ::-1]
    if k in ESPELHAR: log.append(f"espelhados {len([i for i in ESPELHAR[k] if i < n])}")
    base = [feet(a[cell(i)]) for i in range(min(8, n))]; base = [b for b in base if b is not None]
    if base:
        b0 = int(np.median(base)); moved = 0
        for i in range(8, min(32, n)):
            c = a[cell(i)].copy(); fy = feet(c)
            if fy is None or abs(fy - b0) < 3: continue
            dy = b0 - fy; o = np.zeros_like(c)
            if dy > 0: o[dy:] = c[:-dy]
            else: o[:dy] = c[-dy:]
            a[cell(i)] = o; moved += 1
        if moved: log.append(f"pés alinhados em {moved} quadros")
    Image.fromarray(a).save(os.path.join(D, f), optimize=True); done[k] = 1
    if k in ESPELHAR2: done[k + ':2'] = 1
    log and print(k, "·", ", ".join(log))
os.makedirs(os.path.dirname(MARK), exist_ok=True); json.dump(done, open(MARK, "w"), indent=0)
