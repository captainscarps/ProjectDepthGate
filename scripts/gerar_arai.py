"""Araí (Xamã) refeita no PixelLab (p216.250) — mesmo caminho do Druida novo.
Etapa 1 (conceito): 4 opções de 128 px, de lado olhando para a direita, com a Araí atual como referência do
personagem e o Druida novo como referência de estilo (traço e tamanho de pixel dos heróis).
Saída: scripts/art-src/arai2/opcoes-<n>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_arai.py conceito"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, "scripts/art-src/arai2")
CH = os.path.join(ROOT, "assets/pixel-art/characters")
SUBJ = ("Arai, a young indigenous Brazilian warrior shaman woman, athletic, warm brown skin, long black hair in a high ponytail with a small green feather, "
        "a red war paint stripe across the eyes, jade green and leather tribal top and a short leaf-and-leather skirt with a long front cloth, "
        "jade green arm and leg wraps, barefoot, holding a long blue stone-tipped spear, dark fantasy action RPG hero")
if sys.argv[1:2] == ["conceito"]:
    ref = Image.open(os.path.join(CH, "shaman-pack-t0-body.png")).convert("RGBA").crop((0, 0, 128, 128))
    sty = Image.open(os.path.join(ROOT, "scripts/art-src/druida/druid-src.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
    L = images_of(job(post("/generate-image-v2", {"description": SUBJ + ", full body, side view facing right, standing idle pose, pixel art",
        "image_size": {"width": 128, "height": 128}, "no_background": True,
        "reference_images": [{"image": b64(ref), "size": {"width": 128, "height": 128}, "usage_description": "the character to draw: same person, outfit colors and spear"}],
        "style_image": {"image": b64(sty), "size": {"width": 128, "height": 128}}})))
    for i, im in enumerate(L): im.save(os.path.join(OUT, f"opcoes-{i}.png"))
    print(len(L), "opções")

# Etapa 2: 8 rotações a partir da opção escolhida (opção 2 → opcoes-1.png, olhando para a direita = east).
# Saída: scripts/art-src/arai2/rot-<direção>.png (128 px).
DIRS8 = ["east", "south-east", "south", "south-west", "west", "north-west", "north", "north-east"]
if sys.argv[1:2] == ["rot"]:
    src = Image.open(os.path.join(OUT, "opcoes-1.png")).convert("RGBA")
    L = images_of(job(post("/generate-8-rotations-v3", {"first_frame": b64(src), "first_frame_direction": "east", "no_background": True,
        "description": SUBJ, "seed": 5})))
    for d, im in zip(DIRS8, L): im.save(os.path.join(OUT, f"rot-{d}.png"))
    print(len(L), "rotações")

# Etapa 3: animações (animate-pixminimax, 128 px; quadro 0 = pose de entrada). Perfil a partir da opção escolhida
# (olhando para a direita); andar/correr de frente, de costas e nas diagonais a partir das rotações.
# As rotações saíram com os nomes trocados; pela imagem: frente = rot-north, diagonal de frente = rot-north-east,
# costas = rot-south, diagonal de costas = rot-south-east.
SUBJ_CURTO = "Arai, a young indigenous warrior shaman woman with a long black ponytail, red face paint, jade green tribal outfit and a long blue-tipped spear"
ROTF = {"south": "rot-north", "se": "rot-north-east", "north": "rot-south", "ne": "rot-south-east"}
DIRV = {"south": ("south", "front view"), "se": ("south-east", "three-quarter front view"), "north": ("north", "back view"), "ne": ("north-east", "three-quarter back view")}
SIDE = {
 "idle":   "standing in a relaxed ready stance, gentle breathing, ponytail and loincloth swaying slightly, spear held still",
 "walk":   "walking forward at a normal pace, natural alternating steps, arms swinging lightly, spear held forward",
 "run":    "running fast with long powerful strides, sprinting, body leaning forward, both feet off the ground between steps, ponytail flowing behind, spear held forward",
 "attack": "a quick powerful spear thrust forward, then pulls the spear back to the ready stance",
 "spirit": "raises the spear high and calls forest spirit magic, green magical glow around her, then lowers the spear",
 "hurt":   "gets hit, flinches backward in pain, then recovers to the ready stance",
 "death":  "gets mortally wounded, staggers, falls to her knees and collapses lying on the ground",
 "roots":  "slams the spear butt into the ground, green magic roots burst up from the ground in front of her",
 "darts":  "throws small blowgun darts forward with a quick arm motion, twice",
 "dance":  "a spinning tribal ritual dance with the spear, turning around once, green spirit wisps around her",
 "claw":   "lunges forward and slashes with a spectral glowing green jaguar claw",
}
def anim(task):
    kind, name = task; dst = os.path.join(OUT, f"a-{kind}-{name}.png")
    if os.path.exists(dst): return f"{kind}/{name} já"
    if kind == "side":
        src = Image.open(os.path.join(OUT, "opcoes-1.png")).convert("RGBA"); desc = SIDE[name]; d, v, pose = "east", None, "side view facing right, standing with the spear held forward"
    else:
        dr, mv = name.split("-"); src = Image.open(os.path.join(OUT, ROTF[dr] + ".png")).convert("RGBA"); d, vv = DIRV[dr]; v = None
        desc = ("walking at a normal pace, natural alternating steps, arms swinging lightly" if mv == "walk" else
                "running fast with long powerful strides, sprinting, both feet off the ground between steps, ponytail bouncing") + ", " + vv
        pose = vv + ", standing"
    body = {"first_frame": b64(src), "description": desc, "frame_count": 8, "no_background": True, "drift_threshold": 0,
            "direction": d, "subject_description": SUBJ_CURTO, "initial_pose": pose, "seed": 9}
    fr = images_of(job(post("/animate-pixminimax", body)))
    st = Image.new("RGBA", (128 * len(fr), 128))
    for i, f in enumerate(fr): st.paste(f.convert("RGBA").resize((128, 128), Image.NEAREST) if f.size != (128, 128) else f.convert("RGBA"), (i * 128, 0))
    st.save(dst); return f"{kind}/{name} {len(fr)}"
if sys.argv[1:2] == ["anim"]:
    from concurrent.futures import ThreadPoolExecutor
    T = [("side", k) for k in SIDE] + [("dir", f"{d}-{m}") for d in ROTF for m in ("walk", "run")]
    if sys.argv[2:]: T = [t for t in T if t[1] in sys.argv[2:]]
    with ThreadPoolExecutor(8) as ex:
        for r in ex.map(anim, T): print(r, flush=True)
