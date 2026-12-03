"""Inimigos do vulcão refeitos (p216.189) — PixelLab animate-pixminimax em 128 px, movimentos completos.
Fonte: scripts/art-src/inimigos-vulcao/<inimigo>/src.png (perfil olhando para a ESQUERDA: desenho novo de perfil feito com
generate-image-v2 tendo a arte antiga de frente como referência).
Saída: scripts/art-src/inimigos-vulcao/<inimigo>/<anim>.png (tiras 128×128). Montagem: scripts/build_inimigos_vulcao.py.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_inimigos_vulcao.py <inimigo> [anim…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 128
E = {
 "mb-magma-brute": ("a hulking gorilla-like brute of dark volcanic rock with glowing orange magma cracks and huge rock fists",
   {"walk": "a seamless looping walk cycle that ends in the same pose it starts: keeps the same low hunched gorilla posture the whole time, legs taking heavy steps one after the other, arms swinging, shoulders rolling; the same dark rock colours and the same glowing orange magma cracks stay visible in every frame",
    "idle": "standing in place breathing heavily, massive shoulders rising and falling; the same dark rock colours and the same glowing orange magma cracks stay visible in every frame",
    "attack": "rears up and raises both huge fists, then slams them down hard on the ground in front of it, then pulls back; the glowing orange magma cracks stay visible in every frame"}),
 "mb-cinder-stalker": ("a lean humanoid stalker of black charred rock with a glowing molten core in the chest, orange lava veins and long claws",
   {"walk": "stalking forward in a low predatory crouch, legs stepping quickly one after the other, clawed hands ready, the chest core pulsing",
    "idle": "crouching in place, swaying slightly like a predator, claws twitching, the molten core pulsing",
    "attack": "pulls back, then lunges forward slashing with both burning claws leaving orange trails, then returns to the crouch"}),
 "mb-ash-spirit": ("a hunched ghostly spirit of grey ash and smoke, the lower body trailing into smoke, glowing ember eyes and drifting embers",
   {"walk": "floating forward through the air, the smoky tail waving and swirling behind it, embers drifting off, gently bobbing",
    "idle": "hovering in place, the smoky body swirling and rippling, embers drifting upward, gently bobbing up and down",
    "attack": "draws back, then shrieks and lunges forward spewing a burst of hot ash and embers from its mouth, then drifts back",
    "death": "dissolves: the body crumbles into a cloud of grey ash and fading embers that scatters and vanishes"}),
 "mb-crystal-sage": ("a slender fire elemental sage of dark obsidian with glowing orange crystal shards on the shoulders, a burning flame crest on the head and glowing hands",
   {"walk": "walking forward with steady measured steps, legs stepping one after the other, the head flame flickering, hands glowing",
    "idle": "standing in place, the head flame flickering and swaying, hands glowing brighter and dimmer, shoulders rising with breath",
    "attack": "raises both glowing hands gathering a ball of fire, the flames grow bright, then thrusts the hands forward hurling the fireball, then settles"}),
 "mb-meteoro": ("a jagged brown stone golem with glowing ember cracks and one enormous burning meteor fist wreathed in fire",
   {"walk": "stomping forward with heavy steps, legs stepping one after the other, the burning meteor fist swinging and trailing flames",
    "idle": "standing in place, the meteor fist burning and crackling with flames, small rocks orbiting, body shifting weight",
    "attack": "winds the burning meteor fist far back, then smashes it forward in a huge fiery punch with an explosion of flames, then pulls back"}),
 "mb-basalt-colossus": ("a massive blocky colossus of grey basalt stone slabs with glowing orange lava joints and a small glowing head",
   {"walk": "marching forward very slowly with huge heavy stomping steps, legs stepping one after the other, the whole body swaying, dust at the feet",
    "idle": "standing in place like a statue, shoulders slowly rising and falling, lava joints glowing brighter and dimmer",
    "attack": "lifts one massive stone arm high, then brings it down in a crushing overhead slam, then slowly lifts it back"}),
}
COMMON = {"hurt": ("flinches back from a heavy hit, head jerking back, then recovers to the standing pose", 4),
          "death": ("collapses and dies: staggers, falls down to the ground and lies still", 8)}
N = {"walk": 8, "idle": 8, "attack": 8}
k = sys.argv[1]; want = sys.argv[2:]; S = os.path.join(ROOT, "scripts/art-src/inimigos-vulcao", k)
subj, jobs = E[k]; src = Image.open(os.path.join(S, "src.png")).convert("RGBA")
allj = {a: (d, N[a]) for a, d in jobs.items() if a in N}
for a in ("hurt", "death"): allj[a] = (jobs[a], COMMON[a][1]) if a in jobs else COMMON[a]
for name, (desc, n) in allj.items():
    if want and name not in want: continue
    dst = os.path.join(S, name + ".png")
    if os.path.exists(dst): continue
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "west", "subject_description": subj, "initial_pose": "side view facing left"})))
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); print(k, name, len(fr), flush=True)
