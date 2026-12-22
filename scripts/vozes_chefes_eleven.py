"""Vozes dos chefes no ElevenLabs (eleven_v3): uma voz por tipo de criatura, falas em inglês (a dublagem do jogo é só EN).
Chave: ELEVENLABS_API_KEY (ambiente) — fora do repositório. Uso:
  python3 scripts/vozes_chefes_eleven.py add            # adiciona as vozes da biblioteca em "My Voices"
  python3 scripts/vozes_chefes_eleven.py gen [CHEFE..]  # gera as falas (todas, ou só os chefes citados) e atualiza manifest + chefes-fala.js
"""
import json, os, subprocess, sys, tempfile, urllib.request, urllib.error, urllib.parse, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
MAN = os.path.join(ROOT, "assets/audio/voice/voice-manifest.json"); OUT = os.path.join(ROOT, "assets/audio/voice/en")
KEY = os.environ.get("ELEVENLABS_API_KEY", "").strip() or open(os.path.expanduser("~/.depthgate-keys/.eleven")).read().strip()
API = "https://api.elevenlabs.io"

def req(method, path, body=None, raw=False):
    r = urllib.request.Request(API + path, data=json.dumps(body).encode() if body is not None else None, method=method,
                               headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    for t in range(3):
        try:
            x = urllib.request.urlopen(r, timeout=120).read()
            return x if raw else json.loads(x)
        except urllib.error.HTTPError as e:
            msg = e.read()[:300]
            if e.code in (429, 500, 502, 503) and t < 2: time.sleep(4); continue
            raise SystemExit(f"{method} {path} -> {e.code} {msg}")

# nome (busca na biblioteca) -> id da voz
LIB = {
 "dragon_king": ("Dragon King", "6OQjhhF4m5hpkVyLVCNt"), "dracon": ("Dracon - Feral", "A921zklid24OpyVy1Elb"),
 "dragon_sage": ("Ancient Sage Dragon Wizard", "HAvvFKatz0uu0Fv55Riy"), "nyx": ("Lord Nyx", "KjuWmOt9t4c5YfNrJTvn"),
 "finalboss": ("Final Boss", "d3qrd1ge6zWDvUxIeXiH"), "dante": ("Dante - Growly", "wXvR48IpOq9HACltTmt7"),
 "husk": ("Ethereal Husk", "jpUA5miJyO2ygonZPVsO"), "andrew": ("Andrew - Deep, Growly", "0Eut1K2uVqd2FAP2i4XV"),
 "pharaoh": ("Pharaoh - Deep Middle", "6cQk8ev1tWWjRhE1DpR8"), "ciju": ("Ciju - Ancient Evil", "1XSJXu98OIr2zutf3jHf"),
 "beast": ("Ancient Beast", "C6J5avpvCt5D3XfSKeaC"), "mossbeard": ("Mossbeard", "bFrjFL4nlpeYNwNRhXxq"),
 "vivien": ("Vivien - Mysterious Witch", "sssn4wp3AspuK2kvy3Ym"), "kristen": ("Kristen", "Qbw4VpyUrHEG7NigKzty"),
 "lucifer": ("Lucifer - Deep", "X2295PCUkl7636D0KoSI"), "yash": ("Yash M – Monster", "DKSYnVsGaIwlOF31S3sV"),
 "monika": ("Monika Sogam", "6aO1exAR9bDruq155LzQ"), "nora": ("Nora - Evil Halloween", "5PWbsfogbLtky5sxqtBz"),
 "moriana": ("Moriana", "ahuwlnygfGOZ2gufNQh7"), "elariel": ("Elariel X", "ksryVoNAGZT8GxWCTiVm"),
 "britney": ("Britney - Calm and Calculative", "esy0r39YPLQjOczyOib8"), "hameechie": ("Hameechie", "kIZ4aJ3INTGddrn5QqeQ"),
}
# chefe -> (voz, tag de interpretação do v3, filtro de pós-produção)
CAST = {
 "FOREST_ENT": ("mossbeard", "[slowly, ancient, rumbling]", "tree"), "FOX_WITCH": ("kristen", "[cold, seductive, menacing]", "queen"),
 "WILD_ENT": ("vivien", "[hypnotic, whispering, dangerous]", "queen"), "ANCIENT_COLOSSUS": ("husk", "[slow, grinding, stone]", "stone"),
 "RIVER_TENGU": ("yash", "[raspy, arrogant, hissing]", "raw"), "ANHANGA": ("lucifer", "[low, spectral, vengeful]", "spirit"),
 "BOIUNA": ("monika", "[sibilant, whispering, venomous]", "serpent"), "ANUBIS": ("pharaoh", "[deep, regal, ancient, solemn]", "tomb"),
 "IRON_GOLEM": ("finalboss", "[monotone, heavy, mechanical grinding]", "stone"), "FRANKY": ("yash", "[monstrous growl, lumbering, slow, guttural]", "mon:.80"),
 "MAGMA_TITAN": ("dante", "[booming, roaring, volcanic]", "mon:.84"), "PALE_DRAGON": ("dracon", "[monstrous roar, snarling, guttural, savage]", "mon:.74"),
 "DRAGON_ANCIENT": ("beast", "[colossal monstrous voice, deep guttural growl, rumbling, contemptuous]", "mon:.68"), "REAPER": ("ciju", "[whispering, cold, inevitable]", "tomb"),
 "ABYSS_GUARDIAN": ("beast", "[bestial, growling, panting]", "mon:.82"), "SEREIA_A": ("elariel", "[ethereal, hauntingly melodic, then cold]", "siren"),
 "SEREIA_B": ("britney", "[cruel, calm, predatory]", "siren"), "CASTLE_LORD": ("hameechie", "[vast, echoing, unblinking]", "eye"),
 "DG_ESMERALDA": ("nora", "[hissing, playful, predatory]", "serpent"), "DG_ABISSAL": ("moriana", "[dark, seductive, low]", "queen"),
 "DG_SAFIRA": ("dante", "[monstrous, thunderous, proud, deep growl]", "mon:.76"), "DG_DOURADO": ("beast", "[monstrous, greedy, deep guttural growl, smug]", "mon:.72"),
 "LAVA_GOLEM": ("dante", "[crackling, slow, burning]", "stone"), "FROST_WARDEN": ("finalboss", "[frozen, still, resonant]", "stone"),
 "CTHULHU": ("beast", "[abyssal, slow, vast, dreamlike]", "eye"), "BEHOLDER": ("hameechie", "[cold, watchful, echoing]", "eye"),
 "CERBERUS": ("dante", "[snarling, barking growl, hungry, bestial]", "mon:.80"), "SATYR_SISTER_1": ("vivien", "[sly, thorny, mocking]", "queen"),
 "SATYR_SISTER_2": ("moriana", "[low, horned, relentless]", "queen"),
}
FIM = "acompressor=threshold=-20dB:ratio=3,loudnorm=I=-16:TP=-1.5:LRA=9,alimiter=limit=0.95"
POS = {   # leve: o timbre vem da voz; aqui só espaço e corpo, sem robotizar
 "giant": "equalizer=f=120:t=q:w=1.3:g=3,aecho=0.8:0.5:60|140:0.25|0.15",
 "stone": "equalizer=f=160:t=q:w=1.4:g=3,aecho=0.8:0.55:35|80|150:0.3|0.2|0.12",
 "tomb": "equalizer=f=100:t=q:w=1.4:g=2,aecho=0.8:0.6:80|190:0.3|0.2",
 "tree": "equalizer=f=130:t=q:w=1.4:g=2,aecho=0.8:0.5:50|120:0.22|0.14",
 "spirit": "aecho=0.8:0.6:70|160|300:0.35|0.25|0.15",
 "serpent": "equalizer=f=6500:t=q:w=1.5:g=2,aecho=0.8:0.5:40|90:0.2|0.12",
 "queen": "aecho=0.8:0.5:60|130:0.22|0.14",
 "siren": "aecho=0.8:0.6:90|200|340:0.35|0.25|0.15",
 "eye": "aecho=0.85:0.65:110|240|420:0.4|0.28|0.18",
 "raw": "equalizer=f=140:t=q:w=1.4:g=1.5",
}
def P(r):  # baixa o tom (e o tamanho aparente da garganta) sem mudar a duração
    return f"asetrate=44100*{r},aresample=44100,atempo={1/r:.4f}"
def monstro(r):
    """voz de monstro: a voz real (já rouca) ainda mais grave, uma camada de oitava abaixo para o peso, saturação leve e eco de caverna"""
    return (f"[0]{P(r)},highpass=f=50,asoftclip=type=tanh:threshold=0.7,asplit[m][s];"
            f"[s]{P(.5)},lowpass=f=300,volume=0.7[sub];[m][sub]amix=inputs=2:weights='1 0.6':normalize=0:duration=first,"
            f"equalizer=f=110:t=q:w=1.3:g=4,equalizer=f=2500:t=q:w=1.5:g=-2,aecho=0.8:0.55:70|160:0.3|0.18,{FIM}")
def fnv(t):
    t = ' '.join(str(t or '').strip().split()); h = 0x811c9dc5; b = t.encode('utf-16le')
    for i in range(0, len(b), 2): h ^= b[i] | (b[i + 1] << 8); h = (h * 0x01000193) & 0xFFFFFFFF
    return f'{h:08x}'

def add():
    mine = {v["voice_id"]: v["name"] for v in req("GET", "/v1/voices")["voices"]}
    for k, (name, vid) in LIB.items():
        if vid in mine: print("já tenho", k); continue
        owner = None
        for pg in range(0, 3):
            q = urllib.parse.urlencode({"search": name.split(" - ")[0], "page_size": 30, "page": pg, "language": "en"})
            for v in req("GET", "/v1/shared-voices?" + q).get("voices", []):
                if v["voice_id"] == vid: owner = v["public_owner_id"]; break
            if owner: break
        if not owner: print("NÃO ACHEI", k, name); continue
        r = req("POST", f"/v1/voices/add/{owner}/{vid}", {"new_name": "DED " + name[:40]}); print("adicionada", k, r)

def gen(only):
    J = json.load(open(os.path.join(ROOT, "scripts/chefes_falas.json"), encoding="utf-8"))
    man = json.load(open(MAN, encoding="utf-8")); d, kk = man["d"], man["k"]
    for key, j in J.items():
        if only and key not in only: continue
        vk, tag, pos = CAST[key]; vid = LIB[vk][1]
        i = kk.get(fnv(j["pt"])) or fnv(j["pt"])
        for t in (j["pt"], j["en"], j["es"]): kk[fnv(t)] = i
        f = os.path.join(OUT, f"{i}.mp3")
        mp3 = req("POST", f"/v1/text-to-speech/{vid}?output_format=mp3_44100_128",
                  {"text": f"{tag} {j['en']}", "model_id": "eleven_v3", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "style": 0.35, "use_speaker_boost": True}}, raw=True)
        with tempfile.TemporaryDirectory() as td:
            raw = os.path.join(td, "a.mp3"); open(raw, "wb").write(mp3)
            if pos.startswith("mon:"): fa = ["-filter_complex", monstro(float(pos[4:]))]
            else: fa = ["-af", POS[pos] + "," + FIM]
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw] + fa + [ "-ac", "1", "-ar", "44100", "-b:a", "96k", f], check=True)
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True, check=True)
        e = d.setdefault(i, {}); e["en"] = round(float(r.stdout.strip()), 2); e.pop("pt", None)
        print("voz", key, vk, i, e["en"], "s", flush=True)
    json.dump(man, open(MAN, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    DATA = {k: {"pt": j["pt"], "en": j["en"], "es": j["es"], "col": j["col"]} for k, j in J.items()}
    tpl = open(os.path.join(ROOT, "scripts/chefes_fala.tpl.js"), encoding="utf-8").read()
    open(os.path.join(ROOT, "scripts/source/chefes-fala.js"), "w", encoding="utf-8").write(tpl.replace("/*__DATA__*/null", json.dumps(DATA, ensure_ascii=False)))
    print("ok", len(DATA), "chefes")

if __name__ == "__main__":
    c = sys.argv[1] if len(sys.argv) > 1 else ""
    add() if c == "add" else gen(sys.argv[2:]) if c == "gen" else print(__doc__)
