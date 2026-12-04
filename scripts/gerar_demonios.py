"""Demônios refeitos (p216.225): Demônio, Demônio Conjurador e os dois Demônios das Sombras. Etapa 1 (conceito): generate-image-v2 128 px, 4 opções por golem, perfil olhando para a esquerda.
Saída: scripts/art-src/demonios/<chave>/opcoes-<0..3>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_demonios.py conceito [chave…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASE = os.path.join(ROOT, "scripts/art-src/demonios")
STYLE = ("full body, side view facing left, standing on the ground, detailed pixel art enemy sprite for a dark fantasy action RPG, "
         "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
DESC = {
 "demon": "a hulking horned demon brute with dark crimson skin, large curved black horns, glowing yellow eyes, a muscular hunched body, "
          "clawed hands, cloven hooves, a spiked tail, gold arm bands and a tattered loincloth, glowing infernal rune on its chest",
 "demon-caster": "a demon sorcerer, a lean horned demon with dark purple skin, long curved horns, glowing orange eyes, wearing a dark hooded "
                 "robe with gold infernal runes, one clawed hand raised conjuring a ball of hellfire, a thin spiked tail",
 "shadow-demon1": "a shadow demon, a gaunt humanoid creature made of living darkness with a dark violet body, long thin limbs with sharp "
                  "claws, a featureless head with two glowing white eyes, wisps of black smoke rising from its shoulders, hunched stalking pose",
 "shadow-demon2": "a ravenous shadow demon, a larger hunched beast of living darkness with a dark violet body, a wide jaw full of jagged "
                  "fangs, glowing red eyes, long arms with huge claws, spikes of shadow on its back, black smoke dripping from its body",
}
def conc(k):
    D = os.path.join(BASE, k); os.makedirs(D, exist_ok=True)
    if os.path.exists(os.path.join(D, "opcoes-0.png")): return k + " já existe"
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": DESC[k] + ", " + STYLE, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    return k + " ok"
if sys.argv[1:2] == ["conceito"]:
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(conc, sys.argv[2:] or list(DESC)): print(r, flush=True)




# Etapa 2 (animações; escolhidos: Demônio 1, Conjurador 3, Sombras 3, Voraz 2): animate-pixminimax 128 px, perfil olhando
# para a esquerda. Saída em scripts/art-src/inimigos-novos/<textura>/ (montagem: build_inimigos_novos.py).
# Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_demonios.py anim [chave…]
from pixellab_api import b64
from PIL import Image
PICK = {"demon": (0, "mk3e-demon"), "demon-caster": (2, "mk3e-demon-caster"), "shadow-demon1": (2, "enemy-shadow-demon1"), "shadow-demon2": (1, "enemy-shadow-demon2")}
SUBJ = {
 "demon": "a hulking red horned demon brute with curved black horns, glowing eyes, gold arm bands, a loincloth, clawed hands, hooves and a spiked tail",
 "demon-caster": "a horned demon sorcerer in a dark robe with gold runes, purple skin, glowing eyes, a thin tail, conjuring hellfire in his hands",
 "shadow-demon1": "a gaunt shadow demon of living darkness with long thin limbs, sharp claws, a featureless head with two glowing white eyes and smoke rising",
 "shadow-demon2": "a ravenous shadow demon beast of living darkness with a skull-like head, glowing red eyes, long clawed arms and purple smoke",
}
ATK = {"demon": "rears back and smashes both clawed fists forward in a heavy punch, then recovers",
       "demon-caster": "draws back one hand gathering hellfire, then hurls a fireball forward, then recovers",
       "shadow-demon1": "crouches then lunges forward slashing with its long claws, then pulls back",
       "shadow-demon2": "lunges forward with a vicious claw swipe and snapping jaws, then pulls back"}
def jobs(k): return {
 "walk": ("walks forward, legs stepping one after the other, arms swinging" + (", robe swaying" if k == "demon-caster" else ""), 8),
 "idle": ("standing in place breathing, slight sway, tail and smoke moving", 8),
 "attack": ("stays in side view facing left: " + ATK[k], 8),
 "hurt": ("recoils back from a hit, then recovers", 4),
 "death": ("collapses to the ground and dissolves into dark smoke and embers", 8)}
def anim(k, name):
    desc, n = jobs(k)[name]; pick, tex = PICK[k]
    D = os.path.join(ROOT, "scripts/art-src/inimigos-novos", tex); os.makedirs(D, exist_ok=True); dst = os.path.join(D, name + ".png")
    if os.path.exists(dst): return f"{k}/{name} já existe"
    src = Image.open(os.path.join(BASE, k, f"opcoes-{pick}.png")).convert("RGBA"); src.save(os.path.join(D, "src.png"))
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "west", "subject_description": SUBJ[k], "initial_pose": "side view facing left, standing"})))
    F = 128; st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); return f"{k}/{name} {len(fr)}"
if sys.argv[1:2] == ["anim"]:
    T = [(k, n) for k in (sys.argv[2:] or list(PICK)) for n in jobs(k)]
    with ThreadPoolExecutor(7) as ex:
        for r in ex.map(lambda t: anim(*t), T): print(r, flush=True)
