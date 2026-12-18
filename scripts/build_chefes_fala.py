"""Falas dos chefes antes da batalha (p216.355): gera a voz monstruosa em inglês (Kokoro local + ffmpeg),
registra no manifesto e gera scripts/source/chefes-fala.js a partir do molde. Precisa de /tmp/kk (modelo Kokoro)."""
import json, os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = os.path.join(ROOT, "assets/audio/voice/voice-manifest.json"); OUT = os.path.join(ROOT, "assets/audio/voice/en")
J = json.load(open(os.path.join(ROOT, "scripts/chefes_falas.json"), encoding="utf-8"))
ONLY = sys.argv[1:]

def fnv(t):
    t = ' '.join(str(t or '').strip().split()); h = 0x811c9dc5; b = t.encode('utf-16le')
    for i in range(0, len(b), 2): h ^= b[i] | (b[i + 1] << 8); h = (h * 0x01000193) & 0xFFFFFFFF
    return f'{h:08x}'

def P(r):  # muda o tom sem mudar a duração
    return f"asetrate=24000*{r},aresample=24000,atempo={1/r:.4f}"
FIM = "acompressor=threshold=-18dB:ratio=4,loudnorm=I=-16:TP=-1.5:LRA=7,alimiter=limit=0.95"

def cadeia(j):
    c, r = j["cadeia"], j.get("r", .75)
    if c == "anubis":
        tf, td = j.get("trem", [34, .30]); eco = j.get("eco", "0.85:0.55:70|140|230:0.40|0.28|0.18")
        return (f"[0]{P(r)},highpass=f=70,asoftclip=type=tanh:threshold=0.55,tremolo=f={tf}:d={td},equalizer=f=110:t=q:w=1.2:g=7,lowpass=f=5200,asplit[m][s];"
                f"[s]{P(.5)},lowpass=f=420,volume=0.9[sub];[m][sub]amix=inputs=2:weights='1 0.8':normalize=0,aecho={eco},{FIM}")
    if c == "rainha":
        g = j.get("ghost", .70)
        return (f"[0]{P(r)},highpass=f=90,asoftclip=type=tanh:threshold=0.6,tremolo=f=7:d=0.22,asplit=3[m][g][s];"
                f"[g]{P(g)},adelay=45,lowpass=f=3000,volume=0.6,chorus=0.7:0.9:55:0.4:0.25:2[gh];"
                f"[s]{P(.5)},lowpass=f=380,volume=0.55[sub];"
                f"[m][gh][sub]amix=inputs=3:weights='1 0.7 0.7':normalize=0,aecho=0.8:0.6:90|200|340:0.45|0.32|0.2,lowpass=f=4200,{FIM}")
    if c == "dragao":
        return (f"[0]{P(r)},highpass=f=70,asoftclip=type=tanh:threshold=0.6,equalizer=f=140:t=q:w=1.2:g=5,equalizer=f=2200:t=q:w=1.5:g=2,asplit[m][s];"
                f"[s]{P(.5)},lowpass=f=400,volume=0.55[sub];"
                "anoisesrc=c=brown:a=0.5:d=25,bandpass=f=700:w=1.8,tremolo=f=0.9:d=0.9,volume=0.05[br];"
                "[m][sub][br]amix=inputs=3:weights='1 0.8 1':normalize=0:duration=first,tremolo=f=5:d=0.12,"
                "aecho=0.85:0.55:90|210|380:0.38|0.26|0.15,acompressor=threshold=-20dB:ratio=3,loudnorm=I=-16:TP=-1.5:LRA=8,alimiter=limit=0.95")
    if c == "golem":
        crep = ("anoisesrc=c=white:a=0.5:d=25,highpass=f=3000,tremolo=f=11:d=1,volume=0.035[cr];" if j.get("crepita") else "")
        mix = "[m][lo][cr]amix=inputs=3:weights='1 0.8 1':normalize=0:duration=first" if crep else "[m][lo]amix=inputs=2:weights='1 0.8':normalize=0:duration=first"
        return (f"[0]{P(r)},highpass=f=70,asoftclip=type=tanh:threshold=0.55,asplit[m][b];[b]{P(.55)},lowpass=f=500,volume=0.6[lo];{crep}"
                f"{mix},equalizer=f=220:t=q:w=1.5:g=4,equalizer=f=900:t=q:w=2:g=3,aecho=0.8:0.6:25|55|110|190:0.5|0.38|0.28|0.2,{FIM}")
    if c == "boiuna":
        return (f"[0]{P(r)},highpass=f=120,asoftclip=type=tanh:threshold=0.7,equalizer=f=7500:t=q:w=1.5:g=7,equalizer=f=250:t=q:w=1.2:g=3,asplit[m][g];"
                f"[g]{P(round(r*.78,3))},adelay=60,lowpass=f=1800,volume=0.7,aphaser=type=t:speed=0.5:decay=0.6[gh];"
                "anoisesrc=c=pink:a=0.5:d=25,bandpass=f=420:w=2,tremolo=f=9:d=0.9,volume=0.07[wt];"
                "[m][gh][wt]amix=inputs=3:weights='1 0.8 1':normalize=0:duration=first,chorus=0.6:0.9:45|60:0.4|0.32:0.25|0.4:2|1.3,"
                f"aecho=0.8:0.55:80|170|290:0.45|0.3|0.2,acompressor=threshold=-18dB:ratio=3.5,loudnorm=I=-16:TP=-1.5:LRA=7,alimiter=limit=0.95")
    if c == "observador":
        return (f"[0]asplit=4[a][b][c][d];[a]{P(.78)}[v1];[b]{P(.62)},adelay=30,volume=0.8[v2];[c]{P(.95)},adelay=70,volume=0.5,aphaser=speed=0.3[v3];"
                f"[d]{P(.5)},lowpass=f=320,volume=0.7[v4];[v1][v2][v3][v4]amix=inputs=4:normalize=0,highpass=f=60,asoftclip=type=tanh:threshold=0.7,"
                "flanger=delay=5:depth=4:speed=0.2,aecho=0.85:0.7:150|330|560|900:0.55|0.42|0.3|0.2,equalizer=f=3500:t=q:w=1.5:g=-3,"
                "acompressor=threshold=-20dB:ratio=4,loudnorm=I=-16:TP=-1.5:LRA=7,alimiter=limit=0.95")
    raise SystemExit("cadeia desconhecida " + c)

