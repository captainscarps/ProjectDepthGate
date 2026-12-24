"""Animações das armas elementais (PixelLab /vfx: "viva" com o artista lite, 1 geração; golpes, rastros e toques com o pro, 6):
  viva-<id>     a própria arma com o elemento se mexendo nela (laço)
  golpe-<t>-<e> o golpe de cada tipo no elemento, virado para a direita
  rastro-<e>    o que fica no chão (laço) · toque-<e> o acerto
Saída: scripts/art-src/elementais/vfx/<nome>.png + .json. Uso: python3 scripts/gerar_armas_vfx.py [prefixo…]"""
import base64, io, json, os, sys, time, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, b64
from armas_elementais import ARMAS, EL
R = os.path.dirname(os.path.abspath(__file__)); IC = os.path.join(R, "art-src/elementais/icones"); D = os.path.join(R, "art-src/elementais/vfx"); os.makedirs(D, exist_ok=True)
E = {"fogo": "bright orange and red flames with yellow core and rising embers", "gelo": "pale cyan and white ice shards, frost mist and tiny snowflakes",
     "raio": "jagged yellow and white electric arcs with bright sparks", "agua": "deep blue and teal splashing water with white foam and droplets",
     "arcano": "violet and magenta arcane energy with small glowing runes and star sparkles"}
VIVA = {"fogo": "small flames lick and flicker along this weapon and embers rise from it", "gelo": "cold frost mist drifts down from this weapon and snowflakes glint around it",
        "raio": "small jagged electric arcs jump along this weapon", "agua": "thin ribbons of water swirl around this weapon and droplets fall", "arcano": "violet sparkles orbit this weapon and it pulses with a soft violet glow"}
GOLPE = {"katana": "a single fast curved sword slash arc, thin sharp crescent sweeping from top to bottom, facing right, about 96x96",
         "kusa": "a long horizontal whipping sickle strike that shoots out to the right and leaves a thin spinning trail along the line, wide and short, about 128x48",
         "sai": "a quick triple stab: three thin piercing streaks thrusting to the right one after another, about 72x48",
         "nun": "a fast double circular spin of a flail, a full round ring swirl, about 88x88",
         "arco": "a magical arrow projectile flying to the right with a burning-comet style tail behind it, looping, horizontal, the arrow tip at the right end, about 64x24",
         "guerra": "a huge heavy sweeping weapon arc, thick wide crescent from top to bottom facing right that ends in a burst at the bottom, about 128x128"}
JOBS = {}
for i, (t, e) in ARMAS.items(): JOBS["viva-" + i] = (f"{VIVA[e]}. Seamless loop, 8 frames, subtle, keep the weapon fully visible and unchanged.", i)
for t, g in GOLPE.items():
    for e in EL: JOBS[f"golpe-{t}-{e}"] = (f"{g}. Made of {E[e]}. " + ("Loop of 6 frames." if t == "arco" else "Plays once, 7 frames, about 0.4 seconds, ends fully faded.") + " Rich chunky pixel art with a strong readable silhouette and elemental texture, no grey smoke clouds, no plain geometric circles. Transparent background, no character.", None)
CH = {"fogo": "a small patch of low flames burning on the ground", "gelo": "a small cluster of sharp ice crystals growing from a frosted patch of ground", "raio": "only bright yellow and white zigzag electric arcs crawling outward low over the ground from a small glowing center, thick outlined bolts, absolutely no dark patch, no soil, no scorch mark, nothing but the electricity",
      "agua": "a small shallow puddle with ripples and tiny splashes", "arcano": "a small glowing violet rune circle on the ground with rising sparkles"}
for e in EL:
    JOBS["rastro-" + e] = (f"{CH[e]}, seen from a high three-quarter top-down game view, wider than tall, about 44x34. Seamless loop, 8 frames. Transparent background.", None)
    JOBS["toque-" + e] = (f"a punchy star-shaped hit impact made of {E[e]}: chunky pieces burst outward from a bright center, about 56x56. Plays once, 6 frames, 0.35 seconds, ends fully faded. Strong outlined shapes, no smoke, no mist, no soft circles. Transparent background.", None)
def one(n):
    if os.path.exists(os.path.join(D, n + ".json")): return n, "ok"
    d, sp = JOBS[n]; body = {"description": d, "artist": "lite" if n.startswith("viva") else "pro", "name": n}
    try:
        if sp: body["sprite"] = b64(os.path.join(IC, sp + ".png"))
        r = job(post("/vfx", body)); r = r.get("last_response", r); fs = r["files"]
        fs = fs if isinstance(fs, list) else list(fs.values())
        for f in fs:
            u = f if isinstance(f, str) else f.get("url") or f.get("download_url"); nm = (f.get("name") if isinstance(f, dict) else None) or u.split("?")[0]
            x = nm.rsplit(".", 1)[-1].lower()
            if x in ("png", "json") and "normals" not in nm: open(os.path.join(D, n + "." + x), "wb").write(urllib.request.urlopen(u, timeout=120).read())
        open(os.path.join(D, n + ".meta"), "w").write(json.dumps({k: r.get(k) for k in ("canvas", "frames", "fps", "loop", "anchor", "effect_id", "message")}))
        return n, "novo", str(r.get("canvas")), r.get("frames")
    except (SystemExit, Exception) as ex: return n, "ERRO", str(ex)[:300]
if __name__ == "__main__":
    pf = sys.argv[1:]; L = [n for n in JOBS if not pf or any(n.startswith(q) for q in pf)]
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(one, L): print(*r, flush=True)
