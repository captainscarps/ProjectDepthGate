"""Extrator de sprites de PropsV2.png por CONTORNO (componentes conectados do alfa).
Cada entrada do catálogo é uma lista de pontos-semente (px do original): pega o sprite inteiro em que o ponto cai
(ou o mais próximo), junta os de vários pontos e devolve só os pixels desses componentes — nada vaza de vizinhos,
nada é cortado (pernas de mesa, pés de cama, etc.).  composites: (nome, base, [(parte, dx, dy)])."""
import os, numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
PR = Image.open(os.path.join(HERE, "PropsV2.png")).convert("RGBA")
_A = np.array(PR)
_n, _lab = cv2.connectedComponents((_A[..., 3] > 0).astype(np.uint8), connectivity=4)
_ys, _xs = np.nonzero(_A[..., 3] > 0)

def comp_at(x, y):
    if _lab[y, x]: return int(_lab[y, x])
    d = (_xs - x) ** 2 + (_ys - y) ** 2; i = int(d.argmin())
    if d[i] > 36: raise ValueError(f"sem sprite perto de {x},{y}")
    return int(_lab[_ys[i], _xs[i]])

def rect(x0, y0, x1, y1):
    """recorte exato (para móveis que encostam em vizinhos); descarta o que não é do sprite principal"""
    sub = np.zeros_like(_A); sub[y0:y1, x0:x1] = _A[y0:y1, x0:x1]
    ys, xs = np.nonzero(sub[..., 3] > 0)
    return Image.fromarray(sub).crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))

def lgrab(box, seed):
    """componente local (dentro de box) que contém a semente — separa peças que se sobrepõem em caixa"""
    x0, y0, x1, y1 = box; sub = (_A[y0:y1, x0:x1, 3] > 0).astype(np.uint8)
    n, lab = cv2.connectedComponents(sub, connectivity=4); sx, sy = seed[0] - x0, seed[1] - y0
    l = lab[sy, sx]
    if not l: raise ValueError("semente vazia " + str(seed))
    m = lab == l; out = np.zeros((y1 - y0, x1 - x0, 4), np.uint8); out[m] = _A[y0:y1, x0:x1][m]
    ys, xs = np.nonzero(m); return Image.fromarray(out).crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))

def grab(seeds):
    ids = {comp_at(x, y) for x, y in seeds}
    m = np.isin(_lab, list(ids))
    out = np.zeros_like(_A); out[m] = _A[m]
    ys, xs = np.nonzero(m)
    return Image.fromarray(out).crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))

# nome -> sementes
SEEDS = {
 # móveis altos
 "relogio_pe": [(118, 30)], "aparador_espelho": [(150, 40)], "armario_vidro": [(215, 20)],
 "fichario": [(200, 70)], "gaveteiro": [(216, 70)], "escrivaninha": [(305, 70)],
 "guarda_roupa_duplo": [(270, 20)], "planta_verde": [], "planta_roxa": [], "planta_azul": [], "vaso_vazio": [], "balcao_longo": [], "sofa_roxo": [], "sofa_verde": [], "mesa_longa": [(328, 24)], "banco_longo": [(368, 30)],
 "guarda_roupa": [(335, 70)], "armario_estreito": [(360, 70)], "guarda_roupa_aberto": [(335, 125), (362, 120)],
 "mesa_lateral": [(184, 100)], "criado_mudo": [(200, 103)], "banco_madeira": [(225, 108)],
 "mesa": [(310, 295)], "cama": [(305, 225)], "bau_pe_cama": [(350, 240)],
 "lareira": [(392, 292)], "globo": [(382, 175)],
 "armadura": [(357, 255)], "estatua_azul": [(373, 255)], "anjo": [(398, 252)],
 "candelabro": [(448, 290)], "castical_prata": [(343, 205)], "castical_ouro": [(360, 205)],
 "vela_prata": [(326, 182)], "vela_ouro": [(327, 215)], "vela_a": [(40, 24)], "vela_b": [(40, 40)], "vela_c": [(56, 40)], "vela_d": [(72, 40)],
 "calice": [(8, 40)], "pergaminho": [(24, 22)], "bauzinho": [(24, 44)], "quadrinho": [(7, 60)], "relogio_mesa": [(24, 58)],
 # cadeiras (costas = vistas de trás, frente = assento visível, lado)
 "cad_verm_costas": [(183, 145)], "cad_verm_frente": [(199, 150)], "cad_verm_lado": [(215, 150)],
 "cad_verd_costas": [(241, 145)], "cad_verd_frente": [(264, 150)], "cad_verd_lado": [(279, 150)],
 "cad_azul_costas": [(183, 180)], "cad_azul_frente": [(199, 184)], "cad_azul_lado": [(215, 184)],
 "cad_rox_costas": [(241, 180)], "cad_rox_frente": [(264, 184)], "cad_rox_lado": [(279, 184)],
 # sofás
 "sofa_verm": [(200, 232)], "sofa_azul": [(200, 265)],
 # cozinha
 "fogao": [(140, 105)], "geladeira": [(128, 225)], "bancada_branca": [(130, 160)], "pia_azul": [(113, 278)], "pia_marrom": [(143, 278)],
 # vasos e plantas
 "vaso_alto": [(22, 197)], "pote_ouro": [(40, 200)], "pote_marrom": [(56, 200)], "jarro_cinza": [(40, 183)], "jarro_ouro": [(55, 183)],
 "arvorezinha_a": [(62, 265)], "arvorezinha_b": [(88, 270)], "arvore": [(60, 420)],
 "mancha_a": [(250, 235)], "mancha_b": [(254, 262)],
 "quadro_vazio": [(318, 345)], "quadro_castelo": [(350, 342)], "quadro_montanha": [(384, 342)],
 "cortina_verm": [(425, 340)], "cortina_azul": [(455, 340)],
 "papeis": [(410, 75)],
}

