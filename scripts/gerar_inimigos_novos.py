"""Goblins, orcs, golens, harpia, ciclope (p216.190) troll (p216.193) inimigos da neve (p216.194) criados do zero, e versões da Amazônia (p216.195) — PixelLab animate-pixminimax em 128 px, movimentos completos.
Fonte: scripts/art-src/inimigos-novos/<inimigo>/src.png (perfil olhando para a ESQUERDA: desenho novo feito com
generate-image-v2, sem referência).
Saída: scripts/art-src/inimigos-novos/<inimigo>/<anim>.png (tiras 128×128). Montagem: scripts/build_inimigos_novos.py.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_inimigos_novos.py <inimigo> [anim…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 128
E = {
 "mk3e-goblin": ("a small mean green goblin warrior with big pointed ears, yellow eyes, patched leather armour and a rusty short sword",
   {"walk": "scurrying forward with quick sneaky steps, legs stepping one after the other, the sword held low, ears bouncing",
    "idle": "standing in place hunched and twitchy, looking around, ears flicking, tapping the rusty sword",
    "attack": "jumps forward and slashes the rusty sword in a fast downward arc, then hops back into the crouch"}),
 "mk3e-goblin-archer": ("a small green goblin slinger with big pointed ears, a brown leather hood and a leather sling",
   {"walk": "scurrying forward with quick sneaky steps, legs stepping one after the other, the sling dangling from one hand",
    "idle": "crouching in place, slowly swinging the empty sling, ears flicking, looking around",
    "attack": "loads a stone, whirls the sling quickly over the head, then whips the arm forward releasing the stone, then crouches again"}),
 "mk3e-goblin-assassin": ("an elite goblin assassin with dark green skin, a black hooded cloak, a red scarf over the mouth and two curved daggers",
   {"walk": "sneaking forward fast in a low crouch, legs stepping one after the other, the black cloak flowing, daggers held ready",
    "idle": "crouching in a ready stance, spinning a dagger in the fingers, the cloak and red scarf fluttering",
    "attack": "dashes forward and strikes with both daggers in a quick crossing double slash, then leaps back into the crouch"}),
 "mk3e-frost-goblin": ("a small frost goblin with pale blue skin, big pointed ears, white fur pelts and boots and an ice crystal dagger",
   {"walk": "scurrying forward with quick steps, legs stepping one after the other, fur pelts bouncing, frosty breath puffing",
    "idle": "standing in place shivering and hunched, puffing frosty breath, tapping the ice dagger",
    "attack": "jumps forward and stabs with the ice crystal dagger in a quick lunge, then hops back"}),
 "mk3e-frost-goblin-archer": ("a small frost goblin slinger with pale blue skin, a white fur hood and a leather sling with a glowing ice shard",
   {"walk": "scurrying forward with quick steps, legs stepping one after the other, the sling dangling, fur hood bouncing",
    "idle": "crouching in place, slowly swinging the sling with the glowing ice shard, frosty breath puffing",
    "attack": "whirls the sling quickly over the head, then whips the arm forward hurling the glowing ice shard, then crouches again"}),
 "mk3e-orc": ("a muscular green orc grunt with big tusks, a black topknot, leather straps, an iron shoulder pad and a heavy iron axe",
   {"walk": "marching forward with heavy confident strides, legs stepping one after the other, the axe held in both hands, shoulders rolling",
    "idle": "standing in place breathing heavily, gripping the axe, snarling, shoulders rising and falling",
    "attack": "raises the heavy axe high over the head, then chops it down hard in front of him, then lifts it back"}),
 "mk3e-orc-warrior": ("a huge armoured orc warrior with dark green skin, tusks, a horned iron helmet, dark iron plate armour, a jagged cleaver sword and a round spiked shield",
   {"walk": "marching forward heavily behind the round shield, armoured legs stepping one after the other, the cleaver ready",
    "idle": "standing in a guard stance behind the spiked shield, breathing heavily, the cleaver resting on the shoulder",
    "attack": "steps forward and swings the jagged cleaver in a wide horizontal slash, then raises the shield again"}),
 "mk3e-orc-brute": ("a stone golem made of mossy grey boulders with a glowing blue rune on the chest, glowing blue eyes and huge rock fists",
   {"walk": "lumbering forward with slow heavy stomping steps, stone legs stepping one after the other, huge arms swinging, small pebbles falling",
    "idle": "standing in place, boulder shoulders slowly rising and falling, the blue rune pulsing, eyes glowing",
    "attack": "raises both huge rock fists together over the head, then smashes them down onto the ground, then straightens up"}),
 "mk3e-fire-elemental": ("a magma golem with a body of black cooling lava rock, bright molten orange cracks, flames rising from the shoulders and head and glowing molten fists",
   {"walk": "stomping forward with heavy steps, legs stepping one after the other, flames on the shoulders and head flickering, molten cracks glowing",
    "idle": "standing in place, flames flickering on the head and shoulders, molten cracks pulsing brighter and dimmer, fists smouldering",
    "attack": "pulls a molten fist back gathering a ball of fire, then hurls the fireball forward with a throwing motion, then settles"}),
 "mk3e-ice-elemental": ("a crystal ice golem of jagged translucent light-blue ice crystals with a glowing cyan core in the chest and sharp crystal shards on the shoulders",
   {"walk": "striding forward with stiff heavy steps, crystal legs stepping one after the other, the cyan core glowing, frost sparkles falling",
    "idle": "standing in place, the cyan core pulsing, ice crystals shimmering, frost mist drifting",
    "attack": "raises a crystal arm, the core flares bright, then thrusts the arm forward launching a sharp ice shard, then settles"}),
 "mk3e-harpy": ("a fierce harpy, a woman with wild red hair, large brown and grey feathered wings for arms and bird legs with sharp talons, flying",
   {"walk": "flying forward, the big feathered wings flapping fully up and down in a smooth loop, red hair streaming, talons tucked",
    "idle": "hovering in place flapping the feathered wings steadily up and down, bobbing in the air, hair blowing",
    "attack": "rears back in the air, then beats the wings forward hard flinging sharp feathers ahead, then hovers again",
    "death": "is struck, the wings stop flapping, she tumbles and falls to the ground in a heap of feathers and lies still"}),
 "mk3e-frost-wolf": ("a huge fierce glacial bear on four legs with thick frosty white and pale blue fur, sharp icicles along its back and glowing pale blue eyes",
   {"walk": "walking forward on four legs with heavy padding steps, the legs moving in a natural bear gait one after the other, shoulders rolling, head low",
    "idle": "standing on four legs breathing heavily with frosty breath, sniffing the air, swaying the head, icicles glinting",
    "attack": "a quick bite attack in profile: the bear keeps all four paws on the ground and its head pointing left, opens its jaws wide, snaps its head forward to the left biting, then pulls the head back"}),
 "mk3e-yeti": ("a huge shaggy white yeti with long thick fur, a pale blue-grey face with fangs and very long powerful arms with dark blue hands",
   {"walk": "lumbering forward with heavy stomping steps, legs stepping one after the other, the long arms swinging and knuckles brushing the snow, fur bouncing",
    "idle": "standing in place breathing heavily, beating its chest once, shaggy fur swaying, frosty breath puffing",
    "attack": "raises both long arms high, then hammers them down together onto the ground in front of it, then straightens up roaring"}),
 "mk3e-frost-demon": ("a hulking frost brute giant with pale blue skin, ice armour shards on the shoulders and forearms, curled ram horns, an icicle beard and enormous icy fists",
   {"walk": "stomping forward with slow heavy steps, legs stepping one after the other, huge icy fists swinging, ice shards rattling",
    "idle": "standing in place breathing out cold mist, massive shoulders rising and falling, clenching the icy fists",
    "attack": "winds an enormous icy fist far back, then throws a crushing punch forward shattering frost, then pulls back"}),
 "mk3e-wyrmling-frost": ("a young ice dragon on four legs with pale blue and white scales, small white wings, a frosty crest of ice spikes and glowing cyan eyes",
   {"walk": "walking forward on four legs with quick light steps, the legs moving one after the other, tail swaying, small wings twitching",
    "idle": "standing on four legs, breathing out wisps of cold mist, tail swishing, wings flexing, head tilting curiously",
    "attack": "rears the head back, then thrusts it forward breathing a short cone of icy frost from the mouth, then closes the jaws"}),
 "mk3e-goblin-ama": ("a small green goblin warrior wearing Amazon indigenous-inspired attire: a macaw feather headdress, red and black geometric body paint, a woven palm-fiber skirt and a seed necklace, holding a short wooden spear with a stone tip",
   {"walk": "scurrying forward with quick light steps, legs stepping one after the other, the spear held low, feathers of the headdress bouncing",
    "idle": "crouching in place alert, looking around, ears flicking, the headdress feathers swaying, gripping the spear",
    "attack": "leaps forward and thrusts the stone-tipped spear in a quick jab, then hops back into the crouch"}),
 "mk3e-goblin-archer-ama": ("a small green goblin hunter wearing Amazon indigenous-inspired attire: a macaw feather headdress, red and black geometric body paint, a woven palm-fiber skirt and a seed necklace, holding a long wooden blowgun",
   {"walk": "sneaking forward with quick light steps, legs stepping one after the other, the long blowgun held along the body",
    "idle": "crouching in place, peering around, the headdress feathers swaying, the blowgun resting on the shoulder",
    "attack": "raises the long blowgun to the mouth, aims forward, puffs the cheeks and blows a dart out of the tube, then lowers it"}),
 "mk3e-goblin-assassin-ama": ("an elite dark green goblin stalker with black stripes painted across the face and body, a headband of black and red feathers, a woven palm-fiber skirt and two bone knives",
   {"walk": "stalking forward fast in a low crouch, legs stepping one after the other, bone knives held ready",
    "idle": "crouching in a ready stance like a jaguar, swaying slightly, spinning a bone knife in the fingers",
    "attack": "pounces forward and strikes with both bone knives in a quick crossing slash, then leaps back into the crouch"}),
 "mk3e-troll-ama": ("a huge hunched grey-green troll with tusks wearing Amazon indigenous-inspired attire: a macaw feather headdress, red and black geometric body paint, a woven palm-fiber skirt and a seed necklace, dragging a big carved hardwood war club",
   {"walk": "lumbering forward hunched over with heavy slow steps, legs stepping one after the other, the carved war club dragging, feathers bouncing",
    "idle": "standing hunched in place breathing heavily, shoulders rising and falling, the headdress feathers swaying",
    "attack": "stays in side view facing left the whole time, never turning its back: raises the carved war club high in front of him with both hands, then smashes it down onto the ground to the left, then drags it back"}),
 "mk3e-orc-warrior-ama": ("a huge muscular green orc warrior with tusks wearing Amazon indigenous-inspired attire: a macaw feather headdress, red and black geometric body paint, a woven palm-fiber skirt and a seed necklace, a round woven fiber shield and a heavy carved hardwood war club",
   {"walk": "marching forward heavily behind the round woven shield, legs stepping one after the other, the war club ready, feathers bouncing",
    "idle": "standing in a guard stance behind the woven shield, breathing heavily, the war club resting on the shoulder",
    "attack": "stays in side view facing left: steps forward and swings the carved war club in a wide horizontal blow, then raises the shield again"}),
 "hunter-hound-ama": ("a lean fierce jungle hunting dog with dark brown fur, black geometric paint stripes and a woven collar with seeds and red macaw feathers",
   {"walk": "running forward on four legs in a smooth looping trot, legs moving in a natural dog gait, tail up, ears forward",
    "idle": "standing on four legs alert, panting, ears twitching, tail wagging slowly, sniffing the air",
    "attack": "stays in side view facing left: crouches, then lunges forward biting with snapping jaws, then lands back on four legs",
    "death": "yelps, collapses onto its side on the ground and lies still"}),
 "mk3e-troll": ("a huge hunched cave troll with mossy grey-green warty skin, a long crooked nose, lower tusks, long arms dragging a heavy tree-trunk club, a ragged loincloth and moss on the shoulders",
   {"walk": "lumbering forward hunched over with heavy slow steps, legs stepping one after the other, the long arms swinging, the tree-trunk club dragging on the ground",
    "idle": "standing hunched in place breathing heavily, the big belly and shoulders rising and falling, sniffing the air, scratching with the free hand",
    "attack": "stays in side view facing left the whole time, never turning its back: raises the tree-trunk club high in front of him with both hands, then smashes it down onto the ground to the left with great force, then drags it back"}),
 "mk3e-cyclops": ("a giant one-eyed cyclops with grey-green skin, a single huge eye, a bald head with a small horn, a fur loincloth and a big spiked wooden club",
   {"walk": "lumbering forward with huge heavy steps, legs stepping one after the other, the spiked club swinging, the big belly bouncing",
    "idle": "standing in place breathing heavily, the single eye blinking and looking around, tapping the club on the palm",
    "attack": "lifts the spiked club high over the head with both hands, then smashes it down onto the ground with great force, then lifts it back"}),
}
COMMON = {"hurt": ("flinches back from a heavy hit, head jerking back, then recovers to the standing pose", 4),
          "death": ("collapses and dies: staggers, falls down to the ground and lies still", 8)}
N = {"walk": 8, "idle": 8, "attack": 8}
k = sys.argv[1]; want = sys.argv[2:]; S = os.path.join(ROOT, "scripts/art-src/inimigos-novos", k)
subj, jobs = E[k]; src = Image.open(os.path.join(S, "src.png")).convert("RGBA")
allj = {a: (d, N[a]) for a, d in jobs.items() if a in N}
for a in ("hurt", "death"): allj[a] = (jobs[a], COMMON[a][1]) if a in jobs else COMMON[a]
for name, (desc, n) in allj.items():
    if want and name not in want: continue
    dst = os.path.join(S, name + ".png")
    if os.path.exists(dst): continue
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": desc, "frame_count": n, "no_background": True,
         "drift_threshold": 0, "direction": "west", "subject_description": subj, "initial_pose": "side view facing left"})))
    st = Image.new("RGBA", (F * len(fr), F))
    for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
    st.save(dst); print(k, name, len(fr), flush=True)
