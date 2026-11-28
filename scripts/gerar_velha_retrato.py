#!/usr/bin/env python3
"""p216.148 — retrato da Velha da Cabana (bruxa) para a faixa de diálogo, no padrão dos retratos dos NPCs
(busto em pixel art detalhado, 128×128, fundo transparente). Gemini image: referência do boneco do jogo
(scripts/art-src/velha-retrato/ref-boneco.jpg) + retratos de estilo (farias/carcereiro). Gera a expressão base e as
outras a partir dela, para o rosto ser o mesmo. Brutos em scripts/art-src/velha-retrato/; instalação:
python3 scripts/gerar_velha_retrato.py --instalar  → assets/pixel-art/npc/velha-p-<expr>.png"""
import base64, json, os, sys, time, urllib.request, urllib.error, io
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/velha-retrato")
K = next(l.split("=", 1)[1].strip().strip('"') for l in open(os.path.join(ROOT, ".env")) if l.startswith("GEMINI_API_KEY="))
MODEL = "gemini-2.5-flash-image"
def part(path, scale=1):
    im = Image.open(path).convert("RGB")
    if scale != 1: im = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
    b = io.BytesIO(); im.save(b, "PNG"); return {"inline_data": {"mime_type": "image/png", "data": base64.b64encode(b.getvalue()).decode()}}
def gen(parts, out):
    body = {"contents": [{"parts": parts}], "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "1:1"}}}
    for t in range(4):
        try:
            r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent", data=json.dumps(body).encode(), headers={"x-goog-api-key": K, "Content-Type": "application/json"})
            d = json.load(urllib.request.urlopen(r, timeout=300))
            for p in d["candidates"][0]["content"]["parts"]:
                if "inlineData" in p or "inline_data" in p: q = p.get("inlineData") or p["inline_data"]; open(out, "wb").write(base64.b64decode(q["data"])); return True
            print("sem imagem", json.dumps(d)[:300])
        except urllib.error.HTTPError as e: print("HTTP", e.code, e.read()[:300]); time.sleep(10 * (t + 1))
    return False
NPC = os.path.join(ROOT, "assets/pixel-art/npc")
STYLE = ("Pixel art character portrait for a dialogue box in a dark fantasy RPG, in EXACTLY the same art style, pixel density, "
         "outline, shading and framing as the two style reference portraits: head and shoulders bust, slightly turned three-quarter view, "
         "crisp 1-pixel dark outline, limited palette, no anti-aliasing blur, no text. Background: solid flat pure magenta #FF00FF everywhere behind the character.")
WHO = ("The character is the old woman from the sprite reference: an elderly hermit woman (the Old Woman of the Cabin, secretly a witch) "
       "wearing a deep crimson-red hood that covers her head, strands of long grey hair falling over her face, wrinkled pale peach skin, "
       "thin lips, a long nose, a white-lilac robe with a golden fur-trimmed collar and gold trim on the shoulders. Keep these exact colors.")
EXPR = {"calm": "Expression: calm, gentle, slightly tired kind old lady.",
        "talk": "Expression: talking, mouth slightly open, friendly.",
        "smile": "Expression: warm sweet grandmotherly smile, eyes squinting kindly (a bit too sweet).",
        "sadness": "Expression: sad, eyes downcast, lonely.",
        "aggression": "Expression: the witch revealed — sinister wicked grin, eyes glowing toxic green, face lit from below by sickly green light, hood shadows deeper.",
        "special": "Expression: casting a curse — mouth open shouting a spell, eyes blazing bright green, green magical glow and small green sparks around her face."}
def build(ex):
    out = os.path.join(D, f"raw-{ex}.png")
    if os.path.exists(out) and "--refazer" not in sys.argv: return
    refs = [{"text": "Sprite reference of the character (from the game):"}, part(os.path.join(D, "ref-boneco.jpg")),
            {"text": "Style reference portrait 1:"}, part(os.path.join(NPC, "farias-p-talk.png"), 4),
            {"text": "Style reference portrait 2:"}, part(os.path.join(NPC, "carcereiro-p-calm.png"), 4)]
    if ex != "calm":
        refs += [{"text": "This is the SAME character's base portrait — keep the identical face, hood, hair, clothes, framing and position; change only the facial expression (and lighting effects if asked):"}, part(os.path.join(D, "raw-calm.png"))]
    ok = gen(refs + [{"text": STYLE + " " + WHO + " " + EXPR[ex]}], out); print(ex, "ok" if ok else "FALHOU", flush=True)
def install():
    for ex in EXPR:
        f = os.path.join(D, f"raw-{ex}.png")
        if not os.path.exists(f): continue
        im = Image.open(f).convert("RGB"); W, H = im.size; px = im.load()
        # fundo magenta → transparente (tolerante), recorte do busto, 128×128 com pés da imagem no fundo
        rgba = Image.new("RGBA", im.size); q = rgba.load()
        for y in range(H):
            for x in range(W):
                r, g, b = px[x, y]; q[x, y] = (0, 0, 0, 0) if (r > 170 and b > 150 and g < 110 and abs(r - b) < 90) else (r, g, b, 255)
        bb = rgba.getbbox(); rgba = rgba.crop(bb); s = 124 / max(rgba.size)
        sm = rgba.resize((max(1, round(rgba.width * s)), max(1, round(rgba.height * s))), Image.LANCZOS)
        a = sm.getchannel("A").point(lambda v: 255 if v > 128 else 0); rgb = sm.convert("RGB").quantize(64, method=Image.Quantize.MEDIANCUT).convert("RGB")
        sm = Image.merge("RGBA", (*rgb.split(), a))
        out = Image.new("RGBA", (128, 128)); out.paste(sm, ((128 - sm.width) // 2, 128 - sm.height), sm)
        out.save(os.path.join(NPC, f"velha-p-{ex}.png")); print("instalado", ex)
if "--instalar" in sys.argv: install()
elif "--so" in sys.argv: build(sys.argv[sys.argv.index("--so") + 1])
else:
    build("calm")
    for ex in EXPR:
        if ex != "calm": build(ex)
