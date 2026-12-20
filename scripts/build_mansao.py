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
from catalogo import PROPS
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
def prop_img(name): return up(tight(PR.crop(PROPS[name])))
# ───────────────────────── geometria (em tiles) ─────────────────────────
WORLD = (152, 114)
R = {}   # id -> dict
def room(id, name, x, y, w, h, floor, wall=None, face=3, amb=.5, **kw):
    R[id] = dict(id=id, name=name, x=x, y=y, w=w, h=h, floor=floor, wall=wall, face=face, amb=amb, props=[], enemies=[], gaps=[], **kw); return R[id]
# andar de cima
room("quarto", "Quarto Principal", 8, 22, 26, 16, "diamante", ("rosa", 352, 0), amb=.46)
room("hospedes", "Quarto de Hóspedes", 44, 4, 30, 16, "tan", ("verde", 352, 48), amb=.46)
room("escritorio", "Escritório", 84, 22, 24, 16, "parquet", ("azul", 400, 96), amb=.46)
# térreo
room("hall", "Grande Hall", 44, 26, 30, 32, "hall", ("pedra", 448, 96), amb=.5, hall=True)
room("biblioteca", "Biblioteca", 6, 42, 28, 22, "tabua", ("vinho", 496, 96), amb=.42)
room("jantar", "Sala de Jantar", 84, 44, 22, 18, "piramide", ("vinho", 352, 0), amb=.46)
room("cozinha", "Cozinha", 110, 44, 20, 18, "azulejo", ("pedra", 448, 96), amb=.5)
room("salao", "Salão de Estar", 80, 66, 28, 14, "octogono", ("azulb", 496, 0), amb=.44)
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
    add_wall(xs, r["y"], r["x"] + r["w"] - xs, f)
# corredores horizontais: 3 linhas de parede acima (fora dos cômodos, mas contadas como parede = já são sólidas) -> só arte
add_wall(*BAND[:2], STAIR[0] - BAND[0], BAND[3]); add_wall(STAIR[0] + STAIR[2], BAND[1], BAND[0] + BAND[2] - STAIR[0] - STAIR[2], BAND[3])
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
def paint_wall(r):
    f = r["face"]
    if not f or not r["wall"]: return
    kind, px, py = r["wall"]
    pan = TS.crop((px, py, px + 48, py + 48)); pan = up(pan)                      # 96x96
    win_src = {"rosa": (320, 0), "verde": (320, 48), "azul": (320, 96), "vinho": (320, 192), "pedra": (320, 144), "navy": (320, 96), "azulb": (320, 240)}.get(kind, (320, 0))
    win = up(TS.crop((win_src[0], win_src[1], win_src[0] + 32, win_src[1] + 48)))   # 64x96
    # faixa: [painel][janela][painel][janela]... cortando nos vãos (aberturas de corredor)
    x0 = r["x"] * T; wpx = r["w"] * T; band = Image.new("RGBA", (wpx, 96), (0, 0, 0, 0)); cx = 0; k = 0
    while cx < wpx:
        use_win = (k % 2 == 1) and r["id"] not in ("lab",) and cx + 64 <= wpx - 16
        piece = win if use_win else pan
        band.alpha_composite(piece, (cx, 0))
        if use_win: WINDOWS.append((x0 + cx + 8, r["y"] * T + 10, 48, 62))
        cx += piece.width; k += 1
    world.alpha_composite(band.crop((0, 0, wpx, 96)), (x0, r["y"] * T))
    # onde há abertura (corredor vertical) abre o vão: piso escuro
    for gx, gw in r["gaps"]:
        if r["id"] == "jardim": continue
        d = ImageDraw.Draw(world); d.rectangle([gx * T, r["y"] * T, (gx + gw) * T - 1, r["y"] * T + 96 - 1], fill=(14, 10, 14, 255))
        d.rectangle([gx * T - 5, r["y"] * T, gx * T - 1, r["y"] * T + 96], fill=(70, 42, 40, 255)); d.rectangle([(gx + gw) * T, r["y"] * T, (gx + gw) * T + 4, r["y"] * T + 96], fill=(70, 42, 40, 255))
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
# porta de entrada (vão de 3 tiles em y = JY..JY+6): batentes e porta dupla de vidro
door = up(tight(TS.crop((64, 228, 98, 276))))
dx = 129 * T + (96 - door.width) // 2
for cy in range(JY, JY + 7): world.alpha_composite(tile(*rnd.choice([(112, 96), (128, 96)])) if cy > JY + 3 else Image.new("RGBA", (32, 32), (24, 20, 28, 255)), (129 * T, cy * T)) if False else None
d = ImageDraw.Draw(world)
d.rectangle([129 * T, JY * T, 132 * T - 1, (JY + 7) * T - 1], fill=(20, 16, 24, 255))
d.rectangle([129 * T - 8, JY * T + 20, 129 * T - 1, (JY + 7) * T - 1], fill=(96, 92, 100, 255)); d.rectangle([132 * T, JY * T + 20, 132 * T + 7, (JY + 7) * T - 1], fill=(96, 92, 100, 255))
d.arc([129 * T - 8, JY * T + 4, 132 * T + 8, JY * T + 100], 180, 360, fill=(150, 146, 156, 255), width=8)
world.alpha_composite(door.resize((96, int(door.height * 96 / door.width)), Image.NEAREST), (129 * T, (JY + 7) * T - int(door.height * 96 / door.width) - 2))
# cerca de ferro e pilares com gárgula, na base do jardim
gar = up(tight(TS.crop((258, 126, 290, 192)))); fen = up(tight(TS.crop((290, 140, 306, 192))))
fy = (JY + J["h"] - 3) * T + 20
for cx in range(JX * T, (JX + J["w"]) * T, fen.width):
    if 128 * T - 40 <= cx <= 132 * T + 40: continue
    world.alpha_composite(fen, (cx, fy - fen.height + 36))
