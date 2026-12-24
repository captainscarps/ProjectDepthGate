"""Pirâmide do Deserto (p216.395): recorte da arte (scripts/art-src/piramide) e SOMBRA PROJETADA na forma dela — o triângulo do lado
direito deitado no chão, com a ponta (o topo da pirâmide) longe da base — em vez de uma elipse genérica.
Saída: assets/pixel-art/newmaps/ds-pyramid.png e ds-pyramid-sombra.png."""
import os
import numpy as np, cv2
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = os.path.join(R, "assets/pixel-art/newmaps")
im = Image.open(os.path.join(R, "scripts/art-src/piramide/p1-0.png")).convert("RGBA")
a = np.array(im); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); a[a[..., 3] == 0] = 0
h = int(np.where((a[..., 3] > 0).sum(1) > 3)[0].max()) + 1; Image.fromarray(a[:h]).save(os.path.join(O, "ds-pyramid.png"))
# pontos na arte (px): canto da frente F, canto direito D, canto de trás escondido T; P = sombra do topo no chão
F, D, T, P = (288, 272), (399, 184), (150, 150), (548, 236)
W, H = 580, h + 14
m = np.zeros((H * 4, W * 4), np.uint8); s = lambda L: np.array([[x * 4, y * 4] for x, y in L], np.int32)
cv2.fillPoly(m, [s([T, D, P, F])], 255); m = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
yy, xx = np.mgrid[0:H, 0:W]
k = np.clip((xx - 300) / 250, 0, 1); soft = cv2.GaussianBlur(m, (0, 0), 2.6); m = m * (1 - k) + soft * k      # borda firme junto da base e macia na ponta
m *= .52 - .2 * k
c = np.zeros((H * 4, W * 4), np.uint8); cv2.fillPoly(c, [s([(4, 214), (60, 250), (92, h - 2), (165, h + 2), (290, 278), (300, 262), (100, 200)])], 255)  # contato da frente
c = cv2.GaussianBlur(cv2.resize(c, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, (0, 0), 3) * .34
al = np.maximum(m, c); al = np.round(al * 14) / 14                                            # degraus: mesma cara de pixel do cenário
o = np.zeros((H, W, 4), np.uint8); o[..., :3] = (48, 26, 14); o[..., 3] = (al * 255).astype(np.uint8)
Image.fromarray(o).save(os.path.join(O, "ds-pyramid-sombra.png")); print("ok", (a.shape[1], h), (W, H))
