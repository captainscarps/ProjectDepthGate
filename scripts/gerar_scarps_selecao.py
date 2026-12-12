"""Capitão Scarps na tela de escolha e o papagaio (p216.311) — PixelLab.
• selecao-hd/scarps-pose.png (generate-image-v2 com art-src/scarps/ref-front.png como referência e estilo, 256×256),
  scarps-idle.png (animate-pixminimax: 0 = pose, 1–8 respirando) e scarps-acao.png (24 quadros: apoia a âncora no ombro,
  ri e volta à pose).
• art-src/scarps/papagaio.png (arara vermelha de perfil, 64×64) e papagaio-voa.png (batendo as asas, 8 quadros).
Uso: python3 scripts/gerar_scarps_selecao.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "scripts/art-src/selecao-hd"); K = os.path.join(ROOT, "scripts/art-src/scarps")
SUBJ = ("Captain Scarps, a big muscular pirate captain with long wavy dark brown hair, a black eye patch over his right eye and a thick beard, open white shirt, brown leather vest, "
        "red sash, long ragged brown coat, tall boots, carrying exactly one heavy black iron ship anchor")
POSE = "heroic presentation pose facing the viewer, the heavy iron anchor held in front of him with both hands, its tip resting on the ground, confident grin"


def strip(fr, path):
    W, H = fr[0].width, fr[0].height; s = Image.new("RGBA", (W * len(fr), H))
    for i, f in enumerate(fr): s.paste(f, (i * W, 0))
    s.save(path)


def run():
    pp = os.path.join(D, "scarps-pose.png")
    if not os.path.exists(pp):
        ref = Image.open(os.path.join(K, "ref-front.png")).convert("RGBA"); R = {"image": b64(ref), "size": {"width": 192, "height": 192}}
        im = images_of(job(post("/generate-image-v2", {"description": f"{SUBJ}, {POSE}, full body filling the WHOLE canvas height: the head touches the top edge and the boots touch the bottom edge, large character, highly detailed pixel art game character with fine pixels, same design and colours as the reference",
              "image_size": {"width": 256, "height": 256}, "no_background": True,
              "reference_images": [{**R, "usage_description": "this is the exact character: keep the same face, hair, outfit, colours and anchor"}],
              "style_image": R, "style_options": {"color_palette": True, "outline": True, "detail": True, "shading": True}})))[0]
        im.save(pp); print("pose", flush=True)
    pose = Image.open(pp).convert("RGBA")
    ip = os.path.join(D, "scarps-idle.png")
    if not os.path.exists(ip):
        strip(images_of(job(post("/animate-pixminimax", {"first_frame": b64(pose), "description": "slow idle breathing, chest rising and falling, long coat and red sash gently swaying in the sea breeze, hair moving",
              "frame_count": 8, "no_background": True, "direction": "south", "drift_threshold": 0, "subject_description": SUBJ[:290], "initial_pose": POSE[:290]}))), ip); print("idle", flush=True)
    ap = os.path.join(D, "scarps-acao.png")
    if not os.path.exists(ap):
        strip(images_of(job(post("/animate-pixminimax", {"first_frame": b64(pose), "last_frame": b64(pose), "frame_count": 24, "no_background": True, "drift_threshold": 0,
              "direction": "south", "subject_description": SUBJ[:290], "initial_pose": POSE[:290],
              "description": "lifts the one heavy anchor and swings it up to rest on his shoulder, throws his head back laughing heartily, then swings the anchor back down to rest its tip on the ground in front of him. Only one anchor."}))), ap); print("acao", flush=True)
    pg = os.path.join(K, "papagaio.png")
    if not os.path.exists(pg):
        im = images_of(job(post("/generate-image-v2", {"description": "a bright red scarlet macaw parrot with blue and yellow wings flying in side view facing right, wings spread, small game companion, highly detailed pixel art, transparent background",
              "image_size": {"width": 64, "height": 64}, "no_background": True})))[0]
        im.save(pg); print("papagaio", flush=True)
    pv = os.path.join(K, "papagaio-voa.png")
    if not os.path.exists(pv):
        strip(images_of(job(post("/animate-pixminimax", {"first_frame": b64(Image.open(pg).convert("RGBA")), "description": "flying in place, flapping its wings up and down in a smooth loop",
              "frame_count": 8, "no_background": True, "direction": "east", "subject_description": "a bright red scarlet macaw parrot with blue and yellow wings"}))), pv); print("papagaio voa", flush=True)


run()
