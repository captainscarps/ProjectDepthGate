#!/usr/bin/env python3
"""O Lado Oculto da Floresta (p216.426): arte complementar que o jogo ainda não tinha (ocas grandes e queimadas, utensílios, móveis, raízes
corrompidas, penhasco, árvore ancestral, habitantes) e as animações da Caipora, feitas a partir da imagem enviada pelo Rafael (art-src/mata/caipora/base.png).
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_mata.py peca|gente|anim [nomes…]   → scripts/art-src/mata/"""
import os, sys, json
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64, balance
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/mata"); A = os.path.join(ROOT, "assets/pixel-art")
E = ", high top-down three-quarter RPG view, detailed 16-bit pixel art, crisp pixels, dark outline, soft light from the upper left, rich natural amazon rainforest colors, isolated game asset, no ground, no cast shadow, no text, transparent background"
V = ": every cell shows a DIFFERENT object from this list, one object per cell, centered, "
P = {  # nome: (largura, altura, descrição, referência de estilo)
 "oca-familia": (256, 224, "one large brazilian indigenous oca family hut, dome of layered dry palm thatch, woven straw walls, tall arched dark open doorway in the front center tall enough for an adult, wooden poles tied with vines", "aldeia/oca-a"),
 "oca-pequena": (168, 160, "one small round brazilian indigenous oca hut of dry palm thatch, tall arched dark open doorway in the front center tall enough for an adult", "aldeia/oca-a"),
 "maloca": (384, 288, "one very large brazilian indigenous communal maloca longhouse, wide curved roof of layered dry palm thatch, front view, big dark open doorway in the front center, geometric black and red painted wooden panels beside the door, carved posts", "aldeia/oca-a"),
 "oca-paje": (256, 256, "one tall sacred brazilian indigenous shaman oca hut, high conical palm thatch roof, red and blue macaw feathers, hanging gourds, dried herbs and painted masks around the tall dark open doorway in the front center", "aldeia/oca-a"),
 "deposito": (168, 168, "one small brazilian indigenous raised food storage hut on wooden stilts with palm thatch roof, short ladder and dark open doorway in front center, baskets under it", "aldeia/oca-a"),
 "oca-ruina": (168, 160, "one collapsed half destroyed brazilian indigenous thatch hut, broken roof, exposed bent wooden frame, scattered straw", "aldeia/oca-b"),
 "oca-queimada": (168, 160, "one burnt brazilian indigenous thatch hut, blackened charred roof with large holes showing glowing orange embers, exposed charcoal wooden frame, no flames", "aldeia/oca-b"),
 "oca-olho": (256, 224, "one large cursed brazilian indigenous thatch hut, dark greyish thatch pierced by twisted black purple roots, glowing violet cracks, tall dark open doorway in the front center", "aldeia/oca-b"),
 "ancestral": (512, 512, "one colossal ancient amazon kapok tree with enormous spreading buttress roots forming a dark hollow at the center of the trunk, wide dark green canopy, hanging vines, orange bracket mushrooms, violet glowing corrupted veins on the bark", "aldeia/nat-sumauma2"),
 "gigante": (288, 320, "one giant old amazon rainforest kapok tree, thick trunk with tall buttress roots, wide layered dense green canopy, hanging lianas and bromeliads", "aldeia/nat-sumauma0"),
 "gigante2": (256, 288, "one tall old amazon rainforest tree, thick twisted trunk with exposed roots, dense rounded dark green canopy clusters, orange bracket mushrooms, moss", "aldeia/nat-sumauma3"),
 "penhasco": (688, 384, "one wide natural rock cliff wall covered with moss, ferns and hanging vines, front view, brown grey layered boulders, a wide waterfall of clear turquoise water falling in the exact center from top to bottom with white foam at the base", None),
 "retorcida": (168, 168, "one dead twisted corrupted jungle tree, black purple gnarled bark, bare curled branches, exposed roots, a few withered dark leaves, faint violet glowing cracks", "aldeia/nat-sumauma1"),
 "raiz": (168, 120, "one gigantic exposed tree root arching over the ground, thick brown mossy bark, amazon rainforest", "aldeia/nat-sumauma1"),
 "raiz-olho": (128, 128, "one mass of twisted black purple corrupted roots growing from the ground holding a single glowing violet eye with a slit pupil in the middle", "aldeia/nat-sumauma1"),
 "entulho": (128, 80, "low pile of charred black wooden roof beams and burnt palm thatch collapsed on the ground, grey ash, a few glowing orange embers, no plants", "aldeia/nat-sumauma1"),
 "tronco": (168, 96, "one huge fallen mossy jungle log with ferns, bracket mushrooms and broken end", "aldeia/nat-sumauma1"),
 "rocha": (128, 112, "one large mossy grey brown jungle boulder formation with small ferns", "aldeia/nat-sumauma1"),
 "folhagem": (84, 84, "sheet of tropical amazon plants" + V + "monstera leaves, big fern, heliconia with red flowers, bromeliad, taro elephant ear leaves, calathea striped leaves, dense green bush, tall jungle grass clump, bird of paradise flowers", "aldeia/nat-bananeira0"),
 "flores": (64, 64, "sheet of small amazon ground plants" + V + "small fern, purple orchids, red flowers, yellow flowers, white flowers, grass tuft, curled fiddlehead fern, broad leaf sprout, pink flowers, clover patch, reeds, small vine, blue flowers, moss with sprouts, small bromeliad, dry leaves", "aldeia/nat-bananeira0"),
 "cogumelo": (48, 48, "sheet of jungle mushrooms and forest floor details" + V + "red mushrooms, orange shelf mushrooms, brown mushrooms, blue glowing mushrooms, violet glowing mushrooms, small mossy stone, twig, fallen leaf pile, seed pods, small rocks", "aldeia/nat-margem0"),
 "morta": (64, 64, "sheet of corrupted dead jungle plants" + V + "withered black purple fern, wilted plant, thorny dark vine, dead bush, purple spore mushroom, black curled leaves, violet glowing bulb plant, dry branch, rotten flower, small black roots, skeletal leaf, dark thorn bush", "aldeia/nat-margem0"),
 "utensilio": (48, 48, "sheet of brazilian indigenous village utensils" + V + "woven straw basket, basket with cassava roots, basket with acai berries, clay pot, painted marajoara clay vase, wooden bowl, gourd cuia bowl, wooden mortar and pestle, stack of clay bowls, bundle of firewood, woven tray with flour, small wooden stool, bunch of bananas, coconuts, water gourd", "aldeia/jirau"),
 "pessoal": (48, 48, "sheet of brazilian indigenous personal and ritual objects" + V + "red and blue feather headdress, maraca rattle, bow leaning, bundle of arrows, wooden carved jaguar toy, seed necklace, painted wooden mask, bamboo flute, leather drum, folded woven cloth, small carved animal idol, bone comb, broken arrow, dropped sandal, child straw doll", "aldeia/jirau"),
 "movel": (84, 84, "sheet of furniture from inside a brazilian indigenous hut" + V + "colorful hammock hanging on two wooden posts, low carved wooden bench shaped like an animal, wooden shelf with clay pots, large woven storage basket with lid, sleeping straw mat, stone hearth with clay pot, drying rack with herbs, loom with half woven cloth, large painted ceramic urn", "aldeia/rede"),
 "movel2": (84, 84, "sheet of furniture from inside a brazilian indigenous shaman hut" + V + "low wooden table with gourds and herbs, painted mask rack, large ritual drum, carved wooden totem, shelf with feathers and jars, bundle of long spears against a stand, stacked clay jars, wooden chest covered with woven cloth, bench with jaguar skin", "aldeia/rede"),
 "cerimonia": (128, 128, "one ancient mossy stone brazilian indigenous ceremonial monument with carved spirals and animal figures, small offerings at the base", "aldeia/nat-sumauma1"),
 "totem": (84, 112, "one tall carved painted wooden amazon indigenous totem pole with animal faces, feathers and vines", "aldeia/jirau"),
 "ponte": (168, 96, "one rustic bridge deck made of thick tree logs side by side tied with vines, seen from above, walkway running left to right, rope and pole handrails", "aldeia/canoa"),
 "pontev": (144, 272, "one long straight rustic amazon footbridge seen from directly above, the walkway runs vertically from the top edge to the bottom edge, deck of evenly spaced sawn horizontal wooden planks with small gaps, two parallel braided rope handrails running along the left side and the right side tied to short wooden posts, four thick carved corner posts wrapped in rope, a few green vines and tiny flowers on the posts, symmetrical", "aldeia/canoa"),
 "ponteh": (256, 144, "one long straight rustic amazon footbridge, the walkway runs horizontally from the left edge to the right edge, deck of evenly spaced sawn wooden planks laid side by side with small gaps, braided rope handrail with short wooden posts behind the deck and another one in front of the deck, four thick carved corner posts wrapped in rope, a few green vines and tiny flowers on the posts, symmetrical", "aldeia/canoa"),
 "cipo": (84, 128, "one curtain of hanging green lianas and vines with leaves, straight vertical hanging", "aldeia/nat-sumauma2"),
 "cerca": (128, 84, "one section of rustic indigenous village palisade fence made of sharpened thick wooden stakes tied with vines, front view", "aldeia/jirau"),
}
P.update({
 "gigantea": (256, 304, "one colossal ancient amazon kapok tree seen from the front, massive trunk with tall buttress roots spreading on the ground, wide canopy made of many small leaf clusters in several green tones, hanging lianas, bromeliads, very fine small pixel detail", "aldeia/nat-sumauma2"),
 "oca-mediaa": (192, 176, "one round brazilian indigenous oca hut of layered dry palm thatch with fine thin straw strands, front view, tall arched dark open doorway in the exact front center as tall as half of the hut, very fine small pixel detail", "aldeia/oca-a"),
 "oca-media": (208, 192, "one round brazilian indigenous oca hut of layered dry palm thatch, front view, tall arched dark open doorway in the exact front center as tall as half of the hut, wooden poles tied with vines", "aldeia/oca-a"),
 "oca-media2": (208, 192, "one round brazilian indigenous hut with conical straw roof and woven walls painted with red geometric patterns, front view, tall dark open doorway in the exact front center as tall as half of the hut, firewood beside it", "aldeia/oca-b"),
 "oca-fogo": (256, 224, "one large brazilian indigenous family hut half burnt, left side of the thatch roof charred black with glowing orange embers and hole, right side still standing, front view, tall dark open doorway in the exact front center", "aldeia/oca-b"),
 "gruta": (208, 176, "one cave entrance in a mossy boulder rock wall, dark round opening in the center, ferns and hanging vines", "aldeia/nat-sumauma1"),
 "arv-copa": (168, 168, "one medium amazon rainforest tree, thick straight brown trunk with small buttress roots, wide rounded layered dense green canopy, a few hanging vines", "aldeia/nat-sumauma0"),
 "arv-alta": (128, 168, "one tall slender amazon rainforest tree, straight trunk with moss, small dense dark green crown at the top, orchids on the trunk", "aldeia/nat-sumauma3"),
 "arv-escura": (168, 168, "one dense amazon rainforest tree with very dark blue green heavy foliage reaching low, thick mossy trunk", "aldeia/nat-sumauma0"),
 "arv-ipe": (168, 168, "one flowering yellow ipe tree of the amazon, brown trunk, round canopy full of bright yellow flowers mixed with green leaves", "aldeia/nat-sumauma0"),
 "arv-queimada": (128, 160, "one burnt jungle tree, charcoal black trunk and bare broken branches, tiny glowing orange embers on the bark", "aldeia/nat-sumauma1"),
 "chama": (64, 96, "one tall vigorous campfire flame, orange red outer fire with yellow core, only the fire", None),
 "parede": (168, 120, "flat front view of an interior wall inside a brazilian indigenous hut: vertical wooden poles tied with vines and woven golden straw behind, evenly lit, filling the entire image from edge to edge", None),
})
def peca(n):
    w, h, d, r = P[n]; q = {"description": d + E, "image_size": {"width": w, "height": h}, "no_background": True}
    if r: im = Image.open(f"{A}/{r}.png").convert("RGBA"); q["reference_images"] = [{"image": b64(im), "size": {"width": im.width, "height": im.height}, "usage_description": "art style reference only: pixel density, outline, shading and palette"}]
    L = images_of(job(post("/generate-image-v2", q))); os.makedirs(D, exist_ok=True); [im.save(f"{D}/{n}-{i}.png") for i, im in enumerate(L)]; return f"{n} {len(L)} {L[0].size}"
