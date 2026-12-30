#!/usr/bin/env python3
"""Rostos de fala dos NPCs que não tinham retrato ou usavam o próprio boneco ampliado (p216.432).
  PIXELLAB_API_KEY=... python3 scripts/gerar_rostos_npc.py rosto|expr [nomes]   → scripts/art-src/rostos/  (expr nasce do rosto escolhido em escolhas.json)
  python3 scripts/gerar_rostos_npc.py monta                                    → assets/pixel-art/npc/<nome>-p-<expressão>.png"""
import os, sys, json
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = f"{R}/scripts/art-src/rostos"; A = f"{R}/assets/pixel-art"
def corte(f, x, y, w, h, k=2): return Image.open(f"{A}/{f}").convert("RGBA").crop((x, y, x + w, y + h)).resize((w * k, h * k), Image.NEAREST)
N = {  # nome: (descrição, recorte do boneco em jogo)
 "aprendiz": ("Brokk, a stout young blacksmith's apprentice and miner, pointed dark red cloth hood, thick short black beard, big nose, strong neck, dark red tunic, honest friendly look", ("npc/aprendiz.png", 0, 0, 80, 66)),
 "menino": ("a lost small boy about nine years old, messy dark brown hair with lighter tips, dirty cheeks, big tired eyes, worn grey tunic with a leather strap across the chest, cute child proportions", ("npc/menino.png", 0, 0, 64, 77)),
 "senhora": ("a very old kind-looking woman of the woods, dark red headscarf hood, wrinkled face, gentle grandmother smile that is slightly unsettling, yellow shawl over a pale lilac dress", ("npc/velha.png", 0, 0, 48, 68)),
 "bruxa": ("the same old woman revealed as an evil witch, dark red hood, grey green sickly wrinkled skin, long crooked nose, glowing yellow eyes, sharp grin with few teeth, yellow shawl over a pale lilac dress", ("npc/velha.png", 0, 0, 48, 68)),
 "mercador": ("a mysterious hooded merchant, deep dark purple hood hiding the eyes in shadow, only two faint violet glints and a sly crooked smile with a thin goatee visible, purple cloak with brass clasps", ("hub/merchant-npc.png", 0, 0, 0, 0)),
 "hana": ("Hana, a japanese tea house owner woman about thirty, black hair in a simple bun with a wooden comb, light lilac kimono with a cream apron, calm welcoming smile, edo period", ("kagoshima/gente-moradora.png", 0, 128, 128, 128)),
 "moradora": ("a japanese village woman about forty five, tired kind face, white cotton cloth tied over the hair, brown and indigo striped work kimono, edo period", ("kagoshima/gente-moradora.png", 0, 128, 128, 128)),
 "morador": ("a japanese village man about forty, tanned face, short topknot, short stubble, indigo work jacket with a towel around the neck, edo period", ("kagoshima/gente-morador.png", 0, 128, 128, 128)),
 "tengu": ("Lord Tengu, a proud japanese demon, red skin, very long nose, white wild eyebrows and hair, black feather wings behind the shoulders, small black priest cap, cold yellow eyes, dark warrior monk robes", ("bosses/boss-tengu.png", 0, 0, 0, 0)),
 "observador": ("the Observer, an ancient floating eldritch being, one single huge red eye in a dark violet fleshy round body, wide mouth full of fangs, several thin tentacles each ending in a small red eye, dark mist around it", ("bosses/boss-beholder.png", 0, 0, 0, 0)),
}
EX = {"calm": "relaxes into a calm neutral expression, mouth closed", "smile": "smiles warmly with the mouth and the eyes", "sadness": "becomes very sad, eyebrows raised in the middle, eyes looking down, mouth turned down", "aggression": "becomes angry, eyebrows down, teeth clenched", "special": "becomes surprised, eyes wide open, mouth open"}
COM = {"aprendiz": list(EX), "menino": list(EX), "senhora": ["smile", "aggression"], "bruxa": ["aggression"], "mercador": ["smile"], "hana": ["smile"]}
def escolha(n): return json.load(open(f"{D}/escolhas.json")).get(n, 0)
def ref(n):
    f, x, y, w, h = N[n][1]
    if w: return corte(f, x, y, w, h)
    I = Image.open(f"{A}/{f}").convert("RGBA"); q = I.height if I.height < 260 else 256; q = 64 if n == "mercador" else q; return I.crop((0, 0, min(q, I.width), min(q, I.height)))