world.alpha_composite(gar, (128 * T - 36, fy - gar.height + 36)); world.alpha_composite(gar, (132 * T + 4, fy - gar.height + 36))
# porta da frente do hall (vista por dentro) assada na última linha
dr_ = up(tight(TS.crop((64, 228, 98, 276)))); dr_ = dr_.resize((96, int(dr_.height * 96 / dr_.width)), Image.NEAREST)
world.alpha_composite(dr_, ((HX + 13) * T, (HY + 32) * T - dr_.height + 2))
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
ONTOP = {"vela_base", "vela_a", "calice", "jarro_ouro", "livro_vermelho", "pergaminho", "relogio_mesa", "candelabro", "jarro_cinza"}
def P(rid, name, rx, ry, bw=None, bh=12, nc=False, light=None, dy=0, flip=False):
    """coloca o prop com o pé em (rx, ry) tiles relativos ao cômodo (ry = linha de baixo)."""
    r = R[rid]; im = prop_img(name); ATLAS[name] = im
    x = int((r["x"] + rx) * T); y = int((r["y"] + ry) * T) + dy
    if bw is None: bw = max(16, int(im.width * .78))
    PLACED.append([x, y, name, 1, 0 if nc else bw, bh, flip, y + (40 if (nc and name in ONTOP) else 0)])
    if light: LIGHTS.append([x, y - int(im.height * .78), light[0], light[1]])
    return x, y
def PA(name, x, y, bw=None, bh=12, nc=False, light=None, flip=False):    # coordenadas absolutas (px)
    im = prop_img(name); ATLAS[name] = im
    if bw is None: bw = max(16, int(im.width * .78))
    PLACED.append([int(x), int(y), name, 1, 0 if nc else bw, bh, flip, int(y)])
    if light: LIGHTS.append([int(x), int(y) - int(im.height * .78), light[0], light[1]])
