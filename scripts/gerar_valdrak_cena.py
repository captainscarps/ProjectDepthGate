"""Valdrak p216.248 — o Pátio de Armas pintado como UMA cena (como o conceito), no tamanho do jogo.
Base: o próprio cenário montado (assets/pixel-art/castle2/c2ext-*.png, sem luz) em blocos de 512 px; o PixelLab
(edit-images-v2) repinta cada bloco mantendo a arquitetura e o lugar das passagens, seguindo o conceito aprovado
(scripts/art-src/valdrak/conceito-fora-0.png). Saída: scripts/art-src/valdrak/cena/<bloco>-<método>.png
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_valdrak_cena.py x0 y0 [texto|ref]"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C2 = os.path.join(ROOT, "assets/pixel-art/castle2")
OUT = os.path.join(ROOT, "scripts/art-src/valdrak/cena")
def mundo():
    im = Image.new("RGBA", (60 * 32, 68 * 32))
    for x in range(4):
        for y in range(5):
            p = os.path.join(C2, f"c2ext-{x}-{y}.png")
            if os.path.exists(p): im.alpha_composite(Image.open(p).convert("RGBA"), (x * 512, y * 512))
    return im
TXT = ("Transform this castle courtyard into a scene of a royal festival suddenly abandoned and corrupted by an evil eye entity: "
       "keep the castle architecture, walls, towers, gate and doorway exactly in place. Add a giant glowing purple evil eye on the stone facade above the gate, "
       "dark purple tentacles climbing the walls around the gate, torn dark red royal banners hanging on the walls, "
       "glowing purple corruption cracks spreading across the cobblestones from the gate, a toppled broken statue of a crowned king, "
       "overturned market stalls, crates, barrels and benches, spilled fruit, fallen colorful bunting and paper lanterns, "
       "dark fantasy pixel art, same pixel size and outline as the original")
if __name__ == "__main__":
    x0, y0 = int(sys.argv[1]), int(sys.argv[2]); m = sys.argv[3] if len(sys.argv) > 3 else "texto"
    base = mundo().crop((x0, y0, x0 + 512, y0 + 512)); base.save(os.path.join(OUT, f"{x0}-{y0}-base.png"))
    body = {"method": "edit_with_text" if m == "texto" else "edit_with_reference", "edit_images": [{"image": b64(base), "width": 512, "height": 512}],
            "image_size": {"width": 512, "height": 512}, "description": TXT, "seed": 7}
    if m == "ref":
        ref = Image.open(os.path.join(ROOT, "scripts/art-src/valdrak/conceito-fora-0.png")).convert("RGBA")
        bg = base.copy().resize((256, 256)); bg.alpha_composite(ref)
        body["reference_image"] = {"image": b64(bg), "width": 256, "height": 256}
    L = images_of(job(post("/edit-images-v2", body)))
    L[0].convert("RGBA").save(os.path.join(OUT, f"{x0}-{y0}-{m}.png")); print("ok", m)

def escurece(W):
    """o cenário cru do pátio com o mesmo tom escuro do bloco do portão já pintado (ganho por canal medido no chão de
    pedra), para os blocos seguintes receberem uma base uniforme e não preservarem o claro do mapa original"""
    import numpy as np
    g = np.array(Image.open(os.path.join(OUT, "txt-768-100.png")).convert("RGBA")).astype(np.float32)
    a = np.array(W).astype(np.float32); reg = a[400:800, 448:1472]
    fl = lambda q: q[((q[..., :3].max(-1) - q[..., :3].min(-1)) < 40) & (q[..., 3] > 0)][:, :3].mean(0)
    k = fl(g[330:512]) / (fl(reg) + 1)
    a[..., :3] = np.clip(a[..., :3] * k, 0, 255); return Image.fromarray(a.astype(np.uint8))
