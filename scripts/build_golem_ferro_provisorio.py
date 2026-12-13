"""Golem de Ferro PROVISÓRIO (até chegar o modelo do Rafael): o Golem de Lava pintado de ferro escuro rebitado com
placas de latão e a fornalha do peito acesa. Saída: assets/pixel-art/bosses/boss-iron-golem.png (mesma grade 128×128)."""
import os, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "assets", "pixel-art", "bosses")
a = np.asarray(Image.open(os.path.join(B, "boss-lava-golem.png")).convert("RGBA")).astype(np.float32) / 255
rgb = a[..., :3]; mx, mn = rgb.max(-1), rgb.min(-1)
s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
hot = (s > .45) & (mx > .45) & (rgb[..., 0] >= rgb[..., 2])
body = ~hot & (a[..., 3] > 0)
lum = rgb.mean(-1)
out = rgb.copy()
IRON = np.array([(20, 22, 28), (38, 42, 50), (62, 68, 78), (94, 100, 110), (136, 140, 148), (186, 188, 192)]) / 255.
BRASS = np.array([(70, 42, 16), (120, 76, 26), (176, 120, 40), (222, 170, 70), (246, 214, 120)]) / 255.
li = np.clip(lum * 1.5, 0, 1)
ii = np.clip(np.round(li * (len(IRON) - 1)), 0, len(IRON) - 1).astype(int)
out[body] = IRON[ii][body]
# faixas de latão: pixels do corpo que eram mais quentes (vermelho > azul) e claros viram latão
br = body & (rgb[..., 0] > rgb[..., 2] * 1.25) & (lum > .28)
bi = np.clip(np.round(np.clip((lum - .25) / .5, 0, 1) * (len(BRASS) - 1)), 0, len(BRASS) - 1).astype(int)
out[br] = BRASS[bi][br]
FIRE = np.array([(150, 40, 10), (214, 90, 20), (250, 150, 40), (255, 210, 110), (255, 246, 210)]) / 255.
hv = np.clip((rgb[..., 1] - .15) / .8, 0, 1)
fi = np.clip(np.round(hv * (len(FIRE) - 1)), 0, len(FIRE) - 1).astype(int)
out[hot] = FIRE[fi][hot]
a[..., :3] = out
Image.fromarray((a * 255).astype(np.uint8)).save(os.path.join(B, "boss-iron-golem.png"))
Image.fromarray((a * 255).astype(np.uint8)).crop((0, 0, 128 * 6, 128)).resize((128 * 12, 256), 0).save("/tmp/sp/t/golem.png")
print("ok")
