#!/usr/bin/env python3
"""O Último Portão (p216.431): arte que os três pacotes comprados não trazem — construções monumentais, barcos longos em escala real, gente de Dunmere,
os Corvos de Ferro e o Jarl Hrafn. As construções usam recortes do pacote "Medieval Siege Castle" (2048 px, escala 1:1 com o herói) como referência de estilo.
Uso: PIXELLAB_API_KEY=... DUN_PACK=/pasta python3 scripts/gerar_dunmere.py peca|conceito|rosto|rot|anim [nomes…]   → scripts/art-src/dunmere/"""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64, balance
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "scripts/art-src/dunmere"); A = os.path.join(ROOT, "assets/pixel-art"); PK = os.environ.get("DUN_PACK", "/tmp/dun")
E = ", straight front view, high top-down three-quarter RPG view, detailed 16-bit pixel art, crisp pixels, thin dark outline, soft light from the upper left, muted cold greys browns and dark greens, medieval Scotland 14th century, isolated game asset, no ground, no cast shadow, no text, transparent background"
R = {"muro": ("siege/2048-tile-B-01.png", 256, 0, 256, 256), "portao": ("siege/2048-tile-B-01.png", 512, 256, 512, 256), "casa": ("siege/2048-tile-B-01.png", 0, 1280, 640, 256), "torre": ("siege/2048-tile-B-01.png", 0, 512, 512, 256), "forno": ("siege/2048-tile-B-01.png", 1664, 1152, 384, 128), "tenda": ("siege/2048-tile-B-05.png", 0, 0, 768, 256), "barco": ("viking/2 (1).png", 0, 96, 280, 100), "pedra": ("siege/2048-tile-B-05.png", 0, 1280, 768, 256), "movel": ("viking/5 (1).png", 0, 0, 384, 384), "runa": ("viking/3 (1).png", 0, 144, 288, 48), "arv": ("siege/2048-tile-B-01.png", 1536, 1664, 512, 256)}
P = {  # nome: (largura, altura, descrição, referência)
 "portaria": (624, 416, "one monumental medieval stone gatehouse of a scottish fortress, two massive square towers with battlements on both sides, one single very wide and tall central pointed stone archway that is completely open and empty showing only transparent background through it, thick carved arch stones with faint old celtic runes, wooden hoarding gallery above the arch, weathered grey stone blocks with moss at the base, symmetrical", "portao"),
 "torre": (448, 512, "one old massive square scottish keep tower house, five floors tall, thick weathered dark grey stone blocks older than the rest of the castle, narrow arrow slit windows, battlements and corner turrets with slate roofs, short stone stair leading to one small dark open arched doorway in the bottom center, ivy and moss, a worn silver and dark green heraldic banner hanging above the door", "torre"),
 "farol": (256, 480, "one tall round medieval stone lighthouse beacon tower on a rocky base, narrow windows, wooden balcony around the top, open stone lantern room with a big unlit iron fire basket under a small slate cone roof, one small dark open arched doorway in the bottom center", "torre"),
 "taverna": (448, 352, "one large cozy medieval tavern building, ground floor of grey stone, upper floor of half timber and cream plaster, wide mossy green shingle roof with a front gable and a stone chimney, one dark open arched doorway in the bottom center with a short stone step, two small windows with warm light, a hanging wooden sign shaped like a horn mug", "casa"),
 "forja": (416, 288, "one medieval blacksmith workshop building, stone walls, wide slate roof with a big smoking stone chimney, large open wooden front porch showing a glowing brick furnace inside at the left, one dark open doorway at the right side of the front, hanging iron tools and horseshoes on the wall", "casa"),
 "drakkar": (624, 384, "one long narrow viking longship seen from the side, bow pointing left with a carved raven head, black sail furled on a tall mast with ropes, row of round black and iron shields along the hull, many oars, low dark wooden hull with overlapping planks, very long slender proportions", "barco"),
 "drakkarq": (624, 384, "the burnt wreck of one long narrow viking longship seen from the side, bow pointing left, charred black hull with glowing orange embers and holes, broken burnt mast, torn burnt sail remains, burnt shields, no flames, very long slender proportions", "barco"),
 "tendajarl": (384, 320, "one large viking war chief tent, dark black and rust red canvas over carved wooden poles crossing at the top with raven heads, raven banner, fur draped at the entrance, one dark open entrance in the bottom center, iron braziers unlit beside it", "tenda"),
 "grade": (208, 208, "one heavy medieval portcullis gate, thick oak planks reinforced with a grid of black iron bars and rivets, iron spikes along the bottom edge, flat rectangular, straight orthographic front view, fills the whole image", "portao"),
 "guincho": (128, 112, "one medieval wooden gate windlass winch with a thick chain wound around the drum, two crank wheels with handles, on a sturdy oak frame", "pedra"),
 "ariete": (112, 160, "one medieval siege battering ram seen from behind and above, a long thick tree trunk with an iron pointed head pointing straight up away from the viewer, hanging on ropes under a wooden A-frame on four wheels, vertical orientation, the trunk is vertical in the image", "pedra"),
 "broche": (64, 64, "one round worn silver medieval scottish brooch, penannular ring with a long pin, engraved castle gate crest in the center, small dark green enamel details, item icon", None),
 "sino": (128, 176, "one large old bronze church bell hanging from a sturdy dark oak bell frame with a small slate roof, a rope hanging down from it", "torre"),
}
J = {"d": 0}
def ref(n): f, x, y, w, h = R[n]; I = Image.open(f"{PK}/{f}").convert("RGBA").crop((x, y, x + w, y + h)); return I
def grava(pre, L): os.makedirs(os.path.dirname(f"{D}/{pre}"), exist_ok=True); [im.save(f"{D}/{pre}-{i}.png") for i, im in enumerate(L)]; return f"{pre} {len(L)} {L[0].size}"
def peca(n):
    w, h, t, r = P[n]; b = {"description": t + E, "image_size": {"width": w, "height": h}, "no_background": True}
    if r: I = ref(r); b["reference_images"] = [{"image": b64(I), "size": {"width": I.width, "height": I.height}, "usage_description": "art style reference only: same pixel density, outline, palette and shading; do not copy the objects"}]
    return grava(n, images_of(job(post("/generate-image-v2", b))))
