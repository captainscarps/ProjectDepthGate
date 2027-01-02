#!/usr/bin/env python3
"""Heróis (e dois fregueses) dormindo debruçados nas mesas da taverna (PixelLab). Pose: referência do Rafael; rosto e roupa: o retrato e o boneco de cada um.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_dormindo.py <id>…  → scripts/art-src/taverna-dorme/<id>-<i>.png"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, balance, b64
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = R + "/scripts/art-src/taverna-dorme"; PX = R + "/assets/pixel-art/"
BASE = ("fast asleep, slumped forward facing the viewer, both forearms folded flat in front, head resting heavily on the folded arms and turned to the side, eyes closed, shoulders and upper back visible behind the head, "
        "only the upper body, cut straight along the bottom edge of the forearms, no table, no chair, no mug, no candle, no letters, no weapon, highly detailed 16-bit pixel art, crisp pixels, thin dark outline, soft warm light, transparent background. Character: ")
C = {
 "warrior": "knight in polished silver plate armor with a closed visor great helm and a white fur collar, asleep with the helmet still on, steel vambraces and gauntlets folded as a pillow",
 "berserker": "samurai in dark navy blue armor with a plain navy kabuto helmet without horns, a red cloth covering the nose and mouth, orange lacing, eyes closed",
 "archer": "young samurai archer with long black hair, green and white lacquered armor, white and green kabuto helmet with two short horns, eyes closed",
 "rogue": "slender young woman thief, dark purple hood with thin gold trim, purple cloth mask over nose and mouth, brown leather bodice, bare upper arms, brown leather bracers, eyes closed",
 "mage": "young woman sorceress in a dark indigo hooded cloak with thin gold trim, crimson and violet robe sleeves with gold cuffs, eyes closed",
 "druid": "old man druid with a grey beard, green hood with two small brown deer antlers, green cloak with brown fur at the shoulders, wide green sleeves, eyes closed",
 "shaman": "young brazilian indigenous woman, brown skin, long black hair tied in a high ponytail, red painted band across the eyes, two green feathers in the hair, bare arms with green bracelets, green top, eyes closed",
 "necromancer": "pale gaunt man in a black hooded robe with wide dark sleeves, thin gold clasp at the neck, grey pale hands, eyes closed",
 "hunter": "man wearing a wide conical straw hat tilted over the face, orange fur coat with thick fluffy sleeves, black hair, eyes closed",
 "fregues": "chubby old villager, bald on top with white side hair and white moustache, beige linen shirt with rolled sleeves and a brown vest, eyes closed",
 "freguesa": "middle aged village woman with auburn hair in a loose bun, faded teal dress with long sleeves and a cream shawl, eyes closed",
}
CENA = ("seen from the front and slightly above, one person fast asleep on a wooden chair behind a small sturdy wooden tavern table, head resting on folded arms on the tabletop, eyes closed, legs and boots visible under the table on both sides of the central table leg, "
        "a lit candle in a dark dish on the left end of the tabletop and a wooden beer mug on the right end, no letters, no floor, no weapon, highly detailed 16-bit pixel art, crisp pixels, thin dark outline, transparent background. The sleeper: ")
def cena(n):
    c = Image.open(D + "/cena.png"); refs = [{"image": b64(c), "size": {"width": c.width, "height": c.height}, "usage_description": "copy this exact composition: same table, chair, candle, mug, pose, camera and proportions; replace only the person"}]
    if n != "vazia":
        i = {"warrior": 2, "berserker": 1, "archer": 2, "rogue": 2, "mage": 2, "druid": 2, "shaman": 2, "necromancer": 2, "hunter": 3, "fregues": 3, "freguesa": 0}[n]; f = Image.open(f"{D}/{n}-{i}.png").convert("RGBA"); refs.append({"image": b64(f), "size": {"width": f.width, "height": f.height}, "usage_description": "the person who is asleep: same face, headgear, clothes and colors"})
        if os.path.exists(f"{PX}rotina/heroi-{n}.png"): b = Image.open(f"{PX}rotina/heroi-{n}.png").convert("RGBA").crop((0, 0, 128, 128)); refs.append({"image": b64(b), "size": {"width": 128, "height": 128}, "usage_description": "the same person standing: use these legs, boots and clothes under the table"})
    d = CENA + C[n] if n != "vazia" else "an empty small sturdy wooden tavern table with an empty wooden chair behind it, central table leg with a cross foot, an unlit candle in a dark dish on the left end of the tabletop, nobody there, no mug, seen from the front and slightly above, no floor, highly detailed 16-bit pixel art, crisp pixels, thin dark outline, transparent background"
    L = images_of(job(post("/generate-image-v2", {"description": d, "image_size": {"width": 160, "height": 160}, "no_background": True, "reference_images": refs})))
    for i, im in enumerate(L): im.save(f"{D}/mesa-{n}-{i}.png")
    return n, len(L), L[0].size
OBJ = {"vela": "a single lit half-melted cream candle standing in a small round dark iron dish with a tiny orange flame", "caneca": "a single wooden beer mug with two iron bands, iron handle on the right and a little foam dripping"}
def objeto(n):
    L = images_of(job(post("/generate-image-v2", {"description": OBJ[n] + ", seen slightly from above, highly detailed 16-bit pixel art game prop, crisp pixels, thin dark outline, centered, transparent background", "image_size": {"width": 48, "height": 48}, "no_background": True})))
    for i, im in enumerate(L): im.save(f"{D}/{n}-{i}.png")
    return n, len(L), L[0].size
def um(n):
    if n.startswith("mesa:"): return cena(n[5:])
    if n in OBJ: return objeto(n)
    pose = Image.open(D + "/pose.png"); refs = [{"image": b64(pose), "size": {"width": pose.width, "height": pose.height}, "usage_description": "the exact sleeping pose, camera angle and framing to copy; do not copy this person, his clothes or his eyepatch"}]
    if os.path.exists(f"{PX}heroes-p/{n}-p-calm.png"):
        f = Image.open(f"{PX}heroes-p/{n}-p-calm.png").convert("RGBA"); f.thumbnail((192, 192)); b = Image.open(f"{PX}rotina/heroi-{n}.png").convert("RGBA").crop((0, 0, 128, 128))
        refs += [{"image": b64(f), "size": {"width": f.width, "height": f.height}, "usage_description": "the character to draw: same face, headgear and colors"}, {"image": b64(b), "size": {"width": 128, "height": 128}, "usage_description": "the same character standing: same outfit and colors"}]
    L = images_of(job(post("/generate-image-v2", {"description": BASE + C[n], "image_size": {"width": 128, "height": 96}, "no_background": True, "reference_images": refs})))
    for i, im in enumerate(L): im.save(f"{D}/{n}-{i}.png")
    return n, len(L), L[0].size
if __name__ == "__main__":
    a = balance()["subscription"]["generations"]
    with ThreadPoolExecutor(3) as x:
        for r in x.map(um, sys.argv[1:] or [*C, *OBJ]): print(r, flush=True)
    print("custo", round(a - balance()["subscription"]["generations"], 1), "restam", round(balance()["subscription"]["generations"]))
