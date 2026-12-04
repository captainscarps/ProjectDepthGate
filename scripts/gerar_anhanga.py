"""Anhangá refeito (p216.209) — chefe final das Profundezas Amazônicas.
Etapa 1 (conceito): generate-image-v2 128 px, 4 opções, usando a referência que o usuário mandou
(scripts/art-src/anhanga/referencia.jpg: máscara de crânio de cervo com galhada, juba de pelo, pintura vermelha, tanga
com losangos, pernas de cervo e cajado com olho) só como referência de personagem; o estilo é o pixel art do jogo.
Saída: scripts/art-src/anhanga/opcoes-<0..3>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_anhanga.py conceito"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/anhanga")
DESC = ("Anhanga, a tall lean forest spirit guardian: a white deer skull mask with large branching antlers, a shaggy grey fur mane "
        "over the shoulders, pale grey skin with red stripe body paint on the chest and thighs, a white loincloth with a black diamond "
        "pattern, digitigrade deer legs with black hooves, holding a tall carved wooden staff topped with a spear blade with an eye symbol, "
        "the other hand raised with long claws, mysterious and menacing")
STYLE = ("full body, side view facing left, standing on the ground, detailed pixel art boss sprite for a dark fantasy action RPG, "
         "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
if sys.argv[1:2] == ["conceito"] and not os.path.exists(os.path.join(D, "opcoes-0.png")):
    ref = Image.open(os.path.join(D, "referencia.jpg")).convert("RGBA"); ref.thumbnail((256, 256))
    body = {"description": DESC + ", " + STYLE, "image_size": {"width": 128, "height": 128}, "no_background": True,
            "reference_images": [{"image": b64(ref), "size": {"width": ref.width, "height": ref.height},
                                  "usage_description": "character design reference (mask, antlers, mane, body paint, loincloth, deer legs, staff); redraw it in pixel art"}]}
    for i, im in enumerate(images_of(job(post("/generate-image-v2", body)))): im.save(os.path.join(D, f"opcoes-{i}.png"))
    print("conceito ok")

# Etapa 2 (animações, opção 2 escolhida): animate-pixminimax 128 px, perfil olhando para a esquerda.
# Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_anhanga.py anim [nome…]
SUBJ = ("Anhanga, a tall lean forest spirit with a white deer skull mask and large antlers, a shaggy grey fur mane, pale grey skin with "
        "red stripe body paint, a white loincloth with black diamond pattern, deer legs with hooves, holding a long carved staff with a spear blade")
JOBS = {
 "walk": ("stalking forward hunched like a predator, deer legs stepping one after the other, the spear staff held low ahead, mane swaying", 8),
 "idle": ("standing hunched in place breathing slowly, head tilting like a deer listening, mane stirring, clawed hand twitching", 8),
 "attack": ("stays in side view facing left: pulls the spear staff back, then lunges forward thrusting the spear blade hard, then recovers", 8),
 "cast": ("rises up tall, raises the clawed hand high, the antlers and eyes glow with eerie green spirit light, ghostly wisps swirl around him", 8),
 "hurt": ("flinches back from a heavy hit, head jerking back, then recovers to the hunched pose", 4),
 "death": ("staggers, the skull mask cracks, drops to its knees and collapses onto the ground fading like a spirit, lying still", 8),
}
if sys.argv[1:2] == ["anim"]:
    F = 128; src = Image.open(os.path.join(D, "src.png")).convert("RGBA"); want = sys.argv[2:]
    for name, (desc, n) in JOBS.items():
        if want and name not in want: continue
        dst = os.path.join(D, name + ".png")
        if os.path.exists(dst): continue
        fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
             "drift_threshold": 0, "direction": "west", "subject_description": SUBJ, "initial_pose": "side view facing left, hunched hunting pose"})))
        st = Image.new("RGBA", (F * len(fr), F))
        for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
        st.save(dst); print(name, len(fr), flush=True)