CAI = "a fierce Caipora, amazon forest guardian spirit girl with huge wild red hair, red and yellow feather headband, bone earrings and tooth necklaces, clothes made of green leaves, red body paint stripes, barefoot, holding a wooden club with leaves in her right hand"
ANIM = {  # nome: (quadros, movimento)
 "idle": (8, "stays in a low combat stance in place, breathing heavily, hair and leaf skirt swaying in the wind, free hand clawing slightly, loops seamlessly"),
 "walk": (8, "prowls forward to the right with slow heavy steps, legs alternating, club held back, hair swaying, stays centered in frame, loops seamlessly"),
 "run": (8, "sprints forward to the right very fast, legs alternating in long strides, body leaning forward, hair streaming behind, club held back, stays centered in frame, loops seamlessly"),
 "ataque": (8, "raises the wooden club high above her head with both hands, then smashes it down hard to the ground in front of her on the right, then pulls back to guard"),
 "especial": (8, "plants her feet, lifts the club and the free hand up to the sky screaming, hair rising upward, leaves swirling around her, then slams both arms down"),
 "preparo": (4, "crouches and pulls the club far back behind her with both hands, twisting the torso, loading a powerful strike"),
 "dano": (4, "is hit in the chest, head and body recoil back to the left, then recovers her stance"),
 "morte": (12, "drops the club, falls to her knees, head bowed, hair covering the face, then sits exhausted on the ground resting, eyes closed"),
 "grito": (8, "throws her head back and roars with rage, arms spread wide, hair flying wildly, then returns to the stance"),
 "giro": (8, "spins her whole body around swinging the wooden club in a wide horizontal circle, hair and leaves whirling, then returns to the stance"),
}
def anim(n):
    dst = f"{D}/caipora/{n}.png"
    if os.path.exists(dst): return n + " já existe"
    k, m = ANIM[n]; src = Image.open(f"{D}/caipora/base.png").convert("RGBA")
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": m, "frame_count": k, "no_background": True, "drift_threshold": 0, "direction": "east", "view": "side", "subject_description": CAI, "initial_pose": "wide fighting stance facing right, club raised behind her on the left"})))
    o = Image.new("RGBA", (256 * len(fr), 256)); [o.paste(f, (i * 256, 0)) for i, f in enumerate(fr)]; o.save(dst); return f"{n} {len(fr)}"
