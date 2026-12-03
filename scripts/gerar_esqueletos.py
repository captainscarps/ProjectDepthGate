"""Esqueletos criados do zero (p216.191) — os oito esqueletos inimigos e o Servo Erguido (lacaio do Necromante) — PixelLab animate-pixminimax em 128 px, movimentos completos.
Fonte: scripts/art-src/esqueletos/<inimigo>/src.png (perfil olhando para a ESQUERDA: desenho novo feito com
generate-image-v2, sem referência).
Saída: scripts/art-src/esqueletos/<inimigo>/<anim>.png (tiras 128×128). Montagem: scripts/build_esqueletos.py.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_esqueletos.py <inimigo> [anim…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 128
E = {
 "mk3e-skeleton": ("an undead skeleton soldier with yellowed bones, glowing red eye sockets, a tattered loincloth, a rusty short sword and a dented round shield",
   {"walk": "walking forward with a rattling jerky stride, bony legs stepping one after the other, the shield held up, the sword swinging, the skull bobbing",
    "idle": "standing in place swaying slightly, jaw clattering, the skull tilting, bones rattling, sword and shield ready",
    "attack": "steps forward and hacks the rusty sword down in a fast slash, then pulls back behind the shield"}),
 "mk3e-skeleton-archer": ("an undead skeleton archer with a tattered hooded brown cloak, glowing red eye sockets, a longbow and a quiver on the back",
   {"walk": "walking forward with a rattling stride, bony legs stepping one after the other, the bow held low, the cloak flapping",
    "idle": "standing in place, cloak swaying, jaw clattering, fingers tapping the bowstring",
    "attack": "draws an arrow from the quiver, nocks it, pulls the bowstring back fully and releases the arrow forward, then lowers the bow"}),
 "mk3e-skeleton-mage": ("an undead skeleton mage in ragged dark purple robes and a hood, glowing green eye sockets and a crooked staff topped with a glowing green skull",
   {"walk": "gliding forward with slow steps under the long robe, the robe swaying, the staff planted with each step, the green skull glowing",
    "idle": "standing in place, robes fluttering, the green skull on the staff pulsing with light, green wisps rising",
    "attack": "raises the staff high, the green skull flares bright with magic, then thrusts the staff forward casting a green bolt, then settles"}),
 "mk3e-skeleton-warrior": ("an armoured undead skeleton warrior in rusted dark iron plate armour, a horned helmet, a torn red cape and a huge two-handed greatsword",
   {"walk": "marching forward heavily, armoured bony legs stepping one after the other, the greatsword held in both hands, the red cape flowing",
    "idle": "standing in a guard stance gripping the greatsword, the red cape fluttering, the helmet tilting, breathing-like sway",
    "attack": "raises the greatsword high over the head with both hands, then brings it down in a crushing overhead slash, then lifts it back"}),
 "mk3e-ice-skeleton": ("a frozen undead skeleton knight with ice-crusted pale blue bones, frost-covered armour pieces, icicles, glowing cyan eyes and an ice crystal greatsword",
   {"walk": "marching forward stiffly, frozen bony legs stepping one after the other, frost mist trailing, the ice greatsword held low",
    "idle": "standing in place, frost mist drifting off the bones, cyan eyes glowing, the ice sword sparkling",
    "attack": "swings the ice crystal greatsword in a wide sweeping slash leaving a trail of frost, then returns to the stance"}),
 "nf-skeleton-legion": ("an undead skeleton legionary with a bronze helmet with a red crest, a bronze chest plate, a large rectangular red shield and a short gladius",
   {"walk": "marching forward in disciplined step behind the big red shield, bony legs stepping one after the other, the crest bobbing",
    "idle": "standing at attention behind the red shield, the gladius ready, the red crest swaying",
    "attack": "pushes forward with the red shield, then stabs the gladius forward from behind it, then pulls back into formation"}),
 "nf-skeleton-sharp": ("an undead skeleton sharpshooter with a dark green hood, leather bracers, glowing yellow eye sockets and a heavy wooden crossbow",
   {"walk": "sneaking forward in a crouch, bony legs stepping one after the other, the crossbow held at the hip, the green hood swaying",
    "idle": "crouching in place, slowly reloading a bolt into the crossbow, the hood swaying, eyes glowing",
    "attack": "raises the heavy crossbow to the shoulder, aims carefully, then fires the bolt forward with a hard recoil, then lowers it"}),
 "nf-skeleton-spear": ("an undead skeleton spearman with an iron cap helmet, a faded orange tabard and a very long iron-tipped spear",
   {"walk": "walking forward with long rattling strides, bony legs stepping one after the other, the long spear held pointing forward",
    "idle": "standing in place leaning on the long spear, the orange tabard swaying, the skull tilting",
    "attack": "pulls the long spear back, then thrusts it far forward in a powerful lunge, then pulls it back"}),
 "necro-servant": ("a risen skeleton servant summoned by a necromancer, bones glowing with purple necromantic energy, purple flames in the eye sockets and ribcage, holding a bone club",
   {"walk": "lurching forward with a hunched rattling gait, bony legs stepping one after the other, the bone club swinging, purple flames flickering",
    "idle": "standing hunched in place, purple flames flickering in the eyes and ribcage, the bone club hanging, swaying slightly",
    "attack": "raises the bone club high, then smashes it down in front of it with a burst of purple energy, then lifts it back",
    "death": "the purple flames go out, the bones fall apart and collapse into a pile on the ground"}),
}
COMMON = {"hurt": ("flinches back from a heavy hit, head jerking back, then recovers to the standing pose", 4),
          "death": ("collapses and dies: the bones come apart and fall to the ground in a pile", 8)}
N = {"walk": 8, "idle": 8, "attack": 8}
k = sys.argv[1]; want = sys.argv[2:]; S = os.path.join(ROOT, "scripts/art-src/esqueletos", k)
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
