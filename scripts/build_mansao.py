#!/usr/bin/env python3
"""A Mansão Abandonada (p216.364) — chão/paredes "assados" + átlas de móveis a partir de TilesetV2/PropsV2 (scripts/art-src/mansao).
Saídas:
  assets/pixel-art/newmaps/mb-<x>-<y>.png   pedaços de 512 px do chão, paredes, bordas, escada, trilhos (profundidade -2)
  assets/pixel-art/newmaps/mb-props.png/.json  átlas dos móveis (desenhados em profundidade = y, com colisão)
  assets/pixel-art/newmaps/mb-slab-*.png    mezaninos (por cima do herói; ficam translúcidos quando ele passa por baixo)
  scripts/source/mansao-data.js             dados do nível (cômodos, corredores, paredes, inimigos, props, portas…) -> const __MB
Uso: python3 scripts/build_mansao.py [--preview]   (preview grava /tmp/mansao/prev-*.png)"""
import os, sys, json, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts/art-src/mansao"); OUT = os.path.join(ROOT, "assets/pixel-art/newmaps")
sys.path.insert(0, SRC)
import sprites as SP
T = 32; K = 2                                   # tile do jogo e escala da arte (16 px -> 32)
rnd = random.Random(216364)
TS = Image.open(os.path.join(SRC, "TilesetV2.png")).convert("RGBA")
PR = Image.open(os.path.join(SRC, "PropsV2.png")).convert("RGBA")
def up(im, k=K): return im.resize((im.width * k, im.height * k), Image.NEAREST)
def tile(x, y, w=16, h=16): return up(TS.crop((x, y, x + w, y + h)))
def tight(im):
    a = np.array(im)[..., 3] > 0
    if not a.any(): return im
    ys, xs = np.nonzero(a); return im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
ALIAS = {"estante_grande": lambda: SP.estante(6), "estante_media": lambda: SP.estante(4), "estante_peq": lambda: SP.estante(3),
         "mesa_jantar": lambda: SP.mesa_comprida(7), "planta_verde": lambda: SP.planta("verde"), "planta_roxa": lambda: SP.planta("roxa"), "planta_azul": lambda: SP.planta("azul")}
def prop_img(name): return up(ALIAS[name]() if name in ALIAS else SP.sprite(name))
# ───────────────────────── geometria (em tiles) ─────────────────────────
WORLD = (152, 114)
R = {}   # id -> dict
def room(id, name, x, y, w, h, floor, wall=None, face=3, amb=.5, **kw):
    R[id] = dict(id=id, name=name, x=x, y=y, w=w, h=h, floor=floor, wall=wall, face=face, amb=amb, props=[], enemies=[], gaps=[], **kw); return R[id]
# andar de cima
room("quarto", "Quarto Principal", 8, 22, 26, 16, "diamante", ("rosa", 352, 0), amb=.46, win=[9, 20])
room("hospedes", "Quarto de Hóspedes", 44, 4, 30, 16, "tan", ("verde", 352, 48), amb=.46, win=[8, 19])
room("escritorio", "Escritório", 84, 22, 24, 16, "parquet", ("azul", 400, 96), amb=.46, win=[9, 19])
# térreo
room("hall", "Grande Hall", 44, 26, 30, 32, "hall", ("pedra", 448, 96), amb=.5, hall=True, win=[9, 19])
room("biblioteca", "Biblioteca", 6, 42, 28, 22, "tabua", ("vinho", 496, 96), amb=.42, win=[15, 19])
room("jantar", "Sala de Jantar", 84, 44, 22, 18, "piramide", ("vinho", 352, 0), amb=.46, win=[8, 16])
room("cozinha", "Cozinha", 110, 44, 20, 18, "azulejo", ("pedra", 448, 96), amb=.5, win=[9])
room("salao", "Salão de Estar", 80, 66, 28, 14, "octogono", ("azulb", 496, 0), amb=.44, win=[1, 8])
room("gabinete", "Gabinete Secreto", 6, 68, 14, 9, "tabua", ("navy", 400, 0), amb=.55, secret=True)
# porão
room("adega", "Adega", 8, 86, 26, 16, "laje", ("pedra", 448, 96), amb=.42)
room("lab", "Laboratório do Franky", 44, 84, 44, 26, "laje", ("pedra", 448, 96), amb=.4, boss=True)
room("camara", "Câmara dos Retratos", 94, 88, 14, 10, "diamante", ("navy", 352, 96), amb=.55, secret=True)
# exterior
room("jardim", "Jardim da Mansão", 114, 82, 34, 30, "grama", None, face=7, amb=.5, exterior=True)
# corredores: (x,y,w,h,orient) — os horizontais ganham 3 linhas de parede em cima (y-3)
CORR = [
    (34, 31, 10, 3, "h"), (74, 31, 10, 3, "h"),          # hall <-> quarto / escritório (patamar)
    (34, 48, 10, 3, "h"), (74, 48, 10, 3, "h"),          # hall <-> biblioteca / jantar
    (106, 48, 4, 3, "h"),                                # jantar <-> cozinha
    (34, 92, 10, 3, "h"),                                # adega <-> laboratório
    (58, 20, 3, 6, "v"),                                 # hóspedes <-> hall
    (92, 62, 3, 4, "v"),                                 # jantar <-> salão
]
# ── estruturas do hall ──
HX, HY = R["hall"]["x"], R["hall"]["y"]
LAND = (HX, HY + 3, 30, 8)               # patamar (carpete): y 29..36
BAND = (HX, HY + 11, 30, 4)              # parede sob o corrimão: y 37..40
STAIR = (HX + 13, HY + 11, 6, 4)         # escada: x 57..62
LOWER_Y = HY + 15                        # chão do térreo: y 41..57
# ───────────────────────── mundo ─────────────────────────
PW, PH = WORLD[0] * T, WORLD[1] * T
world = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
walk = np.zeros((WORLD[1], WORLD[0]), bool)
def rect_cells(x, y, w, h): return [(cx, cy) for cy in range(y, y + h) for cx in range(x, x + w)]
for r in R.values():
    for cx, cy in rect_cells(r["x"], r["y"], r["w"], r["h"]): walk[cy, cx] = True
for (x, y, w, h, o) in CORR:
    for cx, cy in rect_cells(x, y, w, h): walk[cy, cx] = True
# faces de parede (paredes do topo) e aberturas onde corredores verticais entram
WALLS = []   # (x,y,w,h) tiles bloqueados dentro dos cômodos
def add_wall(x, y, w, h):
    if w > 0 and h > 0: WALLS.append((x, y, w, h))
