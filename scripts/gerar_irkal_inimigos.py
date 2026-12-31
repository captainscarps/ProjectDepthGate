#!/usr/bin/env python3
"""Os Sete Portões: animações dos inimigos e da Ammit (PixelLab), sempre a partir do sprite aprovado, olhando para a direita.
Saída: scripts/art-src/irkal/ini-<nome>/<ação>.png (9 quadros; o 0 é o desenho parado)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art-src/irkal")
L = ", stays in place, loops seamlessly"
S = {   # nome: (arquivo, espelha, quadro, descrição, {ação: texto}, [frente, costas] nas oito vistas)
 "sombra": ("sombra-1", 1, 128, "a hunched black canal water shadow creature with long dripping claws and pale eyes", {"walk": "glides forward to the right over the water, arms swaying, body dripping" + L, "idle": "sways slowly, water dripping from its arms" + L, "attack": "raises both long claws and slashes hard forward to the right, then recovers", "hurt": "flinches backward from a hit, water splashing", "death": "collapses and melts down into a flat black puddle, disappearing"}),
 "argila": ("argila-1", 0, 128, "a heavy terracotta golem guard with blue glazed armor, horned helmet, clay shield and bronze spear", {"walk": "walks forward to the right with heavy slow steps, shield raised in front" + L, "idle": "stands guard breathing slowly behind the shield" + L, "attack": "pulls the spear back and thrusts it hard forward to the right, then recovers", "hurt": "staggers backward from a hit, clay chips flying", "death": "cracks all over, breaks apart and crumbles into a pile of clay shards on the ground"}),
 "escorpiao": ("escorpiao-3", 1, 128, "a scorpion man archer, human torso with horned cap and bow, black and amber scorpion body", {"walk": "crawls forward to the right, scorpion legs alternating quickly" + L, "idle": "stands with the tail swaying slowly, legs shifting" + L, "attack": "draws the bow aiming to the right and releases the arrow, bowstring snapping", "ferrao": "whips the scorpion tail over its body and stings hard forward to the right, then recovers", "hurt": "flinches backward from a hit", "death": "legs give way, collapses to the ground and lies still"}),
 "lamassu": ("lamassu-2", 0, 176, "a cracked stone lamassu, winged bull with a bearded human head, pale sandstone", {"walk": "walks forward to the right with heavy stone steps, legs alternating" + L, "idle": "stands breathing heavily, dust falling" + L, "attack": "lowers its head and charges galloping forward to the right" + L, "atordoada": "head shaking dizzy, legs wobbling, dust falling" + L, "death": "cracks all over, breaks apart and crumbles into a pile of rubble"}),
 "ammit": ("ammit2-0", 1, 224, "Ammit the devourer, crocodile head with blue and gold nemes and horned sun disc crown, dark scaled lion front, brown hippopotamus hindquarters, crocodile tail", {
   "idle": "stands breathing heavily, chest rising, tail slowly moving" + L, "walk": "walks forward to the right with slow heavy steps, legs alternating" + L, "investida": "charges forward to the right running with the head low, legs galloping" + L, "aviso": "leans back, raises its head and slowly opens its huge crocodile jaws wide", "mordida": "lunges its open crocodile jaws forward to the right and snaps them shut hard, then recovers", "patada": "swipes hard to the right with one front paw and then with the other front paw", "salto": "crouches, leaps up high, falls down and slams the ground with its whole weight", "puxar": "stands with jaws wide open inhaling strongly, chest swelling" + L, "engolir": "raises its head, closes its jaws and swallows, throat moving", "atordoada": "stands dizzy with eyes closed, head shaking slowly, legs wobbling" + L, "hurt": "flinches backward from a hit, head turning away", "fase": "roars loudly with the head raised, a golden light glowing in its chest", "death": "legs give way, falls heavily on its side and lies still, golden lights leaving its open mouth"})}
def base(n):
    f, e, q, *_ = S[n]; im = Image.open(f"{D}/{f}.png").convert("RGBA"); im = im.crop((0, 0, im.width, 138)) if n == "lamassu" else im; im = im.crop(im.getbbox()); im = im.transpose(Image.FLIP_LEFT_RIGHT) if e else im; o = Image.new("RGBA", (q, q)); o.paste(im, ((q - im.width) // 2, q - im.height - 6)); return o
def fita(L, f): w = L[0].width; o = Image.new("RGBA", (w * len(L), w)); [o.paste(x, (i * w, 0)) for i, x in enumerate(L)]; o.save(f)
def pede(f, *a, **k):
    for i in range(4):
        try: return images_of(job(post(*a, **k)))
        except SystemExit as e:
            if i == 3: print(f, "ERRO", str(e)[:160], flush=True); return None
VISTA = {"ammit": (1, 5), "sombra": (6, 2), "argila": (7, 3), "escorpiao": (7, 2)}          # frente e costas dentro de rot.png (a Lamassu só investe de lado)
if __name__ == "__main__":
    for arg in sys.argv[1:]:
        n, _, so = arg.partition(":"); d = f"{D}/ini-{n}"; os.makedirs(d, exist_ok=True); b = base(n); b.save(d + "/base.png"); q = b.width; suj = S[n][3]
        if not so and not os.path.exists(d + "/rot.png"): L_ = pede("rot", "/generate-8-rotations-v3", {"first_frame": b64(b), "first_frame_direction": "east", "description": suj, "no_background": True}); L_ and fita(L_, d + "/rot.png"); print(n, "vistas", flush=True)
        for a, t in S[n][4].items():
            f = f"{d}/{a}.png"
            if os.path.exists(f) or so and a not in so.split(","): continue
            L_ = pede(a, "/animate-pixminimax", {"first_frame": b64(b), "description": t, "frame_count": 8, "no_background": True, "drift_threshold": 0, "direction": "east", "view": "side", "subject_description": suj[:300]}); L_ and fita(L_, f); print(n, a, flush=True)
        if n in VISTA and os.path.exists(d + "/rot.png"):
            R = Image.open(d + "/rot.png").convert("RGBA")
            for nome, i, dr, tx in (("frente", VISTA[n][0], "south", "moves towards the viewer, front view"), ("costas", VISTA[n][1], "north", "moves away from the viewer, back view")):
                f = f"{d}/{nome}.png"
                if not os.path.exists(f): L_ = pede(nome, "/animate-pixminimax", {"first_frame": b64(R.crop((i * R.height, 0, i * R.height + R.height, R.height))), "description": tx + ", walking cycle, legs alternating, same size and same position" + L, "frame_count": 8, "no_background": True, "drift_threshold": 0, "direction": dr, "view": "side", "subject_description": suj[:300]}); L_ and fita(L_, f); print(n, nome, flush=True)