# habitantes da mata: mesmo formato dos moradores de Kagoshima (128 px, olhando para a esquerda)
EST = ", brazilian indigenous amazon villager, full body standing, three-quarter side view facing left, realistic adult proportions about six heads tall with a small head, warm brown skin, straight black hair, detailed 16-bit pixel art RPG character, crisp pixels, thin dark outline, soft light from the upper left, no ground, no shadow, no text, single character centered, transparent background"
GENTE = {
 "ubira": "a strong indigenous warrior man in his thirties, short straight black hair with a small headband of blue and yellow macaw feathers, black geometric jenipapo body paint on chest and arms, woven palm fiber skirt, seed necklace, holding a wooden spear upright",
 "jaci": "an indigenous woman in her thirties with long straight black hair, red urucum face paint, white and red seed necklaces, woven cotton top and patterned fiber skirt, carrying a woven basket",
 "potira": "an old thin indigenous grandmother with long grey hair, wrinkled kind face, red cotton wrap dress with geometric pattern, bead necklaces, leaning on a wooden staff",
 "taina": "a small indigenous girl child with black fringe hair, a red flower behind the ear, simple woven cotton dress, seed bracelets, child proportions",
 "cauã": "a lean young indigenous fisherman man, black bowl cut hair, bare chest with red paint lines, brown woven fiber shorts, holding a wooden paddle",
}
GENTE["caua"] = GENTE.pop("cauã")
MOV = {"ubira": ("marches forward holding the spear upright", "stands guard holding the spear, breathing, blinks once", "talks seriously, nodding, free hand gesturing"), "jaci": ("walks forward carrying the basket", "stands holding the basket, breathing, looks around", "talks gently, nodding, holding the basket"), "potira": ("walks forward very slowly leaning on the staff", "stands leaning on the staff, breathing, trembling slightly", "talks kindly, nodding, one hand raised"), "taina": ("runs forward with little steps", "stands swaying side to side, hands behind the back", "talks excitedly, waving both hands"), "caua": ("walks forward relaxed with the paddle on the shoulder", "stands relaxed with the paddle, looks around", "talks with a relaxed hand gesture")}
def gsalva(n, pre, L): os.makedirs(f"{D}/{n}", exist_ok=True); [im.save(f"{D}/{n}/{pre}-{i}.png") for i, im in enumerate(L)]; return f"{n} {pre} {len(L)}"
def conceito(n): return gsalva(n, "opcoes", images_of(job(post("/generate-image-v2", {"description": GENTE[n] + EST, "image_size": {"width": 128, "height": 128}, "no_background": True}))))
def escolha(n):
    try: return json.load(open(f"{D}/escolhas.json")).get(n, 0)
    except Exception: return 0
