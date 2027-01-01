"""p216.428 — minimapa no padrão das regiões secundárias (Kagoshima e Floresta Oculta) para todas as fases de mapa fixo.
Entrada: scripts/art-src/minimapas/<fase>.webp (retrato da fase inteira tirado do próprio jogo, 8 px por célula) + <fase>.json (paredes, água, salas).
Saída: assets/pixel-art/minimapas/<fase>.png (2 px por célula, cores chapadas: chão e caminhos claros, mata/parede escura, água viva)
e scripts/source/minimapa-data.js (__MAPAD: tamanho de cada mapa e cores das fases sorteadas). A geometria é a da fase: nada é desenhado à mão."""
import glob, json, os
import cv2, numpy as np
from PIL import Image
A, O = "scripts/art-src/minimapas/", "assets/pixel-art/minimapas/"; os.makedirs(O, exist_ok=True)
L, PAL = {}, {}
# regiões com partes separadas (interiores e anexos longe do mapa principal): cada parte [x, y, larg, alt] vira a vista quando o herói está nela
VISTAS = {"forest": [[0, 0, 94, 72], [94, 0, 44, 28], [98, 42, 40, 30], [146, 0, 78, 50]], "navio": [[10, 14, 140, 54], [24, 76, 104, 38]], "cripta": [[0, 0, 128, 78], [0, 77, 18, 14]], "mansao": [[0, 0, 134, 82], [0, 80, 110, 34], [108, 78, 44, 36]]}
for f in sorted(glob.glob(A + "*.json")):
    k = os.path.basename(f)[:-5]; J = json.load(open(f)); W, H = J["cols"], J["rows"]; g = np.array([[int(c) for c in r] for r in J["g"]], np.uint8); I = np.array(Image.open(A + k + ".webp").convert("RGB")); ag = np.zeros((H, W), bool)
    for p in J["agua"]: x, y = map(int, p.split(",")); 0 <= x < W and 0 <= y < H and ag.__setitem__((y, x), True)
    s = cv2.medianBlur(I, 7); q = cv2.resize(s, (W * 2, H * 2), interpolation=cv2.INTER_AREA).astype(np.float32); w2 = np.kron(g, np.ones((2, 2), np.uint8)) > 0; a2 = np.kron(ag, np.ones((2, 2), bool))
    # luz igual em todo o mapa: tochas e escuridão não contam, só a cor do chão
    l = q.mean(2); m = (~w2).astype(np.float32); med = cv2.GaussianBlur(l * m, (0, 0), 7) / np.maximum(cv2.GaussianBlur(m, (0, 0), 7), .02); geral = cv2.GaussianBlur(l, (0, 0), 9); ref = np.where(cv2.GaussianBlur(m, (0, 0), 7) > .05, med, geral)
    alvo = 118 if J["id"] not in ("glacial", "temple") else 160; q = q * np.clip(alvo / np.maximum(ref, 6), .7, 7)[..., None]; cz = q.mean(2, keepdims=True); q = np.clip(cz + (q - cz) * 1.12, 0, 255)
    r, gg, b = q[..., 0], q[..., 1], q[..., 2]; viva = a2 | ((b > r * 1.32) & (b > 90) & (gg > r * 1.05) & (J["id"] not in ("glacial", "industrial")) & w2) | ((r > 150) & (r > b * 2.6) & (gg > 60) & (J["id"] == "vulcao"))
    q[w2 & ~viva] = q[w2 & ~viva] * .38 + np.array((14, 16, 20)) * .62 + 4; q[viva] = q[viva] * .92
    q[viva] = np.median(q[viva], 0) * np.where(cv2.GaussianBlur(q.mean(2), (0, 0), 5)[viva] > np.median(q.mean(2)[viva]), 1.06, .94)[:, None] if viva.any() and k in ("rio2",) else q[viva]
    if k in ("catacombs", "fortress", "castelo_b1", "castelo_f0", "mansao", "glacial", "ruins", "industrial"):   # dentro de casa a luz das tochas manchava o chão: cada sala puxa para a própria cor
        for R in [r["rect"] for r in J["rooms"]] + [c for c in J["corr"] or []]:
            y0, y1, x0, x1 = R["y"] * 2, (R["y"] + R["h"]) * 2, R["x"] * 2, (R["x"] + R["w"]) * 2; u = q[y0:y1, x0:x1]; n = ~w2[y0:y1, x0:x1]
            if n.any(): c = np.median(u[n], 0); c = c.mean() + (c - c.mean()) * .8; u[n] = u[n] * .22 + c * .78
    if k == "rio2": viva = w2 & (cv2.GaussianBlur(((r > b * .78) & (r > 70)).astype(np.float32), (0, 0), 2) < .55)              # mar aberto: tudo o que não é pedra
    if k == "vulcao": viva = w2 & (r > 120) & (r > b * 1.9); q[~w2] = q[~w2].mean(1, keepdims=True) * np.array((1.12, .92, .86)); q[w2 & ~viva] = np.array((44, 30, 32))
    if k == "navio": viva = w2 & (b > r * 1.3)
    if viva.any(): v_ = np.median(q[viva], 0); v_ = v_.mean() + (v_ - v_.mean()) * 1.35; v_ = v_ * ((118 if J["id"] != "vulcao" else 140) / max(v_.mean(), 1)); v_ = np.array({"navio": (52, 104, 150), "vulcao": (226, 96, 34), "rio2": (38, 108, 134), "rio": (44, 128, 170)}.get(k, v_)); q[viva] = q[viva] * (.25 if k not in ("rio2", "vulcao", "navio", "rio") else .06) + v_ * (.75 if k not in ("rio2", "vulcao", "navio", "rio") else .94)       # água (e lava) de uma cor só, como nos mapas de referência
    if w2.any() and k not in ("coliseu", "castle", "industrial"): e_ = q[w2 & ~viva]; q[w2 & ~viva] = e_ * .45 + np.median(e_, 0) * .55 if len(e_) else e_
    q = cv2.pyrMeanShiftFiltering(q.clip(0, 255).astype(np.uint8)[..., ::-1].copy(), 5, 22)[..., ::-1].astype(np.float32)      # cores chapadas
    z = q.reshape(-1, 3).astype(np.float32); cv2.setRNGSeed(7); _, lb, C = cv2.kmeans(z, 11, None, (3, 30, .5), 3, cv2.KMEANS_PP_CENTERS); lb = lb.reshape(H * 2, W * 2).astype(np.uint8)
    lim = cv2.medianBlur(lb, 3); out = C[lim].clip(0, 255).astype(np.uint8); out[w2 != (cv2.erode(w2.astype(np.uint8), np.ones((3, 3))) > 0)] = (out[w2 != (cv2.erode(w2.astype(np.uint8), np.ones((3, 3))) > 0)] * .72).astype(np.uint8)       # beirada da parede
    for x, y, w, h in {"forest": [(113, 9, 9, 8)]}.get(k, []): out[y * 2:(y + h) * 2, x * 2:(x + w) * 2] = (222, 178, 104); out[(y + h) * 2 - 4:(y + h) * 2, x * 2:(x + w) * 2] = (128, 84, 56)      # casa vista de fora, no tom das casas de Kagoshima
    c = lambda M: "0x%02x%02x%02x" % tuple(int(v) for v in np.median(out[M], 0)) if M.any() else None
    if k in ("temple", "vulcao", "castelo_f0"): PAL[{"temple": "edesert", "vulcao": "evulcao"}.get(k, "ecastelo")] = [c(~w2), c(w2 & ~viva), c(viva) or "0x3a7aa0"]
    if k.startswith(("inf_", "dorf", "rift")):   # fases sorteadas: só as cores
        PAL[J.get("tema") or k.replace("inf_", "")] = [c(~w2), c(w2 & ~viva), c(viva) or "0x3a7aa0"]; continue
    Image.fromarray(out).quantize(64, method=Image.MEDIANCUT, dither=Image.NONE).save(O + k + ".png", optimize=True); fo = np.median(out[viva if k in ("rio", "rio2", "navio") else w2 & ~viva], 0).astype(int); L[k] = [W, H, int((g == 0).sum()), "0x%02x%02x%02x" % tuple(fo)]
open("scripts/source/minimapa-data.js", "w").write("/* gerado por scripts/build_minimapas.py: [colunas, linhas, células livres] de cada mapa fixo e cores [chão, parede, água] das fases sorteadas */\nconst __MAPAD = " + json.dumps({"m": L, "p": PAL, "v": VISTAS}, separators=(",", ":")).replace('"0x', "0x").replace('",', ",").replace('"]', "]") + ";\n")
print(len(L), "mapas", len(PAL), "paletas")