CAND = (92, 0xffb060)
# ── Quarto Principal (26x16) ──
q = "quarto"
P(q, "cama", 13, 8.6, bw=56, bh=30); P(q, "criado_mudo", 11.2, 6.2, nc=False); P(q, "criado_mudo", 15.6, 6.2)
P(q, "aparador_espelho", 5, 6.2, bw=70); P(q, "relogio_pe", 2, 6.3); P(q, "guarda_roupa_duplo", 20, 6.4, bw=64); P(q, "guarda_roupa_alto", 24, 6.6, bw=70)
P(q, "mesa_lateral", 3.5, 13.2); P(q, "estante_media", 8.5, 5.8, bw=0, nc=True) if False else None
P(q, "sofa_azul", 17, 14.2, bw=90); P(q, "mesa_grande", 18.5, 11.3, bw=60, bh=16)
P(q, "vela_base", 18.5, 11.1, nc=True, light=CAND); P(q, "vaso_alto", 3, 6.2, bw=22); P(q, "arvorezinha_a", 23.5, 14.4, bw=30)
P(q, "cadeira_azul_f", 10, 13.6, bw=26); P(q, "escrivaninha", 9, 13.5, bw=64, nc=False) if False else None
P(q, "relogio_mesa", 11.2, 5.3, nc=True); P(q, "livro_vermelho", 15.6, 5.5, nc=True)
# ── Hóspedes (30x16) ──
h2 = "hospedes"
P(h2, "cama", 6, 8.6, bw=56, bh=30); P(h2, "cama", 24, 8.6, bw=56, bh=30); P(h2, "criado_mudo", 9, 6.2); P(h2, "criado_mudo", 21, 6.2)
P(h2, "armario_vidro", 15, 6.4, bw=76); P(h2, "guarda_roupa_aberto", 27.4, 6.6, bw=80); P(h2, "vaso_alto", 12, 6.2, bw=22)
P(h2, "sofa_verde", 15, 13.6, bw=92); P(h2, "castical_ouro", 4.6, 12.8, bw=20, light=CAND); P(h2, "castical_prata", 26, 12.8, bw=20, light=CAND)
P(h2, "arvorezinha_b", 28, 14.4, bw=24); P(h2, "planta_vaso", 2, 14.4, bw=22); P(h2, "mancha_sangue", 15, 11, nc=True)
# ── Escritório (24x16) ──
e = "escritorio"
P(e, "estante_grande", 6.5, 6.2, bw=190); P(e, "estante_media", 16, 6.2, bw=96); P(e, "escrivaninha", 13, 11, bw=70, bh=16); P(e, "cadeira_verm_f", 13, 12.6, bw=26)
P(e, "globo", 20.5, 7.4, bw=26); P(e, "fichario", 22, 12.5, bw=28); P(e, "castical_ouro", 3, 12.8, bw=20, light=CAND); P(e, "vela_a", 13.3, 10, nc=True, light=CAND)
P(e, "sofa_verm", 6, 13.6, bw=92); P(e, "arvorezinha_a", 22, 7.4, bw=30); P(e, "livro_vermelho", 11.8, 10.2, nc=True)
# ── Hall: patamar (andar de cima), band doors, térreo ──
hl = "hall"
P(hl, "estante_media", 4, 9.6, bw=96); P(hl, "criado_mudo", 8.2, 9.2); P(hl, "balcao_longo", 25, 9.6, bw=120, bh=16); P(hl, "vela_a", 24, 8.0, nc=True, light=CAND)
P(hl, "vela_a", 8.2, 7.8, nc=True, light=CAND); P(hl, "vaso_alto", 20, 9.4, bw=22); P(hl, "planta_vaso", 11.2, 9.6, bw=22); P(hl, "castical_ouro", 3, 6.4, bw=20, light=CAND)
P(hl, "armadura", 11.2, 6.2, bw=24); P(hl, "estatua_azul", 18.8, 6.2, bw=24); P(hl, "relogio_pe", 28, 6.3)
# portas decorativas na parede sob o corrimão
for dxp in (5, 11, 22, 26):
    PA("armario_estreito", (HX + dxp) * T + 16, (HY + 15) * T - 2, nc=True)