def rosto(n):
    ref = Image.open(f"{D}/{n}/opcoes-{escolha(n)}.png").convert("RGBA"); est = Image.open(f"{A}/npc/ziel-p-talk.png").convert("RGBA")
    return gsalva(n, "rosto", images_of(job(post("/generate-image-v2", {"description": "dialogue portrait bust, head and shoulders, of " + GENTE[n] + ", brazilian indigenous, face seen from the front slightly turned, calm expression looking at the viewer, detailed painterly pixel art RPG dialogue portrait, crisp pixels, dark outline, no frame, no text, transparent background, shoulders touching the bottom edge", "image_size": {"width": 128, "height": 128}, "no_background": True,
        "reference_images": [{"image": b64(ref), "size": {"width": 128, "height": 128}, "usage_description": "the same character: same face, hair and clothes"}, {"image": b64(est), "size": {"width": est.width, "height": est.height}, "usage_description": "art style reference only: portrait framing, pixel density and shading"}]}))))
def ganim(q):
    n, k = q; dst = f"{D}/{n}/{('walk', 'idle', 'talk')[k]}.png"
    if os.path.exists(dst): return f"{n} {k} já existe"
    src = Image.open(f"{D}/{n}/opcoes-{escolha(n)}.png").convert("RGBA"); fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": MOV[n][k] + ", loops seamlessly", "frame_count": 8, "no_background": True, "drift_threshold": 0, "direction": "west", "view": "side", "subject_description": GENTE[n], "initial_pose": "standing, side view facing left"})))
    o = Image.new("RGBA", (128 * len(fr), 128)); [o.paste(f, (i * 128, 0)) for i, f in enumerate(fr)]; o.save(dst); return f"{n} {k} {len(fr)}"