EST = ", full body standing, three-quarter side view facing left, realistic adult proportions about six heads tall with a small head, detailed 16-bit pixel art RPG character, crisp pixels, thin dark outline, soft light from the upper left, muted natural colors, medieval Scotland 14th century, no ground, no shadow, no text, single character centered, transparent background"
G = {
 "alasdair": "an old proud scottish lord over seventy years old, long white hair and trimmed white beard, tired stern face, dark green wool cloak with silver wolf fur collar and a silver brooch, long black tunic, leaning on a tall dark walking cane",
 "maud": "a tough scottish woman guard captain about forty, short auburn hair tied back, scar on the cheek, chainmail hauberk under a dark green surcoat, steel pauldron, sword at the belt, one hand on the hilt",
 "ishbel": "a worried scottish peasant mother in her thirties, long brown hair under a grey wool shawl, patched dark blue wool dress, worn apron",
 "ewan": "a small scottish peasant boy child about nine, messy red hair, oversized brown wool tunic with a rope belt, short trousers, boots, child proportions",
 "duncan": "a strong bald scottish blacksmith man about fifty with a thick black grey beard, bare muscular arms, burnt leather apron over a linen shirt, holding a heavy hammer",
 "morag": "a thin very old scottish woman bell ringer, white braided hair, black wool headscarf, long faded purple dress, bunch of keys at the belt, hunched slightly",
 "fergus": "a stout scottish tavern keeper and brawler man about forty, broken nose, ginger moustache and sideburns, rolled sleeves showing big forearms, green waistcoat, stained white apron, broad grin",
 "eirik": "a young norse raider about nineteen, short messy blond hair, thin beard, black wool tunic, worn leather lamellar vest, tattered dark cloak, small axe hanging at the belt, anxious look",
 "refua": "a scottish peasant refugee man about forty, brown beard, flat wool cap, grey patched cloak over a brown tunic, carrying a cloth bundle on his back",
 "refub": "a scottish peasant refugee young woman, blond braid, dull green wool dress, cream shawl, holding a wrapped baby in her arms",
 "refuc": "an old scottish peasant refugee man, white stubble, hooded brown cloak, bent back, wooden walking stick",
 "milicia": "a scottish militia spearman, simple iron kettle helmet, dark green padded gambeson with a small silver crest, brown boots, holding an upright long spear in one hand",
 "padeiro": "a big round scottish baker man about forty five, bald with a brown beard, rolled sleeves, cream linen shirt dusted with flour, long brown apron, both bare fists raised in a boxing guard, no weapons",
 "pastor": "a very tall lean strong scottish shepherd man about thirty five, long dark hair and short beard, sleeveless sheepskin vest over a dark tunic, green kilt, leather boots, both bare fists raised in a boxing guard, no weapons",
 "arqueiro": "a scottish militia archer, dark green hood, leather jerkin, quiver on the back, holding a longbow",
}
V = {
 "saqueador": "a fierce norse descended raider warrior of an island clan, dark iron spectacle helmet, long brown braided beard, black wool tunic with leather lamellar armor, raven feather cloak on the shoulders, one bearded axe in the right hand, no shield, menacing stance",
 "escudeiro": "a heavy norse descended shield warrior of an island clan, iron nasal helmet, thick chainmail and black fur mantle, holding a very large round black shield with an iron raven painted on it in front of his body, short spear in the other hand, solid defensive stance",
 "arqfogo": "a lean norse descended archer raider of an island clan, black hood, face painted with dark lines, leather armor with raven feathers, holding a short bow with an arrow whose tip is burning with orange fire",
 "furia": "a wild norse descended berserker of an island clan, bare chest covered with black raven tattoos, black bear fur and raven feathers on the shoulders, long loose dark hair, wide mad eyes, two short axes, crouched aggressive stance",
 "hrafn": "the war chief Jarl Hrafn, a tall broad imposing norse descended jarl about fifty, long iron grey hair tied back, thick braided grey beard with iron rings, cold calm eyes, black iron lamellar armor with engraved raven, long mantle of black raven feathers, big bearded battle axe in one hand and a large round black shield with iron raven boss in the other",
}
ESTB = ", full body, side view facing left, realistic adult human proportions with a small head, detailed 16-bit pixel art RPG enemy, crisp pixels, thin dark outline, light from the upper left, no ground, no shadow, no text, single character centered, transparent background"
SUJ = {**G, **V}
def pick(n):
    try: return json.load(open(f"{D}/escolhas.json")).get(n, 0)
    except Exception: return 0
