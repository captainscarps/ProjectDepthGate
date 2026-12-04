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


