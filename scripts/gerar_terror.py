#!/usr/bin/env python3
"""Cemitério e Floresta Morta de terror: peças que não existiam no jogo (PixelLab). Cada conjunto sai de um pedido só, para a mesma
figura aparecer em várias poses. Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_terror.py <conjunto>…  → scripts/art-src/terror/<conjunto>-<i>.png"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, balance
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art-src/terror"); os.makedirs(D, exist_ok=True)
P = ", dark gothic horror, detailed 16-bit pixel art RPG prop, crisp pixels, thin dark outline, muted cold grey and blue colors, soft moonlight from the upper left, no ground, no shadow, straight front view, not isometric, one object per image, centered"
G = ", dark gothic horror, detailed 16-bit pixel art RPG character, realistic adult proportions about seven heads tall, full body head to feet visible, crisp pixels, thin dark outline, pale cold colors, no ground, no shadow"
C = {
 "anjo": (128, 168, "the same weathered stone weeping angel statue with folded wings standing on a low square pedestal, in four poses: first hands covering its face; second hands lowered and blank eyes staring straight at the viewer; third one arm stretched out reaching toward the viewer with an angry face; fourth both clawed arms raised toward the viewer, mouth wide open with fangs" + P),
 "mulher": (128, 168, "the same ghostly dead woman in a long torn white burial dress with very long wet black hair covering her face, in four poses: first seen from behind standing still, only hair and dress visible; second facing the viewer, head down, arms hanging; third facing the viewer, head tilted sideways, black empty eyes visible through the hair; fourth lunging toward the viewer, arms stretched forward, mouth unnaturally wide open screaming" + G),
 "menina": (96, 128, "the same ghost little girl about eight years old in an old victorian grey dress with a ribbon and short dark hair, in four poses: first seen from behind sitting on the ground hugging a rag doll; second seen from behind standing and holding the doll by the arm; third standing facing the viewer, head down, holding the doll; fourth standing facing the viewer with empty black eyes and a wide smile, dark gothic horror, detailed 16-bit pixel art RPG character, child proportions, crisp pixels, thin dark outline, pale cold colors, no ground, no shadow"),
 "gaiola": (96, 168, "the same medieval iron gibbet cage, a tall narrow human-sized cage of rusty iron bands with a ring and a short chain on top, in four states: first an old skeleton in rags slumped inside with its head down; second a hooded monk skeleton sitting inside; third the cage empty with its small door hanging open; fourth the same skeleton of the first awake, skull raised with pale glowing eyes, bony arms stretched out through the bars toward the viewer" + P),
 "mao": (96, 96, "animation in four steps of a rotting dead hand and forearm coming out of a small mound of loose dark grave soil: first only the soil mound cracked; second fingers coming out; third the hand and wrist out, fingers spread; fourth the whole forearm out, hand clawing" + P),
 "vulto": (128, 168, "the same very tall thin black shadow man with long arms, wide brimmed hat and long coat, almost a pure black silhouette with two small white glowing eyes, in four poses: first standing still facing the viewer; second seen from the side facing right mid stride walking; third peeking out with the head tilted; fourth seen from the side facing right running with long arms stretched forward" + G),
 "rosto": (256, 256, "extreme close-up horror face filling the whole image, screaming dead woman, skin pale grey and cracked, black hollow eyes with tiny white pupils, mouth unnaturally wide open with broken teeth, long wet black hair, black background, terrifying jump scare, detailed painterly pixel art, crisp pixels"),
 "rosto2": (256, 256, "extreme close-up horror face filling the whole image, rotten skull face of a dead monk in a dark hood lunging at the viewer, jaw wide open, one milky eye, torn skin, black background, terrifying jump scare, detailed painterly pixel art, crisp pixels"),
 "mausoleu": (192, 192, "small old stone family mausoleum, heavy iron barred double door slightly open with total darkness inside, pointed roof with a stone cross, two columns, cracks, dead ivy" + P),
 "grade": (128, 96, "four pieces of the same old cemetery wrought iron fence with spear points, flat side view, horizontal: first a straight complete section reaching both image edges; second a broken bent section with missing bars reaching both image edges; third a stone pillar with an iron lamp on top; fourth a rusty double iron gate half open" + P),
 "cova": (128, 96, "four different open graves dug in dark earth seen from above at a three-quarter angle, rectangular pit with piles of loose soil: first an empty dark pit with a small headstone; second a pit with an open empty coffin inside; third a pit with a broken coffin and bones; fourth a closed fresh mound of soil with a wooden cross" + P),
 "lapide": (64, 96, "four different old tombstones: first a cracked rounded headstone; second a tall celtic cross; third a leaning broken headstone; fourth a small obelisk with a stone urn on top" + P),
}
def um(n):
    w, h, d = C[n]; L = images_of(job(post("/generate-image-v2", {"description": d, "image_size": {"width": w, "height": h}, "no_background": not n.startswith("rosto")})))
    for i, im in enumerate(L): im.save(f"{D}/{n}-{i}.png")
    return n, len(L), L[0].size
if __name__ == "__main__":
    a = balance()["subscription"]["generations"]
    with ThreadPoolExecutor(3) as x:
        for r in x.map(lambda n: um(n), sys.argv[1:] or list(C)): print(r, flush=True)
    print("custo", round(a - balance()["subscription"]["generations"], 1))