def conceito(n): t = 192 if n == "hrafn" else 128; return grava(f"{n}/opcoes", images_of(job(post("/generate-image-v2", {"description": SUJ[n] + (EST if n in G else ESTB), "image_size": {"width": t, "height": t}, "no_background": True}))))
LOOP = ", loops seamlessly"
MG = {  # gente: andar, parado, falar (e um ofício), olhando para a esquerda
 "alasdair": ("walks forward slowly and dignified with the cane", "stands leaning on the cane, breathing, cloak moving slightly", "talks sternly, nodding, free hand gesturing", None),
 "maud": ("marches forward firmly, hand on the sword hilt", "stands guard, breathing, looks around", "talks seriously, free hand gesturing", ("comando", "draws the sword, raises it high shouting an order and points it forward")),
 "ishbel": ("walks forward worried holding her shawl", "stands wringing her hands, breathing, looks around", "pleads with both hands, talking emotionally", None),
 "ewan": ("runs forward with quick little steps", "stands swaying, looking up curiously", "talks excitedly, waving both hands", None),
 "duncan": ("walks forward heavily carrying the hammer", "stands resting the hammer, breathing", "talks with a gruff nod, gesturing with one hand", ("oficio", "raises the hammer high and strikes down hard in front of him as if hitting an anvil, then raises it again")),
 "morag": ("walks forward very slowly, hunched", "stands hunched, breathing, trembling slightly", "talks kindly, nodding, one hand raised", ("oficio", "pulls down a rope hard with both hands and lets it go up again, ringing a big bell")),
 "fergus": ("walks forward with a swagger", "stands with fists on the hips, breathing, grinning", "laughs and talks, waving one hand", ("oficio", "boxing, throws two fast punches forward with bare fists then returns to guard")),
 "eirik": ("walks forward sneaking, looking around nervously", "stands nervous, breathing, looks over the shoulder", "whispers nervously, one hand raised", ("oficio", "swings his small axe forward in a quick blow and returns to guard")),
 "refua": ("walks forward tired carrying the bundle", "stands tired, breathing", "talks tired, shaking the head", None),
 "refub": ("walks forward holding the baby", "stands rocking the baby gently", "talks softly to the baby", None),
 "refuc": ("walks forward very slowly with the stick", "stands leaning on the stick, breathing, trembling", "talks weakly, nodding", None),
 "milicia": ("marches forward holding the spear upright", "stands guard holding the spear, breathing", "talks nodding, free hand gesturing", ("oficio", "lowers the spear and thrusts it forward strongly, then pulls it back to guard")),
 "padeiro": ("steps forward with fists raised", "bounces in a boxing guard, fists raised, breathing", "laughs and talks, fists lowered", ("oficio", "boxing, throws one strong straight punch forward with a bare fist then returns to guard")),
 "pastor": ("steps forward with fists raised", "bounces in a boxing guard, fists raised, breathing", "talks nodding, fists lowered", ("oficio", "boxing, throws one wide hook punch forward with a bare fist then returns to guard")),
 "arqueiro": ("walks forward holding the bow", "stands guard holding the bow, breathing", "talks nodding", ("oficio", "raises the bow, draws the string back fully and releases an arrow forward")),
}
MV = {k: {"walk": "marches forward aggressively, weapon ready" + LOOP, "idle": "stands in a fighting stance, breathing, weapon ready" + LOOP, "ataque": a, "dano": "is hit hard, flinches backwards in pain and recovers", "morte": "is defeated, staggers, falls to the ground and lies still on the ground"} for k, a in {
 "saqueador": "raises the axe behind the head and then chops forward with a wide strong blow", "escudeiro": "braces behind the big round shield, then thrusts the spear forward over the shield with force", "arqfogo": "raises the bow, draws the burning arrow back fully and releases it forward", "furia": "raises both axes and slashes forward wildly with a double blow"}.items()}