for r in R.values():
    f = r["face"]
    if not f: continue
    gaps = []
    for (x, y, w, h, o) in CORR:
        if o == "v" and y + h == r["y"] and x >= r["x"] and x + w <= r["x"] + r["w"]: gaps.append((x, w))
    if r["id"] == "jardim": gaps.append((129, 3))     # a porta da frente
    r["gaps"] = gaps
    xs = r["x"]
    for gx, gw in sorted(gaps):
        add_wall(xs, r["y"], gx - xs, f); xs = gx + gw
        if r["id"] == "jardim": add_wall(gx, r["y"], gw, f - 1)      # a porta da frente: só a última linha é passagem
    add_wall(xs, r["y"], r["x"] + r["w"] - xs, f)
# corredores horizontais: 3 linhas de parede acima (fora dos cômodos, mas contadas como parede = já são sólidas) -> só arte
EXIT_X = HX + 9                                          # porta de saída do hall (3 tiles), na parede sob o corrimão
add_wall(BAND[0], BAND[1], EXIT_X - BAND[0], BAND[3]); add_wall(EXIT_X, BAND[1], 3, BAND[3] - 1); add_wall(EXIT_X + 3, BAND[1], STAIR[0] - EXIT_X - 3, BAND[3])
add_wall(STAIR[0] + STAIR[2], BAND[1], BAND[0] + BAND[2] - STAIR[0] - STAIR[2], BAND[3])
# cerca do jardim (fundo) e muros do mansão
add_wall(114, 109, 34, 3)
for (x, y, w, h) in WALLS:
    for cx, cy in rect_cells(x, y, w, h): walk[cy, cx] = False
# ───────────────────────── estilos de chão e parede ─────────────────────────
FLOOR = {
    "diamante": [(256, 96), (240, 96)], "tan": [(112, 96), (128, 96), (144, 96)], "parquet": [(256, 64), (272, 64)],
    "hall": [(160, 48), (176, 48), (192, 48)], "tabua": [(208, 80), (224, 80), (240, 80)], "piramide": [(208, 112), (224, 112), (240, 112)],
    "azulejo": [(160, 32), (176, 32), (192, 32)], "octogono": [(160, 80), (176, 80), (192, 80)], "laje": [(160, 64), (176, 64), (160, 96), (176, 96)],
    "grama": [(112, 112), (128, 112), (144, 112)], "carpete": [(208, 64), (224, 64)],
}
def paint_floor(style, x, y, w, h, seed=1):
    rr = random.Random(seed + x * 31 + y); opts = FLOOR[style]
    imgs = [tile(*o) for o in opts]
    for cy in range(y, y + h):
        for cx in range(x, x + w):
            t = imgs[rr.randrange(len(imgs))] if style not in ("diamante", "octogono") else imgs[(cx + cy) % len(imgs)]
            world.alpha_composite(t, (cx * T, cy * T))
WINDOWS = []   # retângulos de janela (px) — recebem o brilho dos raios
DOORS = []     # portas de verdade (JS cria a imagem, a colisão e a animação)
def door_frame(gx, gw, top, base):
    """vão de porta pintado no rosto da parede: interior escuro, batentes de madeira e verga; a folha é um sprite em tempo de jogo."""
    d = ImageDraw.Draw(world); X0 = gx * T; X1 = (gx + gw) * T
    d.rectangle([X0, top, X1 - 1, base - 1], fill=(12, 8, 12, 255))
    for xx0, xx1, hi in ((X0, X0 + 15, True), (X1 - 16, X1 - 1, False)):
        d.rectangle([xx0, top, xx1, base - 1], fill=(78, 46, 40, 255)); d.rectangle([xx0, top, xx0 + 4, base - 1], fill=(150, 98, 82, 255) if hi else (112, 70, 58, 255))
        d.line([(xx1, top), (xx1, base - 1)], fill=(34, 18, 22, 255), width=2)
    d.rectangle([X0, top, X1 - 1, top + 11], fill=(96, 58, 48, 255)); d.rectangle([X0, top, X1 - 1, top + 3], fill=(168, 112, 92, 255)); d.line([(X0, top + 12), (X1 - 1, top + 12)], fill=(34, 18, 22, 255), width=2)
    d.rectangle([X0 + 15, base - 6, X1 - 16, base - 1], fill=(52, 34, 36, 255))     # soleira
def paint_wall(r):
    f = r["face"]
    if not f or not r["wall"]: return
    kind, px, py = r["wall"]
    pan = up(TS.crop((px, py, px + 48, py + 48)))                                   # 96x96
    win_src = {"rosa": (320, 0), "verde": (320, 48), "azul": (320, 96), "vinho": (320, 192), "pedra": (320, 144), "navy": (320, 96), "azulb": (320, 240)}.get(kind, (320, 0))
    win = up(TS.crop((win_src[0], win_src[1], win_src[0] + 32, win_src[1] + 48)))   # 64x96
    x0 = r["x"] * T; wpx = r["w"] * T; band = Image.new("RGBA", (wpx, 96), (0, 0, 0, 0))
    for cx in range(0, wpx, 96): band.alpha_composite(pan, (cx, 0))
    for wc in r.get("win", []):
        band.alpha_composite(win, (wc * T, 0)); WINDOWS.append((x0 + wc * T + 8, r["y"] * T + 10, 48, 62)); CURT.append((r["id"], wc + 1.0))
    world.alpha_composite(band, (x0, r["y"] * T))
    for gx, gw in r["gaps"]:
        if r["id"] == "jardim": continue
        door_frame(gx, gw, r["y"] * T, r["y"] * T + 96)