CARA = {"possessa": "her eyes glow bright violet without pupils, thin glowing violet cracks spread on her cheeks and forehead, enraged expression, everything else identical", "calma": "calm serious expression, closed mouth, clear brown eyes, everything else identical", "sorriso": "gentle warm smile, soft brown eyes, everything else identical", "triste": "sad tired expression, eyes looking down, a tear, closed mouth, everything else identical"}
def cara(n):
    src = Image.open(f"{D}/caipora/rosto-base.png").convert("RGBA"); L = images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(src), "width": 128, "height": 128}], "image_size": {"width": 128, "height": 128}, "seed": 5, "no_background": True, "description": CARA[n]})))
    L[0].save(f"{D}/caipora/rosto-{n}.png"); return f"cara {n} {len(L)}"
def mov(n):                                                                     # chama e cachoeira em movimento, a partir da peça já desenhada
    if n == "chama": src, w, h, t, a = Image.open(f"{D}/chama-0.png").convert("RGBA"), 0, 0, "the fire burns and flickers upward continuously, flame tongues rising and splitting, loops seamlessly", "one vigorous fire flame"
    else: im = Image.open(f"{D}/penhasco-0.png").convert("RGBA"); src, t, a = im.crop((216, 128, 472, 384)), "the waterfall water streams down continuously and fast, white foam boiling at the base, rocks stay completely still, loops seamlessly", "a waterfall between mossy rocks"
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": t, "frame_count": 8, "no_background": True, "drift_threshold": 0, "direction": "south", "view": "low top-down", "subject_description": a, "initial_pose": "static"})))
    o = Image.new("RGBA", (src.width * len(fr), src.height)); [o.paste(f, (i * src.width, 0)) for i, f in enumerate(fr)]; o.save(f"{D}/mov-{n}.png"); return f"mov {n} {len(fr)}"
def seg(f, q):
    try: return f(q)
    except BaseException as e: return f"{q} ERRO {str(e)[:260]}"
if __name__ == "__main__":
    st, L = sys.argv[1], sys.argv[2:]
    F, T = {"peca": (peca, L or [n for n in P if not os.path.exists(f"{D}/{n}-0.png")]), "anim": (anim, L or list(ANIM)), "conceito": (conceito, L or list(GENTE)), "mov": (mov, L or ["chama", "cachoeira"]), "cara": (cara, L or list(CARA)), "rosto": (rosto, L or list(GENTE)), "ganim": (ganim, [(n, k) for n in (L or GENTE) for k in range(3)])}[st]
    with ThreadPoolExecutor(int(os.environ.get("N", 5))) as ex: [print(r, flush=True) for r in ex.map(lambda q: seg(F, q), T)]
    print("saldo", balance()["subscription"]["generations"])
