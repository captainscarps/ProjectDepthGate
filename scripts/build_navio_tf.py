"""Navio do Capitão Scarps com a arte do pacote "Time Fantasy — Ships Expansion" (finalbossblues).
Uso: python3 scripts/build_navio_tf.py <pasta extraída do tf_ship_.zip>
Recorta as peças da versão base de 16 px (pasta 100/) e grava em 2x (grade de 32 px do jogo) em
assets/pixel-art/navio/tf/: chão do convés, casco, parede/piso dos interiores, mastro com velas, leme, canhões,
balas, barris, caixotes, grade/escotilhas, cordas, âncora, boia, lanterna, bandeira e os 4 quadros do mar."""
import os, sys
from PIL import Image
SRC = os.path.join(sys.argv[1] if len(sys.argv) > 1 else "/tmp/tfship", "100")
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "pixel-art", "navio", "tf")
os.makedirs(OUT, exist_ok=True)
L = lambda f: Image.open(os.path.join(SRC, f)).convert("RGBA")
E, N, I = L("tileset/tf_ship_tileA5_east.png"), L("tileset/tf_ship_tileA5_north.png"), L("tileset/tf_ship_tileA5_interior.png")
B, C = L("tileset/tf_ship_tileB.png"), L("tileset/tf_ship_tileC.png")
P = {
  "deck": (E, (0, 16, 16, 32)), "deck2": (I, (16, 0, 48, 16)), "hull": (N, (16, 208, 48, 224)),
  "wall": (I, (0, 16, 80, 64)), "wallport": (I, (80, 16, 128, 64)), "stairs": (I, (48, 80, 64, 112)),
  "port": (E, (0, 64, 16, 80)), "portglass": (E, (16, 64, 32, 80)),
  "mast": (C, (16, 0, 128, 224)), "nest": (B, (48, 152, 96, 192)), "flag": (B, (0, 128, 48, 160)),
  "wheel": (B, (0, 16, 32, 64)), "cannon": (B, (128, 0, 160, 16)), "cannon2": (B, (128, 16, 160, 32)), "cannonv": (B, (176, 0, 192, 32)),
  "ball": (B, (224, 0, 240, 16)), "balls": (B, (224, 16, 256, 32)),
  "anchor": (B, (16, 0, 32, 16)), "coil": (B, (32, 0, 48, 16)), "coil2": (B, (48, 0, 64, 16)), "bucket": (B, (64, 16, 80, 32)),
  "grate": (B, (128, 112, 160, 144)), "hatch": (B, (160, 112, 192, 144)), "hatchopen": (B, (192, 112, 224, 144)),
  "crate": (B, (128, 144, 144, 176)), "crates": (B, (144, 144, 160, 176)), "barrel": (B, (160, 144, 176, 176)), "barrelopen": (B, (176, 144, 192, 176)),
  "barrels": (B, (208, 144, 240, 176)), "fishbarrel": (B, (240, 144, 256, 176)), "ring": (B, (208, 176, 224, 192)), "lantern": (B, (224, 176, 240, 192)),
  "table": (B, (208, 192, 240, 224)), "ladder": (B, (0, 208, 16, 256)), "stool": (B, (48, 16, 64, 32)),
  "cabinfront": (E, (0, 224, 96, 256)), "bowsprit": (E, (32, 48, 80, 64)), "figure": (E, (112, 16, 128, 48)),
}
TWO = {"deck", "deck2", "hull", "wall", "wallport", "stairs", "port", "portglass", "mast", "nest", "flag", "grate", "hatch", "hatchopen", "ladder", "wheel", "cabinfront", "bowsprit", "figure"}
for k, (im, box) in P.items():
    t = im.crop(box); bb = t.getbbox()
    if k not in ("deck", "deck2", "hull", "wall", "wallport", "port", "portglass") and bb: t = t.crop(bb)
    k2 = 2 if k in TWO else 3   # chão, paredes, mastro e bandeira na grade de 32 px; as peças soltas em 3x (no tamanho dos heróis)
    t.resize((t.width * k2, t.height * k2), Image.NEAREST).save(os.path.join(OUT, k + ".png"), optimize=True)
# p216.177: mastro de navio de lado (como o pacote monta os navios na horizontal): poste inteiro, mastaréu com o cesto
# da gávea no alto e as velas de lado (bojudas) presas ao poste — no lugar da vela quadrada de frente
def mastside():
    sail, top, sail2, seg = B.crop((102, 149, 114, 256)), B.crop((50, 82, 86, 205)), B.crop((87, 37, 96, 95)), B.crop((114, 200, 127, 232))
    H, o = 300, Image.new("RGBA", (64, 300)); tx = 14; px = tx + 15          # poste grosso alinhado com o do mastaréu
    y = H
    while y > 60: o.alpha_composite(seg, (px, y - seg.height)); y -= seg.height
    o.alpha_composite(top, (tx, 0)); o.alpha_composite(sail, (px - 11, H - sail.height - 6)); o.alpha_composite(sail2, (px - 9, top.height + 2))
    return o.crop(o.getbbox())
m = mastside(); m.resize((m.width * 2, m.height * 2), Image.NEAREST).save(os.path.join(OUT, "mastside.png"), optimize=True)
for i, s in enumerate("abcd"):
    t = L(f"parallax/parallax_water_{s}.png"); t.resize((32, 32), Image.NEAREST).save(os.path.join(OUT, f"sea{i}.png"), optimize=True)
print(len(P) + 5, "peças em", OUT)
