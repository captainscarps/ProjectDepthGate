"""Sereias refeitas (p216.210): animações das duas irmãs, cada uma com o próprio desenho (antes a Partênope era recolorida).
Fontes: scripts/art-src/sereias2/<ligeia|partenope>/src.png (conceitos escolhidos: Ligeia 4, Partênope 2), olhando para a direita.
Mesmas animações da versão anterior (idle, swim, claw, scream, hurt, death) → scripts/build_sereias.py.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_sereias2.py <ligeia|partenope> [anim…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 128
SUBJ = {"ligeia": "a deep sea siren with pale aqua-green skin, long flowing sea-green hair with pearls, a coral crown, a shell top, webbed claws and a long emerald-teal scaled mermaid tail with translucent fins",
        "partenope": "a fierce crimson siren with pale grey-blue skin, wild blood-red hair, glowing gold eyes, a fanged mouth, a black and gold spiked crown, gold chains, long black claws and a crimson scaled mermaid tail with dark spiny fins"}
JOBS = {
 "idle": ("hovering in place above the ground, body gently bobbing up and down, long hair and fins waving slowly as if underwater, clawed hands flexing, tail swaying, she does not move forward", 8),
 "swim": ("gliding forward to the right through the air like swimming underwater, the tail undulating in strong waves behind and below her, hair streaming back, body leaning forward, arms reaching ahead", 8),
 "claw": ("a vicious clawed slash to the right: she pulls her clawed hand back, lunges forward and rakes it hard across in front of her, hair whipping, then recovers to the floating stance", 8),
 "scream": ("a terrifying siren scream: she arches back, spreads both clawed arms wide, throws her head forward and shrieks with her mouth wide open, hair flaring out, fins spreading, then holds the pose", 8),
 "hurt": ("recoils from a hit: flinches backwards, head jerks back, arms pulled in, then returns to floating", 4),
 "death": ("dies: shrieks weakly, her body twists and sinks slowly downward, arms falling limp, and she collapses onto the ground coiled in her tail, lying still", 8),
}
k = sys.argv[1]; want = sys.argv[2:]; D = os.path.join(ROOT, "scripts/art-src/sereias2", k)
src = Image.open(os.path.join(D, "src.png")).convert("RGBA")
for name, (desc, n) in JOBS.items():
    if want and name not in want: continue
    dst = os.path.join(D, name + ".png")
    if os.path.exists(dst): continue
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "east", "subject_description": SUBJ[k], "initial_pose": "floating upright facing right"})))
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); print(k, name, len(fr), flush=True)
