"""Chefes restantes refeitos (p216.222): Elyndra, Cérbero Infernal, Beholder Abissal, Ceifador da Morte e Irmãs Sátiro
(Kallisto e Thalia). Etapa 1 (conceito): generate-image-v2 128 px, 4 opções por golem, perfil olhando para a esquerda.
Saída: scripts/art-src/chefes4/<chave>/opcoes-<0..3>.png.  Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_chefes4.py conceito [chave…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASE = os.path.join(ROOT, "scripts/art-src/chefes4")
STYLE = ("full body, side view facing left, standing on the ground, detailed pixel art boss sprite for a dark fantasy action RPG, "
         "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
DESC = {
 "elyndra": "Elyndra the Seal Devourer, a fallen guardian woman transformed by corrupted magic seals: tall, in cracked ornate silver and "
            "crimson armor, long burning crimson hair like flames, glowing red runic seals floating around her and carved into her skin, "
            "dark red energy cracks across her body, ragged crimson cape, holding a long glowing crimson sword, menacing and regal",
 "cerberus": "Cerberus the infernal hound, a huge three-headed hellhound with black scaled hide and cracks of glowing magma, three snarling "
             "heads with burning orange eyes and fangs, spiked iron collars with chains, a flaming mane, a long tail ending in a serpent head",
 "beholder": "an abyssal beholder, a floating spherical eldritch monster with one huge central glowing eye and a wide fanged maw, purple and "
             "dark violet scaly hide, many writhing eyestalks on top each ending in a small glowing eye, levitating above the ground",
 "reaper": "the Grim Reaper, a tall skeletal figure in a long tattered black hooded robe, a bony skull face with glowing pale blue eyes, "
           "skeletal hands holding a huge curved scythe with a rusty iron blade, ghostly blue mist and souls swirling around the hem",
 "satyr1": "Kallisto the Thorn Spear, a fierce satyr warrior woman: goat legs with hooves, curled ram horns, wild golden-blonde hair, "
           "tanned skin, leather and bronze armor with thorny vines, holding a long spear with a thorn-covered blade, a fierce expression",
 "satyr2": "Thalia the Shadow Horn, a dark satyr sorceress woman: goat legs with black hooves, long curved black horns, long silver-white "
           "hair, pale skin, dark purple and black robes with bone ornaments, holding a gnarled wooden staff with a shadowy violet flame",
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



# Etapa 2 (animações; escolhidos: Elyndra 1, Cérbero 2, Beholder 1, Ceifador 3, Kallisto 1, Thalia 1): animate-pixminimax
# 128 px, perfil olhando para a esquerda. Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_chefes4.py anim [chave…]
from pixellab_api import b64
from PIL import Image
PICK = {"elyndra": 0, "cerberus": 1, "beholder": 0, "reaper": 2, "satyr1": 0, "satyr2": 0}
SUBJ = {
 "elyndra": "a fallen guardian woman in cracked silver and crimson armor, long flaming crimson hair, glowing red runic seals around her, a ragged crimson cape and a glowing crimson sword",
 "cerberus": "a huge three-headed black hellhound with glowing magma cracks, a flaming mane, spiked iron collars with chains and a serpent tail",
 "beholder": "a floating purple spherical beholder monster with one huge red central eye, a wide fanged maw and many eyestalks with small red eyes",
 "reaper": "a tall skeletal grim reaper in a tattered black hooded robe with glowing pale blue eyes, holding a huge curved scythe, blue ghostly mist around the hem",
 "satyr1": "a satyr warrior woman with goat legs and hooves, curled ram horns, wild golden hair, leather and bronze armor with thorny vines, holding a long thorn spear",
 "satyr2": "a dark satyr sorceress woman with goat legs and black hooves, long black horns, long silver hair, dark purple robes with bone ornaments, holding a staff with a violet shadow flame",
}
W = lambda walk, idle, atk, hurt, death, spec: {"walk": (walk, 8), "idle": (idle, 8), "attack": (atk, 8), "hurt": (hurt, 4), "death": (death, 8), "special": (spec, 8)}
JOBS = {
 "elyndra": W("strides forward with purpose, armored legs stepping, cape and flaming hair streaming, sword held low",
              "stands in a battle stance breathing, flaming hair flickering, red seals slowly orbiting, sword glowing",
              "stays in side view facing left: raises the crimson sword high, then slashes it down hard in a wide arc trailing red light, then recovers",
              "recoils back from a hit, armor cracking with red light, then recovers to stance",
              "drops the sword and falls to her knees, the red seals shatter and the flames in her hair die out, she collapses to the ground",
              "raises the sword overhead, the red runic seals spin faster and flare, crimson energy bursting out around her"),
 "cerberus": W("prowls forward with heavy paws, legs stepping in a four-legged gait, three heads swaying, flaming mane flickering",
               "stands growling, three heads snarling and turning, flames on the mane flickering, chains swaying",
               "stays in side view facing left: crouches, then lunges forward biting viciously with all three heads, then pulls back",
               "recoils from a hit, three heads yelping and jerking back, then recovers",
               "staggers and collapses onto its side, the flames die out and the magma cracks go dark",
               "rears up and all three heads breathe a burst of fire forward, flames roaring"),
 "beholder": W("floats forward through the air, bobbing, eyestalks swaying and writhing",
               "hovers in place bobbing slowly, eyestalks writhing, the big eye blinking and looking around",
               "stays in side view facing left: the big eye glows bright, then fires a red beam forward, then dims",
               "recoils from a hit, the big eye squeezing shut, eyestalks flaring, then recovers",
               "shudders, the eye goes dark, it deflates and falls to the ground, eyestalks going limp",
               "opens its maw wide and all the eyestalks glow, the big eye blazing with swirling violet energy"),
 "reaper": W("glides forward, the robe flowing, scythe held diagonally, blue mist trailing",
             "hovers in place, robe drifting in the wind, the scythe swaying slightly, blue mist swirling",
             "stays in side view facing left: swings the huge scythe back, then sweeps it forward in a wide horizontal slash, then recovers",
             "recoils from a hit, the robe fluttering, skull jerking back, then recovers",
             "the scythe falls, the robe collapses empty to the ground and the bones scatter as blue mist fades",
             "raises the scythe high, ghostly blue souls swirl up around it and burst outward"),
 "satyr1": W("runs forward on goat legs with springy hooved steps, spear held ready, golden hair bouncing",
             "stands in a guard stance, bouncing lightly on goat legs, spear ready, hair drifting",
             "stays in side view facing left: pulls the spear back, then lunges and thrusts the spear forward hard, then recovers",
             "recoils from a hit, staggering back on her hooves, then recovers",
             "drops the spear, falls to her knees and collapses onto the ground",
             "spins the thorn spear overhead, then slams it down as thorny vines burst from the ground"),
 "satyr2": W("walks forward on goat legs, robes flowing, staff held upright, violet flame flickering",
             "stands calmly, robes and silver hair drifting, the violet shadow flame on the staff flickering",
             "stays in side view facing left: raises the staff, charges violet shadow energy, then thrusts it forward launching a shadow bolt, then recovers",
             "recoils from a hit, robes fluttering, then recovers",
             "staggers, the staff flame goes out, she collapses onto the ground fading into shadow",
             "raises the staff high, dark violet shadows swirl around her in a storm of shadow energy"),
}
def anim(k, name):
    desc, n = JOBS[k][name]; D = os.path.join(BASE, k); dst = os.path.join(D, name + ".png")
    if os.path.exists(dst): return f"{k}/{name} já existe"
    src = Image.open(os.path.join(D, f"opcoes-{PICK[k]}.png")).convert("RGBA"); src.save(os.path.join(D, "src.png"))
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "west", "subject_description": SUBJ[k], "initial_pose": "side view facing left"})))
    F = 128; st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); return f"{k}/{name} {len(fr)}"
if sys.argv[1:2] == ["anim"]:
    T = [(k, n) for k in (sys.argv[2:] or list(PICK)) for n in JOBS[k]]
    with ThreadPoolExecutor(7) as ex:
        for r in ex.map(lambda t: anim(*t), T): print(r, flush=True)
