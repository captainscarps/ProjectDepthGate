#!/usr/bin/env python3
"""Heróis da campanha cortando lenha — PixelLab. Parte do herói com a vara de pesca (scripts/art-src/pesca/<classe>-rod.png: arma
guardada, mãos à frente), troca a vara por um machado (edit-images-v2) e anima o golpe (animate-pixminimax, 256 px).
Saída em scripts/art-src/lenha: <classe>-base.png e <classe>-chop.png (tira de 9 quadros; o 0 é a base). Montagem: build_lenha_herois.py
Uso: PIXELLAB_API_KEY=… python3 scripts/gerar_lenha_herois.py base|chop [classe…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from pixellab_api import post, job, images_of, b64, balance
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 256
P = os.path.join(ROOT, "scripts/art-src/pesca"); O = os.path.join(ROOT, "scripts/art-src/lenha")
SUBJ = {
 "warrior": "an armoured knight with a closed steel helmet, white fur collar, plate armour, round shield on his back and a sheathed sword at the hip",
 "berserker": "a samurai in dark navy blue lamellar armour with gold trim, a horned kabuto helmet and a red face mask, sheathed katana at the hip",
 "archer": "a samurai archer in green lamellar armour with a white crested helmet, bow and quiver of arrows on his back",
 "mage": "a slender woman mage in a dark purple hooded cloak over a crimson robe with gold trim",
 "rogue": "a woman rogue with a dusty purple hood, brown leather top, bare arms, brown trousers and boots, daggers sheathed at the belt",
 "necromancer": "a gaunt necromancer in a long dark brown hooded robe, his bone staff with a red orb strapped on his back",
 "hunter": "a hunter with a wide conical straw hat, thick orange fur cloak, dark bracers and boots, a crossbow on his back",
 "shaman": "an indigenous Amazonian warrior woman with a very long black ponytail tied with green leaves, red face paint, green leaf top and loincloth, green arm and shin wraps",
 "druid": "a druid in a long green leafy hooded cloak with small antlers, wooden staff with a green gem on the back",
}
# armaduras únicas e cabeça descoberta das lendárias (mesma lista da pesca)
SUBJ.update({
 "warrior-saqueador": "a viking raider with long blond hair and beard, brown fur collar, steel shoulder plates, leather tunic, blue trousers, round wooden shield on his back and a sheathed sword at the hip",
 "warrior-dh": "a knight in dark red and black dragon scale armour, closed red helmet with a flaming orange crest, round shield on his back and a sheathed sword at the hip",
 "warrior-templario": "a bearded templar knight with a brown hood, chain mail, a long white tabard with a red cross, white shield on his back and a sheathed sword at the hip",
 "warrior-nh": "a bareheaded dark haired bearded knight in polished steel plate armour with a white fur collar, round shield on his back and a sheathed sword at the hip",
 "berserker-oni": "a samurai in engraved silver armour with a silver horned oni mask helmet, black and gold plated skirt, sheathed katana at the hip",
 "berserker-ronin": "a ronin samurai with a black topknot and headband, worn dark red lamellar armour, black trousers and straw sandals, sheathed katana at the hip",
 "berserker-nh": "a bareheaded samurai with a black topknot in dark navy blue lamellar armour with gold trim, sheathed katana at the hip",
 "archer-rubro": "a samurai archer in crimson red and black armour with a black horned helmet and a red demon mask, golden bow and quiver of arrows on his back",
 "archer-kyudo": "a kyudo archer with a black topknot, one bare shoulder, black kimono top, long dark green hakama trousers and white socks, bow and quiver on his back",
 "archer-nh": "a bareheaded samurai archer with a black topknot in green lamellar armour, bow and quiver of arrows on his back",
 "mage-vendaval": "a slender woman mage with very long teal hair and a golden tiara, long red cape over a red robe with gold trim",
 "mage-nh": "a slender woman mage with long black hair, dark purple cloak over a crimson robe with gold trim",
 "rogue-esmeralda": "a woman with long black hair and a golden tiara, emerald green dress with gold armour details, long green sleeves and golden sandals",
 "rogue-nh": "a woman rogue with red hair in a ponytail, brown leather top, bare arms, brown trousers and boots, daggers sheathed at the belt",
 "necromancer-ossos": "a skeletal necromancer with a skull face in a ragged dark purple hooded robe, bone ribs showing, a staff with a purple crystal strapped on his back",
 "necromancer-nh": "a gaunt bald grey skinned necromancer in a long dark brown robe, his bone staff with a red orb strapped on his back",
 "hunter-lobo": "a red bearded hunter with a grey hood, thick grey wolf fur collar, long grey cloak and trousers, a crossbow on his back",
 "hunter-nh": "a hunter with messy black hair, thick orange fur cloak, dark bracers and boots, a crossbow on his back",
 "druid-corvo": "a druid with a black wolf-like feathered hood, long cloak of black raven feathers, dark leather, wooden staff on the back",
 "druid-selvagem": "a wild druid with a white painted bone mask, black hair with small horns, fur shoulders, leather and grass skirt, a leafy staff on the back",
 "druid-nh": "a bearded druid with long brown hair and a leaf crown, long green leafy cloak, wooden staff with a green gem on the back",
 "shaman-penas": "an indigenous warrior woman with a big white feathered headdress, long black hair, light leather top and loincloth, fur boots, a blue-tipped spear on her back",
})
AX = {"shaman": "the axe takes the place of the blue-tipped spear, which is gone; "}      # correções de texto por classe
def canvas(c):
    if c == "shaman":      # a folha de pesca da Araí é da arte antiga: parte do sprite atual, em tamanho nativo (128)
        r = Image.open(os.path.join(ROOT, "assets/pixel-art/characters/shaman-pack-t0-body.png")).convert("RGBA").crop((0, 0, 128, 128))
        im = Image.new("RGBA", (F, F)); im.paste(r, (56, 112), r); return im
    r = Image.open(os.path.join(P, f"{c}-rod.png")).convert("RGBA"); im = Image.new("RGBA", (F, F))
    im.paste(r, (18, F - 192 - 2), r); return im
def base(c, seed=11):
    dst = os.path.join(O, f"{c}-base.png")
    if os.path.exists(dst): return c + " já existe"
    L = images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(canvas(c)), "width": F, "height": F}],
        "image_size": {"width": F, "height": F}, "seed": seed, "no_background": True,
        "description": "replace the " + ("spear" if c == "shaman" else "fishing rod") + " with a sturdy woodcutter's felling axe: a wooden handle gripped with both hands in front of the body, a steel axe head at the "
        "upper end with the sharp blade facing right; nothing of the old pole remains; " + AX.get(c, "") +
        "keep the character exactly the same: same face, outfit, colours, size, position, side pose facing right and pixel art style"})))
    L[0].convert("RGBA").save(dst); return c + " base ok"
def chop(c, seed=None):
    dst = os.path.join(O, f"{c}-chop.png")
    if os.path.exists(dst): return c + " já existe"
    b = {"first_frame": b64(Image.open(os.path.join(O, f"{c}-base.png"))), "frame_count": 8, "no_background": True, "drift_threshold": 0,
         "direction": "east", "subject_description": SUBJ[c] + ", holding a woodcutter's axe with both hands",
         "initial_pose": "standing in side view facing right, holding an axe with both hands",
         "description": "chopping firewood, side view facing right: raises the axe with both hands high over the head and behind, then swings it down hard in front "
         "to the right until the blade hits low at knee height with the back bent, then lifts the axe back to the starting pose; feet stay planted, one axe only"}
    if seed: b["seed"] = seed
    fr = images_of(job(post("/animate-pixminimax", b)))
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f if f.size == (F, F) else f.resize((F, F), Image.NEAREST), (i * F, 0))
    st.save(dst); return f"{c} chop {len(fr)} quadros"
if __name__ == "__main__":
    a = balance()["subscription"]["generations"]; fn = {"base": base, "chop": chop}[sys.argv[1]]
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(fn, sys.argv[2:] or list(SUBJ)): print(r, flush=True)
    n = balance()["subscription"]["generations"]; print("custo", a - n, "saldo", n)
