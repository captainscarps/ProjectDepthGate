#!/usr/bin/env python3
"""Vozes em INGLÊS do Último Portão (dunmere-falas.js) — p216.431. Gente de Dunmere, Hrafn e a Voz: ElevenLabs (ELEVENLABS_API_KEY). Draven: Kokoro,
com a mesma voz do resto do jogo. Saída: assets/audio/voice/en/<id>.mp3 (Draven: <id>-WARRIOR.mp3) + voice-manifest.json.
Uso: python3 scripts/gravar_dunmere.py [--refazer] · depois: python3 scripts/build_asset_versions.py"""
import importlib.util, json, os, re, subprocess, sys
R0 = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R0); sys.path.insert(0, "scripts")
import gravar_dan as D; E = D.E
VOZ = {"A": ("bFrjFL4nlpeYNwNRhXxq", .55, .2), "U": ("Xb7hH8MSUJpSbSDYk0k2", .55, .15), "I": ("cgSgspJ2msm6clMCkdW9", .4, .35), "W": ("kIZ4aJ3INTGddrn5QqeQ", .4, .4), "D": ("JBFqnCBsd6RMkjVDRZzb", .5, .2), "B": ("pFZP5JQG7iQjIQuC4Bku", .5, .3), "F": ("IKne3meq5aSn9XLyUdCD", .4, .45), "E": ("TX3LPaxmHKxFdv7VOQHJ", .45, .3), "R": ("0Eut1K2uVqd2FAP2i4XV", .6, .15), "S_": ("SOYHLrjzK2X1ezoPC6cr", .4, .4), "O": ("1XSJXu98OIr2zutf3jHf", .5, .3), "G": None}
TOM = {"special": "[surprised] ", "aggression": "[urgent] ", "sadness": "[sad] ", "smile": "[warmly] ", "calm": "[calm] "}; POR = {"A": "[strong Scottish accent, old lord, stern, tired] ", "U": "[strong Scottish accent, dry, firm] ", "I": "[Scottish accent, worried mother] ", "W": "[little Scottish boy] ", "D": "[strong Scottish accent, gruff blacksmith] ", "B": "[strong Scottish accent, elderly woman] ", "F": "[strong Scottish accent, jovial, mocking] ", "E": "[slight Norse accent, nervous young man] ", "R": "[Norse accent, deep, grave, calm] ", "S_": "[Norse accent, rough, suspicious] ", "O": "[slow, hollow, menacing whisper] "}
STR = r'"((?:[^"\\]|\\.)*)"'
def falas():
    s = "".join(open(f"scripts/source/dunmere-{f}.js", encoding="utf-8").read() for f in ("falas", "missao"))
    for m in re.finditer(r'(?:(?<![\w.])|T\.)(S_|[AUIWDBFEROGHK])\(' + STR + ", " + STR + r'(?:, "(\w+)")?\)', s): yield m[1], m[4] or "talk", m[2], m[3]
def main():
    M = json.load(open(E.MAN, encoding="utf-8")); K = E.api_key(); redo = "--refazer" in sys.argv; L = list(falas()); DUB = None
    if "--lista" in sys.argv: [print(*q, sep=" | ") for q in L]; return
    save = lambda: open(E.MAN, "w", encoding="utf-8").write(json.dumps(M, ensure_ascii=False, separators=(",", ":"))); dur = lambda p: round(float(subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout), 2)
    for who, ex, pt, en in L:
        i = D.fnv(pt); d = M["d"].setdefault(i, {}); M["k"][D.fnv(pt)] = M["k"][D.fnv(en)] = i; p = os.path.join(E.VOICE, "en", i + ".mp3")
        if d.get("en") and not redo: continue
        if who in "HGK":
            if not DUB: a, sys.argv = sys.argv, sys.argv[:1]; sp = importlib.util.spec_from_file_location("dubv", "scripts/build_voice_dub.py"); DUB = importlib.util.module_from_spec(sp); sp.loader.exec_module(DUB); sys.argv = a; DUB.KOKORO = os.environ.get("KOKORO_Q8", "/tmp/kq8"); os.makedirs(DUB.KOKORO, exist_ok=True)
            for c in ("WARRIOR",): v = "hero-" + c if who == "H" else "rei" if who == "K" else "guardia"; emo = DUB.emotion_of({"voice": v, "text": en}); x, sr = DUB.phrased(lambda q, mm: DUB.synth_en_raw(q, v, emo, mm), en, v, emo); o = os.path.join(E.VOICE, "en", f"{i}-{c}.mp3"); x = DUB.fx(x, DUB.voice_cfg(v)["fx"], sr, emo, 0); DUB.save_mp3(x, sr, o); who == "H" and d.setdefault("byClass", {}).setdefault("en", {}).__setitem__(c, dur(o))
            (subprocess.run(["cp", o, p], check=True) if who == "H" else os.replace(o, p)); d["en"] = dur(p); print(who, d["en"], en, flush=True); save(); continue
        vid, est, sty = VOZ[who]; b = {"text": POR.get(who, "") + TOM.get(ex, "") + E.clean(en), "model_id": "eleven_v4", "language_code": "en", "voice_settings": {**E.SETTINGS, "stability": est, "style": sty}}
        E.save_mp3(E.req(K, "POST", f"/v1/text-to-speech/{vid}?output_format=mp3_44100_128", b, raw=True), p); r = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr; g = max(-12, min(12, -21 - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-af", f"volume={g:.2f}dB,alimiter=limit=.89:level=0", "-b:a", "128k", "-ar", "24000", "-ac", "1", p + ".mp3"], check=True); os.replace(p + ".mp3", p); d["en"] = dur(p); d["el"] = {"_": 1}; print(who, d["en"], en, flush=True); save()
    save(); print("pronto", len(L))
if __name__ == "__main__": main()
