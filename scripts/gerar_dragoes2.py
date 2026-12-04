"""Dragões refeitos do zero (p216.187) — PixelLab, sem a arte de referência antiga.
Fontes: scripts/art-src/dragoes/<id>/src.png (conceito 256×256 de generate-image-v2, virado para a direita).
  fortaleza = Dragão Ancião (Fortaleza) · palido = Dragão Pálido (Vulcão, p216.226; antes "vulcao" recolorido no build)
  serpe / classico = dragões do modo infinito (cores alternativas no build)
animate-pixminimax, direção leste (o jogo espelha). Saída: scripts/art-src/dragoes/<id>/<anim>.png (tiras 256×256).
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_dragoes2.py <id> [anim…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = 256
SUBJ = {
 "fortaleza": "a massive ancient red dragon with heavy overlapping crimson armor plates, dark curved obsidian horns, glowing molten "
              "orange cracks between the scales, broad dark red leathery wings and a long tail ending in a spiked club",
 "serpe": "a sleek red wyrm dragon with a long serpentine neck, an angular head with swept-back bone horns, scarlet scales, a "
          "golden-yellow belly, huge wings with orange membranes and a long whip tail",
 "vulcao": "a monstrous volcanic dragon of dark basalt rock with glowing lava veins, burning ember eyes, jagged rock spikes along "
           "the spine and tattered charred wings with fire glowing through the holes",
 "palido": "a huge pale ash-grey dragon with cracked grey stone scales and thin glowing orange ember lines, a horned head with a crown of "
            "dark horns and burning orange eyes, jagged spikes along the spine, big tattered ash-grey wings with smoldering edges and a long spiked tail",   # p216.226
 "classico": "a bulky muscular red dragon with bright red scales, a cream ridged belly, two long ivory horns, big bat wings with "
             "orange membranes, a spiked back ridge and a long tail",
}
POSE = "standing on four legs in side view facing right, wings raised"
JOBS = {
 "idle": ("standing in place breathing heavily, chest rising and falling, wings slowly folding and opening a little, tail "
          "swaying, head bobbing slightly, it does not walk and stays in the same spot", 8),
 "walk": ("walking forward to the right with heavy powerful steps, four legs alternating, body swaying, wings half folded on "
          "the back, tail swinging behind", 8),
 "bite": ("a savage lunge attack to the right: rears the head back, then snaps forward biting hard with the jaws and slashes a "
          "front claw, then pulls back to the standing pose", 8),
 "breath": ("breathes a long stream of fire to the right: raises the head, inhales with the chest swelling, then thrusts the head "
            "forward and spews a big roaring jet of orange flames from the mouth, wings spread wide", 12),
 "spit": ("spits a single fireball: pulls the head back, then whips it forward and spits a round ball of fire out of the mouth "
          "to the right, then returns to the standing pose", 4),
 "fly": ("hovering high in the air flapping its big wings: the wings beat fully up and then fully down in a smooth loop, the "
         "body stays level facing right with the legs tucked, tail hanging behind, the same pose every cycle", 8),
 "roar": ("a terrifying roar: rears up on the hind legs, spreads the wings fully, throws the head back and roars with the jaws "
          "wide open, then comes back down", 8),
 "hurt": ("takes a heavy hit: the whole body flinches backwards, the head pulls back with eyes shut in pain, the wings jerk, no "
          "fire, then returns to the standing pose", 4),
 "death": ("dies: staggers, the wings droop, the legs give way and the dragon collapses heavily onto its side on the ground and "
           "lies still", 8),
}
dg = sys.argv[1]; want = sys.argv[2:]; S = os.path.join(ROOT, "scripts/art-src/dragoes", dg)
src = Image.open(os.path.join(S, "src.png")).convert("RGBA")
for name, (desc, n) in JOBS.items():
    if want and name not in want: continue
    dst = os.path.join(S, name + ".png")
    if os.path.exists(dst): continue
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "east", "subject_description": SUBJ[dg], "initial_pose": POSE})))
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); print(dg, name, len(fr), flush=True)
