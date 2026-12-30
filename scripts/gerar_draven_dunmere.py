#!/usr/bin/env python3
"""Draven em Dunmere (p216.432): andar com o balde e com o saco (lado, frente e costas) e lutar com os punhos. Parte dos quadros que o jogo já usa
(warrior-agua.png e warrior-pack-t0-dirs.png), como já é feito na pesca, na lenha e na água do lago; as folhas originais não mudam.
  PIXELLAB_API_KEY=... python3 scripts/gerar_draven_dunmere.py troca|anim [nomes]  → scripts/art-src/draven-dunmere/"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64, balance
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = f"{R}/scripts/art-src/draven-dunmere"; C = f"{R}/assets/pixel-art/characters"
KN = "the same armored knight: steel plate armor, closed helmet with visor, white fur collar, brown leather tabard"
def lado(): return Image.open(f"{C}/warrior-agua.png").convert("RGBA").crop((7 * 208 + 40, 40, 7 * 208 + 168, 168))
def dirs(l, c=0): return Image.open(f"{C}/warrior-pack-t0-dirs.png").convert("RGBA").crop((c * 128, l * 128, c * 128 + 128, l * 128 + 128))
ANIM = {"soco-guarda": ("soco-e", "east", "stands in a boxing guard, both fists raised, bouncing lightly, breathing, loops seamlessly"), "soco-golpe": ("soco-e", "east", "throws one fast straight punch forward to the right with the armored fist, arm fully extended, then returns to the boxing guard"),
 "balde-e": ("lado", "east", "walks forward carrying the full bucket with one hand, legs alternating, loops seamlessly")}
for k, d, t in (("balde-s", "south", "walks towards the viewer carrying the bucket, front view"), ("balde-n", "north", "walks away from the viewer carrying the bucket, back view"), ("saco-e", "east", "walks forward carrying the heavy sack on the shoulder"), ("saco-s", "south", "walks towards the viewer carrying the heavy sack on the shoulder, front view"), ("saco-n", "north", "walks away from the viewer carrying the heavy sack on the shoulder, back view")): ANIM[k] = (k, d, t + ", legs alternating, loops seamlessly")
TROCA = {  # poses de frente e de costas feitas por animação curta (vale o último quadro)
 "soco-e": (lado, "east", "puts the bucket down out of view and raises both empty armored fists in front of the chest in a boxing guard, holds the guard, facing right, no bucket at the end"),
 "saco-e": (lado, "east", "puts the bucket down out of view, then lifts one big full beige cloth grain sack onto his shoulder and stands holding it with both hands, facing right, no bucket at the end"),
 "balde-s": (lambda: dirs(0), "south", "puts the sword away in the sheath at the waist, slings the shield onto his back, then picks up one wooden bucket full of water by the handle and stands holding it beside his leg, front view all the time"),
 "balde-n": (lambda: dirs(1, 4), "north", "puts the sword away, slings his round plain silver steel shield onto the middle of his back, the shield is a perfect circle, then stands holding one wooden bucket by the handle beside his leg, back view all the time"),
 "saco-s": (lambda: dirs(0), "south", "puts away the sword and the shield, then lifts one big full beige cloth grain sack onto his shoulder and stands holding it with both hands, front view all the time"),
 "saco-n": (lambda: dirs(1, 4), "north", "puts away the sword and the shield, then lifts one big full beige cloth grain sack onto his shoulder and stands holding it with both hands, back view all the time")}
def troca(n):
    f, d, t = TROCA[n]; fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(f()), "description": t, "frame_count": 8, "no_background": True, "drift_threshold": 0, "direction": d, "view": "side", "subject_description": KN})))
    w = fr[0].width; o = Image.new("RGBA", (w * len(fr), fr[0].height)); [o.paste(x, (i * w, 0)) for i, x in enumerate(fr)]; o.save(f"{D}/troca-{n}.png"); return f"{n} {len(fr)}"
def ult(b): I = Image.open(f"{D}/troca-{b}.png").convert("RGBA"); return I.crop((I.width - I.height, 0, I.width, I.height))
def anim(n):
    b, d, t = ANIM[n]; I = lado() if b == "lado" else ult(b); fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(I), "description": t, "frame_count": 8, "no_background": True, "drift_threshold": 0, "direction": d, "view": "side", "subject_description": KN})))
    w = fr[0].width; o = Image.new("RGBA", (w * len(fr), fr[0].height)); [o.paste(x, (i * w, 0)) for i, x in enumerate(fr)]; o.save(f"{D}/anim-{n}.png"); return f"{n} {len(fr)}"
def seg(f, q):
    try: return f(q)
    except BaseException as e: return f"{q} ERRO {str(e)[:260]}"
if __name__ == "__main__":
    F, T = {"anim": (anim, ANIM), "troca": (troca, TROCA)}[sys.argv[1]]
    with ThreadPoolExecutor(4) as ex: [print(r, flush=True) for r in ex.map(lambda q: seg(F, q), sys.argv[2:] or list(T))]
    print("saldo", balance()["subscription"]["generations"])
