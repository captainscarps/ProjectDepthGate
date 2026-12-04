"""Últimos inimigos comuns refeitos (p216.227): Fantasma, Cão de Caça, Lâmina das Cinzas e Zelote Piromante. Etapa 1 (conceito): generate-image-v2 128 px, 4 opções por golem, perfil olhando para a esquerda.
Saída: scripts/art-src/inimigos-finais/<chave>/opcoes-<0..3>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_inimigos_finais.py conceito [chave…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASE = os.path.join(ROOT, "scripts/art-src/inimigos-finais")
STYLE = ("full body, side view facing left, standing on the ground, detailed pixel art enemy sprite for a dark fantasy action RPG, "
         "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
DESC = {
 "ghost": "a wailing ghost, a translucent pale blue spectral spirit of a hooded woman with a long flowing tattered shroud, no legs, the "
          "lower body fading into wisps, long thin ghostly arms reaching forward, hollow dark eyes and an open wailing mouth, faint glow",
 "hound": "a lean vicious hunting hound, a dark grey and black muscular war dog with a spiked leather collar, scarred hide, sharp ears, "
          "bared fangs, glowing amber eyes, a short tail, prowling stance on four legs",
 "ashblade": "an ash-blade fire cultist assassin, a lean agile human in dark charred grey and ember-red wrappings and a hood with a cloth "
             "mask, glowing orange eyes, wielding two curved daggers with glowing ember-hot edges, ash and sparks around him",
 "zealot": "a pyro zealot, a burly fanatic fire priest with a shaved head and ritual burn scars, a crimson and black robe with a hood "
           "down, holding a heavy flaming censer flail on a chain, fire flickering from the censer, a fanatical fierce expression",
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





# Etapa 2 (animações; escolhidos: Fantasma 3, Cão 4, Lâmina 1, Zelote 1): animate-pixminimax 128 px, perfil olhando para
# a esquerda. Saída em scripts/art-src/inimigos-novos/<textura>/ (montagem: build_inimigos_novos.py).
# Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_inimigos_finais.py anim [chave…]
from pixellab_api import b64
from PIL import Image
PICK = {"ghost": (2, "mk3e-ghost"), "hound": (3, "hunter-hound"), "ashblade": (0, "nf-pyro-ashblade"), "zealot": (0, "nf-pyro-zealot")}
SUBJ = {
 "ghost": "a translucent pale blue wailing ghost of a hooded woman with a tattered flowing shroud, no legs, a wispy tail, long ghostly arms",
 "hound": "a lean muscular dark grey war hound with a spiked collar, scars, glowing amber eyes and bared fangs, on four legs",
 "ashblade": "a hooded masked fire cultist assassin in charred grey and ember-red wrappings with glowing eyes, wielding two curved ember-hot daggers",
 "zealot": "a burly bald fanatic fire priest with burn scars in a crimson and black robe, swinging a flaming censer flail on a chain",
}
JOB = {
 "ghost": {"walk": "floats forward, the shroud and wispy tail rippling behind, arms reaching ahead, bobbing", "idle": "hovers in place bobbing, shroud drifting, arms swaying slowly",
           "attack": "lunges forward screaming with ghostly claws outstretched, then drifts back", "death": "wails and fades away into scattering pale blue wisps until nothing is left"},
 "hound": {"walk": "runs forward on four legs in a fast gallop, legs alternating, head low", "idle": "stands on four legs growling, chest heaving, head low, tail stiff",
           "attack": "crouches then lunges forward biting viciously with its jaws, then pulls back", "death": "yelps and collapses onto its side and lies still"},
 "ashblade": {"walk": "runs forward in a low crouch, light quick steps, daggers held back", "idle": "stands in a low ready stance, daggers ready, embers drifting",
              "attack": "dashes forward slashing with both ember daggers in a quick cross cut, then recovers", "death": "staggers, drops the daggers and collapses to the ground in ash"},
 "zealot": {"walk": "walks forward heavily, the flaming censer swinging on its chain", "idle": "stands swinging the flaming censer slowly back and forth, flames flickering",
            "attack": "swings the flaming censer around overhead, then smashes it forward in a burst of flames, then recovers", "death": "drops the censer and falls to his knees, collapsing to the ground as the flames go out"},
}
def jobs(k): j = JOB[k]; return {"walk": (j["walk"], 8), "idle": (j["idle"], 8), "attack": ("stays in side view facing left: " + j["attack"], 8), "hurt": ("recoils back from a hit, then recovers", 4), "death": (j["death"], 8)}
def anim(k, name):
    desc, n = jobs(k)[name]; pick, tex = PICK[k]
    D = os.path.join(ROOT, "scripts/art-src/inimigos-novos", tex); os.makedirs(D, exist_ok=True); dst = os.path.join(D, name + ".png")
    if os.path.exists(dst): return f"{k}/{name} já existe"
    src = Image.open(os.path.join(BASE, k, f"opcoes-{pick}.png")).convert("RGBA"); src.save(os.path.join(D, "src.png"))
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "west", "subject_description": SUBJ[k], "initial_pose": "side view facing left"})))
    F = 128; st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); return f"{k}/{name} {len(fr)}"
if sys.argv[1:2] == ["anim"]:
    T = [(k, n) for k in (sys.argv[2:] or list(PICK)) for n in jobs(k)]
    with ThreadPoolExecutor(7) as ex:
        for r in ex.map(lambda t: anim(*t), T): print(r, flush=True)
