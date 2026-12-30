#!/usr/bin/env python3
"""Vozes em INGLÊS do Lado Oculto da Floresta (mata-missao.js) — p216.426. Moradores, Pajé, Caipora e o Observador: ElevenLabs (ELEVENLABS_API_KEY). Araí: Kokoro,
com a mesma voz do resto do jogo. Saída: assets/audio/voice/en/<id>.mp3 (Araí: <id>-SHAMAN.mp3) + voice-manifest.json.
Uso: python3 scripts/gravar_mata.py [--refazer] · depois: python3 scripts/build_asset_versions.py"""
import importlib.util, json, os, re, subprocess, sys
R0 = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R0); sys.path.insert(0, "scripts")
import gravar_dan as D; E = D.E
VOZ = {"P": ("pqHfZKP75CvOlQylNhV4", .5, .25), "U": ("nPczCjzI2devNBz1zQrb", .5, .2), "J": ("XrExE9yKIg1WjnnlVkGX", .5, .2), "V": ("pFZP5JQG7iQjIQuC4Bku", .5, .25), "M": ("cgSgspJ2msm6clMCkdW9", .4, .4), "C": ("TX3LPaxmHKxFdv7VOQHJ", .5, .25), "K": ("sssn4wp3AspuK2kvy3Ym", .4, .4), "O": ("1XSJXu98OIr2zutf3jHf", .5, .3)}
TOM = {"special": "[surprised] ", "aggression": "[urgent] ", "sadness": "[sad] ", "smile": "[warmly] ", "calm": "[calm] "}; POR = {"P": "[wise old man, slow] ", "V": "[elderly woman] ", "M": "[little girl] ", "O": "[slow, amused, menacing] "}
STR = r'"((?:[^"\\]|\\.)*)"'
def falas():
    s = open("scripts/source/mata-missao.js", encoding="utf-8").read()
    for m in re.finditer(r'(?:(?<![\w.])|T\.)([PUJVMCKOH])\(' + STR + ", " + STR + r'(?:, "(\w+)")?\)', s): yield m[1], m[4] or "talk", m[2], m[3]
def main():
    M = json.load(open(E.MAN, encoding="utf-8")); K = E.api_key(); redo = "--refazer" in sys.argv; L = list(falas()); DUB = None
    if "--lista" in sys.argv: [print(*q, sep=" | ") for q in L]; return
    save = lambda: open(E.MAN, "w", encoding="utf-8").write(json.dumps(M, ensure_ascii=False, separators=(",", ":"))); dur = lambda p: round(float(subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout), 2)
    for who, ex, pt, en in L:
        i = D.fnv(pt); d = M["d"].setdefault(i, {}); M["k"][D.fnv(pt)] = M["k"][D.fnv(en)] = i; p = os.path.join(E.VOICE, "en", i + ".mp3")
        if d.get("en") and not redo: continue
        if who == "H":
            if not DUB: a, sys.argv = sys.argv, sys.argv[:1]; sp = importlib.util.spec_from_file_location("dubv", "scripts/build_voice_dub.py"); DUB = importlib.util.module_from_spec(sp); sp.loader.exec_module(DUB); sys.argv = a; DUB.KOKORO = os.environ.get("KOKORO_Q8", "/tmp/kq8"); os.makedirs(DUB.KOKORO, exist_ok=True)
            for c in ("SHAMAN",): v = "hero-" + c; emo = DUB.emotion_of({"voice": v, "text": en}); x, sr = DUB.phrased(lambda q, mm: DUB.synth_en_raw(q, v, emo, mm), en, v, emo); o = os.path.join(E.VOICE, "en", f"{i}-{c}.mp3"); x = DUB.fx(x, DUB.voice_cfg(v)["fx"], sr, emo, 0); DUB.save_mp3(x, sr, o); d.setdefault("byClass", {}).setdefault("en", {})[c] = dur(o)
            subprocess.run(["cp", o, p], check=True); d["en"] = dur(p); print(who, d["en"], en, flush=True); save(); continue
        vid, est, sty = VOZ[who]; b = {"text": ("[cold, hollow whisper] " if who == "K" and ex == "special" else POR.get(who, "") or TOM.get(ex, "")) + E.clean(en), "model_id": "eleven_v4", "language_code": "en", "voice_settings": {**E.SETTINGS, "stability": est, "style": sty}}
        E.save_mp3(E.req(K, "POST", f"/v1/text-to-speech/{vid}?output_format=mp3_44100_128", b, raw=True), p); r = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr; g = max(-12, min(12, -21 - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-af", f"volume={g:.2f}dB,alimiter=limit=.89:level=0", "-b:a", "128k", "-ar", "24000", "-ac", "1", p + ".mp3"], check=True); os.replace(p + ".mp3", p); d["en"] = dur(p); d["el"] = {"_": 1}; print(who, d["en"], en, flush=True); save()
    save(); print("pronto", len(L))
if __name__ == "__main__": main()
