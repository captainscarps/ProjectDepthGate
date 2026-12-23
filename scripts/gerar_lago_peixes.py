#!/usr/bin/env python3
"""Peixes mágicos, quadro de pesca e troféu do Lago Sereno — PixelLab pixflux.
Saída: scripts/art-src/lago-peixes/<peça>-<semente>.png. Uso: PIXELLAB_API_KEY=… python3 scripts/gerar_lago_peixes.py [peça…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ThreadPoolExecutor
from pixellab_api import post, job, images_of, balance
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art-src/lago-peixes"); os.makedirs(O, exist_ok=True)
EF = "single fish, full body side view facing left, horizontal, 16-bit RPG item icon, fantasy, crisp pixel art, clean dark outline, rich shading, no water, no background"
EO = "16-bit JRPG prop sprite, strict front view facing the camera, symmetrical, clean dark outline, pixel art"
P = {   # peça: (largura, altura, descrição, sementes)
 "lambari": (64, 48, "small slender silver freshwater fish with a bright yellow tail and a thin blue stripe", (1, 2)),
 "musgo": (64, 48, "fat green carp covered with soft moss and tiny white flowers growing on its back", (1, 2)),
 "pedra": (64, 48, "armored catfish whose body is made of grey river stones and pebbles, orange glowing eyes, whiskers", (1, 2)),
 "libelula": (64, 48, "slim turquoise fish with four transparent dragonfly wings instead of fins", (1, 2)),
 "vagalume": (64, 48, "dark brown catfish with long whiskers and round glowing yellow firefly lights along its body", (1, 2, 3)),
 "lua": (64, 48, "elegant dark indigo fish shaped like a crescent moon, pale silver glowing belly, small star spots", (1, 2)),
 "vitral": (64, 48, "fish made of colorful stained glass pieces, red blue green and yellow panes with dark lead lines", (1, 2)),
 "solar": (64, 48, "radiant golden fish with flowing fins shaped like sun rays, orange and yellow", (1, 2)),
 "folha": (64, 48, "brown fish with a very large red maple leaf as its tail and big orange autumn leaves as dorsal fin and side fins", (1, 2, 3, 4)),
 "abobora": (64, 48, "chubby round orange striped fish with a big eye, open mouth, small orange side fin and an orange tail fin, a curly green vine stem growing on top of its head", (1, 2, 3, 4)),
 "cristal": (64, 48, "trout with a body of translucent light blue ice crystals and sharp icicle fins", (1, 2)),
 "geada": (64, 48, "white koi fish with pale blue snowflake patterns and long frosty veil fins", (1, 2)),
 "gota": (64, 48, "round translucent blue fish shaped like a water drop, big cute eyes, small fins", (1, 2)),
 "trovao": (64, 48, "electric eel, long curved dark purple body with bright yellow lightning bolt markings and sparks", (1, 2)),
 "fantasma": (64, 48, "ghostly pale white translucent fish with a wispy misty tail and hollow glowing teal eyes", (1, 2, 3, 4)),
 "guardiao": (80, 64, "small majestic eastern water dragon fish, long emerald scaled body, golden horns and whiskers, golden mane and flowing fins", (1, 2, 3)),
 "quadro": (128, 112, "a wide rustic wooden notice board with a small shingled roof, standing on two log posts, large completely empty plain light wooden panel, a tiny carved fish on top of the roof", (1, 2, 3)),
 "quadrao": (160, 128, "a very wide rustic wooden notice board with a thin small shingled roof, standing on two short log posts, the board is a very large wide completely empty plain parchment panel that fills almost the whole sign, a tiny carved wooden fish on top of the roof", (1, 2, 3)),
 "trofeu": (64, 96, "a golden trophy of a leaping fish over golden waves, mounted on a round dark wooden pedestal with a small golden plate", (1, 2, 3)),
}
def um(a):
    n, s = a; w, h, d, _ = P[n]; dst = os.path.join(O, f"{n}-{s}.png")
    if os.path.exists(dst): return
    f = n not in ("quadro", "quadrao", "trofeu")
    L = images_of(job(post("/create-image-pixflux", {"description": d + ", " + (EF if f else EO), "negative_description": "text, letters, water, background, shadow, frame, multiple fish" if f else "text, letters, papers, isometric, diagonal, background, shadow, floor",
        "image_size": {"width": w, "height": h}, "no_background": True, "view": "side" if f else "high top-down", "direction": "west" if f else "south", "seed": s})))
    L[0].convert("RGBA").save(dst); print(n, s, flush=True)
if __name__ == "__main__":
    a = balance()["subscription"]["generations"]
    with ThreadPoolExecutor(5) as ex: list(ex.map(um, [(n, s) for n in (sys.argv[1:] or P) for s in P[n][3]]))
    n = balance()["subscription"]["generations"]; print("custo", a - n, "saldo", n)