P(hl, "vaso_alto", 2.4, 20.4, bw=22); P(hl, "vaso_alto", 27.6, 20.4, bw=22)
P(hl, "cadeira_verm_f", 12, 19.6, bw=26); P(hl, "cadeira_verm_f", 13.7, 19.6, bw=26); P(hl, "cadeira_verd_f", 16.3, 19.6, bw=26); P(hl, "cadeira_verd_f", 18, 19.6, bw=26)
P(hl, "mesa_grande", 6, 25, bw=60, bh=16); P(hl, "vela_base", 6, 24.6, nc=True, light=CAND)
P(hl, "armadura", 9.3, 18.4, bw=24); P(hl, "estatua_azul", 20.7, 18.4, bw=24)
P(hl, "castical_prata", 9, 28.4, bw=18, light=CAND); P(hl, "castical_prata", 21, 28.4, bw=18, light=CAND)
P(hl, "planta_vaso", 3, 30.6, bw=22); P(hl, "planta_vaso", 27, 30.6, bw=22); P(hl, "sofa_roxo", 15, 24.6, bw=90) if False else None
P(hl, "anjo", 15, 28.4, bw=40, nc=False)
# ── Biblioteca (28x22) ──
b = "biblioteca"
P(b, "estante_grande", 5.5, 6.0, bw=190); P(b, "estante_grande", 14.7, 6.0, bw=190); P(b, "estante_media", 23.6, 6.0, bw=96)
P(b, "mesa_grande", 8, 14.6, bw=60, bh=16); P(b, "cadeira_verm_f", 8, 16.4, bw=26); P(b, "cadeira_verm_f", 8, 12.6, bw=0, nc=True)
P(b, "mesa_grande", 19, 14.6, bw=60, bh=16); P(b, "cadeira_verd_f", 19, 16.4, bw=26)
P(b, "vela_base", 7, 14.0, nc=True, light=CAND); P(b, "vela_base", 20, 14.0, nc=True, light=CAND); P(b, "globo", 26, 9.0, bw=26)
P(b, "escrivaninha", 3, 19.6, bw=60, bh=14); P(b, "castical_ouro", 2.2, 9.8, bw=18, light=CAND); P(b, "planta_vaso", 26, 20.6, bw=22); P(b, "vaso_alto", 12, 20.4, bw=22)
P(b, "sofa_azul", 22, 20.6, bw=92); P(b, "livro_vermelho", 8.6, 13.6, nc=True)
# ── Jantar (22x18) ──
j = "jantar"
P(j, "mesa_grande", 11, 10.6, bw=70, bh=20) if False else None
# mesa longa de jantar montada com tampos + louças
for i in range(3): P(j, "bancada_branca", 7.1 + i * 2.2, 11.4, bw=70, bh=22, nc=(i != 1)) if False else None
P(j, "balcao_longo", 8.9, 11.4, bw=122, bh=26); P(j, "balcao_longo", 13.1, 11.4, bw=122, bh=26); P(j, "calice", 7.6, 10.4, nc=True); P(j, "jarro_ouro", 14.4, 10.5, nc=True); P(j, "calice", 10.6, 10.5, nc=True)
for cxp in (7.0, 11, 15.0):
    P(j, "cadeira_verm_f", cxp, 8.3, bw=26); P(j, "cadeira_verm_f", cxp, 14.6, bw=26)
