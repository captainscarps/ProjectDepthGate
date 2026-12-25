#!/usr/bin/env python3
"""Vozes em INGLÊS do Ziel, da Dona Yonne e do herói na fazenda (fazenda.tpl.js) e de todas as falas da Sarah (sarah.js) — p216.401.
Personagens: ElevenLabs (ELEVENLABS_API_KEY). Herói: Kokoro com a voz de cada classe (build_voice_dub.KVOICE "hero-<CLASSE>").
Saída: assets/audio/voice/en/<id>.mp3 (herói: <id>-<CLASSE>.mp3) + voice-manifest.json. Uso: python3 scripts/gravar_fazenda.py [--refazer]
Depois: python3 scripts/build_asset_versions.py"""
import importlib.util, json, os, re, subprocess, sys
R0 = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R0); sys.path.insert(0, "scripts")
import regravar_dublagem_elevenlabs as E
def fnv(t):
    h = 2166136261
    for u in memoryview(" ".join(t.split()).encode("utf-16-le")).cast("H"): h = ((h ^ u) * 16777619) & 0xffffffff
    return f"{h:08x}"
VOZ = {"ziel": ("pqHfZKP75CvOlQylNhV4", .42, .3), "esposa": ("hpp4J3VqNfWAUOO0d1Us", .45, .25), "sarah": ("cgSgspJ2msm6clMCkdW9", .45, .2)}   # Bill, Bella, Jessica: (voz, estabilidade, estilo)
TOM = {"special": "[laughs] ", "aggression": "[angry] ", "shout": "[shouting] ", "sadness": "[sad] ", "surpresa": "[surprised] ", "smug": "[playful] ", "doubt": "[curious] ", "amor": "[warmly] ", "worry": "[concerned] "}
FALA = lambda t: t.replace("Dona Yonne", "Dona Yohnee").replace("I'm Yonne", "I'm Yohnee").replace("Ziel", "Zee-ell")                          # como se pronuncia
STR = r'"((?:[^"\\]|\\.)*)"'
def falas():
    s = open("scripts/source/fazenda.tpl.js", encoding="utf-8").read(); s = s[s.index("const __fzFalas"):s.index("function __fzInit")]; z = s.index("  esposa: {")
    for m in re.finditer(r'\["(\w+)", T\(' + STR + ", " + STR + r'\)(, 1)?\]', s): yield ("hero" if m[4] else "ziel" if m.start() < z else "esposa", m[1], m[2], m[3])
    for m in re.finditer(r'sl\(' + STR + ", " + STR + ", " + STR + r', "(\w+)"\)', open("scripts/source/sarah.js", encoding="utf-8").read()): yield "sarah", m[4], m[1], m[2]
def main():
    M = json.load(open(E.MAN, encoding="utf-8")); K = E.api_key(); redo = "--refazer" in sys.argv; L = list(falas()); DUB = None
    def save(): open(E.MAN, "w", encoding="utf-8").write(json.dumps(M, ensure_ascii=False, separators=(",", ":")))
    def nivel(p):                                                           # mesmo volume das outras falas (-21 LUFS)
        r = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr; i = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]); g = max(-12, min(12, -21 - i))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-af", f"volume={g:.2f}dB,alimiter=limit=.89:level=0", "-b:a", "128k", "-ar", "24000", "-ac", "1", p + ".mp3"], check=True); os.replace(p + ".mp3", p)
    for who, ex, pt, en in L:
        i = fnv(pt); d = M["d"].setdefault(i, {}); M["k"][fnv(pt)] = M["k"][fnv(en)] = i; p = os.path.join(E.VOICE, "en", i + ".mp3")
        if who == "hero":
            if d.get("en") and not redo: continue
            if not DUB:
                a, sys.argv = sys.argv, sys.argv[:1]; sp = importlib.util.spec_from_file_location("dubv", "scripts/build_voice_dub.py"); DUB = importlib.util.module_from_spec(sp); sp.loader.exec_module(DUB); sys.argv = a; DUB.KOKORO = os.environ.get("KOKORO_Q8", "/tmp/kq8"); os.makedirs(DUB.KOKORO, exist_ok=True)
            for v in [v for v in DUB.KVOICE if v.startswith("hero-")]:
                c = v[5:]; emo = DUB.emotion_of({"voice": v, "text": en}); x, sr = DUB.phrased(lambda q, mm: DUB.synth_en_raw(q, v, emo, mm), en, v, emo); o = os.path.join(E.VOICE, "en", f"{i}-{c}.mp3"); x = DUB.fx(x, DUB.voice_cfg(v)["fx"], sr, emo, 0); DUB.save_mp3(x, sr, o)
                dur = round(float(subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", o], capture_output=True, text=True).stdout), 2); d.setdefault("byClass", {}).setdefault("en", {})[c] = dur
                if c == "WARRIOR": subprocess.run(["cp", o, p], check=True); d["en"] = dur
            print("hero", en); save(); continue
        if d.get("en") and not redo: continue
        vid, est, sty = VOZ[who]; b = {"text": TOM.get(ex, "") + FALA(E.clean(en)), "model_id": "eleven_v4", "language_code": "en", "voice_settings": {**E.SETTINGS, "stability": est, "style": sty}}
        E.save_mp3(E.req(K, "POST", f"/v1/text-to-speech/{vid}?output_format=mp3_44100_128", b, raw=True), p); nivel(p)
        d["en"] = round(float(subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout), 2); d["el"] = {"_": 1}; print(who, d["en"], en, flush=True); save()
    save(); print("pronto", len(L))
if __name__ == "__main__": main()
