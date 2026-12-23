#!/usr/bin/env python3
"""Coliseu de treino (p216.386) — PixelLab. Uso: PIXELLAB_API_KEY=… python3 scripts/gerar_coliseu.py sentar|animar|pecas [nomes…]
sentar: herói de frente (folha -dirs, linha 0) e a Guardiã, sentados num banco (edit-images-v2, 128 px) → coliseu/<nome>-sit.png
animar: torcida sentada (animate-pixminimax) → coliseu/<nome>-cheer.png (tira de 9 quadros)
pecas:  quadro de batalha, trono, estandartes, portão, braseiro (pixflux) → coliseu/<peça>-<semente>.png"""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from pixellab_api import post, job, images_of, b64, balance
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(ROOT, "assets/pixel-art/"); O = os.path.join(ROOT, "scripts/art-src/coliseu"); F = 128
H = ["warrior", "berserker", "archer", "mage", "rogue", "necromancer", "hunter", "shaman", "druid"]
def frente(c):
    if c == "guardia": p = glob.glob(A + "**/guardia*idle*.png", recursive=True)[0]
    else: p = next(q for q in (A + f"characters/{c}-pack-t0-dirs.png", A + f"characters/{c}-pack-dirs.png") if os.path.exists(q))
    a = Image.open(p).convert("RGBA"); print(c, p.split("/")[-1], a.size); return a.crop((0, 0, 128, 128))
def sentar(L):
    im = [frente(c) for c in L]
    r = images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(i), "width": F, "height": F} for i in im], "image_size": {"width": F, "height": F}, "seed": 5, "no_background": True,
        "description": "the character is now sitting down facing the camera, front view, as a spectator: hips lowered, knees bent forward with the thighs foreshortened, both feet flat on the ground, hands resting on the knees, upright relaxed back, no weapon in the hands; "
        "no chair and no bench drawn, only the character; keep the same face, outfit, colours, head size and pixel art style"})))
    for c, a in zip(L, r): a.convert("RGBA").save(f"{O}/{c}-sit.png")
def animar(c):
    dst = f"{O}/{c}-cheer.png"
    if os.path.exists(dst): return
    d = ("sitting and calmly watching, gently nods and claps her hands softly in front of the chest, then rests the hands again" if c == "guardia" else "sitting spectator cheering: raises one fist up in the air, pumps it twice, then lowers it back to the knee")
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(Image.open(f"{O}/{c}-sit.png")), "frame_count": 8, "no_background": True, "drift_threshold": 0, "direction": "south",
        "subject_description": "a fantasy character sitting, front view", "initial_pose": "sitting facing the camera with hands on the knees", "description": d + "; stays seated in the same place, the legs do not move"})))
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f if f.size == (F, F) else f.resize((F, F), 0), (i * F, 0))
    st.save(dst); print(c, len(fr), flush=True)
E = "16-bit JRPG prop sprite, strict front view facing the camera, clean dark outline, pixel art, rich shading"
P = {
 "quadro": (128, 112, "wooden battle board hanging on a wall, wide dark oak frame with iron corners, two crossed swords and a round shield mounted on top, dark red leather panel with six pinned parchment wanted posters showing monster faces", (1, 2, 3)),
 "trono": (128, 160, "royal spectator box throne, white marble high back chair with golden trim and emerald gems, small green silk canopy with golden fringe held by two slim golden posts, empty seat", (1, 2, 3)),
 "estandarte": (48, 112, "long hanging emerald green banner with golden border and a golden glowing gate rune emblem in the center, pointed bottom, golden rod on top", (1, 2)),
 "portao": (128, 112, "ancient stone arched gate with closed iron portcullis, two carved pale stone pillars, golden rune keystone, dark interior", (1, 2, 3)),
 "braseiro": (48, 64, "tall bronze brazier on a stone pedestal, bowl filled with glowing coals, no flame", (1, 2)),
 "estatua": (64, 128, "white marble statue of an armoured gladiator holding a sword point down, standing on a square pedestal", (1, 2)),
}
def peca(a):
    n, s = a; w, h, d, _ = P[n]; dst = f"{O}/{n}-{s}.png"
    if os.path.exists(dst): return
    images_of(job(post("/create-image-pixflux", {"description": d + ", " + E, "negative_description": "text, letters, isometric, diagonal, background, floor, shadow, people", "image_size": {"width": w, "height": h}, "no_background": True, "view": "high top-down", "direction": "south", "seed": s})))[0].convert("RGBA").save(dst); print(n, s, flush=True)
if __name__ == "__main__":
    a = balance()["subscription"]["generations"]; m, L = sys.argv[1], sys.argv[2:]
    if m == "sentar": sentar(L or H + ["guardia"])
    elif m == "animar":
        with ThreadPoolExecutor(3) as ex: list(ex.map(animar, L or H + ["guardia"]))
    else:
        with ThreadPoolExecutor(5) as ex: list(ex.map(peca, [(n, s) for n in L or P for s in P[n][3]]))
    n = balance()["subscription"]["generations"]; print("custo", a - n, "saldo", n)
