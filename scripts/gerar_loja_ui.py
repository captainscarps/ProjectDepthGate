"""Peças da loja nova (p216.328) — PixelLab generate-ui-v2, no estilo da referência do Rafael (couro escuro, pergaminho,
bordas douradas). Saída: scripts/art-src/loja/<nome>.png → build_loja_ui.py corta e grava assets/pixel-art/ui/loja/.
Uso: python3 scripts/gerar_loja_ui.py [nome…]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/loja")
REF = os.path.join(D, "ref.png")
PAL = "dark brown leather, warm parchment beige, polished gold trim"
UI = {  # nome: (descrição, largura, altura, usa a referência)
    "moldura": ("large empty game shop window panel: dark brown wood and leather background, thick ornate polished gold border with decorated gold corners, plain empty center, pixel art", 256, 256, 1),
    "carta": ("empty square inventory item slot: light parchment beige fill, rounded corners, thin warm brown and gold border, subtle inner shadow, pixel art", 96, 96, 1),
    "carta-sel": ("empty square inventory item slot highlighted as selected: light parchment fill, rounded corners, bright glowing gold border, pixel art", 96, 96, 1),
    "botao": ("wide empty golden button: polished gold plate with darker gold bevel border and small ornaments at both ends, no text, pixel art", 192, 56, 1),
    "aba-on": ("empty tab header: light parchment beige plate with gold border and small gold fleur ornaments at the ends, rounded top corners, no text, pixel art", 192, 48, 1),
    "aba-off": ("empty tab header: dark brown leather plate with thin gold border and small gold ornaments at the ends, rounded top corners, no text, pixel art", 192, 48, 1),
    "fita": ("empty menu selection ribbon: light parchment beige banner with gold edges, pointed arrow tip on the right side, no text, pixel art", 192, 40, 1),
    "pilula": ("empty rounded pill-shaped counter frame: dark brown inside, polished gold border, no text, pixel art", 192, 48, 1),
    "detalhe": ("empty wide parchment info panel: light beige parchment with a thin gold and brown ornate border, plain center, pixel art", 256, 128, 1),
    "quadrado": ("small square pixel art button: gold border, parchment beige center, no symbol", 32, 32, 1),
}
CROP = {"moldura": (100, 100, 1185, 975), "carta": (408, 135, 552, 268), "carta-sel": (408, 135, 552, 268), "botao": (876, 868, 1150, 942),
        "aba-on": (150, 18, 468, 108), "aba-off": (468, 28, 738, 102), "fita": (126, 148, 378, 214), "pilula": (928, 28, 1168, 94),
        "detalhe": (118, 702, 1170, 962), "quadrado": (894, 755, 952, 807)}
ICON = "single game ui icon, pixel art, dark outline, warm colours, transparent background"
IC = {"i-tudo": "four small rounded squares in a 2 by 2 grid, dark brown", "i-armas": "two crossed steel swords", "i-armaduras": "a simple leather tunic shirt",
      "i-acessorios": "a gold ring with a red gem", "i-consumiveis": "a small round glass potion flask with red liquid", "i-materiais": "a pale gold metal ingot bar",
      "i-pets": "a brown animal paw print", "i-comprar": "a small wooden shopping cart", "i-vender": "a small stack of gold coins", "i-moeda": "one round shiny gold coin",
      "i-fragmento": "a glowing purple crystal shard", "i-mais": "a bold plus sign, dark brown", "i-menos": "a bold minus sign, dark brown",
      "i-melhorias": "an upward golden arrow over a small shield", "i-encomendas": "a rolled parchment scroll with a red wax seal", "i-pocoes": "three small potion bottles red blue and gold",
      "i-cobalto": "a glowing blue cobalt ore stone", "i-fundir": "three small gems merging into one bright gem",
      "m-vitality": "a red heart with a small golden plus", "m-might": "a strong arm holding a sword, abyss purple glow", "m-swiftness": "a leather boot with white wind lines",
      "m-precision": "a red and white archery target with an eye in the center", "m-fortune": "a leather pouch overflowing with gold coins", "m-alchemy": "a green bubbling alchemy flask",
      "m-satchel": "a leather satchel bag with potion bottles", "m-hammer": "a blacksmith hammer over an anvil with sparks"}


def ui(n):
    p = os.path.join(D, n + ".png")
    if os.path.exists(p): return n + " já existe"
    if n in UI:
        d, w, h, r = UI[n]; body = {"description": d, "image_size": {"width": w, "height": h}, "no_background": True, "color_palette": PAL, "seed": 7}
        if r and os.path.exists(REF):
            c = Image.open(REF).convert("RGB").crop(CROP.get(n, (0, 0, 1290, 992))); k = min(1, 256 / max(c.size)); c = c.resize((max(16, round(c.width * k)), max(16, round(c.height * k))))
            body["concept_image"] = {"image": b64(c), "size": {"width": c.width, "height": c.height}}
        images_of(job(post("/generate-ui-v2", body)))[0].save(p)
    else:
        images_of(job(post("/generate-image-v2", {"description": IC[n] + ", " + ICON, "image_size": {"width": 32, "height": 32}, "no_background": True})))[0].save(p)
    return n


if __name__ == "__main__":
    w = sys.argv[1:] or list(UI) + list(IC)
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(ui, w): print(r, flush=True)
