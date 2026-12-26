"""p216.408 — caminhadas/corridas de costas que o desenho antigo não fechava (animate-pixminimax, 1 geração por direção).
Fontes em scripts/art-src/direcoes-novas/<folha>-<linha>.png. Quem monta é corrigir_direcoes_herois.py.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_direcoes_faltantes.py [nome …]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from pixellab_api import post, job, images_of, b64, balance
C, A = "assets/pixel-art/characters/", "scripts/art-src/direcoes-novas/"; os.makedirs(A, exist_ok=True)
W = "walking at a steady pace, left leg and right leg alternate evenly, small symmetric steps, seamless walk cycle loop, body never turns, "
R = "running fast with quick alternating strides, knees lifting, seamless run cycle loop, body never turns sideways, "
N = "back view, facing away, moving straight away from the camera, face never visible"; NE = "three-quarter back view, moving diagonally away from the camera, face never visible"
S = "long green silk skirt swaying gently left and right, both black boots stepping one after the other under the skirt, arms still, "
J = {"rogue-esmeralda-1": ("rogue-esmeralda", 1, 0, "north", W + S + N), "rogue-esmeralda-3": ("rogue-esmeralda", 3, 0, "north-east", W + S + NE),
     "rogue-esmeralda-5": ("rogue-esmeralda", 1, 0, "north", R + "long green silk skirt flowing behind, black boots kicking back one after the other, " + N),
     "shaman-pack-1": ("shaman-pack", 5, 6, "north", W + "spear held still in the right hand, long ponytail swaying gently, arms low, " + N),
     "warrior-templario-5": ("warrior-templario", 1, 0, "north", R + "shield on the left arm and sword in the right hand kept low, white surcoat flowing, " + N),
     "warrior-nh-3": ("warrior-nh", 1, 8, "north-east", W + "round shield on the left arm stays visible, sword in the right hand pointing down, long dark cape hanging from the fur collar, " + NE),
     "warrior-dh-3": ("warrior-dh", 1, 8, "north-east", W + "round red shield on the left arm stays visible, flaming sword in the right hand pointing down, no cape, " + NE)}
b0 = balance()["subscription"]["generations"]
for k in sys.argv[1:] or J:
    f, r, c, d, t = J[k]
    if os.path.exists(A + k + ".png"): print(k, "já existe"); continue
    src = Image.open(C + f + "-dirs.png").convert("RGBA").crop((c * 128, r * 128, c * 128 + 128, r * 128 + 128))
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "frame_count": 8, "no_background": True, "drift_threshold": 0, "description": t, "direction": d,
         "subject_description": "the same hero character exactly as in the image, same outfit and colors", "initial_pose": t.split(", ")[-3] + ", standing", "seed": 11})))
    st = Image.new("RGBA", (128 * len(fr), 128))
    for i, q in enumerate(fr): st.paste(q.convert("RGBA").resize((128, 128), Image.NEAREST) if q.size != (128, 128) else q.convert("RGBA"), (i * 128, 0))
    st.save(A + k + ".png"); print(k, len(fr), flush=True)
print("gasto", b0 - balance()["subscription"]["generations"])
