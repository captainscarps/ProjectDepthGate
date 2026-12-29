"""p216.421 — colisão do interior da forja, medida no DESENHO (village.json → interior.coll/spawn/door).
A grade antiga era de outra arrumação dos móveis e valia para a posição do herói (24 px acima dos pés): sobrava parede invisível no
meio da sala e metade da oficina ficava fora de alcance. Aqui cada móvel é um retângulo no lugar onde ele encosta no chão (coordenadas
do desenho 320×224) e a grade sai daí. Rode depois de build_hub_village.py. Re-executável."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = os.path.join(R, "assets/pixel-art/hub/village/village.json"); D = json.load(open(F)); I = D["interior"]; g, FO = D["g"], D.get("feetOff", 24)
S = [  # x0, y0, x1, y1 — onde o PÉ não pode ficar
    (0, 0, 20, 224), (315, 0, 320, 224), (0, 0, 320, 64), (0, 0, 84, 94), (252, 0, 320, 94), (0, 206, 46, 260), (82, 206, 320, 260),   # paredes
    (20, 90, 58, 136), (28, 130, 79, 166), (24, 172, 42, 206),                                     # estante e caixotes, couro no varal, bancada da esquerda
    (86, 60, 102, 71), (106, 60, 144, 90), (138, 60, 195, 94), (149, 60, 187, 105), (193, 60, 228, 90), (234, 60, 252, 76),           # barril, carvão, fornalha, lenha, caixotes
    (102, 119, 137, 143), (156, 151, 184, 164), (207, 127, 227, 164), (234, 108, 243, 119), (245, 104, 267, 121),                     # tina, bigorna, bancada de ferramentas, banco, esmeril
    (259, 90, 279, 101), (281, 90, 300, 139), (296, 90, 320, 130), (272, 136, 307, 158),                                              # baú, pilar, barril, suporte de armas
    (89, 190, 104, 206), (104, 178, 151, 206), (160, 182, 208, 206), (216, 184, 263, 206), (264, 188, 320, 206)]                      # caixotes, armaduras, mesa, espadas, lenha
def fora(c, r):
    x0, y0 = c * g, r * g + FO; m = 0
    for a, b, p, q in S: m = max(m, max(0, min(x0 + g, p) - max(x0, a)) * max(0, min(y0 + g, q) - max(y0, b)))
    return m >= g * g * .45
W, H = I["w"] // g, I["h"] // g; I["coll"] = ["".join("1" if fora(c, r) else "0" for c in range(W)) for r in range(H)]
I["spawn"] = [1248, 212]; I["door"] = [1248, 230]; I["medida"] = 1
json.dump(D, open(F, "w"), separators=(",", ":"), ensure_ascii=False); print("\n".join(I["coll"]))
