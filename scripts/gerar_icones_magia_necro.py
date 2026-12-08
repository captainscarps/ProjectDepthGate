"""p216.290 — ícones das habilidades novas da Maga e do Necromante, desenhados no estilo dos ix-<ID> (24×24: moldura de
ferro escuro, cantos dourados, fundo colorido, um emblema forte no centro). Desenha em 96×96, reduz para 22×22,
limita a paleta e aplica a moldura. Saída: assets/pixel-art/ui/icons/<ID>.png (+ prévia ampliada em scripts/art-src)."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(R, "assets/pixel-art/ui/icons"); PRE = os.path.join(R, "scripts/art-src/icones-magia-necro"); os.makedirs(PRE, exist_ok=True)
S = 96

def bg(c0, c1):
    im = Image.new("RGBA", (S, S)); d = ImageDraw.Draw(im)
    for r in range(S, 0, -2):
        t = r / S; col = tuple(int(c1[i] * (1 - t) + c0[i] * t) for i in range(3)) + (255,)
        d.ellipse((S / 2 - r * .75, S / 2 - r * .75, S / 2 + r * .75, S / 2 + r * .75), fill=col)
    return im

def glow(im, col, rad=8):
    a = im.split()[3].filter(ImageFilter.GaussianBlur(rad)); g = Image.new("RGBA", im.size, col + (0,)); g.putalpha(a.point(lambda v: min(255, v * 2)))
    return g

def finish(art, ID, crisp=None):
    small = art.resize((22, 22), Image.LANCZOS).convert("RGB").quantize(24, method=Image.Quantize.MEDIANCUT).convert("RGBA")
    if crisp is not None: small.alpha_composite(crisp)
    ic = Image.new("RGBA", (24, 24), (41, 36, 34, 255)); ic.paste(small, (1, 1))
    d = ImageDraw.Draw(ic)
    d.rectangle((0, 0, 23, 23), outline=(45, 41, 42, 255))
    for (x, y) in [(0, 0), (23, 0), (0, 23), (23, 23)]:
        d.point((x, y), fill=(196, 160, 72, 255))
    for (x, y) in [(1, 0), (0, 1), (22, 0), (23, 1), (0, 22), (1, 23), (23, 22), (22, 23)]:
        d.point((x, y), fill=(140, 110, 50, 255))
    ic.save(os.path.join(OUT, ID + ".png")); ic.resize((192, 192), Image.NEAREST).save(os.path.join(PRE, ID + ".png"))

# 1) Vórtice Arcano: espiral violeta-azul girando com centro branco
def vortex():
    im = bg((20, 10, 50), (90, 40, 160)); fg = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(fg)
    for arm in range(4):
        pts = []
        for k in range(70):
            t = k / 70; a = arm * math.pi / 2 + t * 4.2; r = 6 + t * 40
            pts.append((S / 2 + math.cos(a) * r, S / 2 + math.sin(a) * r))
        for k in range(len(pts) - 1):
            w = int(10 * (1 - k / 70)) + 2; c = (200, 150, 255) if arm % 2 else (120, 190, 255)
            d.line([pts[k], pts[k + 1]], fill=c + (255,), width=w)
    random.seed(4)
    for _ in range(26):
        a = random.random() * 6.28; r = 14 + random.random() * 34; x, y = S / 2 + math.cos(a) * r, S / 2 + math.sin(a) * r
        d.rectangle((x - 2, y - 2, x + 2, y + 2), fill=(240, 220, 255, 255))
    d.ellipse((S / 2 - 11, S / 2 - 11, S / 2 + 11, S / 2 + 11), fill=(255, 255, 255, 255))
    im = Image.alpha_composite(im, glow(fg, (190, 120, 255), 7)); im = Image.alpha_composite(im, fg); return im

# 2) Erguer os Mortos: mão esquelética saindo da cova com luz verde de alma
def raise_dead():
    im = bg((10, 30, 20), (40, 120, 70)); fg = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(fg)
    d.ellipse((14, 66, 82, 90), fill=(40, 28, 22, 255)); d.ellipse((20, 70, 76, 86), fill=(18, 12, 10, 255))   # cova
    bone = (232, 222, 196, 255); sh = (150, 140, 118, 255)
    d.rectangle((40, 44, 54, 78), fill=bone); d.rectangle((50, 44, 54, 78), fill=sh)                     # punho/antebraço
    for i, (x, h) in enumerate([(34, 22), (41, 30), (48, 32), (55, 28)]):                                 # dedos
        d.rectangle((x, 44 - h, x + 5, 46), fill=bone); d.rectangle((x, 44 - h + h // 2, x + 5, 44 - h + h // 2 + 2), fill=sh)
        d.rectangle((x, 44 - h - 3, x + 5, 44 - h), fill=bone)
    d.rectangle((58, 40, 70, 46), fill=bone); d.rectangle((66, 30, 72, 42), fill=bone)                    # polegar
    random.seed(9)
    for _ in range(14):
        x = 20 + random.random() * 56; y = 10 + random.random() * 50; r = 2 + random.random() * 3
        d.ellipse((x - r, y - r, x + r, y + r), fill=(150, 255, 170, 230))
    im = Image.alpha_composite(im, glow(fg, (90, 255, 140), 9)); im = Image.alpha_composite(im, fg); return im

# 3) Golem de Ossos: o golem do jogo (pixel nítido) sobre um círculo de runas roxo
def golem():
    im = bg((25, 10, 35), (110, 55, 135)); fg = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(fg)
    d.ellipse((8, 66, 88, 92), outline=(210, 130, 255, 255), width=5)
    im = Image.alpha_composite(im, glow(fg, (190, 110, 255), 8)); im = Image.alpha_composite(im, fg)
    sheet = Image.open(os.path.join(R, "assets/pixel-art/enemies/v2/enemy-bone-golem.png")).convert("RGBA")
    cols = sheet.width // 128; f = 8; fr = sheet.crop(((f % cols) * 128, (f // cols) * 128, (f % cols + 1) * 128, (f // cols + 1) * 128)); fr = fr.crop(fr.getbbox())
    k = 19 / fr.height; fr = fr.resize((max(1, round(fr.width * k)), 19), Image.LANCZOS)
    a = fr.split()[3].point(lambda v: 255 if v > 110 else 0); from PIL import ImageEnhance; fr = ImageEnhance.Brightness(fr).enhance(1.45); fr = ImageEnhance.Contrast(fr).enhance(1.25); fr.putalpha(a)
    cr = Image.new("RGBA", (22, 22), (0, 0, 0, 0)); cr.alpha_composite(fr, ((22 - fr.width) // 2, 21 - fr.height))
    return im, cr

finish(vortex(), "MG_VORTEX"); finish(raise_dead(), "NC_RAISE"); g, c = golem(); finish(g, "NC_GOLEM", c)
print("ícones: MG_VORTEX, NC_RAISE, NC_GOLEM")