def rosto(n):
    from pixellab_api import post, job, images_of, b64
    r, e = ref(n), Image.open(f"{A}/npc/ziel-p-talk.png").convert("RGBA")
    L = images_of(job(post("/generate-image-v2", {"description": "dialogue portrait bust, head and shoulders, of " + N[n][0] + ", face seen from the front slightly turned, detailed painterly pixel art RPG dialogue portrait, crisp pixels, dark outline, no frame, no text, transparent background, shoulders touching the bottom edge", "image_size": {"width": 128, "height": 128},
        "reference_images": [{"image": b64(r), "size": {"width": r.width, "height": r.height}, "usage_description": "the in-game sprite of the same character: keep hair, colors and clothes"}, {"image": b64(e), "size": {"width": 128, "height": 128}, "usage_description": "art style reference only: portrait framing, pixel density and shading"}]})))
    [i.convert("RGBA").save(f"{D}/{n}-{k}.png") for k, i in enumerate(L)]; return f"{n} {len(L)}"
def expr(q):
    from pixellab_api import post, job, images_of, b64
    n, e = q.split("."); fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(Image.open(f"{D}/{n}-{escolha(n)}.png")), "description": "portrait, only the face moves: " + EX[e] + " and holds the expression; head, hair, clothes and position stay still", "frame_count": 8, "no_background": True, "drift_threshold": 0, "direction": "south", "view": "side", "subject_description": N[n][0][:300]})))
    w = fr[0].width; o = Image.new("RGBA", (w * len(fr), w)); [o.paste(x, (i * w, 0)) for i, x in enumerate(fr)]; o.save(f"{D}/{n}.{e}.png"); return f"{q} {len(fr)}"
def limpa(i):
    import numpy as np; a = np.array(i.convert("RGBA")); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); b = a[-10:]; b[(b[..., :3].min(2) > 228)] = 0; a[a[..., 3] == 0] = 0   # risco branco que às vezes sai no rodapé
    y = np.nonzero(a[..., 3].any(1))[0].max(); a = np.roll(a, 127 - y, 0); return Image.fromarray(a)
def monta():
    for n in N:
        b = limpa(Image.open(f"{D}/{n}-{escolha(n)}.png")); n0 = {"senhora": "velha"}.get(n, n)
        for e in ["talk", *EX]:
            f = f"{D}/{n}.{e}.png"; i = b
            if os.path.exists(f): I = Image.open(f); i = limpa(I.crop((I.width - I.height, 0, I.width, I.height)))
            if e == "talk" or n in ("aprendiz", "menino") or os.path.exists(f): i.quantize(200, method=Image.FASTOCTREE, dither=Image.NONE).save(f"{A}/npc/{n0}-p-{e}.png", optimize=True)
def seg(f, q):
    try: return f(q)
    except BaseException as e: return f"{q} ERRO {str(e)[:260]}"
if __name__ == "__main__":
    if sys.argv[1] == "monta": monta(); sys.exit()
    from pixellab_api import balance
    F, T = {"rosto": (rosto, list(N)), "expr": (expr, [f"{n}.{e}" for n in COM for e in COM[n]])}[sys.argv[1]]
    with ThreadPoolExecutor(5) as ex: [print(r, flush=True) for r in ex.map(lambda q: seg(F, q), sys.argv[2:] or T)]
    print("saldo", balance()["subscription"]["generations"])
