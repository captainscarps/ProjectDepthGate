#!/usr/bin/env python3
"""p216.149 — efeitos sonoros refeitos no ElevenLabs Sound Effects (eleven_text_to_sound_v2).
Cada chave do banco (assets/audio/sfx/sfx-bank.*) ganha N variações gravadas; as que não estão aqui continuam
com o som sintetizado antigo. Brutos: scripts/art-src/sfx-eleven/<chave>-<n>.mp3 (pula o que já existe).
Depois: python3 scripts/build_sfx_eleven.py (normaliza, recorta silêncio e remonta o banco).
Uso: python3 scripts/gerar_sfx_eleven.py [prefixo…]"""
import json, os, sys, time, urllib.request, urllib.error
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, "scripts/art-src/sfx-eleven")
K = next(l.split("=", 1)[1].strip().strip('"') for l in open(os.path.join(ROOT, ".env")) if l.startswith("ELEVENLABS_API_KEY="))
NM = " Single isolated sound effect, no music, no background ambience."
NV = " No speech, no words."
# chave: (descrição, variações, duração em s ou None, influência)
S = {
  # ── armas e impactos ─────────────────────────────────────────────────────────────
  "sword-swing": ("A fast steel sword swing whooshing through the air, sharp metallic swish", 4, .7, .6),
  "attack-miss": ("A quick empty whoosh of a weapon missing its target, light air swish", 3, .5, .6),
  "weapon-axe": ("A heavy battle axe swung hard, deep heavy whoosh with a weighty metallic edge", 3, .8, .6),
  "weapon-dagger": ("A very quick light dagger slash, short thin metallic swish", 4, .5, .6),
  "weapon-staff": ("A wooden quarterstaff swung quickly, hollow wooden whoosh", 3, .6, .6),
  "weapon-bow": ("A bow string released, arrow shot: taut string twang and fast arrow whoosh", 4, .7, .6),
  "hit": ("A weapon hitting a creature's body, meaty punchy flesh impact thud", 4, .5, .6),
  "heavy-smash": ("A massive heavy weapon smashing into the ground, deep powerful boom with debris", 3, 1.2, .6),
  "arrow-hit": ("An arrow striking and sticking into a target, short thunk", 3, .5, .6),
  "shield-block": ("A sword clanging against a metal shield, bright metallic clang block", 3, .8, .6),
  "shield-block-heavy": ("A heavy blow blocked by a big iron shield, deep loud metal clang with ring", 3, 1.0, .6),
  "dash": ("A quick dodge roll dash, fast cloth rustle and short air whoosh", 3, .5, .55),
  # ── magias e técnicas dos heróis ─────────────────────────────────────────────────
  "mage-fireball": ("A fireball spell cast and launched: magical fire whoosh and roaring flame burst", 3, 1.0, .55),
  "mage-arcane-blast": ("An arcane magic blast: bright magical energy burst with shimmering sparkle and low thump", 3, 1.0, .55),
  "mage-meteor": ("A magical meteor falling from the sky and exploding: descending fiery whistle then big fiery explosion", 2, 1.8, .55),
  "ice-bolt": ("An ice magic bolt: crystalline freezing crackle and shattering ice", 3, .9, .55),
  "archer-explosive-arrow": ("An arrow whistling through the air and exploding on impact with a fiery blast", 2, 1.5, .55),
  "archer-multishot": ("Several bow arrows shot in rapid succession, multiple quick string twangs and whooshes", 3, .9, .55),
  "warrior-whirlwind": ("A warrior spinning with a sword, repeated circular blade whooshes like a whirlwind", 2, 1.1, .55),
  "warrior-heavy-strike": ("A powerful overhead sword strike with a battle effort, heavy slash and impact", 3, .9, .55),
  "warrior-iron-skin": ("A magical protective barrier activating: metallic shimmer and deep resonant hum like armor hardening", 2, 1.0, .55),
  "rogue-smoke": ("A smoke bomb exploding: soft pop followed by a rushing hiss of thick smoke", 2, 1.0, .55),
  "rogue-shadow-step": ("A shadow teleport: quick dark magical whoosh with a ghostly reversed swell", 3, .7, .55),
  "rogue-backstab": ("A dagger stabbing into flesh from behind, quick sharp stab and squelch", 3, .6, .55),
  "rogue-fan": ("A fan of throwing knives thrown at once, multiple fast metallic whizzes", 2, .8, .55),
  "heal": ("A healing magic spell: warm gentle rising chimes and soft glowing shimmer", 2, 1.3, .55),
  "necro-bone-spear": ("A necromancer conjures a spear of bone and hurls it: dry bones cracking and a fast whoosh", 3, .9, .55),
  "necro-curse": ("A dark curse spell: ominous low whispering energy burst with an eerie echoing wail" + NV, 2, 1.2, .5),
  "necro-summon": ("Raising skeletons from the ground: earth cracking, rattling bones assembling, dark magical swell", 2, 1.5, .55),
  "shaman-roots": ("Magical roots bursting out of the ground and wrapping around: creaking wood and rustling earth", 2, 1.1, .55),
  "shaman-darts": ("A blowgun shooting poison darts, quick puffs of air and tiny whistles", 3, .6, .55),
  "shaman-hawk": ("A hawk spirit summoned: a sharp hawk screech with flapping wings and a mystical shimmer", 2, 1.2, .55),
  "druid-boar": ("A druid transforms into a wild boar: magical nature swell and an angry boar squeal and grunt", 2, 1.3, .55),
  "druid-werewolf": ("A druid transforms into a werewolf: magical swell, growl and a fierce wolf howl", 2, 1.8, .55),
  "druid-eagle": ("An eagle screeching loudly while flapping big wings, summoned by magic", 2, 1.2, .55),
  "hunter-wolf": ("A loyal wolf companion barking and growling, then a short howl", 2, 1.3, .55),
  "beast-bite": ("A wolf snapping its jaws and biting, aggressive snarl and bite", 3, .6, .55),
  "boar-charge": ("A wild boar charging and ramming, heavy grunts and hooves impact", 2, .8, .55),
  # ── heróis: dor e morte ─────────────────────────────────────────────────────────
  "hero-hurt-male": ("A young adult man grunting in pain after being hit, short painful 'ugh'" + NV, 3, .5, .6),
  "hero-hurt-female": ("A young adult woman gasping in pain after being hit, short painful 'ah'" + NV, 3, .5, .6),
  "hero-death-male": ("A warrior man's dying groan as he falls, long painful final breath" + NV, 2, 1.3, .6),
  "hero-death-female": ("A warrior woman's dying cry as she falls, painful final breath" + NV, 2, 1.3, .6),
  # ── inimigos por família: alerta, dor, morte (e ataque) ─────────────────────────
  "skeleton-alert": ("An undead skeleton rattling its bones menacingly with a hollow raspy hiss", 2, .9, .55),
  "skeleton-hurt": ("Dry bones cracking from a hit, brittle clatter", 3, .5, .55),
  "skeleton-death": ("A skeleton collapsing into a pile of clattering bones", 2, 1.0, .55),
  "skeleton-attack": ("A skeleton swinging a rusty blade with rattling bones", 2, .6, .55),
  "goblin-alert": ("A small goblin creature screeching and cackling, high-pitched nasty shriek" + NV, 2, .9, .55),
  "goblin-hurt": ("A small goblin creature squealing in pain, high-pitched yelp" + NV, 3, .5, .55),
  "goblin-death": ("A small goblin creature's dying high-pitched wail" + NV, 2, .9, .55),
  "goblin-attack": ("A small goblin creature attacking with a short nasty battle screech" + NV, 2, .5, .55),
  "orc-alert": ("A big orc warrior roaring a deep guttural battle cry" + NV, 2, 1.1, .55),
  "orc-hurt": ("A big orc grunting in pain, deep guttural grunt" + NV, 3, .5, .55),
  "orc-death": ("A big orc's deep dying roar fading out" + NV, 2, 1.3, .55),
  "orc-attack": ("A big orc swinging a heavy weapon with a deep effort grunt" + NV, 2, .6, .55),
  "troll-hurt": ("A huge troll bellowing in pain, very deep monstrous grunt" + NV, 3, .6, .55),
  "troll-death": ("A huge troll's very deep dying bellow and heavy body falling", 2, 1.6, .55),
  "troll-attack": ("A huge troll smashing with its fists, very deep grunt and heavy thud", 2, .8, .55),
  "demon-alert": ("A demon's deep distorted infernal growl with fiery crackle" + NV, 2, 1.3, .55),
  "demon-hurt": ("A demon snarling in pain, distorted deep hiss" + NV, 3, .6, .55),
  "demon-death": ("A demon's dying infernal shriek dissolving into fire", 2, 1.6, .55),
  "demon-attack": ("A demon slashing with claws, infernal growl and fiery swipe", 2, .8, .55),
  "ghost-alert": ("A ghost's eerie hollow moaning wail echoing" + NV, 2, 1.3, .5),
  "ghost-hurt": ("A ghost shrieking briefly when hit, ethereal hiss", 3, .6, .5),
  "ghost-death": ("A ghost fading away with a long ethereal dissolving wail", 2, 1.5, .5),
  "beast-alert": ("A wolf beast snarling and growling aggressively", 2, 1.0, .55),
  "beast-hurt": ("A wolf yelping in pain", 3, .5, .55),
  "beast-death": ("A wolf beast's dying whimper and collapse", 2, .9, .55),
  "frost-wolf-attack": ("A large bear roaring and swiping with claws", 2, .9, .55),
  "bigbeast-alert": ("A huge monstrous beast like a minotaur roaring loudly, bull-like bellow", 2, 1.3, .55),
  "bigbeast-hurt": ("A huge bull-like monster grunting in pain, deep snort", 3, .6, .55),
  "bigbeast-death": ("A huge bull-like monster's dying bellow and heavy fall", 2, 1.6, .55),
  "dragon-alert": ("A young dragon roaring fiercely", 2, 1.3, .55),
  "dragon-death": ("A dragon's long agonized dying roar fading out", 2, 2.5, .55),
  "dragon-bite": ("A dragon snapping its huge jaws, fierce bite and growl", 2, .7, .55),
  "dragon-fire-breath": ("A dragon breathing a stream of fire, roaring flames", 2, 1.4, .55),
  "ancient-dragon-roar": ("A gigantic ancient dragon roaring, earth-shaking massive roar with echo", 2, 2.2, .55),
  "mimic-hurt": ("A treasure chest monster grunting, wooden creak with a wet snarl", 2, .7, .55),
  "mimic-death": ("A treasure chest monster dying, wooden lid slamming and wet gurgle", 2, 1.2, .55),
  "female-alert": ("An evil witch woman hissing and cackling menacingly, female voice" + NV, 2, 1.1, .55),
  "female-hurt": ("A monstrous evil woman screaming briefly in pain, female voice" + NV, 3, .5, .55),
  "female-death": ("An evil witch woman's dying shriek fading out, female voice" + NV, 2, 1.3, .55),
  "harpy-attack": ("A harpy screeching shrilly while swooping with flapping wings, female bird-woman shriek" + NV, 2, .8, .55),
  "zombie-alert": ("A zombie groaning hungrily, wet raspy undead moan" + NV, 2, 1.2, .55),
  "zombie-hurt": ("A zombie grunting from a hit, wet raspy groan" + NV, 3, .5, .55),
  "zombie-death": ("A zombie's final gurgling groan and body collapsing", 2, 1.2, .55),
  "golem-alert": ("A stone golem awakening, deep grinding rocks and rumbling", 2, 1.2, .55),
  "golem-hurt": ("Rocks cracking and chipping from a heavy hit", 3, .5, .55),
  "golem-death": ("A stone golem crumbling apart into falling rocks and rubble", 2, 1.5, .55),
  "yeti-smash": ("A yeti roaring and smashing the ice with its fists, deep roar and icy impact", 2, 1.0, .55),
  "plant-alert": ("A cursed tree creature awakening, deep wooden creaking and groaning", 2, 1.2, .55),
  "plant-hurt": ("Wood splintering and cracking from a hit", 3, .5, .55),
  "plant-death": ("A tree creature falling apart, big wood cracking and timber crash", 2, 1.5, .55),
  "wood-attack": ("A tree creature swinging a heavy wooden branch arm, creak and whoosh", 2, .7, .55),
  "human-alert": ("A man shouting an angry battle cry, deep male voice" + NV, 2, .9, .55),
  "human-hurt": ("A man grunting in pain, deep male voice" + NV, 3, .5, .55),
  "human-death": ("A man's dying groan as he falls, male voice" + NV, 2, 1.1, .55),
  "enemy-death": ("A creature's dying groan and body falling to the ground" + NV, 3, .9, .55),
  # ── chefes ──────────────────────────────────────────────────────────────────────
  "boss-laugh-male": ("A villainous man's deep booming evil laugh echoing in a dungeon, male voice", 3, 2.2, .6),
  "boss-laugh-female": ("An evil sorceress queen's wicked cackling laugh echoing in a dungeon, female voice", 3, 2.2, .6),
  "boss-roar": ("A gigantic monster's terrifying roar echoing in a cavern", 3, 2.2, .55),
  "boss-intro": ("A dramatic boss appearance: deep cinematic boom with a dark rising swell", 2, 2.0, .55),
  "boss-death": ("A powerful boss defeated: huge dramatic explosion and dark energy dissipating", 2, 2.6, .55),
}
def sfx(text, out, dur, inf):
    body = {"text": text + NM, "model_id": "eleven_text_to_sound_v2", "prompt_influence": inf}
    if dur: body["duration_seconds"] = max(.5, dur)
    for t in range(4):
        try:
            r = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128", data=json.dumps(body).encode(), headers={"xi-api-key": K, "Content-Type": "application/json"})
            with urllib.request.urlopen(r, timeout=240) as f: open(out, "wb").write(f.read()); return True
        except urllib.error.HTTPError as e:
            msg = e.read()[:300]
            if e.code in (429, 500, 502, 503) and t < 3: time.sleep(8 * (t + 1)); continue
            raise SystemExit(f"HTTP {e.code}: {msg}")
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); n = 0
    for k, (d, nv, dur, inf) in S.items():
        if len(sys.argv) > 1 and not any(k.startswith(p) for p in sys.argv[1:]): continue
        for i in range(nv):
            f = os.path.join(OUT, f"{k}-{i}.mp3")
            if os.path.exists(f): continue
            sfx(d, f, dur, inf); n += 1; print(k, i, flush=True)
    json.dump({k: v[1] for k, v in S.items()}, open(os.path.join(OUT, "_lista.json"), "w"))
    print("gerados", n)
