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




