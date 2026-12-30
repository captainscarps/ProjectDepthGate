"""Padrão de sombras do DEPTHGATE (p216.435), usado por todos os mapas pintados: luz de cima e da esquerda, sombra para a direita e para baixo.
A sombra NASCE na base visível de cada coluna do desenho (o contorno de baixo), não na última linha da imagem; por isso não sobra vão entre a pedra e a
sombra dela. Categorias: arvore (tronco e copa projetados do pé do tronco), pedra, casa, objeto (curta e colada), gente. contato = linha escura no pé."""
import cv2, numpy as np
CAT = {"arvore": (.40, .20, 150), "pedra": (.30, .10, 90), "casa": (.34, .12, 170), "torre": (.30, .10, 200), "objeto": (.24, .09, 60), "movel": (.16, .06, 40)}
def categoria(n):
    n = n.lstrip("xq")
    if n.startswith(("arv", "gigante", "retorcida", "pin", "car", "nat-palm", "nat-suma", "nat-banan", "ancestral", "cerejeira", "pinheiro")) and not n.startswith("carr") and not n.startswith("carv") and not n.startswith("carn"): return "arvore"
    if n.startswith(("roc", "runa", "blocos", "moi", "pedra", "muro", "rui", "toten", "totem", "raiz", "pen")): return "pedra"
    if n.startswith(("torre", "farol", "vigia")): return "torre"
    if n == "tendaJ": return "pedra"
    if n.startswith(("casa", "oca", "maloca", "taverna", "forja", "estab", "galp", "casebre", "tenda", "jirau", "deposito", "gruta")): return "casa"
    return "objeto"
def projeta(A, cat="objeto", forca=1.):
    """A: máscara opaca (h, w). Devolve (sombra 0-255, x0, y0) com a posição relativa ao canto de baixo à esquerda da imagem, e o contato [(x, y)] nas mesmas coordenadas."""
    A = np.asarray(A) > 0; h, w = A.shape; kx, ky, alto = CAT[cat]; tem = A.any(0); base = np.where(tem, h - 1 - np.argmax(A[::-1], 0), -1).astype(np.float32); fim = base.max()
    lim = {"arvore": max(5, h * .06), "casa": max(8, h * .07), "torre": max(14, h * .1)}.get(cat, max(7, h * .42)); chao = tem & (fim - base <= lim); xs = np.arange(w)
    b = np.interp(xs, xs[chao], base[chao]) if cat != "arvore" else np.full(w, np.median(base[chao])); 
    if cat != "arvore" and w > 9: b = cv2.blur(b[None].astype(np.float32), (5, 1))[0]
    yy, xx = np.nonzero(A); hh = np.clip(b[xx] - yy, 0, alto); W2, H2 = int(w + kx * alto) + 8, int(ky * alto) + 14 + int(fim - b.min()); y0 = int(b.min()) - h - 2
    S = np.zeros((H2, W2), np.uint8); tx = np.clip((xx + kx * hh).round().astype(int), 0, W2 - 1); ty = np.clip((b[xx] + ky * hh - h - y0).round().astype(int), 0, H2 - 1); S[ty, tx] = 255
    S = cv2.morphologyEx(S, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); return (S * forca).astype(np.uint8), 0, y0, [(int(x), int(round(base[x])) - h + 1) for x in xs[chao]]
def aplica(SOMB, CONT, A, X, Y, cat="objeto", forca=1., aumenta=2):
    """X, Y: meio e base (primeira linha depois do desenho) no mapa. Soma sem escurecer duas vezes."""
    cat = "casa" if cat == "objeto" and A.shape[0] > 118 and A.shape[1] > 60 else cat; S, x0, y0, C = projeta(A, cat, forca); H, W = SOMB.shape; L, T = X - A.shape[1] // 2 + x0, Y + y0; xa, ya, xb, yb = max(0, L), max(0, T), min(W, L + S.shape[1]), min(H, T + S.shape[0])
    if xb > xa and yb > ya: q = SOMB[ya:yb, xa:xb]; np.maximum(q, S[ya - T:yb - T, xa - L:xb - L], out=q)
    if CONT is not None:
        for dx, dy in C:
            x, y = X - A.shape[1] // 2 + dx, Y + dy
            if 0 <= x < W and 2 <= y < H - aumenta: CONT[y - 2:y + aumenta, x] = 255
