"""Sons das armas elementais (ElevenLabs sound-generation) → scripts/art-src/elementais/sons/<nome>.mp3: um por arma, um toque e um rastro por elemento.
Chave em ELEVENLABS_API_KEY. Uso: python3 scripts/gerar_armas_sons.py"""
import json, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from armas_elementais import ARMAS, EL
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art-src/elementais/sons"); os.makedirs(O, exist_ok=True)   # brutos; tratar_armas_sons.py corta e nivela
T = {"katana": "one very fast sharp katana slash whoosh", "kusa": "one swinging metal chain rattle and a spinning sickle whip through the air", "sai": "three quick light metallic dagger stabs in a row",
     "nun": "nunchaku spinning fast twice with short wooden clacks and a small chain", "arco": "one bow string twang and an arrow whooshing away",
     "guerra": "one heavy two-handed weapon swing with a deep whoosh and a solid ground thud"}
G = {"fogo": "a two-handed greatsword", "gelo": "a battle axe", "raio": "a warhammer", "agua": "a trident", "arcano": "a longsword"}
E = {"fogo": "bursting into roaring flame", "gelo": "with crackling ice and a crystalline frosty shimmer", "raio": "with a crackling electric zap", "agua": "with a splashing water surge", "arcano": "with a magical shimmering arcane hum"}
S = {}
for i, (t, e) in ARMAS.items(): S[i] = (f"{T[t]}{' of ' + G[e] if t == 'guerra' else ''}, {E[e]}, fantasy game weapon sound effect, dry, close, starts immediately, no music, no voice", 1.0 if t in ("guerra", "kusa") else .8)
Q = {"fogo": "short fiery hit, flames bursting on impact", "gelo": "one loud sharp ice crack, thick icicle breaking on impact, close and punchy", "raio": "short electric shock hit, sharp zap", "agua": "short wet splash hit", "arcano": "short magical arcane hit with a bright chime"}
R = {"fogo": "one quick flame whoosh igniting, close and clear, then crackling fire", "gelo": "ice crystals quickly growing on the ground, soft crackle", "raio": "small electric arcs buzzing on the ground", "agua": "one clear water splash on the ground, close", "arcano": "magic rune appearing on the ground, soft hum"}
for e in EL: S["toque-" + e] = (Q[e] + ", game sound effect, dry, starts immediately, no music", .6); S["rastro-" + e] = (R[e] + ", quiet game sound effect, no music", .9)
def one(n):
    p = os.path.join(O, n + ".mp3")
    if os.path.exists(p): return n, "ok"
    t, d = S[n]
    try:
        rq = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_96", json.dumps({"text": t, "duration_seconds": d, "prompt_influence": .65}).encode(), {"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
        b = urllib.request.urlopen(rq, timeout=120).read(); open(p, "wb").write(b); return n, len(b)
    except Exception as ex: return n, "ERRO", str(ex)[:200]
if __name__ == "__main__":
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(one, S): print(*r, flush=True)
