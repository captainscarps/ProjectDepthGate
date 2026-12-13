#!/usr/bin/env python3
"""Cidade das Engrenagens — refino no PixelLab (edit-images-v2, edit_with_text) só onde a arte foi montada:
a rua entre a praça e a fábrica, o pátio dos trilhos e as emendas com as cenas prontas (inclusive o portão aberto).
Cada bloco de 512 px parte da base (build_engrenagem_map.py base) já com os vizinhos refinados por cima.
Saída: scripts/art-src/engrenagem/blocos/bloco-<x>-<y>.png (retoma de onde parou).
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_engrenagem_cena.py [x,y ...]"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(ROOT, "scripts/art-src/engrenagem")
ESTILO = ("top-down steampunk town, detailed pixel art like a hand-painted RPG map, warm sunset light: "
          "worn grey-brown cobblestone streets with moss between the stones, brass and copper pipes, riveted iron, "
          "brick workshops with slate roofs and glowing furnace windows, brass street lamps, red banners with a golden gear, "
          "patches of green grass, bushes and grey rocks at the edges")
REGRA = ("keep every building, road, rail track and object exactly where it is and the same size, the road stays clear and walkable, "
         "blend the ground so the cobblestones and grass flow naturally with no square seams, same pixel size, no text, no characters, no creatures")
BLOCOS = {  # (x, y) da pintura (base.png atual) → o que tem ali; só as junções de caminho entre cena e área montada
 (2351, 1792): "a cobblestone road coming down from the north joins the stone path that passes under a brass gear archway, forest on both sides",
 (2205, 1050): "a cobblestone road leaves the open gate of a brick factory wall and continues south between forest and grass",
 (3070, 330): "a cobblestone yard with a mine rail track crossing from west to east, forest on the north and south",
}

def main(sel):
    from pixellab_api import post, job, images_of, b64, balance
    can = Image.open(os.path.join(A, "base.png")).convert("RGBA")
    b0 = balance()["subscription"]["generations"]
    for (x, y), t in BLOCOS.items():
        if sel and f"{x},{y}" not in sel: continue
        dst = os.path.join(A, "blocos", f"bloco-{x}-{y}.png")
        if not os.path.exists(dst):
            blk = can.crop((x, y, x + 512, y + 512))
            L = images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(blk), "width": 512, "height": 512}],
                  "image_size": {"width": 512, "height": 512}, "description": ESTILO + "; in this area: " + t + "; " + REGRA, "seed": 31})))
            L[0].convert("RGBA").save(dst); print("bloco", x, y, flush=True)
        can.paste(Image.open(dst).convert("RGBA"), (x, y))
    print("gasto", round(b0 - balance()["subscription"]["generations"], 2))

if __name__ == "__main__":
    main(sys.argv[1:])
