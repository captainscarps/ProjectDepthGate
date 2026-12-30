"""p216.428 — auditoria das direções dos heróis: poses paradas novas para as direções que usavam o desenho de lado (PixelLab, generate-8-rotations-v3).
Saída: scripts/art-src/direcoes-audit/<folha>-rot.png (8 quadros na ordem de ORD). Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_direcoes_auditoria.py rot [folha …]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from pixellab_api import post, job, images_of, b64, balance
C, A = "assets/pixel-art/characters/", "scripts/art-src/direcoes-audit/"; os.makedirs(A, exist_ok=True)
D = {  # folha: (linha, coluna da pose de partida, direção dela, descrição)
 "shaman-pack": (2, 0, "south-east", "indigenous shaman woman, long black ponytail with green leaves, green leaf top and skirt, green shin wraps, barefoot, wooden spear with blue crystal tip held diagonally"),
 "necromancer-nh": (2, 0, "south-east", "bald pale skull-faced necromancer, long dark brown hooded robe with the hood down, tall wooden staff with crimson orb in his left hand"),
 "necromancer-ossos": (2, 0, "south-east", "skeleton lich in tattered purple hooded robe with golden trim, tall staff with purple crystal"),
 "archer-nh": (2, 0, "south-east", "samurai archer with black topknot hair, green lamellar armor, white chest plate, quiver on the back, tall longbow"),
 "druid-nh": (2, 0, "south-east", "druid with long brown hair and leaf crown, long green robe, wooden staff with glowing tip"),
 "druid-pack": (2, 0, "south-east", "hooded druid with small antlers on the green hood, long green robe, wooden staff with glowing tip"),
 "druid-corvo": (2, 0, "south-east", "raven druid, black feather cloak, dark hood with raven head, tall carved wooden staff"),
 "berserker-ronin": (0, 0, "south-east", "ronin samurai, dark red lamellar armor, white sash, black hair in a topknot with headband, katana at the waist"),
 "berserker-oni": (0, 0, "south", "samurai with white and gold oni armor, horned kabuto and demon mask, black and gold skirt plates, katana at the waist")}
def rot(k):
    dst = A + k + "-rot.png"
    if os.path.exists(dst): return
    r, c, d, t = D[k]; src = Image.open(C + k + "-dirs.png").convert("RGBA").crop((c * 128, r * 128, c * 128 + 128, r * 128 + 128))
    L = images_of(job(post("/generate-8-rotations-v3", {"first_frame": b64(src), "first_frame_direction": d, "no_background": True, "description": t + ", dark fantasy pixel art hero, neutral standing pose", "seed": 5})))
    st = Image.new("RGBA", (128 * len(L), 128))
    for i, f in enumerate(L): st.paste(f.convert("RGBA").resize((128, 128), Image.NEAREST), (i * 128, 0))
    st.save(dst); print(k, len(L), flush=True)
if __name__ == "__main__" and sys.argv[1:2] == ["rot"]:
    b0 = balance()["subscription"]["generations"]
    with ThreadPoolExecutor(4) as p: list(p.map(rot, sys.argv[2:] or D))
    print("gastou", b0 - balance()["subscription"]["generations"])
# ── animações: folha → {linha: (pose, detalhe do que não pode sumir)}; pose "r3" = coluna 3 das rotações, "m5" = coluna 5 espelhada, "d1" = parado da linha 1 da folha atual
ARMA = {"shaman-pack": "spear held firmly in both hands the whole time, long black ponytail swaying", "necromancer-nh": "tall wooden staff with crimson orb held in the hand and fully visible the whole time, long closed brown robe",
 "necromancer-ossos": "tall staff with purple crystal held in the hand and fully visible the whole time, long purple robe", "archer-nh": "longbow held in the hand and fully visible the whole time, quiver on the back",
 "druid-nh": "wooden staff with glowing tip held in the hand and visible the whole time, long green robe", "druid-pack": "wooden staff with glowing tip held in the hand and visible the whole time, hood up with small antlers, long green robe",
 "druid-corvo": "tall wooden staff held in the hand and visible the whole time, black feather cloak", "berserker-ronin": "katana sheathed at the waist, white sash and headband fluttering", "berserker-oni": "katana sheathed at the waist, heavy skirt plates swinging",
 "mage-nh": "one hand raised holding a glowing purple magic orb that stays beside the head and never disappears, long dark cape", "mage-vendaval": "one hand raised holding a glowing purple magic orb that stays beside the head and never disappears, long red cape",
 "shaman-penas": "blue-tipped spear held low in the hand and fully visible the whole time, tall white feather headdress", "dan-exo": "huge heavy steampunk power armor robot, brass and iron plates, cannon on the back"}
LIN = {"shaman-pack": {0: "r7", 4: "r7", 3: "m5", 7: "m5"}, "necromancer-nh": {0: "r0", 4: "r0", 1: "r4", 5: "r4", 3: "m5", 7: "m5"}, "necromancer-ossos": {0: "r0", 4: "r0", 1: "r4", 5: "r4", 3: "m5", 7: "m5"},
 "archer-nh": {3: "r3", 7: "r3"}, "druid-nh": {3: "m5", 7: "m5", 5: "r4"}, "druid-pack": {3: "m5", 7: "m5"}, "druid-corvo": {3: "m4", 7: "m4"}, "berserker-ronin": {0: "r7", 4: "r7", 2: "r0", 6: "r0"}, "berserker-oni": {0: "r7", 4: "r7", 2: "r0", 6: "r0"},
 "mage-nh": {4: "d0", 6: "d2", 7: "d3"}, "mage-vendaval": {4: "d0", 6: "d2", 7: "d3", 8: "b"}, "shaman-penas": {5: "d1", 7: "d3"}, "dan-exo": {4: "d0", 5: "d1", 6: "d2", 7: "d3", 8: "b"}}   # linha 8 = corrida de perfil (folha -body)
VIS = {0: ("south", "front view, facing the viewer, moving straight toward the camera"), 1: ("north", "back view, facing away, moving straight away from the camera, face never visible"),
 2: ("south-east", "three-quarter front view, moving diagonally toward the camera"), 3: ("north-east", "three-quarter back view, moving diagonally away from the camera, face never visible")}
def pose(k, p):
    if p == "b": return Image.open(C + k + "-body.png").convert("RGBA").crop((0, 0, 128, 128))
    if p[0] == "d": return Image.open(C + k + "-dirs.png").convert("RGBA").crop((0, int(p[1]) * 128, 128, int(p[1]) * 128 + 128))
    c = int(p[1]); q = Image.open(A + k + "-rot.png").convert("RGBA").crop((c * 128, 0, c * 128 + 128, 128)); return q.transpose(Image.FLIP_LEFT_RIGHT) if p[0] == "m" else q
def anim(t):
    k, r, s = t; dst = f"{A}{k}-{r}-s{s}.png"
    if os.path.exists(dst): return
    d, v = VIS[r % 4] if r < 8 else ("east", "side view facing right, moving to the right"); mv = "running fast with quick alternating strides, knees lifting, seamless run cycle loop, body never turns, " if r > 3 else "walking at a steady pace, left and right leg alternate evenly, small symmetric steps, seamless walk cycle loop, body never turns, "
    if k == "dan-exo": mv = "heavy charging run, big powerful alternating strides, torso leaning forward, arms pumping, seamless run cycle loop, body never turns, "
    try: L = images_of(job(post("/animate-pixminimax", {"first_frame": b64(pose(k, LIN[k][r])), "frame_count": 8, "no_background": True, "drift_threshold": 0, "description": mv + ARMA[k] + ", " + v, "direction": d,
          "subject_description": "the same hero character exactly as in the image, same outfit, weapon and colors", "initial_pose": v.split(",")[0] + ", standing", "seed": s})))
    except (SystemExit, Exception) as e: print("ERRO", t, str(e)[:200], flush=True); return
    st = Image.new("RGBA", (128 * len(L), 128))
    for i, f in enumerate(L): st.paste(f.convert("RGBA").resize((128, 128), Image.NEAREST), (i * 128, 0))
    st.save(dst); print(k, r, s, len(L), flush=True)
if __name__ == "__main__" and sys.argv[1:2] == ["anim"]:
    b0 = balance()["subscription"]["generations"]; T = [(k, r, s) for s in map(int, os.environ.get("SEEDS", "11,23").split(",")) for k in (sys.argv[2:] or LIN) for r in LIN[k]]
    with ThreadPoolExecutor(5) as p: list(p.map(anim, T))
    print("gastou", b0 - balance()["subscription"]["generations"])