CURT = []
def border(x, y, w, h):
    """moldura de madeira em volta do cômodo (nos tiles de fora que não são caminháveis)."""
    d = ImageDraw.Draw(world)
    def free(cx, cy): return 0 <= cx < WORLD[0] and 0 <= cy < WORLD[1] and walk[cy, cx]
    for cy in range(y, y + h):                # laterais
        for (cx, side) in ((x - 1, "L"), (x + w, "R")):
            if free(cx, cy): continue
            X = cx * T
            if side == "L": d.rectangle([X + 18, cy * T, X + 31, cy * T + 31], fill=(70, 40, 38, 255)); d.rectangle([X + 26, cy * T, X + 31, cy * T + 31], fill=(150, 98, 86, 255)); d.line([(X + 18, cy * T), (X + 18, cy * T + 31)], fill=(30, 16, 20, 255), width=2)
            else: d.rectangle([X, cy * T, X + 13, cy * T + 31], fill=(70, 40, 38, 255)); d.rectangle([X, cy * T, X + 5, cy * T + 31], fill=(150, 98, 86, 255)); d.line([(X + 13, cy * T), (X + 13, cy * T + 31)], fill=(30, 16, 20, 255), width=2)
    for cx in range(x - 1, x + w + 1):        # base
        cy = y + h
        if free(cx, cy): continue
        Y = cy * T; d.rectangle([cx * T, Y, cx * T + 31, Y + 13], fill=(70, 40, 38, 255)); d.rectangle([cx * T, Y, cx * T + 31, Y + 5], fill=(150, 98, 86, 255)); d.line([(cx * T, Y + 13), (cx * T + 31, Y + 13)], fill=(30, 16, 20, 255), width=2)
# ───────────────────────── pintura dos cômodos ─────────────────────────
for r in R.values():
    paint_floor(r["floor"], r["x"], r["y"], r["w"], r["h"], seed=7)
for (x, y, w, h, o) in CORR:
    st = "laje"; paint_floor(st, x, y, w, h, seed=3)
    if o == "h":   # parede de corredor (3 linhas acima) — pintura simples de pedra escura com friso
        pan = up(TS.crop((448, 96, 496, 144)))
        for k in range(0, w * T, 96): world.alpha_composite(pan.crop((0, 0, min(96, w * T - k), 96)), (x * T + k, (y - 3) * T))
for r in R.values(): paint_wall(r)
for rid in ("hall", "salao"):
    r = R[rid]
    for gx, gw in r["gaps"]:
        DOORS.append(dict(id=rid + "_n", kind="wood", x=gx * T + 48, y=r["y"] * T + 96, to=None, trig=None))
# ── hall: carpete do patamar, escada, corrimão, parede sob o corrimão com portas ──
def carpet(x, y, w, h, seed=2):
    paint_floor("carpete", x, y, w, h, seed)
    d = ImageDraw.Draw(world)
    # tapete central (roxo do tileset, 3x3 de 16 px -> 96 px) esticado em faixa
    rug = up(TS.crop((112, 0, 160, 48)))
    return rug
carpet(*LAND)
rug = up(TS.crop((112, 0, 160, 48)))
for k in range(0, 8): world.alpha_composite(rug.crop((0, 0, 96, 96)), ((HX + 4 + k * 3) * T, (HY + 4) * T)) if k < 7 else None
# parede sob o corrimão (pedra azul-esverdeada com rodapé) e portas
bandpan = up(TS.crop((448, 96, 496, 144)))
for k in range(0, BAND[2] * T, 96):
    world.alpha_composite(bandpan.crop((0, 0, min(96, BAND[2] * T - k), 96)), (BAND[0] * T + k, BAND[1] * T + 32))
