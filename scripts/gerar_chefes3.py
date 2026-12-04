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

