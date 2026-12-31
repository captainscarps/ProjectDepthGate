#!/usr/bin/env python3
"""Caminhada de costas e de frente para quem só tinha desenho de lado (PixelLab, a partir do próprio sprite do jogo).
Entrada: /tmp/audi/anims.json (auditoria: primeiro quadro de cada animação de andar). Uso: PIXELLAB_API_KEY=... gerar_direcoes.py <textura>…
Passo 1 rot: oito vistas → scripts/art-src/direcoes/<t>-rot.png · passo 2 anda: <t>-costas.png e <t>-frente.png (9 quadros: 0 = parado)."""
import base64, io, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art-src/direcoes"); DB = json.load(open("/tmp/audi/anims.json"))
VISTA = json.load(open(D + "/vistas.json")) if os.path.exists(D + "/vistas.json") else {}          # textura: [frente, costas] quando a ordem padrão não serve
FRENTE, COSTAS = 7, 3                                                                              # desenho original olha para a direita (leste)
def base(t):
    k = t + "-walk" if t + "-walk" in DB else t + "-fly"; v = DB[k]; im = Image.open(io.BytesIO(base64.b64decode(v["png"].split(",")[1]))).convert("RGBA").crop((0, 0, v["w"], v["h"])); n = max(128, v["w"], v["h"]) if max(v["w"], v["h"]) <= 128 else 256
    q = Image.new("RGBA", (n, n)); s = 1 if max(im.size) <= n else n / max(im.size); im = im.resize((round(im.width * s), round(im.height * s)), 0) if s != 1 else im; q.paste(im, ((n - im.width) // 2, n - im.height if im.height < n else 0)); return q
def fita(L, f): w, h = L[0].size; o = Image.new("RGBA", (w * len(L), h)); [o.paste(x, (i * w, 0)) for i, x in enumerate(L)]; o.save(f)
def tenta(f, *a):
    for i in range(3):
        try: return f(*a)
        except SystemExit as e:
            if i == 2: raise
            time.sleep(8)
def rot(t): f = f"{D}/{t}-rot.png"; os.path.exists(f) or fita(tenta(lambda: images_of(job(post("/generate-8-rotations-v3", {"first_frame": b64(base(t)), "first_frame_direction": "east", "no_background": True})))), f)
def anda(t):
    R = Image.open(f"{D}/{t}-rot.png").convert("RGBA"); w = R.height; fr, co = VISTA.get(t, [FRENTE, COSTAS])
    for nome, i, dr, tx in (("frente", fr, "south", "moves towards the viewer, front view"), ("costas", co, "north", "moves away from the viewer, back view")):
        f = f"{D}/{t}-{nome}.png"
        if not os.path.exists(f): fita(tenta(lambda: images_of(job(post("/animate-pixminimax", {"first_frame": b64(R.crop((i * w, 0, i * w + w, w))), "description": tx + ", walking cycle, legs alternating, same size and same position, stays in place, loops seamlessly", "frame_count": 8, "no_background": True, "drift_threshold": 0, "direction": dr, "view": "side"})))), f)
if __name__ == "__main__":
    for t in [a for a in sys.argv[1:] if a[0] != "-"]:
        try: rot(t); "--rot" in sys.argv or anda(t); print(t, "ok", flush=True)
        except SystemExit as e: print(t, "ERRO", str(e)[:200], flush=True)