MV["hrafn"] = {"walk": "walks forward heavily and calmly, shield in front, axe ready" + LOOP, "idle": "stands calm and imposing, breathing, feather mantle moving" + LOOP, "preparo": "raises the big axe far behind the head, preparing a huge blow", "ataque": "swings the big axe forward in one huge wide horizontal blow and follows through", "arremesso": "pulls the axe back and throws it forward with full force, the axe leaves the hand, arm stays extended with empty hand", "bloqueio": "crouches slightly behind the round shield blocking, the shield shakes from an impact, holds the guard", "grito": "raises the axe to the sky and roars commanding his warriors", "dano": "is hit, staggers back one step and recovers"}
MV["hrafn2"] = {"walk": "stalks forward aggressively with two axes" + LOOP, "idle": "stands enraged breathing heavily, two axes ready" + LOOP, "combo": "slashes forward very fast with the left axe, then the right axe, then both axes crossing", "salto": "crouches, then leaps high into the air with both axes raised over the head", "queda": "lands from a jump crouching hard and smashes both axes into the ground", "grito": "spreads both arms with the axes and roars furiously to the sky", "cansado": "leans forward exhausted, panting heavily, axes lowered, tired" + LOOP, "morte": "is defeated, drops both axes, falls slowly to his knees and then collapses to the ground and lies still"}
def base(n): return Image.open(f"{D}/{n}/opcoes-{pick(n)}.png").convert("RGBA")
def anim(q):
    n, k = q.split("."); dst = f"{D}/{n}/{k}.png"
    if os.path.exists(dst): return q + " já existe"
    if n in G: i = ("walk", "idle", "talk").index(k) if k in ("walk", "idle", "talk") else 3; t = MG[n][i]; t = (t if i < 3 else t[1]) + LOOP; s = G[n]
    else: t = MV[n][k]; s = V["hrafn" if n == "hrafn2" else n]
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(base(n)), "description": t, "frame_count": 8, "no_background": True, "drift_threshold": 0, "direction": "west", "view": "side", "subject_description": s[:400], "initial_pose": "standing, side view facing left"})))
    w, h = fr[0].size; o = Image.new("RGBA", (w * len(fr), h)); [o.paste(f, (i * w, 0)) for i, f in enumerate(fr)]; o.save(dst); return f"{q} {len(fr)} {w}"
