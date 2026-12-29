#!/usr/bin/env python3
"""Gente e criaturas de Kagoshima (p216.422) — só o que o pacote de cenário não traz: moradores, rostos das falas e dois inimigos.
1) conceito: generate-image-v2 128 px → scripts/art-src/kagoshima/<nome>/opcoes-<i>.png   2) rosto → rosto-<i>.png
3) anim: animate-pixminimax a partir da opção escolhida (PICK) → <nome>/<anim>.png (quadro 0 = pose base)
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_kagoshima.py conceito|rosto|anim [nomes…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/kagoshima")
EST = ", full body standing, three-quarter side view facing left, realistic adult proportions about six heads tall with a small head, detailed 16-bit pixel art RPG character, crisp pixels, thin dark outline, soft light from the upper left, muted natural colors, feudal Japan Edo period, no ground, no shadow, no text, single character centered, transparent background"
GENTE = {
 "kiku": "a graceful Japanese innkeeper woman in her forties, black hair in a neat bun with a red kanzashi hairpin, plum purple kimono with a cream obi sash, hands folded in front",
 "genzo": "a tall stout Japanese merchant man in his fifties with a small head and long legs, white hachimaki headband, short grey beard, indigo blue haori over a beige kimono, brown apron, straw sandals",
 "jin": "a Japanese ashigaru castle guard, conical black jingasa hat, dark blue lamellar armor with red cords, holding an upright yari spear in one hand",
 "enku": "an old Japanese buddhist monk, shaved head, long thin white beard, saffron orange and dark brown robes, wooden prayer beads around the neck, holding a wooden ringed staff",
 "taro": "a lean tanned Japanese fisherman, wide straw kasa hat, sleeveless faded teal jacket, rolled brown trousers, bare feet, a bamboo fishing rod over the shoulder",
 "ume": "an old thin Japanese grandmother with a small head, slightly hunched, white hair in a bun, wrinkled kind face, moss green kimono with a brown shawl, leaning on a wooden cane",
 "sayo": "a small Japanese village girl child, black bob hair with a red ribbon, red kimono with white flowers and a yellow obi, wooden geta sandals, child proportions",
 "ren": "a mysterious Japanese wandering traveler, wide woven straw hat shading the eyes, long worn dark grey cloak, travel backpack box of wicker on his back, stubble",
 "moradora": "a young Japanese village woman, black hair tied back with a white cloth, light blue simple kimono with white apron, carrying a wicker basket with both hands",
 "morador": "a Japanese village craftsman man in his thirties, short topknot, brown work kimono with tied sleeves, dark leggings, a wooden toolbox in one hand",
}
BICHO = {
 "kappa": "a fierce corrupted kappa river yokai, hunched green scaly humanoid turtle with a dark shell, water dish on its head, yellow beak, webbed clawed hands, glowing violet corruption veins, side view facing left, menacing stance",
 "karasu": "a small karasu tengu crow soldier flying, humanoid crow with black feathered wings spread, sharp grey beak, red eyes, tattered dark red warrior monk robe, holding a short curved katana, bird talons, side view facing left",
}
ESTB = ", full body, detailed 16-bit pixel art RPG enemy, crisp pixels, thin dark outline, light from the upper left, no ground, no shadow, no text, single creature centered, transparent background"
SUJ = {**GENTE, **BICHO}
PICK = {}
try: PICK = __import__("json").load(open(os.path.join(D, "escolhas.json")))
except Exception: pass
A = {"kiku": ("walks forward with small graceful steps, kimono hem swaying", "stands breathing gently with hands folded, blinks once", "talks politely, small bow of the head and a gentle hand gesture"),
 "genzo": ("walks forward with a cheerful heavy gait, apron swaying", "stands breathing with hands on his belt, blinks once", "talks loudly with both hands gesturing, laughing"),
 "jin": ("marches forward holding the spear upright", "stands at attention holding the spear, breathing, blinks once", "talks seriously, nodding, one hand pointing"),
 "enku": ("walks forward slowly, leaning the ringed staff on each step", "stands praying quietly, beads moving slightly, robe swaying", "talks calmly, one hand raised in blessing"),
 "taro": ("walks forward relaxed with the fishing rod on the shoulder", "stands relaxed, fishing rod on the shoulder, looks around", "talks with a relaxed hand gesture, shrugging"),
 "ume": ("walks forward very slowly with the cane, tiny steps", "stands leaning on the cane, breathing, trembling slightly", "talks kindly, nodding, one hand lifted from the cane"),
 "sayo": ("runs forward happily with little steps, sleeves waving", "stands swaying side to side, hands behind the back", "talks excitedly, waving both hands"),
 "ren": ("walks forward steadily, cloak swaying", "stands still, cloak moving in the wind, hat low", "talks quietly, lifts the brim of the hat with one hand"),
 "moradora": ("walks forward carrying the basket", "stands holding the basket, breathing, looks around", "talks gently, nodding, holding the basket"),
 "morador": ("walks forward carrying the toolbox", "stands holding the toolbox, breathing, wipes his forehead", "talks with a hand gesture, nodding")}
B = {"kappa": {"walk": "scuttles forward on two webbed feet with quick hunched steps, legs alternating, claws ready", "idle": "stands hunched breathing, claws opening and closing, water dish glinting", "attack": "stays in side view facing left: lunges forward slashing with its webbed claws, then pulls back", "death": "staggers back, the water spills from its head dish and it collapses onto its shell and lies still"},
 "karasu": {"walk": "flies forward flapping the black wings fully up and down in a loop, robe streaming", "idle": "hovers in place flapping the black wings steadily, bobbing, katana ready", "attack": "stays in side view facing left: swoops forward and slashes the katana in a wide arc, then hovers back", "death": "is struck, the wings stop, tumbles down to the ground in a burst of black feathers and lies still"}}
def salva(n, pre, r):
    os.makedirs(os.path.join(D, n), exist_ok=True); [im.save(os.path.join(D, n, f"{pre}-{i}.png")) for i, im in enumerate(r)]; return f"{n} {pre} {len(r)} {r[0].size}"
def conceito(n): return salva(n, "opcoes", images_of(job(post("/generate-image-v2", {"description": SUJ[n] + (EST if n in GENTE else ESTB), "image_size": {"width": 128, "height": 128}, "no_background": True}))))
def rosto(n):
    ref = Image.open(os.path.join(D, n, f"opcoes-{PICK.get(n, 0)}.png")).convert("RGBA"); est = Image.open(os.path.join(ROOT, "assets/pixel-art/npc/ziel-p-talk.png")).convert("RGBA")
    return salva(n, "rosto", images_of(job(post("/generate-image-v2", {"description": "dialogue portrait bust, head and shoulders, of " + GENTE[n] + ", face seen from the front slightly turned, calm friendly expression looking at the viewer, detailed painterly pixel art RPG dialogue portrait, crisp pixels, dark outline, no frame, no text, transparent background, shoulders touching the bottom edge", "image_size": {"width": 128, "height": 128}, "no_background": True,
        "reference_images": [{"image": b64(ref), "size": {"width": 128, "height": 128}, "usage_description": "the same character: same face, hair, hat and clothes"}, {"image": b64(est), "size": {"width": est.width, "height": est.height}, "usage_description": "art style reference only: portrait framing, pixel density and shading"}]}))))
def anim(q):
    n, k = q; dst = os.path.join(D, n, k + ".png")
    if os.path.exists(dst): return f"{n}/{k} já existe"
    d = dict(zip(("walk", "idle", "talk"), A[n])) if n in A else {**B[n], "hurt": "recoils back from a hit, then recovers"}
    if k == "golpe": d[k] = "stays in side view facing left: pulls the yari spear back, then thrusts the spear blade forward to the left in a fast straight stab, then returns to guard"
    src = Image.open(os.path.join(D, n, f"opcoes-{PICK.get(n, 0)}.png")).convert("RGBA")
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": d[k] + ", loops seamlessly" * (k in ("walk", "idle", "talk")), "frame_count": 4 if k == "hurt" else 8, "no_background": True, "drift_threshold": 0, "direction": "west", "subject_description": SUJ[n], "initial_pose": "side view facing left"})))
    o = Image.new("RGBA", (128 * len(fr), 128)); [o.paste(f if f.size == (128, 128) else f.resize((128, 128), Image.NEAREST), (i * 128, 0)) for i, f in enumerate(fr)]; o.save(dst); return f"{n}/{k} {len(fr)}"
def seg(f, q):
    try: return f(q)
    except BaseException as e: return f"{q} ERRO {str(e)[:200]}"
st, L = sys.argv[1], sys.argv[2:]
T = [(n, k) for n in (L or SUJ) for k in (("walk", "idle", "talk") if n in A else ("walk", "idle", "attack", "hurt", "death")) + (("golpe",) if n == "jin" else ())] if st == "anim" else (L or list(SUJ if st == "conceito" else GENTE))
with ThreadPoolExecutor(5) as ex:
    for r in ex.map(lambda q: seg({"conceito": conceito, "rosto": rosto, "anim": anim}[st], q), T): print(r, flush=True)
