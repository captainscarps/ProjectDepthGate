"""Golens refeitos (p216.215): Golem de Lava (elite do Vulcão), Titã de Magma (chefe do Vulcão no Infinito) e Golem de Gelo
(chefe do Inverno Eterno). Etapa 1 (conceito): generate-image-v2 128 px, 4 opções por golem, perfil olhando para a esquerda.
Saída: scripts/art-src/golens/<chave>/opcoes-<0..3>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_golens.py conceito [chave…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASE = os.path.join(ROOT, "scripts/art-src/golens")
STYLE = ("full body, side view facing left, standing on the ground, detailed pixel art boss sprite for a dark fantasy action RPG, "
         "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
DESC = {
 "lava-golem": "a hulking lava golem made of cracked black volcanic rock plates, glowing orange molten magma seeping through the cracks, "
               "massive heavy fists, hunched broad shoulders, small glowing ember eyes, smoke and sparks rising from its back",
 "magma-titan": "a colossal magma titan, the heart of the volcano: a towering giant of dark basalt armor with a huge glowing molten core in "
                "its chest, horns of obsidian, rivers of bright lava flowing down its arms, crown of flames on its head, enormous stone fists",
 "icegolem": "a massive ice golem made of jagged blue glacier ice and frosted grey stone, a glowing cyan crystal core in its chest, "
             "icicle spikes on shoulders and back, heavy frozen fists, cold mist drifting around it, small glowing pale blue eyes",
}
def conc(k):
    D = os.path.join(BASE, k); os.makedirs(D, exist_ok=True)
    if os.path.exists(os.path.join(D, "opcoes-0.png")): return k + " já existe"
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": DESC[k] + ", " + STYLE, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    return k + " ok"
if sys.argv[1:2] == ["conceito"]:
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(conc, sys.argv[2:] or list(DESC)): print(r, flush=True)

# Etapa 2 (animações; escolhidos: Golem de Lava 1, Titã de Magma 4, Golem de Gelo 2): animate-pixminimax 128 px, perfil
# olhando para a esquerda. Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_golens.py anim [chave…]
PICK = {"lava-golem": 0, "magma-titan": 3, "icegolem": 1}
SUBJ = {
 "lava-golem": "a hulking lava golem of cracked black volcanic rock with glowing orange magma veins, massive fists, smoke rising from its back",
 "magma-titan": "a colossal magma titan of dark basalt armor with curved obsidian horns, a crown of flames, a glowing molten core in its chest and lava flowing down its huge arms",
 "icegolem": "a massive ice golem of jagged blue glacier ice with a glowing cyan crystal core in its chest, icicle spikes on its shoulders and heavy frozen fists",
}
SPEC = {
 "lava-golem": "roars and slams both fists into the ground, magma erupting around it in a burst of fire and flying embers",
 "magma-titan": "throws its head back and roars, the flame crown flaring huge, the chest core blazing bright as lava bursts from its body",
 "icegolem": "raises both fists to the sky and roars, the crystal core glowing bright, sharp ice shards bursting out around it with cold mist",
}
def jobs(k):
    return {
     "walk": ("heavy slow stomping walk forward, legs stepping one after the other, huge arms swinging, body swaying with weight", 8),
     "idle": ("standing still, heavy breathing, shoulders rising and falling slowly, core glowing and pulsing", 8),
     "attack": ("stays in side view facing left: lifts both huge fists high overhead, then smashes them down hard onto the ground in front, then recovers", 8),
     "hurt": ("recoils back from a heavy hit, body jolting, chunks cracking, then recovers to stance", 4),
     "death": ("staggers, cracks spread across its body, the glow fades out and it crumbles and collapses into a pile of rubble on the ground", 8),
     "special": (SPEC[k], 8),
    }
def anim(k, name, desc, n):
    from pixellab_api import b64
    from PIL import Image
    D = os.path.join(BASE, k); dst = os.path.join(D, name + ".png")
    if os.path.exists(dst): return f"{k}/{name} já existe"
    src = Image.open(os.path.join(D, f"opcoes-{PICK[k]}.png")).convert("RGBA"); src.save(os.path.join(D, "src.png"))
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "west", "subject_description": SUBJ[k], "initial_pose": "side view facing left, standing"})))
    F = 128; st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); return f"{k}/{name} {len(fr)}"
if sys.argv[1:2] == ["anim"]:
    T = [(k, n, d, c) for k in (sys.argv[2:] or list(PICK)) for n, (d, c) in jobs(k).items()]
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(lambda t: (lambda: anim(*t))() if True else None, T):
            print(r, flush=True)
