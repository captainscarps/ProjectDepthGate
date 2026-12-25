#!/usr/bin/env python3
"""Vozes em INGLÊS do Dan e do herói na missão da Industrial City (industrial-dan.js) — p216.404.
Personagens: ElevenLabs (ELEVENLABS_API_KEY). Herói: Kokoro com a voz de cada classe (build_voice_dub.KVOICE "hero-<CLASSE>").
Saída: assets/audio/voice/en/<id>.mp3 (herói: <id>-<CLASSE>.mp3) + voice-manifest.json. Uso: python3 scripts/gravar_dan.py [--refazer]
Depois: python3 scripts/build_asset_versions.py"""
import importlib.util, json, os, re, subprocess, sys
R0 = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R0); sys.path.insert(0, "scripts")
import regravar_dublagem_elevenlabs as E
def fnv(t):
    h = 2166136261
    for u in memoryview(" ".join(t.split()).encode("utf-16-le")).cast("H"): h = ((h ^ u) * 16777619) & 0xffffffff
    return f"{h:08x}"
VOZ = {"dan": ("iP95p4xoKVk53GoZ742B", .42, .3)}   # Chris: grave, simples, bem-humorado
TOM = {"special": "[surprised] ", "aggression": "[shouting] ", "sadness": "[sad] ", "smile": "[warmly] ", "wink": "[playful] "}
FALA = lambda t: t
STR = r'"((?:[^"\\]|\\.)*)"'
def falas():
    s = open("scripts/source/industrial-dan.js", encoding="utf-8").read(); s = s[s.index("const __danT"):s.index("const __danDiz")]
    for m in re.finditer(r'D\(L\(' + STR + ", " + STR + r'\)(?:, "(\w+)")?\)|H\(' + STR + ", " + STR + r'\)', s): yield ("hero", "talk", m[4], m[5]) if m[4] else ("dan", m[3] or "talk", m[1], m[2])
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