RECTS = {
 "mesa_longa": (304, 4, 352, 43), "banco_longo": (352, 20, 386, 42), "guarda_roupa": (320, 46, 353, 95),
 "armario_estreito": (352, 46, 370, 98), "guarda_roupa_aberto": (320, 95, 370, 147), "estante_grande": (384, 4, 481, 63),
 "cad_verm_costas": (176, 133, 192, 160), "cad_verm_frente": (192, 133, 208, 160), "cad_verm_lado": (208, 133, 222, 160),
 "cad_verd_costas": (240, 133, 256, 160), "cad_verd_frente": (256, 133, 272, 160), "cad_verd_lado": (272, 133, 286, 160),
 "cad_azul_costas": (176, 165, 192, 192), "cad_azul_frente": (192, 165, 208, 192), "cad_azul_lado": (208, 165, 222, 192),
 "cad_rox_costas": (240, 165, 256, 192), "cad_rox_frente": (256, 165, 272, 192), "cad_rox_lado": (272, 165, 286, 192),
 "bancada_branca": (111, 133, 177, 194), "balcao_longo": (226, 47, 288, 72), "sofa_roxo": (176, 195, 225, 226), "sofa_verde": (226, 195, 277, 226),
 "planta_verde": (32, 207, 48, 224), "planta_roxa": (48, 207, 64, 224), "planta_azul": (64, 207, 80, 224), "vaso_vazio": (48, 224, 64, 243),
}
SEEDS["estante_grande"] = []
_cache = {}
LOCAL = {"armadura": ((350, 238, 376, 276), (360, 262))}
def sprite(name):
    if name in LOCAL and name not in _cache: _cache[name] = lgrab(*LOCAL[name])
    if name not in _cache:
        v = SEEDS.get(name); _cache[name] = rect(*RECTS[name]) if name in RECTS else grab(v)
    return _cache[name]

BIG = None
def estante(cols):
    """estante inteira (6 colunas) ou menor: corta numa divisória (16 px por coluna) e recoloca a moldura direita."""
    global BIG
    if BIG is None: BIG = sprite("estante_grande")
    if cols >= 6: return BIG
    cut = 4 + 16 * cols
    out = Image.new("RGBA", (cut + 3, BIG.height), (0, 0, 0, 0))
    out.paste(BIG.crop((0, 0, cut, BIG.height)), (0, 0)); out.paste(BIG.crop((BIG.width - 3, 0, BIG.width, BIG.height)), (cut, 0))
    return out

def planta(cor="verde"):
    """vaso grande + planta por cima (o pacote traz os dois separados)"""
    pl = sprite("planta_" + cor); vz = sprite("vaso_vazio")
    out = Image.new("RGBA", (max(pl.width, vz.width), pl.height + vz.height - 5), (0, 0, 0, 0))
    out.alpha_composite(pl, ((out.width - pl.width) // 2, 0)); out.alpha_composite(vz, ((out.width - vz.width) // 2, pl.height - 5)); return out

def mesa_comprida(slices=4):
    """mesa de jantar: pontas da mesa grande com o miolo repetido"""
    m = sprite("mesa"); w = m.width; L = m.crop((0, 0, 24, m.height)); Mi = m.crop((20, 0, 28, m.height)); Rr = m.crop((w - 24, 0, w, m.height))
    out = Image.new("RGBA", (48 + 8 * slices, m.height), (0, 0, 0, 0)); out.alpha_composite(L, (0, 0))
    for i in range(slices): out.alpha_composite(Mi, (24 + 8 * i, 0))
    out.alpha_composite(Rr, (24 + 8 * slices, 0)); return out