P(j, "vela_base", 11, 10.6, nc=True, light=CAND); P(j, "candelabro", 8.2, 10.7, nc=True, light=CAND); P(j, "candelabro", 13.8, 10.7, nc=True, light=CAND)
P(j, "armario_vidro", 6, 6.3, bw=76); P(j, "aparador_espelho", 15.8, 6.2, bw=70); P(j, "relogio_pe", 3, 6.3)
P(j, "castical_ouro", 2.6, 15.6, bw=18, light=CAND); P(j, "castical_ouro", 19.4, 15.6, bw=18, light=CAND); P(j, "vaso_alto", 20.4, 6.4, bw=22); P(j, "planta_vaso", 2.4, 17.2, bw=22)
# ── Cozinha (20x18) ──
c = "cozinha"
P(c, "fogao", 5, 7.2, bw=100, bh=16); P(c, "geladeira", 10.6, 7.2, bw=60); P(c, "armario_vidro", 15, 6.4, bw=76); P(c, "pia_a", 18.6, 6.0, bw=40)
P(c, "bancada_branca", 7, 12.4, bw=124, bh=28); P(c, "bancada_branca", 7, 12.4, bw=0, nc=True) if False else None
P(c, "mesa_lateral", 16, 11.4, bw=26); P(c, "vaso_alto", 2.4, 16.6, bw=22); P(c, "jarro_ouro", 17.4, 15.6, nc=True); P(c, "planta_vaso", 18, 16.8, bw=22); P(c, "castical_ouro", 12, 16.4, bw=18, light=CAND)
# ── Salão (28x14) ──
s = "salao"
P(s, "lareira", 14, 5.6, bw=90, bh=14, light=(120, 0xff8a40)); P(s, "sofa_roxo", 8, 11.8, bw=96); P(s, "sofa_verde", 20, 11.8, bw=96); P(s, "mesa_grande", 14, 9.8, bw=60, bh=14)
P(s, "vela_base", 14, 9.2, nc=True, light=CAND); P(s, "castical_prata", 4, 6.6, bw=18, light=CAND); P(s, "castical_prata", 24, 6.6, bw=18, light=CAND)
P(s, "armadura", 2.4, 8.6, bw=24); P(s, "estatua_azul", 25.6, 8.6, bw=24); P(s, "planta_vaso", 2, 13.6, bw=22); P(s, "arvorezinha_a", 26, 13.6, bw=30)
P(s, "relogio_pe", 20, 6.3); P(s, "aparador_espelho", 8.5, 6.2, bw=70)
# ── Gabinete secreto (14x9) ──
g = "gabinete"
P(g, "estante_media", 4, 5.6, bw=96); P(g, "mesa_grande", 9, 7.0, bw=60, bh=14); P(g, "vela_base", 9, 6.4, nc=True, light=CAND); P(g, "castical_ouro", 12.6, 7.8, bw=18, light=CAND); P(g, "pergaminho", 8, 6.3, nc=True)
# ── Adega (26x16) ──
a = "adega"
for i, xx in enumerate((4, 7, 10)): P(a, "vaso_alto", xx, 6.4 + (i % 2) * .6, bw=22)
for i, xx in enumerate((14, 17, 20)): P(a, "pote_marrom", xx, 6.0, bw=22) if False else P(a, "vaso_alto", xx, 6.4, bw=22)
P(a, "estante_grande", 21.6, 6.4, bw=190) if False else None
P(a, "balcao_longo", 8, 12.6, bw=120, bh=18); P(a, "mesa_lateral", 20, 11.6, bw=26); P(a, "castical_prata", 3, 14.4, bw=18, light=CAND); P(a, "castical_prata", 23, 14.4, bw=18, light=CAND)
P(a, "jarro_cinza", 22, 7.0, nc=True); P(a, "planta_vaso", 24, 15, bw=22) if False else None
# ── Laboratório (44x26): arena do chefe ──
lb = "lab"
P(lb, "estante_media", 6, 6.0, bw=96); P(lb, "armario_vidro", 12, 6.4, bw=76); P(lb, "estante_media", 38, 6.0, bw=96); P(lb, "armario_vidro", 32, 6.4, bw=76)
P(lb, "mesa_grande", 22, 12.4, bw=0, nc=True) if False else None
P(lb, "castical_prata", 8, 23, bw=18, light=CAND); P(lb, "castical_prata", 36, 23, bw=18, light=CAND); P(lb, "castical_ouro", 8, 12, bw=18, light=CAND); P(lb, "castical_ouro", 36, 12, bw=18, light=CAND)
P(lb, "mesa_grande", 22, 8.8, bw=60, bh=14); P(lb, "vela_base", 22, 8.3, nc=True, light=CAND); P(lb, "mancha_sangue", 22, 17, nc=True)
P(lb, "armadura", 3, 20, bw=24); P(lb, "estatua_azul", 41, 20, bw=24); P(lb, "vaso_alto", 3, 8.6, bw=22); P(lb, "vaso_alto", 41, 8.6, bw=22)
# ── Câmara dos Retratos (14x10) ──
cm = "camara"
P(cm, "estatua_azul", 3, 5.6, bw=24); P(cm, "anjo", 7, 5.8, bw=40); P(cm, "armadura", 11, 5.6, bw=24); P(cm, "castical_ouro", 2.4, 9, bw=18, light=CAND); P(cm, "castical_ouro", 11.6, 9, bw=18, light=CAND)
P(cm, "mancha_sangue", 7, 8, nc=True)
# ── Jardim ──
jd = "jardim"
for (tx, ty) in ((5, 14), (27, 12), (7, 24), (29, 24), (10, 18), (24, 20)): P(jd, "arvore", tx, ty, bw=22, bh=14)
P(jd, "vaso_alto", 12.4, 8.0, bw=22); P(jd, "vaso_alto", 20.6, 8.0, bw=22); P(jd, "planta_vaso", 3, 9.4, bw=22); P(jd, "planta_vaso", 30.6, 9.4, bw=22)
# ───────────────────────── portas / estruturas interativas ─────────────────────────
def C(rid, rx, ry): r = R[rid]; return (r["x"] + rx) * T, (r["y"] + ry) * T
# ───────────────────────── mezaninos (por cima do herói) ─────────────────────────
SLABS = []
def slab(name, x, y, w, h, side):
    """sacada: piso de carpete + corrimão, desenhada por cima; vive no tile (x,y,w,h)."""
    im = Image.new("RGBA", (w * T, h * T + 40), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    for cy in range(h):
        for cx in range(w): im.alpha_composite(tile(*rnd.choice([(208, 64), (224, 64)])), (cx * T, cy * T + 40))
    dd.rectangle([0, 0, w * T - 1, 40], fill=(66, 40, 36, 255)); dd.rectangle([0, 34, w * T - 1, 40], fill=(120, 76, 60, 255))
    ex = [0, w * T - 6] if side == "W" else [0, w * T - 6]
    inner = w * T - 8 if side == "W" else 2
    dd.rectangle([inner, 36, inner + 6, h * T + 40], fill=(140, 92, 70, 255))                 # corrimão interno (lado do salão)
    for by in range(46, h * T + 40, 14): dd.rectangle([inner - 1 if side == "W" else inner + 1, by, inner + 7, by + 5], fill=(190, 132, 98, 255))
    dd.rectangle([0, h * T + 28, w * T - 1, h * T + 40], fill=(120, 76, 60, 255)); dd.rectangle([0, h * T + 38, w * T - 1, h * T + 40], fill=(50, 28, 28, 255))   # frente da sacada
    # sombra projetada para dentro
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh); sd.rectangle([0, h * T + 40 - 10, w * T, h * T + 40], fill=(0, 0, 0, 90))
    im.alpha_composite(sh)
    im.save(os.path.join(OUT, f"mb-slab-{name}.png")); SLABS.append(dict(name=name, x=x * T, y=y * T - 40, w=w * T, h=h * T + 40, rect=[x * T, y * T, w * T, h * T], side=side))
SLAB_Y = LOWER_Y + 1
slab("W", HX, SLAB_Y, 7, 11, "W"); slab("E", HX + 30 - 7, SLAB_Y, 7, 11, "E")
# colunas que sustentam as sacadas (sólidas no nível de baixo)
PILLARS = []
for (px_, py_) in ((HX + 6.5, SLAB_Y + 11.2), (HX + 30 - 6.5, SLAB_Y + 11.2), (HX + 6.5, SLAB_Y + 5.4), (HX + 30 - 6.5, SLAB_Y + 5.4)):
    PILLARS.append([int(px_ * T), int(py_ * T)])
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
DATA = dict(world=dict(cols=WORLD[0], rows=WORLD[1]),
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
