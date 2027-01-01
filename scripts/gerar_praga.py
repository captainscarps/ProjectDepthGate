#!/usr/bin/env python3
"""A Carga (missão da Ladina e do Necromante): o Doutor Corvin no PixelLab. Única arte nova de personagem da missão.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_praga.py conceito | giro <opção> | anim <nome>…   → scripts/art-src/praga/corvin/"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64, balance
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art-src/praga/corvin"); os.makedirs(D, exist_ok=True); W = 192
SUJ = "Doctor Corvin, a tall gaunt sinister plague doctor of 1720 France, bone white leather plague mask with a long curved beak and round dark glass eyes, wide brimmed flat black hat, long black waxed coat reaching the ankles with a short shoulder cape and worn grey stained hem, black gloves and boots, leather belt with small glowing pale blue glass flasks, a small bronze hand bell hanging from the belt, a long steel surgeon bone saw in his right hand held low"
EST = ", full body standing, three-quarter side view facing right, head to boots visible, realistic adult proportions about seven heads tall with a small head, dark fantasy, detailed 16-bit pixel art RPG boss character, crisp pixels, thin dark outline, soft light from the upper left, muted cold colors, no ground, no shadow, no text, single character centered, transparent background"
LOOP = ", loops seamlessly"
MV = {   # nome: (vista do giro: 0 = pose aprovada, 1 lado, 2 costas de viés, 7 frente; direção; movimento)
 "idle": (0, "east", "stands still and sinister, breathing slowly, coat hem swaying a little, head tilts slightly like a bird" + LOOP),
 "walk": (1, "east", "walks forward with calm straight steady steps, long coat swaying, saw held low" + LOOP),
 "walk-n": (2, "north-east", "walks away from the camera with calm straight steady steps, long coat swaying, saw held low" + LOOP),
 "walk-s": (7, "south", "walks toward the camera with calm straight steady steps, long coat swaying, saw held low" + LOOP),
 "estocada": (1, "east", "pulls the saw arm far back behind the body and holds it as a warning, then lunges forward with one long fast thrust of the bone saw straight ahead to the right"),
 "frasco": (0, "east", "reaches into the coat with the free left hand, takes out a small glowing blue flask, swings the arm back and throws it forward to the right, hand ends empty and extended"),
 "sino": (0, "east", "raises both hands above the head, grabs a hanging bell rope and pulls it down hard with both hands, bending the knees, then lets it rise again"),
 "dano": (0, "east", "is hit, recoils one short step backwards, shoulders hunched, then recovers his stance"),
 "morte": (0, "east", "is defeated, drops the saw, falls to his knees and collapses forward on the ground, the white beak mask comes off and rolls away to the right, lies still")}
MV.update({   # segunda passada: passo bem marcado de frente e de costas, e o fim da estocada sem risco branco
 "walk-n2": (2, "north-east", "walking cycle, strides away from the camera with long clear steps, knees bending, each boot clearly lifting off the ground and stepping forward in turn, coat hem swinging from side to side" + LOOP),
 "walk-s2": (7, "south", "walking cycle, strides toward the camera with long clear steps, knees bending, each boot clearly lifting off the ground and stepping forward in turn, coat hem swinging from side to side" + LOOP),
"walk-n3": (2, "north-east", "walking cycle away from the camera with long clear steps, each boot lifting and stepping forward in turn, the right arm stays down firmly holding the big steel bone saw, the saw is always visible at his side in every frame" + LOOP),
 "golpe": ("estocada:6", "east", "steps forward and thrusts the steel bone saw straight ahead to the right with the arm fully extended, holds the thrust with the saw clearly visible, then pulls it back, no motion blur, no white streaks")})
CENA = {   # a peça de cenário que os pacotes não têm (a placa com a máscara de bico é montada com peças dos pacotes)
 "portal": (192, 192, "one unfinished round stone archway seen exactly from the front, flat frontal elevation, symmetrical, two vertical pillars of stacked rough grey stone blocks standing side by side at the same height on a horizontal base line, semicircular arch on top with a few blocks missing near the top right, wide open empty passage between the pillars, a big black iron bell hanging from the center of the arch, faint pale blue runes on some blocks, ropes and two wooden poles leaning against the left pillar")}
def cena(n): w, h, d = CENA[n]; L = images_of(job(post("/create-image-pixen", {"description": d + ", France 1720, dark fantasy 16-bit pixel art RPG prop, crisp pixels, thin dark outline, muted cold colors, no ground, no shadow, no people, straight front view, not isometric, no perspective, single object centered", "image_size": {"width": min(w, 192), "height": min(h, 192)}, "no_background": True, "outline": "single color outline", "detail": "highly detailed", "view": "side"}))); [im.save(os.path.join(os.path.dirname(D), f"{n}-{i}.png")) for i, im in enumerate(L)]; print(n, len(L), L[0].size)
ROSTOS = {"rostosA": (("praga/odile", 128), ("praga/colette", 128), ("praga/bastien", 128), ("praga/vasseur", 128), "first an old kind stern apothecary woman with white hair in a side braid and a dark blue shawl, cream collar; second a small skinny girl about nine with messy short brown hair, one thin side braid, worn blue tunic, curious freckled face; third a tall thin old gravedigger man with a short grey beard under a black worn hood, tired dry humor look; fourth a wealthy anxious merchant man about fifty five with grey hair tied back and grey moustache, wine red waistcoat with gold trim and white lace collar, nervous eyes"),
 "rostosB": (("severin/boss-corvin", 192), "the same sinister plague doctor, bone white leather mask with a long curved beak and round dark glass eyes, wide brimmed flat black hat, black waxed coat with short shoulder cape")}
def rostos(n):
    *F, d = ROSTOS[n]; R = []
    for f, w in F: q = Image.open(os.path.join(os.path.dirname(D), "../../../assets/pixel-art", f + ".png")).convert("RGBA").crop((0, 0 if "vasseur" in f else w, w, w if "vasseur" in f else 2 * w)); R.append(q.crop(q.getbbox()))
    L = images_of(job(post("/generate-image-v2", {"description": ("four different dialogue portrait busts, one person per image, " if len(F) > 1 else "dialogue portrait bust, ") + "head and shoulders, face seen from the front slightly turned, detailed painterly pixel art RPG dialogue portrait, France 1720, crisp pixels, dark outline, no frame, no text, transparent background, shoulders touching the bottom edge: " + d, "image_size": {"width": 128, "height": 128}, "no_background": True, "reference_images": [{"image": b64(i), "size": {"width": i.width, "height": i.height}, "usage_description": "the character to portray: same face, hair, clothes and colors"} for i in R]}))); [im.save(os.path.join(os.path.dirname(D), f"{n}-{i}.png")) for i, im in enumerate(L)]; print(n, len(L), L[0].size)
def grava(n, L): [im.save(f"{D}/{n}-{i}.png") for i, im in enumerate(L)]; print(n, len(L), L[0].size)
def fita(n, L): o = Image.new("RGBA", (W * len(L), W)); [o.paste(f, (i * W, 0)) for i, f in enumerate(L)]; o.save(f"{D}/{n}.png"); print(n, len(L), L[0].size)
def gasto(f): a = balance()["subscription"]["generations"]; f(); print("custo", round(a - balance()["subscription"]["generations"], 1))
def conceito(): grava("opcao", images_of(job(post("/generate-image-v2", {"description": SUJ + EST, "image_size": {"width": W, "height": W}, "no_background": True}))))
def giro(i): im = Image.open(f"{D}/opcao-{i}.png").convert("RGBA"); im.save(D + "/base.png"); fita("rot", images_of(job(post("/generate-8-rotations-v3", {"first_frame": b64(im), "first_frame_direction": "east", "description": SUJ, "no_background": True}))))
def anim(n):
    i, dr, t = MV[n]; im = Image.open(D + "/base.png").convert("RGBA") if i == 0 else Image.open(f"{D}/{i.split(':')[0]}.png").convert("RGBA").crop((int(i.split(":")[1]) * W, 0, int(i.split(":")[1]) * W + W, W)) if isinstance(i, str) else Image.open(D + "/rot.png").convert("RGBA").crop((i * W, 0, i * W + W, W))
    fita(n, images_of(job(post("/animate-pixminimax", {"first_frame": b64(im), "description": t, "frame_count": 8, "no_background": True, "drift_threshold": 0, "direction": dr, "view": "side", "subject_description": SUJ[:300], "initial_pose": "standing"}))))
if __name__ == "__main__":
    c, r = sys.argv[1], sys.argv[2:]
    if c == "conceito": gasto(conceito)
    elif c == "giro": gasto(lambda: giro(r[0]))
    elif c == "rostos": [gasto(lambda n=n: rostos(n)) for n in r]
    elif c == "cena": [gasto(lambda n=n: cena(n)) for n in r]
    else: [gasto(lambda n=n: anim(n)) for n in r]
