"""Paletas dos dragões refeitos (p216.187) — usadas por build_dragoes.py.
Cada função recebe (H graus 0–360, S, V) de um pixel e devolve (H, S, V). Faixas medidas nos conceitos:
vermelho do corpo ≈ 330–8°, laranja das asas/brilho ≈ 8–40°, amarelo/dourado ≈ 40–60°, creme/osso = pouca saturação."""
def _h(H): return (H + 30) % 360 - 30   # vermelho contínuo: −30…330
def vulcao(H, S, V):   # basalto cinza com as veias de lava acesas
    h = _h(H)
    if -10 <= h <= 60 and S > .45 and V > .42: return (H, min(1, S * 1.05), min(1, V * 1.08))   # lava, olhos, brasas
    return (28, min(S, .3) * .18, min(1, .21 + V * 1.1))                                        # rocha: cinza levemente quente
def _swap(body, wing, belly=None, dark=1.0, wsat=1.0, split=8, vb=1.0):
    def f(H, S, V):
        h = _h(H)
        if S < .3: return (H, S, V) if belly is None else (belly[0], S * belly[1], V)            # creme/osso
        if h < split: return (body, S, min(1, V * dark * vb))
        if h < 40: return (wing + (h - 22) * .6, S * wsat, V)
        return (H, S, V) if belly is None else (belly[0], S * belly[1], V)
    return f
VARS = {
 "esmeralda": _swap(138, 160),                    # serpe verde, barriga dourada mantida, fogo verde
 "abissal": _swap(272, 296, (285, .35), .95, wsat=.72),     # serpe roxa, asas magenta, barriga lilás
 "safira": _swap(218, 196),                       # clássico azul, asas ciano, barriga creme
 "dourado": _swap(40, 24, split=20, vb=1.12),                        # clássico dourado, asas âmbar
}
