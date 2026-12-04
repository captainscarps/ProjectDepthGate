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



