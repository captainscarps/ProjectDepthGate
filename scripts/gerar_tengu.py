"""Senhor Tengu refeito (p216.211) — Guardião das Ilhas.
Etapa 1 (conceito): generate-image-v2 128 px, 4 opções, perfil olhando para a esquerda.
Saída: scripts/art-src/tengu/opcoes-<0..3>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_tengu.py conceito"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/tengu"); os.makedirs(D, exist_ok=True)
DESC = ("the Tengu Lord, a Japanese mountain yokai warrior: a red tengu face with a very long nose, fierce eyes and bushy white eyebrows, "
        "long wild white hair, large black crow wings on the back, a small black tokin cap, dark crimson and black samurai-monk robes with a "
        "rope belt, prayer beads, wooden geta sandals, holding a curved katana in one hand and a feather fan in the other")
STYLE = ("full body, side view facing left, standing on the ground, detailed pixel art boss sprite for a dark fantasy action RPG, "
         "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
if sys.argv[1:2] == ["conceito"] and not os.path.exists(os.path.join(D, "opcoes-0.png")):
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": DESC + ", " + STYLE, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    print("conceito ok")

# Etapa 2 (animações, opção 2 escolhida): animate-pixminimax 128 px, perfil olhando para a esquerda.
# Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_tengu.py anim [nome…]
SUBJ = ("a tengu lord yokai with a red long-nosed face, wild white hair, large black crow wings, a small black cap, dark crimson and black "
        "monk robes with a rope belt, prayer beads, wooden geta sandals, a curved katana in one hand and a feather fan in the other")
JOBS = {
 "walk": ("striding forward in a low guard with quick light steps, legs stepping one after the other, katana raised behind, wings half open and swaying", 8),
 "idle": ("standing in a crouched guard, breathing, wings slowly opening and closing, white hair stirring in the wind, katana held ready", 8),
 "attack": ("stays in side view facing left: raises the katana high behind, then dashes forward slashing it down in a fast diagonal cut, then recovers to guard", 8),
 "cast": ("spreads both black wings wide, lifts the feather fan and sweeps it forward hard, a gust of wind and black feathers bursting ahead", 8),
 "hurt": ("flinches back from a heavy hit, head jerking back, wings flaring, then recovers to the guard pose", 4),
 "death": ("staggers, drops the katana, the wings fold limp and he collapses onto the ground among scattered black feathers, lying still", 8),
}
if sys.argv[1:2] == ["anim"]:
    F = 128; src = Image.open(os.path.join(D, "src.png")).convert("RGBA"); want = sys.argv[2:]
    for name, (desc, n) in JOBS.items():
        if want and name not in want: continue
        dst = os.path.join(D, name + ".png")
        if os.path.exists(dst): continue
        fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
             "drift_threshold": 0, "direction": "west", "subject_description": SUBJ, "initial_pose": "side view facing left, crouched guard"})))
        st = Image.new("RGBA", (F * len(fr), F))
        for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
        st.save(dst); print(name, len(fr), flush=True)
