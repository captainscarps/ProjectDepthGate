#!/usr/bin/env python3
"""Goblins, orcs, golens, harpia e ciclope (mk3e-*) — p216.190, criados do zero com movimentos completos em 128 px (mesma montagem do cemitério).
Fontes: scripts/art-src/inimigos-novos/<inimigo>/{walk,idle,attack,hurt,death}.png (PixelLab, scripts/gerar_inimigos_novos.py;
o quadro 0 de cada tira é a pose base e fica de fora). O perfil desenhado olha para a ESQUERDA: aqui é espelhado para olhar
à direita (o jogo espelha quando o inimigo anda para a esquerda).
Saída assets/pixel-art/enemies/v2/<inimigo>.png — quadros 128×128, 8 colunas:
  linha 0 andando (0–7) · 1 parado (8–15) · 2 golpe (16–19 preparo, 20–23 ataque) · 3 dano (24–27) · 4 morte (32–39).
A caminhada e o parado ficam travados no lugar (sem escorregar); quem anda no chão também fica com os pés na mesma linha."""
import os
import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, "scripts/art-src/inimigos-novos"); O = os.path.join(ROOT, "assets/pixel-art/enemies/v2"); F = 128
ALL = ["mk3e-goblin", "mk3e-goblin-archer", "mk3e-goblin-assassin", "mk3e-frost-goblin", "mk3e-frost-goblin-archer", "mk3e-orc", "mk3e-orc-warrior",
       "mk3e-orc-brute", "mk3e-fire-elemental", "mk3e-ice-elemental", "mk3e-harpy", "mk3e-cyclops", "mk3e-troll",
       "mk3e-frost-wolf", "mk3e-yeti", "mk3e-frost-demon", "mk3e-wyrmling-frost",
       "mk3e-goblin-ama", "mk3e-goblin-archer-ama", "mk3e-goblin-assassin-ama", "mk3e-troll-ama", "mk3e-orc-warrior-ama", "hunter-hound-ama",
       "mk3e-wyrmling", "mk3e-wyrmling-shadow", "mk3e-drake", "mk3e-dragon-priest", "mk3e-dragon-knight",   # p216.207: Fortaleza dos Dragões
       "mk3e-cursed-ent2", "mk3e-cursed-ent1", "mk3e-cursed-ent3",   # p216.208: Floresta Morta
       "enemy-mimic",   # p216.212
       "nf-anubis", "nf-manticore", "nf-revived-statue", "nf-pyro-cultist",   # p216.213: Deserto Esquecido
       "enemy-bone-golem",   # p216.219: Golem de Ossos (invocação da Rainha Necromante)
       "enemy-necro-shade",   # p216.220: Sombra Invocada
       "mk3e-demon", "mk3e-demon-caster", "enemy-shadow-demon1", "enemy-shadow-demon2",   # p216.225: demônios
       "mk3e-ghost", "hunter-hound", "nf-pyro-ashblade", "nf-pyro-zealot"]   # p216.227: últimos inimigos comuns
# p216.231: arte-fonte destes já olhava para a DIREITA (o PixelLab ignorou "facing left"): não espelhar, senão andam de costas
SRC_RIGHT = {"mk3e-skeleton-warrior", "mk3e-cyclops", "mk3e-dragon-priest",
             "mk3e-orc-warrior", "mk3e-cursed-ent3"}   # p216.304: estes dois também (andavam e golpeavam de costas); o PNG já foi desvirado
FLY = {"mk3e-harpy", "enemy-necro-shade", "mk3e-ghost"}   # flutuam: o sobe e desce do desenho fica
os.makedirs(O, exist_ok=True)
def fr(k, a):
    im = Image.open(os.path.join(S, k, a + ".png")).convert("RGBA")
    return [im.crop((i * F, 0, i * F + F, F)) for i in range(im.width // F)]
def hard(f):
    a = np.array(f); a[..., 3] = np.where(a[..., 3] > 110, 255, 0)
    al = a[..., 3] > 0; lab, n = ndimage.label(al)   # pontinhos soltos longe do corpo saem
    if n > 1:
        sz = ndimage.sum(al, lab, range(1, n + 1)); a[~np.isin(lab, [i + 1 for i, s in enumerate(sz) if s >= 6])] = 0
    return a
def anchor(a):   # centro horizontal da metade de baixo do desenho e linha dos pés
    ys, xs = np.nonzero(a[..., 3]); cut = ys.min() + (ys.max() - ys.min()) * .55
    return xs[ys >= cut].mean(), ys.max()
def lock(frames, ref, fly):
    rx, rb = ref; out = []
    for a in frames:
        if not a[..., 3].any(): out.append(a); continue
        cx, b = anchor(a); dx, dy = int(round(rx - cx)), 0 if fly else int(rb - b)
        out.append(np.roll(np.roll(a, dy, 0), dx, 1))
    return out
import sys
for k in (sys.argv[1:] or ALL):
    ref = anchor(hard(Image.open(os.path.join(S, k, "src.png")).convert("RGBA"))); fly = k in FLY
    rows = [lock([hard(f) for f in fr(k, "walk")[1:9]], ref, fly), lock([hard(f) for f in fr(k, "idle")[1:9]], ref, fly),
            [hard(f) for f in fr(k, "attack")[1:9]], [hard(f) for f in fr(k, "hurt")[1:5]], [hard(f) for f in fr(k, "death")[1:9]]]
    sheet = Image.new("RGBA", (F * 8, F * 5))
    for r, L in enumerate(rows):
        for c, a in enumerate(L[:8]): im_ = Image.fromarray(a); sheet.alpha_composite(im_ if k in SRC_RIGHT else ImageOps.mirror(im_), (c * F, r * F))
    sheet.save(os.path.join(O, f"{k}.png"), optimize=True)
    hs = [np.nonzero(a[..., 3])[0] for a in rows[1]]; H = float(np.median([h.max() - h.min() + 1 for h in hs if len(h)]))
    print(k, [len(L) for L in rows], "altura do desenho parado:", H)   # usada em inimigos-novos.js para manter o tamanho na tela
