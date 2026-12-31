#!/usr/bin/env python3
"""Arte e sons do minijogo da forja (forja-mini.js). Fontes: scripts/art-src/forja (PixelLab: gerar_forja_oficina.py e as peças do protótipo
da bigorna) e scripts/art-src/forja/sfx (ElevenLabs). Saída: ui/forja/*.png, ui/materiais/ferro.png e ambient/bioma/forja-*.mp3."""
import os, shutil, glob
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = R + "/scripts/art-src/forja"; O = R + "/assets/pixel-art/ui/forja"; os.makedirs(O, exist_ok=True)
Image.open(S + "/oficina-0.png").convert("RGB").crop((16, 62, 384, 196)).save(O + "/oficina.png", optimize=True)
for n in ("fornalha", "bigorna", "martelo", "ferro", "ferro-quente", "barril-agua", "barril-oleo"):
    im = Image.open(f"{S}/{n}.png").convert("RGBA"); im.crop(im.getbbox()).save(f"{O}/{n}.png", optimize=True)
import numpy as np                                                              # ícone do material: o mesmo lingote, mais claro, para ler no escuro da loja
a = np.array(Image.open(O + "/ferro.png")).astype(float); l = a[..., :3].mean(2, keepdims=True); m = (l > 26) & (a[..., 3:] > 0)
a[..., :3] = np.where(m, np.clip((l / 255) ** .62 * 330, 0, 255) * np.array((.86, .93, 1.05)), a[..., :3]); Image.fromarray(np.clip(a, 0, 255).astype("uint8")).save(R + "/assets/pixel-art/ui/materiais/ferro.png", optimize=True)
for f in glob.glob(S + "/sfx/*.mp3"): shutil.copy(f, R + "/assets/audio/ambient/bioma/forja-" + os.path.basename(f))