paint_floor("hall", BAND[0], BAND[1], BAND[2], 1, seed=9)                       # linha de baixo do corrimão (piso do patamar)
paint_floor("carpete", BAND[0], BAND[1], BAND[2], 1, seed=9)
# faixa escura (sombra sob o patamar) entre o corrimão e a pedra
d = ImageDraw.Draw(world)
# escada: degraus listrados de carpete vermelho entre corrimãos
sx, sy, sw, sh = STAIR[0] * T, STAIR[1] * T, STAIR[2] * T, STAIR[3] * T
for k in range(0, sh, 8):
    c = (122, 48, 40, 255) if (k // 8) % 2 == 0 else (150, 64, 50, 255)
    d.rectangle([sx, sy + k, sx + sw - 1, sy + k + 7], fill=c); d.line([(sx, sy + k + 7), (sx + sw - 1, sy + k + 7)], fill=(70, 26, 26, 255))
for k in range(0, sh, 16): d.line([(sx + 6, sy + k), (sx + sw - 7, sy + k)], fill=(214, 168, 90, 120))
d.rectangle([sx, sy, sx + 11, sy + sh], fill=(0, 0, 0, 0))
def post(cx, cy, hgt=44):   # pilar do corrimão com bola
    d.rectangle([cx - 5, cy - hgt + 8, cx + 5, cy], fill=(150, 98, 70, 255)); d.rectangle([cx - 5, cy - hgt + 8, cx - 3, cy], fill=(196, 134, 98, 255)); d.rectangle([cx + 3, cy - hgt + 8, cx + 5, cy], fill=(100, 60, 48, 255))
    d.ellipse([cx - 7, cy - hgt, cx + 7, cy - hgt + 14], fill=(176, 118, 86, 255), outline=(60, 34, 30, 255))
def rail_h(x0, x1, y):
    d.rectangle([x0, y - 24, x1, y - 18], fill=(156, 100, 76, 255)); d.line([(x0, y - 18), (x1, y - 18)], fill=(80, 46, 40, 255), width=2)
    d.rectangle([x0, y - 2, x1, y + 2], fill=(120, 76, 60, 255))
    for bx in range(x0 + 8, x1, 14): d.rectangle([bx - 2, y - 18, bx + 2, y - 2], fill=(190, 132, 98, 255)); d.line([(bx + 2, y - 18), (bx + 2, y - 2)], fill=(90, 54, 46, 255))
rail_y = BAND[1] * T + 30
rail_h(BAND[0] * T + 4, sx - 4, rail_y); rail_h(sx + sw + 4, (BAND[0] + BAND[2]) * T - 4, rail_y)
for px_ in (BAND[0] * T + 8, sx - 4, sx + sw + 4, (BAND[0] + BAND[2]) * T - 8): post(px_, rail_y + 2)
# corrimão lateral da escada (sobe nas duas bordas)
for xx in (sx - 4, sx + sw + 4):
    d.rectangle([xx - 4, sy + 6, xx + 4, sy + sh], fill=(136, 90, 70, 255)); d.line([(xx - 4, sy + 6), (xx - 4, sy + sh)], fill=(80, 46, 40, 255), width=2); d.line([(xx + 4, sy + 6), (xx + 4, sy + sh)], fill=(200, 140, 100, 255))
    post(xx, sy + sh + 4, 30)
# degraus dão para o chão do térreo
# ───────────────────────── fachada e jardim ─────────────────────────
J = R["jardim"]; JX, JY = J["x"], J["y"]
facade_h = 7 * T
stone = up(TS.crop((576, 262, 624, 300))); base = up(TS.crop((576, 304, 640, 320))); winp = up(TS.crop((578, 197, 626, 242)))
for cx in range(0, J["w"] * T, stone.width):
    for cy in range(0, facade_h - 32, stone.height): world.alpha_composite(stone, (JX * T + cx, JY * T + cy))
for cx in range(0, J["w"] * T, base.width): world.alpha_composite(base, (JX * T + cx, JY * T + facade_h - base.height))
for wx in (3, 9, 20, 26):    # janelas azuis
    world.alpha_composite(winp, ((JX + wx) * T, JY * T + 40)); WINDOWS.append(((JX + wx) * T + 10, JY * T + 46, 76, 70))
paint_floor("grama", JX, JY + 7, J["w"], J["h"] - 7, seed=5)
# caminho de pedra até a porta
for cy in range(JY + 7, JY + J["h"] - 3):
    for cx in range(129, 132):
        world.alpha_composite(tile(*random.Choice([(112, 96), (128, 96)])) if False else tile(*rnd.choice([(112, 96), (128, 96), (144, 96)])), (cx * T, cy * T))
# porta de entrada: vão em arco de pedra, batentes e verga; a folha de vidro é sprite (abre quando o herói chega)
d = ImageDraw.Draw(world)
FB = (JY + 7) * T
d.rectangle([129 * T - 10, FB - 118, 132 * T + 9, FB - 1], fill=(104, 100, 110, 255)); d.rectangle([129 * T - 10, FB - 118, 132 * T + 9, FB - 112], fill=(150, 146, 156, 255))
d.line([(129 * T - 10, FB - 118), (129 * T - 10, FB - 1)], fill=(52, 48, 58, 255), width=2); d.line([(132 * T + 9, FB - 118), (132 * T + 9, FB - 1)], fill=(52, 48, 58, 255), width=2)
door_frame(129, 3, FB - 106, FB)
DOORS.append(dict(id="front", kind="glass", x=130 * T + 16, y=FB, to="hall", trig=[129 * T + 16, FB - 28, 132 * T - 16, FB - 8]))
# cerca de ferro e pilares com gárgula, na base do jardim
gar = up(tight(TS.crop((258, 126, 290, 192)))); fen = up(tight(TS.crop((290, 140, 306, 192))))
fy = (JY + J["h"] - 3) * T + 20
for cx in range(JX * T, (JX + J["w"]) * T, fen.width):
    if 128 * T - 40 <= cx <= 132 * T + 40: continue
    world.alpha_composite(fen, (cx, fy - fen.height + 36))
world.alpha_composite(gar, (128 * T - 36, fy - gar.height + 36)); world.alpha_composite(gar, (132 * T + 4, fy - gar.height + 36))
# porta de saída do hall (parede sob o corrimão): mesma mecânica da fachada
door_frame(EXIT_X, 3, BAND[1] * T + 32, LOWER_Y * T)
DOORS.append(dict(id="exit", kind="glass", x=EXIT_X * T + 48, y=LOWER_Y * T, to="jardim", trig=[EXIT_X * T + 16, LOWER_Y * T - 28, EXIT_X * T + 80, LOWER_Y * T - 8]))
def stairs_down(x, y, w, h, up_=False):
    d_ = ImageDraw.Draw(world); X, Y = x * T, y * T
    d_.rectangle([X, Y, X + w * T - 1, Y + h * T - 1], fill=(18, 14, 18, 255))
    for k in range(0, h * T, 10):
        v = 70 - int(k / (h * T) * 50) if not up_ else 30 + int(k / (h * T) * 50)
        d_.rectangle([X + 3, Y + k, X + w * T - 4, Y + k + 8], fill=(v + 30, v + 12, v, 255)); d_.line([(X + 3, Y + k + 9), (X + w * T - 4, Y + k + 9)], fill=(14, 10, 12, 255))
    d_.rectangle([X, Y, X + 3, Y + h * T], fill=(110, 70, 56, 255)); d_.rectangle([X + w * T - 4, Y, X + w * T - 1, Y + h * T], fill=(110, 70, 56, 255))
stairs_down(R["cozinha"]["x"] + 1, R["cozinha"]["y"] + 14, 3, 3)
stairs_down(R["adega"]["x"] + 23, R["adega"]["y"] + 11, 3, 3, True)
# ───────────────────────── bordas ─────────────────────────
for r in R.values(): border(r["x"], r["y"], r["w"], r["h"])
# ───────────────────────── props ─────────────────────────
ATLAS = {}            # nome -> Image
PLACED = []           # [x,y,nome,escala,bw,bh,luz]
SOLIDS = []
LIGHTS = []
ONTOP = {"vela_ouro", "vela_prata", "vela_a", "calice", "jarro_ouro", "papeis", "pergaminho", "relogio_mesa", "candelabro", "jarro_cinza", "cortina_verm", "cortina_azul", "quadro_castelo", "quadro_montanha"}
def P(rid, name, rx, ry, bw=None, bh=12, nc=False, light=None, dy=0, flip=False):
    """coloca o prop com o pé em (rx, ry) tiles relativos ao cômodo (ry = linha de baixo)."""
    r = R[rid]; im = prop_img(name); ATLAS[name] = im
    x = int((r["x"] + rx) * T); y = int((r["y"] + ry) * T) + dy
    if bw is None: bw = max(16, int(im.width * .78))
    PLACED.append([x, y, name, 1, 0 if nc else bw, bh, flip, y + (40 if (nc and name in ONTOP and not name.startswith(("cortina", "quadro"))) else 0)])
    if light: LIGHTS.append([x, y - int(im.height * .78), light[0], light[1]])
    return x, y
def PA(name, x, y, bw=None, bh=12, nc=False, light=None, flip=False):    # coordenadas absolutas (px)
    im = prop_img(name); ATLAS[name] = im
    if bw is None: bw = max(16, int(im.width * .78))
    PLACED.append([int(x), int(y), name, 1, 0 if nc else bw, bh, flip, int(y)])
    if light: LIGHTS.append([int(x), int(y) - int(im.height * .78), light[0], light[1]])
CAND = (92, 0xffb060)
# ── cortinas nas janelas e tapetes ──
def rug(rid, rx, ry, w, h, cor=(122, 40, 44)):
    r = R[rid]; X, Y = int((r["x"] + rx) * T), int((r["y"] + ry) * T)
    for cy in range(h):
        for cx in range(w): world.alpha_composite(tile(*rnd.choice([(208, 64), (224, 64)])), (X + cx * T, Y + cy * T))
    d_ = ImageDraw.Draw(world); d_.rectangle([X, Y, X + w * T - 1, Y + h * T - 1], outline=(34, 14, 20, 255), width=2); d_.rectangle([X + 4, Y + 4, X + w * T - 5, Y + h * T - 5], outline=(196, 150, 84, 255), width=1)
CORTINA = {"quarto": "cortina_verm", "hospedes": "cortina_azul", "escritorio": "cortina_azul", "hall": "cortina_verm", "biblioteca": "cortina_verm", "jantar": "cortina_verm", "salao": "cortina_azul"}
# ── Quarto Principal (26x16): cama à esquerda com baú no pé, janelas com cortinas, cômodas, sofá e mesinha com vela ──
q = "quarto"
rug(q, 14.5, 9, 8, 5)
P(q, "cama", 4.0, 6.4, bw=60, bh=34); P(q, "mesa_lateral", 1.7, 4.9, bw=28, bh=12); P(q, "mesa_lateral", 6.4, 4.9, bw=28, bh=12)
P(q, "relogio_mesa", 6.4, 4.0, nc=True); P(q, "vela_ouro", 1.7, 4.0, nc=True, light=CAND); P(q, "bauzinho", 4.0, 7.7, bw=34, bh=12)
P(q, "guarda_roupa", 13.3, 4.5, bw=62); P(q, "aparador_espelho", 16.7, 4.5, bw=84); P(q, "relogio_pe", 23.7, 4.5, bw=28)
P(q, "quadro_castelo", 4.0, 2.4, nc=True); P(q, "quadro_montanha", 13.2, 1.9, nc=True) if False else None
P(q, "sofa_azul", 19.0, 13.4, bw=92); P(q, "mesa_lateral", 15.0, 12.8, bw=28, bh=12); P(q, "vela_ouro", 15.0, 11.9, nc=True, light=CAND)
P(q, "escrivaninha", 5.2, 12.4, bw=62, bh=14); P(q, "cad_verm_costas", 5.2, 13.7, bw=24)
P(q, "planta_verde", 24.2, 14.6, bw=26); P(q, "vaso_alto", 1.6, 14.4, bw=22)
# ── Hóspedes (30x16): cama e criado, armário de vidro entre as janelas, guarda-roupa secreto à direita ──
h2 = "hospedes"
rug(h2, 11, 8, 8, 5)
P(h2, "cama", 3.6, 6.4, bw=60, bh=34); P(h2, "mesa_lateral", 6.0, 4.9, bw=28, bh=12); P(h2, "vela_prata", 6.0, 4.0, nc=True, light=CAND)
P(h2, "armario_vidro", 14.4, 4.5, bw=90); P(h2, "relogio_pe", 17.6, 4.5, bw=28); P(h2, "mesa_lateral", 22.8, 4.9, bw=28, bh=12); P(h2, "candelabro", 22.8, 4.0, nc=True, light=CAND)
P(h2, "guarda_roupa_aberto", 27.4, 4.5, bw=92)
P(h2, "sofa_verde", 15.0, 13.6, bw=92); P(h2, "castical_ouro", 10.0, 13.4, bw=18, light=CAND); P(h2, "castical_prata", 20.0, 13.4, bw=18, light=CAND)
P(h2, "planta_roxa", 2.2, 14.6, bw=26); P(h2, "planta_azul", 28.0, 14.6, bw=26); P(h2, "mancha_a", 15.0, 10.4, nc=True)
# ── Escritório (24x16): estantes, janela, escrivaninha com cadeira, sofá ──
e = "escritorio"
rug(e, 8, 8, 8, 5)
P(e, "estante_grande", 4.0, 4.5, bw=190); P(e, "estante_media", 15.0, 4.5, bw=140); P(e, "globo", 22.4, 4.5, bw=26); P(e, "fichario", 22.6, 9.6, bw=54)
P(e, "mesa_longa", 12.0, 11.0, bw=92, bh=16); P(e, "cad_verm_costas", 12.0, 12.6, bw=24); P(e, "vela_prata", 10.4, 10.0, nc=True, light=CAND); P(e, "pergaminho", 13.6, 10.2, nc=True)
P(e, "sofa_verm", 5.0, 14.0, bw=92); P(e, "castical_ouro", 2.0, 14.2, bw=18, light=CAND); P(e, "planta_verde", 21.8, 14.6, bw=26)
# ── Hall: patamar, parede sob o corrimão (porta de saída), térreo ──
hl = "hall"
rug(hl, 4, 17, 22, 10)
P(hl, "estante_peq", 3.6, 4.5, bw=104); P(hl, "relogio_pe", 6.8, 4.5, bw=28); P(hl, "armadura", 11.4, 4.5, bw=22)
P(hl, "armadura", 18.6, 4.5, bw=22); P(hl, "estante_peq", 25.6, 4.5, bw=104); P(hl, "relogio_pe", 28.6, 4.5, bw=28)
P(hl, "planta_verde", 2.2, 10.4, bw=26); P(hl, "planta_azul", 27.8, 10.4, bw=26)
P(hl, "relogio_pe", 7.4, 15.6, bw=28); P(hl, "armadura", 5.0, 15.6, bw=22); P(hl, "castical_prata", 12.0, 15.8, bw=18, light=CAND)
P(hl, "armario_vidro", 22.2, 15.6, bw=88); P(hl, "armadura", 25.4, 15.6, bw=22); P(hl, "castical_prata", 19.0, 15.8, bw=18, light=CAND)
P(hl, "sofa_roxo", 3.2, 20.6, bw=92); P(hl, "sofa_verde", 26.8, 20.6, bw=92); P(hl, "mesa_lateral", 3.2, 23.2, bw=28, bh=12); P(hl, "vela_ouro", 3.2, 22.3, nc=True, light=CAND)
P(hl, "mesa_lateral", 26.8, 23.2, bw=28, bh=12); P(hl, "vela_prata", 26.8, 22.3, nc=True, light=CAND)
P(hl, "castical_ouro", 8.0, 29.6, bw=18, light=CAND); P(hl, "castical_ouro", 22.0, 29.6, bw=18, light=CAND)
P(hl, "planta_verde", 0.9, 30.6, bw=26); P(hl, "planta_roxa", 29.1, 30.6, bw=26); P(hl, "estatua_azul", 15.0, 30.2, bw=24)
# ── Biblioteca (28x22): 2 estantes grandes + 1 média (a secreta), janelas com cortinas, 2 mesas de leitura com cadeiras ──
b = "biblioteca"
rug(b, 5, 9, 18, 8)
P(b, "estante_grande", 4.2, 4.5, bw=190); P(b, "estante_grande", 10.9, 4.5, bw=190); P(b, "estante_media", 23.8, 4.5, bw=140); P(b, "relogio_pe", 13.9, 4.5, bw=28)
for tx, cor in ((8.5, "verm"), (19.5, "verd")):
    P(b, "mesa", tx, 13.0, bw=88, bh=16)
    P(b, f"cad_{cor}_frente", tx - 1.1, 10.7, bw=24); P(b, f"cad_{cor}_frente", tx + 1.1, 10.7, bw=24)
    P(b, f"cad_{cor}_costas", tx - 1.1, 14.4, bw=24); P(b, f"cad_{cor}_costas", tx + 1.1, 14.4, bw=24)
    P(b, "vela_ouro", tx - .6, 12.0, nc=True, light=CAND); P(b, "papeis", tx + .7, 12.1, nc=True)
P(b, "globo", 26.0, 9.6, bw=26); P(b, "mesa_longa", 3.6, 19.4, bw=92, bh=14); P(b, "cad_azul_costas", 3.6, 20.7, bw=24)
P(b, "castical_ouro", 1.6, 9.2, bw=18, light=CAND); P(b, "planta_verde", 26.4, 20.6, bw=26); P(b, "sofa_azul", 21.5, 20.6, bw=92)
# ── Jantar (22x18): mesa comprida, 3 cadeiras de cada lado, castiçais altos nas pontas ──
j = "jantar"
rug(j, 4, 7, 14, 8)
P(j, "armario_vidro", 4.5, 4.5, bw=90); P(j, "aparador_espelho", 13.6, 4.5, bw=84); P(j, "relogio_pe", 20.0, 4.5, bw=28)
P(j, "mesa_jantar", 11.0, 11.8, bw=196, bh=18)
for cxp in (8.2, 11.0, 13.8):
    P(j, "cad_verm_frente", cxp, 10.0, bw=24); P(j, "cad_verm_costas", cxp, 13.5, bw=24)
for xx, nme in ((8.6, "calice"), (11.0, "candelabro"), (13.4, "calice")): P(j, nme, xx, 10.45, nc=True, light=CAND if nme == "candelabro" else None)
P(j, "castical_prata", 6.2, 12.2, bw=16, light=CAND); P(j, "castical_prata", 15.8, 12.2, bw=16, light=CAND)
P(j, "castical_ouro", 2.0, 16.6, bw=18, light=CAND); P(j, "castical_ouro", 20.0, 16.6, bw=18, light=CAND); P(j, "planta_verde", 2.0, 8.6, bw=26)
# ── Cozinha (20x18): fogão, geladeira, janela, armário de vidro, pia; ilha ao centro; a escada do porão fica livre ──
c = "cozinha"
P(c, "fogao", 3.3, 4.6, bw=92, bh=16); P(c, "geladeira", 6.5, 4.6, bw=56); P(c, "armario_vidro", 13.8, 4.6, bw=90); P(c, "pia_azul", 17.7, 4.6, bw=40)
P(c, "bancada_branca", 11.0, 12.4, bw=122, bh=30); P(c, "jarro_ouro", 10.6, 10.6, nc=True); P(c, "calice", 12.0, 10.7, nc=True)
P(c, "vaso_alto", 18.4, 14.6, bw=22); P(c, "planta_verde", 18.4, 17.0, bw=26); P(c, "castical_ouro", 8.0, 16.4, bw=18, light=CAND)
# ── Salão (28x14): lareira, aparador, relógio, sofás e mesinha ──
s = "salao"
rug(s, 8, 7, 12, 5)
P(s, "aparador_espelho", 5.4, 4.5, bw=84); P(s, "relogio_pe", 17.0, 4.5, bw=28); P(s, "lareira", 21.2, 3.9, bw=92, bh=14, light=(120, 0xff8a40)); P(s, "estatua_azul", 25.6, 4.5, bw=24)
P(s, "sofa_roxo", 9.0, 11.6, bw=92); P(s, "sofa_verde", 19.0, 11.6, bw=92); P(s, "mesa", 14.0, 9.6, bw=88, bh=14); P(s, "vela_ouro", 14.0, 8.4, nc=True, light=CAND)
P(s, "castical_prata", 3.0, 8.6, bw=16, light=CAND); P(s, "castical_prata", 25.0, 9.4, bw=16, light=CAND); P(s, "armadura", 1.8, 13.2, bw=22); P(s, "planta_azul", 26.2, 13.2, bw=26)
# ── Gabinete secreto (14x9) ──
g = "gabinete"
P(g, "estante_media", 4.2, 4.5, bw=140); P(g, "mesa", 9.2, 7.6, bw=88, bh=14); P(g, "vela_ouro", 8.6, 6.4, nc=True, light=CAND); P(g, "pergaminho", 10.0, 6.5, nc=True)
P(g, "cad_verm_costas", 9.2, 8.8, bw=24); P(g, "castical_ouro", 13.0, 6.6, bw=18, light=CAND); P(g, "quadro_castelo", 10.4, 2.4, nc=True)
# ── Adega (26x16): jarros nas prateleiras de pedra, balcão ──
a = "adega"
for xx in (3, 5, 7, 14, 16, 18): P(a, "vaso_alto", xx, 4.6, bw=22)
P(a, "balcao_longo", 10.0, 11.4, bw=120, bh=18); P(a, "jarro_cinza", 8.8, 10.0, nc=True); P(a, "calice", 11.2, 10.0, nc=True)
P(a, "mesa_lateral", 20.4, 5.0, bw=28, bh=12); P(a, "vela_prata", 20.4, 4.1, nc=True, light=CAND); P(a, "castical_prata", 3.0, 14.4, bw=18, light=CAND); P(a, "castical_prata", 21.0, 9.6, bw=18, light=CAND)
# ── Laboratório (44x26): arena do chefe — móveis só nas bordas ──
lb = "lab"
P(lb, "estante_grande", 4.2, 4.5, bw=190); P(lb, "armario_vidro", 9.6, 4.5, bw=90); P(lb, "armario_vidro", 34.4, 4.5, bw=90); P(lb, "estante_grande", 39.8, 4.5, bw=190)
P(lb, "mesa", 22.0, 8.6, bw=88, bh=14); P(lb, "vela_ouro", 21.0, 7.4, nc=True, light=CAND); P(lb, "calice", 23.0, 7.5, nc=True); P(lb, "mancha_a", 22.0, 17, nc=True)
for yy in (11.5, 22.0): P(lb, "castical_prata", 2.0, yy, bw=16, light=CAND); P(lb, "castical_ouro", 42.0, yy, bw=16, light=CAND)
P(lb, "armadura", 2.2, 16.4, bw=22); P(lb, "armadura", 41.8, 16.4, bw=22)
# ── Câmara dos Retratos (14x10) ──
cm = "camara"
P(cm, "quadro_castelo", 4.6, 2.6, nc=True); P(cm, "quadro_montanha", 9.4, 2.6, nc=True)
P(cm, "estatua_azul", 3.0, 5.0, bw=24); P(cm, "anjo", 7.0, 5.0, bw=40); P(cm, "armadura", 11.6, 5.0, bw=22)
P(cm, "castical_ouro", 2.0, 9.0, bw=18, light=CAND); P(cm, "castical_ouro", 12.0, 9.0, bw=18, light=CAND); P(cm, "mancha_a", 7, 8, nc=True)
# ── Jardim ──
jd = "jardim"
for (tx, ty) in ((5, 14), (27, 12), (7, 24), (29, 24), (10, 18), (24, 20)): P(jd, "arvore", tx, ty, bw=22, bh=14)
P(jd, "vaso_alto", 12.8, 8.0, bw=22); P(jd, "vaso_alto", 20.2, 8.0, bw=22); P(jd, "planta_verde", 3, 9.4, bw=26); P(jd, "planta_roxa", 30.6, 9.4, bw=26)
# ── quadros de portas e quadros de parede nas salas com parede livre ──
# ── frames das portas (3 quadros por tipo) ──
def _leaf(box, flip=False):
    im = TS.crop(box); return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
for kind, closed, half in (("wood", (0, 236, 32, 272), ((32, 236, 44, 272), (52, 236, 64, 272))), ("glass", (64, 236, 96, 272), ((96, 236, 107, 272), (116, 236, 128, 272)))):
    c0 = TS.crop(closed); l, rr_ = TS.crop(half[0]), TS.crop(half[1])
    f1 = Image.new("RGBA", (32, 36), (0, 0, 0, 0)); f1.alpha_composite(l, (0, 0)); f1.alpha_composite(rr_, (32 - rr_.width, 0))
    f2 = Image.new("RGBA", (32, 36), (0, 0, 0, 0)); ls = l.resize((max(3, l.width // 2), l.height), Image.NEAREST); rs = rr_.resize((max(3, rr_.width // 2), rr_.height), Image.NEAREST)
    f2.alpha_composite(ls, (0, 0)); f2.alpha_composite(rs, (32 - rs.width, 0))
    for i, fr in enumerate((c0, f1, f2)): ATLAS[f"door-{kind}-{i}"] = up(fr)
# ───────────────────────── portas / estruturas interativas ─────────────────────────
def C(rid, rx, ry): r = R[rid]; return (r["x"] + rx) * T, (r["y"] + ry) * T
# ───────────────────────── mezaninos (por cima do herói) ─────────────────────────
# ── peças do pack para a balaustrada e a escada ──
def _pk(x0, y0, x1, y1): return up(TS.crop((x0, y0, x1, y1)))
_POST = _pk(48, 39, 56, 64)                                 # pilar com bola (8x25 -> 16x50)
_SEC = TS.crop((56, 39, 88, 64))                            # trecho entre pilares: conexões, trilhos e um balaústre
_POLE = _pk(27, 118, 32, 134)                               # corrimão vertical (5x16 -> 10x32)
_STEP = _pk(272, 96, 288, 112)                              # degrau de carpete vermelho (2 degraus por tile)
def BAL_POST(im, cx, ybase): im.alpha_composite(_POST, (int(cx - 8), int(ybase - _POST.height)))
def BAL_RUN(im, x0, x1, ybase):
    """balaustrada horizontal entre x0 e x1: pilares nas pontas e, no meio, trilhos (coluna do pack repetida) com balaústres do pack."""
    BAL_POST(im, x0 + 8, ybase); BAL_POST(im, x1 - 8, ybase)
    xs, xe = x0 + 16, x1 - 16
    if xe <= xs: return
    n = (xe - xs) // 2; sec = Image.new("RGBA", (n, 25), (0, 0, 0, 0))
    left, right, mid, bal = _SEC.crop((0, 0, 4, 25)), _SEC.crop((28, 0, 32, 25)), _SEC.crop((6, 0, 12, 25)), _SEC.crop((12, 0, 20, 25))
    sec.alpha_composite(left, (0, 0)); sec.alpha_composite(right, (n - 4, 0))
    for xx in range(4, n - 4, 6): sec.alpha_composite(mid.crop((0, 0, min(6, n - 4 - xx), 25)), (xx, 0))
    nb = max(1, round((n - 8) / 22))
    for k in range(nb): sec.alpha_composite(bal, (int(4 + (n - 8) * (k + .5) / nb - 4), 0))
    im.alpha_composite(up(sec), (xs, int(ybase - 50)))
def POLE_V(im, cx, y0, y1):
    for yy in range(int(y0), int(y1), 32): im.alpha_composite(_POLE.crop((0, 0, 10, min(32, int(y1) - yy))), (int(cx - 5), yy))
SLABS = []
def slab(name, x, y, w, h, side):
    """sacada: piso de carpete + corrimão, desenhada por cima; vive no tile (x,y,w,h)."""
    im = Image.new("RGBA", (w * T, h * T + 40), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    for cy in range(h):
        for cx in range(w): im.alpha_composite(tile(*rnd.choice([(208, 64), (224, 64)])), (cx * T, cy * T + 40))
    dd.rectangle([0, 0, w * T - 1, 40], fill=(66, 40, 36, 255)); dd.rectangle([0, 34, w * T - 1, 40], fill=(120, 76, 60, 255))
    # balaustrada e escada com as PEÇAS DO PACK (TilesetV2): pilar com bola, trecho de balaústres e corrimão de escada
    IH = h * T + 40; sxl = w * T // 2 - 48; sxr = sxl + 96                      # vão da escada (3 tiles) centrado na frente do mezanino
    BAL_RUN(im, 0, sxl, IH - 4); BAL_RUN(im, sxr, w * T, IH - 4)                # frente: dois trechos, aberta na escada
    xin = (w * T - 14) if side == "W" else 4                                      # lado de dentro (voltado ao salão): corrimão de pilares e barras
    POLE_V(im, xin + 2, 78, IH - 30); BAL_POST(im, xin - 3, 78); BAL_POST(im, xin - 3, IH - 4)
    # sombra projetada para dentro
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh); sd.rectangle([0, h * T + 40 - 10, w * T, h * T + 40], fill=(0, 0, 0, 90))
    im.alpha_composite(sh)
    im.save(os.path.join(OUT, f"mb-slab-{name}.png")); SLABS.append(dict(name=name, x=x * T, y=y * T - 40, w=w * T, h=h * T + 40, rect=[x * T, y * T, w * T, h * T], side=side))
SLAB_Y = LOWER_Y + 1
slab("W", HX, SLAB_Y, 7, 11, "W"); slab("E", HX + 30 - 7, SLAB_Y, 7, 11, "E")
for _sx in (HX, HX + 30 - 7):                                                    # escadas de carpete (peça do pack) descendo do mezanino para o térreo
    x0 = _sx * T + (7 * T // 2 - 48); y0 = (SLAB_Y + 11) * T
    for ty in range(4):
        for tx in range(3): world.alpha_composite(_STEP, (x0 + tx * T, y0 + ty * T))
    for yy in range(y0, y0 + 4 * T, 4):                                           # sombra suave nos degraus mais baixos
        a_ = int(70 * (yy - y0) / (4 * T)); ImageDraw.Draw(world).line([(x0, yy), (x0 + 3 * T - 1, yy)], fill=(0, 0, 0, a_ // 3))
    for xr in (x0 - 8, x0 + 3 * T + 8):
        POLE_V(world, xr, y0 - 8, y0 + 4 * T - 6); BAL_POST(world, xr, y0 + 4 * T + 4)
# colunas que sustentam as sacadas (sólidas no nível de baixo)
PILLARS = []
for (px_, py_) in ((HX + 6.5, SLAB_Y + 11.2), (HX + 30 - 6.5, SLAB_Y + 11.2), (HX + 6.5, SLAB_Y + 5.4), (HX + 30 - 6.5, SLAB_Y + 5.4)):
    pass   # p216.378: sem colunas de madeira — a balaustrada e a escada do pack sustentam o mezanino
# ───────────────────────── exportação ─────────────────────────
os.makedirs(OUT, exist_ok=True)
CH = 512; cols, rows = math.ceil(PW / CH), math.ceil(PH / CH); saved = []
for old in os.listdir(OUT):
    if old.startswith("mb-") and old.endswith(".png") and "slab" not in old and "props" not in old: os.remove(os.path.join(OUT, old))
for cy in range(rows):
    for cx in range(cols):
        c = world.crop((cx * CH, cy * CH, cx * CH + CH, cy * CH + CH))
        if np.array(c)[..., 3].max() == 0: continue
        c.save(os.path.join(OUT, f"mb-{cx}-{cy}.png")); saved.append(f"{cx},{cy}")
# átlas dos móveis (empilha por linhas)
names = sorted(ATLAS, key=lambda n: -ATLAS[n].height); AW = 1024; x = y = rh = 0; frames = {}
for n in names:
    im = ATLAS[n]
    if x + im.width + 2 > AW: x = 0; y += rh + 2; rh = 0
    frames[n] = [x, y, im.width, im.height]; x += im.width + 2; rh = max(rh, im.height)
atlas = Image.new("RGBA", (AW, y + rh + 2), (0, 0, 0, 0))
for n, (fx, fy, fw, fh) in frames.items(): atlas.alpha_composite(ATLAS[n], (fx, fy))
atlas.save(os.path.join(OUT, "mb-props.png"))
json.dump({"frames": {n: {"frame": {"x": f[0], "y": f[1], "w": f[2], "h": f[3]}, "spriteSourceSize": {"x": 0, "y": 0, "w": f[2], "h": f[3]}, "sourceSize": {"w": f[2], "h": f[3]}} for n, f in frames.items()},
           "meta": {"image": "mb-props.png", "size": {"w": atlas.width, "h": atlas.height}, "scale": "1"}}, open(os.path.join(OUT, "mb-props.json"), "w"))
meta = dict(chunk=CH, cols=cols, rows=rows, chunks=saved, windows=WINDOWS, slabs=SLABS, sizes={n: [im.width, im.height] for n, im in ATLAS.items()})
json.dump(meta, open(os.path.join(OUT, "mb-meta.json"), "w"))
print("chunks", len(saved), "atlas", atlas.size, "props", len(PLACED), "janelas", len(WINDOWS))
# dados do nível para o JS (const __MB)
DATA = dict(doors=DOORS, world=dict(cols=WORLD[0], rows=WORLD[1]),
            rooms={rid: dict(id=r["id"], name=r["name"], rect=dict(x=r["x"], y=r["y"], w=r["w"], h=r["h"]), amb=r["amb"], secret=bool(r.get("secret")), exterior=bool(r.get("exterior")), boss=bool(r.get("boss"))) for rid, r in R.items()},
            corr=[dict(x=x, y=y, w=w, h=h) for (x, y, w, h, o) in CORR], walls=[dict(x=x, y=y, w=w, h=h) for (x, y, w, h) in WALLS],
            props=PLACED, lights=LIGHTS, pillars=PILLARS, stair=dict(x=STAIR[0], y=STAIR[1], w=STAIR[2], h=STAIR[3]), land=dict(x=LAND[0], y=LAND[1], w=LAND[2], h=LAND[3]),
            lowerY=LOWER_Y, slabs=[dict(name=s["name"], rect=s["rect"]) for s in SLABS])
open(os.path.join(ROOT, "scripts/source/mansao-data.js"), "w").write("/* gerado por scripts/build_mansao.py — não editar à mão */\nconst __MB = " + json.dumps(DATA, ensure_ascii=False, separators=(",", ":")) + ";\n")
if "--preview" in sys.argv:
    os.makedirs("/tmp/mansao", exist_ok=True)
    full = world.copy()
    for (x, y, n, s, bw, bh, fl, dp) in PLACED:
        im = ATLAS[n]; full.alpha_composite(im, (x - im.width // 2, y - im.height))
    for sd in SLABS: full.alpha_composite(Image.open(os.path.join(OUT, f"mb-slab-{sd['name']}.png")), (sd["x"], sd["y"]))
    full.save("/tmp/mansao/prev-full.png")
    for rid, r in R.items():
        full.crop((r["x"] * T - 40, r["y"] * T - 40, (r["x"] + r["w"]) * T + 40, (r["y"] + r["h"]) * T + 40)).save(f"/tmp/mansao/prev-{rid}.png")
