"""Valdrak p216.248 — Pátio de Armas inteiro pintado como uma cena só (edit-images-v2, "edit_with_text"), no clima da
opção escolhida (B: escura, muros fechando o pátio, tentáculos escuros, tochas). O método guiado pela imagem do
conceito copiava a composição do conceito em todo bloco; o guiado por texto mantém a arquitetura do jogo no lugar.
Blocos de 512 px em sequência, começando pelo do portão; cada um recebe por baixo o que os anteriores já pintaram, e a
colagem só mistura uma faixa nas bordas novas. Saída: scripts/art-src/valdrak/cena/patio.png (X0..X1 × Y0..Y1)."""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from gerar_valdrak_cena import mundo, ROOT, OUT, escurece
X0, Y0, X1, Y1 = 384, 100, 1536, 800
CLIMA = ("dark moody dark fantasy pixel art, dim purple night light, keep the castle architecture, walls, towers, gate, doorway and cobblestone floor exactly "
         "in place and keep the same pixel size and outline, fill the green grass gaps between the buildings with dark stone castle wall so the courtyard is fully enclosed by walls")
B = [  # (x, y, o que pintar)
 (768, 100, "a giant dark purple evil eye carved into the stone facade above the gate with purple veins around it, dark purple tentacles climbing the facade around the gate, "
            "torn dark red royal banners, lit wall torches beside the gate, glowing purple corruption cracks spreading from the gate across the cobblestones"),
 (384, 100, "dark purple tentacles creeping over the castle wall and tower, torn dark red royal banners hanging on the wall, a lit wall torch, "
            "a toppled broken white stone statue of a crowned king lying on the cobblestones, broken crates, purple corruption cracks"),
 (1024, 100, "dark purple tentacles creeping over the castle wall and tower, torn dark red royal banners hanging on the wall, a lit wall torch, "
             "overturned market stalls with torn cloth roofs, barrels, spilled fruit, purple corruption cracks"),
 (384, 288, "an abandoned festival on the cobblestones: collapsed market stalls, piles of crates, fallen colorful bunting and paper lanterns, overturned benches, purple corruption cracks"),
 (768, 288, "an abandoned festival on the cobblestones: overturned tables and benches, spilled food and fruit, fallen colorful bunting and paper lanterns, wide glowing purple corruption cracks"),
 (1024, 288, "an abandoned festival on the cobblestones: a torn blue market tent, barrels, crates, spilled fruit, fallen bunting, purple corruption cracks"),
]
W = mundo(); canvas = escurece(W) if os.path.exists(os.path.join(OUT, "txt-768-100.png")) else W.copy(); painted = np.zeros((W.height, W.width), bool)
for i, (x, y, desc) in enumerate(B):
    dst = os.path.join(OUT, f"txt-{x}-{y}.png")
    base = canvas.crop((x, y, x + 512, y + 512))
    if not os.path.exists(dst):
        L = images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(base), "width": 512, "height": 512}],
              "image_size": {"width": 512, "height": 512}, "description": desc + ", " + CLIMA, "seed": 7 + i})))
        L[0].convert("RGBA").save(dst)
    res = Image.open(dst).convert("RGBA")
    pr = painted[y:y + 512, x:x + 512]
    m = np.where(pr, 0, 255).astype(np.uint8); m = np.array(Image.fromarray(m).filter(ImageFilter.GaussianBlur(10))); m[~pr] = 255
    canvas.paste(res, (x, y), Image.fromarray(m)); painted[y:y + 512, x:x + 512] = True; print("bloco", i, flush=True)
    if len(sys.argv) > 1 and i + 1 >= int(sys.argv[1]): break
canvas.crop((X0, Y0, X1, Y1)).save(os.path.join(OUT, "patio.png"))
