#!/usr/bin/env python3
"""Rotina dos moradores (p216.447), arte no PixelLab: caminhada de lado/costas/frente de quem só trabalhava parado, casas novas do Refúgio
e animais da fazenda dormindo. Saída: scripts/art-src/rotina/ (pula o que já existe). Uso: PIXELLAB_API_KEY=... gerar_rotina.py nome…
Folhas finais: scripts/build_rotina.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ThreadPoolExecutor
import gerar_irkal as K
from pixellab_api import post, job, images_of, b64
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"; A = R + "assets/pixel-art/"; D = R + "scripts/art-src/rotina"; os.makedirs(D, exist_ok=True); K.D = D; K.DIREITA = set(); K.VISTA = {n: {"north": 4} for n in ("rapaz", "moca", "lavrador", "elfa", "scarps", "ziel", "esposa")}
def rec(f, w, h, i, esq, alt=100):   # recorta o quadro i, deixa com `alt` px de altura num quadro de 128 e olhando para a esquerda
    im = Image.open(A + f).convert("RGBA"); c = im.width // w; q = im.crop((i % c * w, i // c * h, i % c * w + w, i // c * h + h)); q = q.crop(q.point(lambda v: 255 if v > 90 else 0).getchannel("A").getbbox()); s = min(1, alt / q.height); q = q.resize((round(q.width * s), round(q.height * s)), 1) if s < 1 else q
    a = q.getchannel("A").point(lambda v: 255 if v > 120 else 0); q.putalpha(a); q = q if esq else q.transpose(0); o = Image.new("RGBA", (128, 128)); o.paste(q, ((128 - q.width) // 2, 122 - q.height)); return o
G = {   # nome: (arquivo, w, h, quadro, já olha para a esquerda?, quem é)
 "ferreiro": ("npc/ferreiro.png", 192, 192, 16, 1, "muscular old blacksmith man with grey hair and short grey beard, tattooed arms, long brown leather apron over bare chest, dark trousers, leather boots and bracers, empty hands"),
 "farias": ("npc/farias.png", 192, 192, 0, 0, "stocky old tavern keeper man with white beard and brown flat cap, dark green shirt, long wine red apron, dark boots, empty hands"),
 "sarah": ("npc/sarah.png", 128, 128, 0, 0, "young herbalist woman with wavy copper hair, green blouse with golden trim and long skirt"),
 "mercador": ("hub/merchant-npc.png", 128, 128, 0, 0, "mysterious hooded merchant in a dark purple hooded cloak, face hidden in shadow"),
 "scarps": ("navio/scarps-prov.png", 128, 128, 0, 0, "pirate captain man with dark hair and red bandana, open shirt, dark trousers and boots"),
 "ziel": ("npc/ziel.png", 128, 192, 0, 1, "old farmer man with white hair and beard, red vest over white shirt, brown trousers and boots, walking with a wooden cane"),
 "esposa": ("npc/esposa.png", 128, 192, 0, 1, "farmer woman with long reddish brown hair, glasses, ochre yellow long dress"),
 "rapaz": ("valdrak/npc/camp-rapaz-2.png", 128, 128, 0, 0, "young villager man"), "moca": ("valdrak/npc/camp-moca-1.png", 128, 128, 0, 0, "village woman with dark hair in a long dark purple skirt"),
 "lavrador": ("valdrak/npc/camp-lavrador-1.png", 128, 128, 0, 0, "peasant farm worker man"), "elfa": ("valdrak/npc/elf-3-0.png", 128, 128, 0, 0, "elf villager"),
}
def base(n):
    f = f"{D}/{n}-0.png"
    if os.path.exists(f): return
    a = G[n]; im = rec(*a[:5])
    if n == "ferreiro": im = images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(im), "width": 128, "height": 128}], "image_size": {"width": 128, "height": 128}, "no_background": True, "description": "remove the anvil and the wooden stump completely, the same blacksmith man now stands upright in side view facing left, full legs and boots visible, both arms relaxed at his sides, empty hands, same size, same pixel art style"})))[0]
    im.save(f)
def gente(n): base(n); return "base " + n if "--base" in sys.argv else K.pessoa(n, n + "-0", G[n][5], ("walk", "walk-n", "walk-s"))
EC = ", medieval fantasy village house for a top-down RPG, straight front view with the roof seen slightly from above, one closed wooden door in the lower middle touching the ground, pixel art game asset matching the reference houses in scale, outline, colors and light, crisp pixels, no ground, no grass, no shadow, no text, no people, transparent background"
CASAS = {
 "ferreiro": (136, 136, "the blacksmith family home, sturdy two storey cottage with grey fieldstone ground floor, white plaster and dark timber framing above, dark red tiled gable roof, one stone chimney on the right, two small windows with blue shutters, an iron horseshoe over the door"),
 "gatos": (120, 120, "a small cozy cottage with warm ochre plaster walls, mossy brown wooden shingle roof, round attic window, two small square windows with flower boxes, little climbing ivy on one side"),
 "mercador": (128, 128, "a tidy merchant townhouse with teal blue wooden planks walls, light timber corners, slate grey gable roof, two small windows with violet curtains, a small hanging lantern beside the door"),
 "estalagem": (184, 144, "a wide two storey roadside inn, fieldstone ground floor and timber framed cream upper floor with a row of four small windows, broad brown thatched roof with two chimneys, one wide door in the middle under a small wooden awning, a blank hanging wooden sign with a bed carved on it"),
}
def casa(n):
    f = f"{D}/casa-{n}-0.png"
    if os.path.exists(f): return
    w, h, d = CASAS[n]; P = Image.open(A + "hub/village/house.png").convert("RGBA").crop((0, 0, 208, 160)); at = __import__("json").load(open(A + "hub/village/props.json"))["frames"]; at = at["cabin"] if isinstance(at, dict) else next(x for x in at if x["filename"] == "cabin"); q = at["frame"]; C = Image.open(A + "hub/village/props.png").convert("RGBA").crop((q["x"], q["y"], q["x"] + q["w"], q["y"] + q["h"]))
    return K.grava("casa-" + n, images_of(job(post("/generate-image-v2", {"description": d + EC, "image_size": {"width": w, "height": h}, "no_background": True, "reference_images": [{"image": b64(x), "size": {"width": x.width, "height": x.height}, "usage_description": "neighbouring house of the same village: copy its pixel art style, scale of door and windows, and light"} for x in (P, C)]}))))
DORME = {"vacas": (112, 96, 15, 13, 3, "the same cow lying down on the ground asleep, legs folded under the body, head resting low, eyes closed"), "porcos": (96, 72, 15, 13, 3, "the same pig lying down on its belly asleep, legs folded under the body, snout on the ground, eyes closed"), "aves": (48, 48, 15, 13, 6, "the same bird sitting down asleep on the ground like a round loaf, legs hidden, head tucked, eyes closed")}
def dorme(n):
    if os.path.exists(f"{D}/dorme-{n}-0.png"): return
    w, h, c, q, L, d = DORME[n]; im = Image.open(A + f"fazenda/{n}.png").convert("RGBA"); E = [im.crop((q * w, r * h, q * w + w, r * h + h)) for r in range(L)]
    return K.grava("dorme-" + n, images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(x), "width": w, "height": h} for x in E], "image_size": {"width": w, "height": h}, "no_background": True, "description": d + ", same colors and markings, same size, side view facing right, pixel art"}))))
KP = {"ferreiro": 1, "gatos": 3, "mercador": 0, "estalagem": 0}
def porta(n):   # porta na altura de um adulto (28 px): a primeira versão tinha 19 px
    if os.path.exists(f"{D}/portac-{n}-0.png"): return
    I = Image.open(f"{D}/casa-{n}-{KP[n]}.png").convert("RGBA"); return K.grava("portac-" + n, images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(I), "width": I.width, "height": I.height}], "image_size": {"width": I.width, "height": I.height}, "no_background": True, "description": "make the front door much taller, a tall wooden door whose top reaches the horizontal beam that divides the floors and whose bottom touches the ground, and a little wider, so an adult can walk through it upright; keep the rest of the house, its windows, roof, colors, outline and size exactly the same"}))))
def avulso(n):   # barraca coberta (fechada) e a placa de fechado usada no lugar do retrato
    if os.path.exists(f"{D}/{n}-0.png"): return
    if n == "barraca-fechada": im = Image.open(A + "hub/stall.png").convert("RGBA"); im = im if im.width % 4 == 0 else im; w, h = im.size; return K.grava(n, images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(im), "width": w, "height": h}], "image_size": {"width": w, "height": h}, "no_background": True, "description": "the same market stall closed for the night: the counter and all goods are fully covered by a plain beige canvas tarp tied with ropes, lantern off, same awning, same size and position, pixel art"}))))
    if n == "bigorna": im = Image.open(A + "npc/ferreiro.png").convert("RGBA").crop((0, 192, 192, 384)); return K.grava(n, images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(im), "width": 192, "height": 192}], "image_size": {"width": 192, "height": 192}, "no_background": True, "description": "remove the blacksmith man completely, keep only the anvil standing on its wooden stump, with the hammer resting on top of the anvil, exactly same position, size and pixel art style"}))))
    return K.grava(n, images_of(job(post("/generate-image-v2", {"description": "a wooden closed-for-the-night shop sign hanging from a wrought iron bracket with two small chains, a crescent moon and three stars carved and painted in pale gold on dark wood, a small unlit lantern beside it, detailed painterly pixel art RPG dialogue illustration, dark outline, no letters, no text, transparent background", "image_size": {"width": 128, "height": 128}, "no_background": True}))))
def faz(n):
    try: return n, gente(n) if n in G else casa(n[5:]) if n.startswith("casa-") else porta(n[7:]) if n.startswith("portac-") else dorme(n[6:]) if n.startswith("dorme-") else avulso(n)
    except SystemExit as e: return n, "ERRO " + str(e)[:300]
if __name__ == "__main__":
    with ThreadPoolExecutor(4) as ex: [print(*r, flush=True) for r in ex.map(faz, [a for a in sys.argv[1:] if a[0] != "-"])]