man = json.load(open(MAN, encoding="utf-8")); d = man["d"]; k = man["k"]
kk = None
def tts(key, j, f):
    global kk
    if kk is None:
        from kokoro_onnx import Kokoro; kk = Kokoro("/tmp/kk/kokoro-v1.0.onnx", "/tmp/kk/voices-v1.0.bin")
    import soundfile as sf
    a, sr = kk.create(j["en"], voice=j["voz"], speed=j["vel"], lang="en-gb" if j["voz"][0] == "b" else "en-us")
    with tempfile.TemporaryDirectory() as td:
        w = os.path.join(td, "a.wav"); sf.write(w, a, sr)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", w, "-filter_complex", cadeia(j), "-ac", "1", "-ar", "44100", "-b:a", "96k", f], check=True)
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True, check=True)
    return round(float(r.stdout.strip()), 2)

DATA = {}
for key, j in J.items():
    i = k.get(fnv(j["pt"])) or fnv(j["pt"])
    for t in (j["pt"], j["en"], j["es"]): k[fnv(t)] = i
    f = os.path.join(OUT, f"{i}.mp3"); e = d.setdefault(i, {})
    if (not ONLY or key in ONLY) and (ONLY or "en" not in e or not os.path.exists(f)):
        e["en"] = tts(key, j, f); e.pop("pt", None); print("voz", key, i, e["en"], "s")
    DATA[key] = {"pt": j["pt"], "en": j["en"], "es": j["es"], "col": j["col"]}
json.dump(man, open(MAN, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
tpl = open(os.path.join(ROOT, "scripts/chefes_fala.tpl.js"), encoding="utf-8").read()
open(os.path.join(ROOT, "scripts/source/chefes-fala.js"), "w", encoding="utf-8").write(tpl.replace("/*__DATA__*/null", json.dumps(DATA, ensure_ascii=False)))
print("ok", len(DATA), "chefes")