# golpes refeitos a partir da pose já erguida (nome: arquivo de origem, quadro, texto)
GOLPE = {"hrafn.golpe": ("hrafn/preparo", 8, "swings the raised big axe forward and down in one huge powerful blow, the axe travels in front of him to the left and hits low, then holds"), "saqueador.golpe": ("saqueador/ataque", 6, "chops the raised axe forward and down with force to the left, the axe ends low in front of him, then holds"),
 "furia.golpe": ("furia/ataque", 6, "slashes both raised axes down forward to the right with force, ends low, then holds"), "escudeiro.golpe": ("escudeiro/idle", 2, "thrusts the spear quickly far forward to the left past the edge of the shield, arm fully extended, then pulls the spear back"),
 "hrafn2.impacto": ("hrafn2/salto", 8, "falls down from the jump and smashes both axes into the ground in front of him, crouching, then holds the crouch"), "hrafn2.morrer": ("hrafn2/cansado", 4, "is defeated, lets go of both axes, falls slowly to his knees, then collapses forward and lies still on the ground")}
def golpe(q):
    f, i, t = GOLPE[q]; n, k = q.split("."); I = Image.open(f"{D}/{f}.png").convert("RGBA"); w = I.height; src = I.crop((i * w, 0, i * w + w, w)); s = V["hrafn"].split(", big bearded")[0] + ", a battle axe in each hand, no shield" if n == "hrafn2" else V[n]
    fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": t, "frame_count": 8, "no_background": True, "drift_threshold": 0, "direction": "east" if n == "furia" else "west", "view": "side", "subject_description": s[:400]}))); o = Image.new("RGBA", (w * len(fr), w)); [o.paste(x, (j * w, 0)) for j, x in enumerate(fr)]; o.save(f"{D}/{n}/{k}.png"); return f"{q} {len(fr)}"
def rot(n):                                                                    # oito vistas a partir do conceito
    b = base(n); L = images_of(job(post("/generate-8-rotations-v3", {"first_frame": b64(b), "first_frame_direction": "east" if n == "furia" else "west", "no_background": True, "description": SUJ[n][:300] + ", pixel art RPG character, neutral standing pose", "seed": 5}))); w = b.width; o = Image.new("RGBA", (w * len(L), w)); [o.paste(x.convert("RGBA").resize((w, w), Image.NEAREST), (i * w, 0)) for i, x in enumerate(L)]; o.save(f"{D}/{n}/rot.png"); return f"{n} rot {len(L)}"
