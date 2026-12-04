"""Conceitos dos inimigos refeitos: Fortaleza dos Dragões (p216.207) e Floresta Morta (p216.208) — PixelLab generate-image-v2, 128 px, 4 opções cada,
perfil olhando para a ESQUERDA, sem referência (mesmo processo dos outros inimigos refeitos).
Saída: scripts/art-src/inimigos-novos/<inimigo>/opcoes-<0..3>.png (a escolhida vira src.png).
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_conceitos_fortaleza.py [inimigo…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = ("full body, side view facing left, standing on the ground, detailed pixel art game sprite for a dark fantasy action RPG, "
     "clean dark outline, rich shading, soft top-left light, isolated on transparent background")
C = {
 "mk3e-wyrmling": "a young fire dragon wyrmling on four legs with crimson red scales, a glowing golden-orange belly, small leathery wings, little horns and embers drifting from its nostrils",
 "mk3e-wyrmling-shadow": "a young shadow dragon wyrmling on four legs with black and deep purple scales, glowing violet eyes, violet rune marks on the belly, small tattered wings and dark smoke wisps around it",
 "mk3e-drake": "a furious wingless fire drake on four legs, bigger and muscular, dark red and orange scales, a row of jagged spikes along the back, curved horns, glowing magma cracks between the scales and smoke from its jaws",
 "mk3e-dragon-priest": "a dragon cult priest in long dark purple and gold robes wearing a horned white dragon skull mask, holding a tall staff topped with a burning orange crystal, a sash with dragon symbols",
 "mk3e-dragon-knight": "a dragonkin knight, a tall humanoid dragon warrior with red scales and a reptile snout, dark iron plate armour with gold trim, a horned dragon helm, a small tail and a heavy spiked mace",
  # p216.208: Floresta Morta — árvores amaldiçoadas que andam
 "mk3e-cursed-ent2": "a small cursed sapling creature, a young twisted dead tree that walks on two root legs, dark grey-brown bark, a few sickly pale green leaves, a carved angry face with glowing green eyes and thin branch arms",
 "mk3e-cursed-ent1": "a cursed walking tree, a tall dead tree monster walking on thick root legs, cracked dark bark, bare twisted branches as arms with claw twigs, a hollow snarling face with glowing red eyes and dripping black sap",
 "mk3e-cursed-ent3": "a huge ancient corrupted treant elder, a massive old tree giant walking on root legs, rotting dark bark covered in moss and purple fungus, a heavy crown of dying leaves, long branch arms, a deep bearded wooden face with glowing yellow eyes",
  # p216.212: Mímico (catacumbas e castelo)
 "enemy-mimic": "a treasure chest mimic monster, an old iron-banded wooden chest with its lid open like a huge mouth full of sharp fangs, a long purple tongue, glowing yellow eyes inside the lid, small gold coins spilling out, standing on short clawed wooden legs",
  # p216.213: Deserto Esquecido
 "nf-anubis": "an Anubis warden, a tall jackal-headed Egyptian guardian warrior with black fur, golden eyes, a striped blue and gold nemes headdress, a gold collar and armlets, a white linen kilt, holding a golden was-staff with a hooked top",
 "nf-manticore": "a manticore on four legs, a lion body with a tawny mane, leathery bat wings folded on the back, a scorpion tail curled up over the back with a venom stinger, a fierce snarling face with sharp fangs",
 "nf-revived-statue": "an awakened ancient sandstone statue guardian, a huge cracked golden-sandstone humanoid figure with Egyptian carvings, glowing turquoise eyes and glowing cracks, broken pieces floating off its shoulders, heavy stone fists",
 "nf-pyro-cultist": "a fire cultist mage in dark red and black hooded robes with a gold sash, a pale masked face under the hood, flames dancing in one raised hand, burning embers around the robe hem",
}
for k, d in C.items():
    if sys.argv[1:] and k not in sys.argv[1:]: continue
    D = os.path.join(ROOT, "scripts/art-src/inimigos-novos", k); os.makedirs(D, exist_ok=True)
    if os.path.exists(os.path.join(D, "opcoes-0.png")): continue
    for i, im in enumerate(images_of(job(post("/generate-image-v2", {"description": d + ", " + V, "image_size": {"width": 128, "height": 128}, "no_background": True})))):
        im.save(os.path.join(D, f"opcoes-{i}.png"))
    print(k, flush=True)
