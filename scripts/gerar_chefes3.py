"""Chefes da campanha refeitos (p216.221): O Observador (Castelo de Valdrak), Górgona das Ruínas e Górgona da Floresta
(Ilhas). Etapa 1 (conceito): generate-image-v2 128 px, 4 opções por golem, perfil olhando para a esquerda.
Saída: scripts/art-src/chefes3/<chave>/opcoes-<0..3>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_chefes3.py conceito [chave…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASE = os.path.join(ROOT, "scripts/art-src/chefes3")
STYLE = ("full body, side view facing left, standing on the ground, detailed pixel art boss sprite for a dark fantasy action RPG, "
         "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
DESC = {
 "observer": "the corrupted King of Valdrak possessed by an eldritch horror: a tall gaunt king in dark ornate plate armor and a tattered royal "
             "purple cape, a cracked golden crown, his chest torn open revealing a huge glowing orange eldritch eye, dark tentacles "
             "writhing out of his back and shoulders, pale corrupted face with empty glowing eyes, holding a long black greatsword",
 "gorgon": "a gorgon queen of the ancient ruins: a woman's upper body with a long coiling dark grey-violet serpent tail instead of legs, "
           "hair made of hissing purple snakes, glowing yellow petrifying eyes, ancient bronze breastplate and armored shoulder pauldrons, "
           "a bronze diadem, holding a curved bronze bow, cracked stone dust around her tail",
 "gorgon-forest": "a forest gorgon: a woman's upper body with a long coiling moss-green serpent tail instead of legs, hair made of green "
                  "vipers, glowing green eyes, armor of bark and leaves with vines wrapped around her arms and tail, a wooden circlet "
                  "with leaves, holding a vine-wrapped spear, small flowers and moss on her scales",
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


# Etapa 2 (animações; escolhidos: Observador 1, Górgona das Ruínas 4, Górgona da Floresta 2): animate-pixminimax 128 px,
# perfil olhando para a esquerda. Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_chefes3.py anim [chave…]
from pixellab_api import b64
from PIL import Image
PICK = {"observer": 0, "gorgon": 3, "gorgon-forest": 1}
SUBJ = {
 "observer": "a corrupted possessed king in dark plate armor and a tattered purple cape, a cracked golden crown, a glowing orange eye in his chest, dark tentacles from his back, a long black greatsword",
 "gorgon": "a gorgon with a woman's upper body and a long coiling dark grey serpent tail, purple snake hair, glowing yellow eyes, bronze armor, holding a bronze bow",
 "gorgon-forest": "a forest gorgon with a woman's upper body and a long coiling green serpent tail, green viper hair, bark and leaf armor, vines, holding a vine-wrapped spear",
}
JOBS = {
 "observer": {
  "walk": ("walks forward slowly and menacingly, armored legs stepping one after the other, cape and tentacles swaying, greatsword dragged low", 8),
  "idle": ("stands still breathing heavily, the chest eye pulsing with orange light, tentacles writhing slowly, cape drifting", 8),
  "attack": ("stays in side view facing left: raises the black greatsword high over his head, then swings it down in a heavy diagonal slash, then recovers", 8),
  "hurt": ("recoils back from a hit, the chest eye flinching shut, tentacles flaring, then recovers", 4),
  "death": ("staggers and drops to his knees, the chest eye bursts with light and goes dark, tentacles wither, he collapses to the ground", 8),
  "special": ("spreads his arms, the chest eye opens wide and blazes bright orange, tentacles lash out in all directions with dark energy", 8)},
 "gorgon": {
  "walk": ("slithers forward on her coiling serpent tail, tail undulating in waves, snake hair writhing, bow held at her side", 8),
  "idle": ("sways gently on her coiled tail, snake hair hissing and writhing, eyes glowing, breathing", 8),
  "attack": ("stays in side view facing left: draws the bronze bow and nocks an arrow, pulls the string back fully, then releases the arrow forward, then lowers the bow", 8),
  "hurt": ("recoils back from a hit, snake hair flaring, tail coiling tighter, then recovers", 4),
  "death": ("shrieks and writhes, her body cracks and turns to grey stone, then crumbles and collapses onto the ground", 8),
  "special": ("rears up tall on her tail and stares forward, her eyes blazing bright yellow with a petrifying gaze, snake hair spreading wide, golden light pulsing", 8)},
 "gorgon-forest": {
  "walk": ("slithers forward on her coiling green serpent tail, tail undulating in waves, viper hair writhing, spear held upright", 8),
  "idle": ("sways gently on her coiled tail, viper hair writhing, leaves drifting, spear held ready", 8),
  "attack": ("stays in side view facing left: pulls the spear back, then lunges forward thrusting the spear hard, then pulls back to guard", 8),
  "hurt": ("recoils back from a hit, viper hair flaring, leaves scattering, then recovers", 4),
  "death": ("writhes and collapses onto the ground, her body withering as leaves fall and vines go limp", 8),
  "special": ("raises the spear high and slams its butt into the ground, thorny green vines bursting up from the ground around her, leaves swirling", 8)},
}
def anim(k, name):
    desc, n = JOBS[k][name]; D = os.path.join(BASE, k); dst = os.path.join(D, name + ".png")
    if os.path.exists(dst): return f"{k}/{name} já existe"
    src = Image.open(os.path.join(D, f"opcoes-{PICK[k]}.png")).convert("RGBA"); src.save(os.path.join(D, "src.png"))
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "west", "subject_description": SUBJ[k], "initial_pose": "side view facing left, standing"})))
    F = 128; st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); return f"{k}/{name} {len(fr)}"
if sys.argv[1:2] == ["anim"]:
    T = [(k, n) for k in (sys.argv[2:] or list(PICK)) for n in JOBS[k]]
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(lambda t: anim(*t), T): print(r, flush=True)