def andarNS(q):                                                                # andar de costas (n) e de frente (s)
    n, d = q.split("."); I = Image.open(f"{D}/{n}/rot.png").convert("RGBA"); w = I.height; i = json.load(open(f"{D}/vistas.json")).get(n, {"s": 1, "n": 5})[d]; src = I.crop((i * w, 0, i * w + w, w)); fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(src), "description": ("walks away from the viewer, back view, legs alternating" if d == "n" else "walks towards the viewer, front view, legs alternating") + ", stays centered" + LOOP, "frame_count": 8, "no_background": True, "drift_threshold": 0, "direction": "north" if d == "n" else "south", "view": "low top-down", "subject_description": SUJ[n][:400]})))
    o = Image.new("RGBA", (w * len(fr), w)); [o.paste(x, (j * w, 0)) for j, x in enumerate(fr)]; o.save(f"{D}/{n}/walk-{d}.png"); return f"{q} {len(fr)}"
NS = ["refua", "refub", "refuc", "ishbel", "ewan", "milicia", "saqueador", "escudeiro", "arqfogo", "furia", "hrafn", "maud", "eirik", "alasdair", "duncan", "morag", "fergus", "arqueiro"]
def rosto(n):
    f = "opcoes"; ref_ = base(n); est = Image.open(f"{A}/npc/ziel-p-talk.png").convert("RGBA")
    return grava(f"{n}/rosto", images_of(job(post("/generate-image-v2", {"description": "dialogue portrait bust, head and shoulders, of " + SUJ[n] + ", face seen from the front slightly turned, serious expression, detailed painterly pixel art RPG dialogue portrait, crisp pixels, dark outline, no frame, no text, transparent background, shoulders touching the bottom edge", "image_size": {"width": 128, "height": 128}, "no_background": True,
        "reference_images": [{"image": b64(ref_), "size": {"width": ref_.width, "height": ref_.height}, "usage_description": "the same character: same face, hair and clothes"}, {"image": b64(est), "size": {"width": est.width, "height": est.height}, "usage_description": "art style reference only: portrait framing, pixel density and shading"}]}))))
def fase2(_):
    b = base("hrafn"); return grava("hrafn2/opcoes", images_of(job(post("/edit-images-v2", {"method": "edit_with_text", "edit_images": [{"image": b64(b), "width": 192, "height": 192}], "image_size": {"width": 192, "height": 192}, "seed": 5, "no_background": True, "description": "remove the round shield completely; now he holds one bearded axe in each hand, two axes, enraged expression, everything else identical"}))))
def seg(f, q):
    try: return f(q)
    except BaseException as e: return f"{q} ERRO {str(e)[:260]}"
MODOS = {"peca": (peca, lambda: [n for n in P if not os.path.exists(f"{D}/{n}-0.png")]), "conceito": (conceito, lambda: [n for n in SUJ if not os.path.exists(f"{D}/{n}/opcoes-0.png")]),
 "anim": (anim, lambda: [f"{n}.{k}" for n in G for k in ["walk", "idle", "talk"] + (["oficio"] if MG[n][3] else [])] + [f"{n}.{k}" for n in MV for k in MV[n]]), "rosto": (rosto, lambda: ["alasdair", "maud", "ishbel", "ewan", "duncan", "morag", "fergus", "eirik", "hrafn", "refua", "milicia", "saqueador"]), "fase2": (fase2, lambda: [0]), "golpe": (golpe, lambda: list(GOLPE)), "rot": (rot, lambda: [n for n in NS if not os.path.exists(f"{D}/{n}/rot.png")]), "ns": (andarNS, lambda: [f"{n}.{d}" for n in NS for d in "ns" if not os.path.exists(f"{D}/{n}/walk-{d}.png")])}
if __name__ == "__main__":
    st, L = sys.argv[1], sys.argv[2:]; F, T = MODOS[st]
    with ThreadPoolExecutor(int(os.environ.get("N", 5))) as ex: [print(r, flush=True) for r in ex.map(lambda q: seg(F, q), L or T())]
    print("saldo", balance()["subscription"]["generations"])
