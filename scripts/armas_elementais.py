"""Armas elementais do Ferreiro (p216.390): dados comuns aos geradores de arte (PixelLab), som (ElevenLabs) e à montagem.
id = ele_<tipo>_<elemento>; tipos: katana, kusa (kusarigama), sai, nun (nunchaku), arco, guerra (corpo a corpo pesado do Guerreiro)."""
EL = {
    "fogo": "burning with living orange-red fire, glowing ember-hot metal, small flames licking along it",
    "gelo": "made of pale blue ice and frosted steel, icicles and frost crystals on it, cold cyan glow",
    "raio": "charged with bright yellow-white lightning, small electric arcs crackling around it, dark steel with gold fittings",
    "agua": "deep blue and teal, flowing water ribbons swirling around it, pearl and wave ornaments, droplets",
    "arcano": "violet and magenta arcane energy, glowing engraved runes, dark purple steel, tiny floating star sparkles",
}
POSE = ", single weapon lying on a diagonal from bottom-left (handle) to top-right (tip), whole weapon visible and centered, pixel art RPG item icon, dark outline, rich shading, no character, no hands, no text"
TIPO = {
    "katana": "a curved japanese katana sword with round tsuba guard and wrapped handle",
    "kusa": "a kusarigama: a short curved kama sickle at the top-right, joined by a long metal chain to a small iron weight at the bottom-left",
    "sai": "a pair of two japanese sai daggers side by side, each with a long central prong and two shorter curved side prongs",
    "nun": "a nunchaku: two short thick wooden sticks joined at the top by a short metal chain, sticks forming a V",
    "arco": "a recurve bow with taut string and one nocked arrow, the arrow points to the bottom-right, the bow limbs go from bottom-left to top-right",
}
GUERRA = {
    "fogo": "a huge broad two-handed greatsword with a wide blade", "gelo": "a heavy double-bladed battle axe with a long haft",
    "raio": "a massive two-handed warhammer with a square runed head", "agua": "a long ornate trident with three prongs",
    "arcano": "a knightly longsword with a wide crossguard and a gem in the pommel"}
ARMAS = {f"ele_{t}_{e}": (t, e) for t in ("katana", "kusa", "sai", "nun", "arco", "guerra") for e in EL}


def desc_icone(i):
    t, e = ARMAS[i]
    return f"{GUERRA[e] if t == 'guerra' else TIPO[t]}, {EL[e]}{POSE}"
