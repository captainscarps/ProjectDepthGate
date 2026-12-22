#!/usr/bin/env python3
"""Chefes em alta resolução (p216.381): para cada chefe de folha 8×6 de 128 px, refina o quadro parado em 256 px (PixelLab pixflux, init_image) e anima
(animate-pixminimax: parado, andar, ataque, pancada, dano, morte e rugido de entrada, 12 quadros) → scripts/art-src/hd/<chefe>/*.png.
A montagem (folha 12×7 + preparo/golpe) é scripts/build_chefes_hd.py. Retoma de onde parou (pula o que já existe).
Uso: PIXELLAB_API_KEY=$(cat ~/.depthgate-keys/.pxl) python3 scripts/chefes_hd.py [chefe…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 256; OUT = os.path.join(ROOT, "scripts/art-src/hd")
# chefe: (descrição, como anda, ataque, pancada/fase 2, rugido de entrada)
B = {
 "reaper": ("a hooded skeletal grim reaper in a tattered black cloak holding a big scythe, glowing cyan ghostly flames around its feet", "floats gently forward in the same upright pose, the body bobbing slightly up and down, the cloak and cyan flames swaying softly", "swings the scythe in a wide deadly arc across the body, then returns", "raises the scythe overhead and slams its butt on the ground, a ring of cyan ghost fire bursting out", "rises out of swirling cyan mist, the hood lifting, then spreads its arms and the scythe and gives a silent scream"),
 "gorgon": ("a serpent-bodied gorgon with a coiled purple snake tail, snake hair and a golden crown, holding a bow", "slithers forward, the coiled tail undulating, the snake hair writhing", "draws the bow back and looses an arrow forward, then relaxes", "rears up high on its coils and slams the tail down hard on the ground, dust bursting", "uncoils from the ground, rears up with the snake hair flaring, and hisses"),
 "icegolem": ("a hulking ice golem made of jagged glowing blue crystal", "walks in heavy stomping steps, shards glinting and frost puffing", "winds the right fist back, then smashes a heavy punch forward, ice shards flying", "raises both fists high and slams them down, ice spikes erupting from the ground around it", "rises from a crouch as frost bursts off its body, then rears back and roars with arms spread wide"),
 "observer": ("a dark armored knight with tentacles on his head, a glowing red eye in his chest, a purple cape, holding a huge sword", "strides forward menacingly, the cape and tentacles swaying", "lifts the huge sword and cuts down in a heavy diagonal slash, then returns", "plants the sword in the ground, dark energy and the red chest eye flaring in a shockwave", "emerges from shadow, the red eye in the chest igniting, then raises the sword and looks down at the viewer"),
 "gorgon-forest": ("a green serpent-bodied gorgon with leafy snake hair, holding a long spear", "slithers slowly forward in the same upright pose, the long tail gently undulating, the upper body swaying slightly", "thrusts the spear forward in a fast lunge, then pulls back", "rears up and slams the tail down, vines bursting from the ground around it", "uncoils from the undergrowth, rears up with the snake hair flaring and hisses"),
 "anhanga": ("a tall gaunt grey forest spirit with a deer skull head and antlers, holding a staff topped with a bone totem", "walks in slow eerie strides, the loincloth swaying, the staff tapping the ground", "swings the totem staff in a heavy overhead strike, then returns", "slams the staff on the ground, a ring of spectral green energy and roots bursting out", "rises as a mist coalesces around it, then throws the antlered head back and lets out a ghostly howl"),
 "guardian-fallen": ("a fallen guardian knight in crimson armor with long flowing red hair and a glowing red sword", "strides forward grimly, the red hair and cape flowing", "slashes the glowing red sword in a wide arc, then returns to guard", "stabs the sword into the ground, a crimson shockwave bursting outward", "kneels in a swirl of red embers, then rises and lifts the sword to the sky"),
 "tengu": ("a red-faced winged tengu warrior with long white hair, black feathered wings, a dark kimono, wielding a katana", "walks with a swaggering stride, the black wings half-open and the hair swaying", "draws the katana and cuts in a fast wide slash, wings flaring, then sheathes into stance", "leaps and beats the black wings down hard, a gale of feathers and wind blasting out", "descends in a flurry of black feathers, spreads the wings wide, and shrieks"),
 "necro-queen": ("a pale necromancer queen with a golden crown and horns, a black and gold gown, holding a skull staff with purple flames", "glides forward gracefully, the gown flowing, the purple flames on the staff flickering", "thrusts the skull staff forward, a purple necrotic bolt bursting from it, then lowers it", "raises the skull staff high, purple fire pillars erupting from the ground around her", "rises from a swirl of purple mist, the crown glowing, then spreads the arms and the staff wide with a cold smile"),
 "beholder": ("a floating purple beholder with one large red eye, many eyestalks and a wide toothy maw", "floats forward, bobbing up and down, the eyestalks swaying and twisting", "opens the maw wide and lunges forward to bite with a flash from the big red eye, then drifts back", "all the eyestalks flare and the big red eye charges, a burst of purple energy exploding outward", "drifts down from the dark, the eyestalks unfurling one by one, then all eyes snap open with a roar"),
 "cerberus": ("a three-headed hellhound of black fur with flames along its back and a snake tail", "trots forward on four paws, the three heads swinging, flames flickering", "lunges forward snapping all three heads at once, then recoils", "rears on the hind legs and slams down, flames erupting in a ring around it", "bursts up out of flames, throws the three heads back and howls together"),
 "satyr-sister1": ("a female satyr huntress with long golden hair, ram horns and a fur outfit, holding a vine-wrapped spear", "prowls forward in light quick steps, the hair swaying, the spear held low", "thrusts the spear forward in a quick lunge, then pulls back", "spins the spear overhead and plants it in the ground, thorny vines bursting from the earth around her", "leaps in from the side, lands in a crouch, then rises and points the spear forward with a wild laugh"),
 "satyr-sister2": ("a pale dark satyr sorceress with long white hair and horns in a purple hooded robe, holding a staff with a purple flame", "glides forward, the robe flowing, the purple flame on the staff flickering", "points the staff forward, a purple shadow bolt blasting out, then lowers it", "raises the staff high, shadow tendrils erupting from the ground around her", "steps out of a swirl of purple shadow, raising the staff as the flame flares, and grins"),
 "magma-titan": ("a colossal horned magma titan of black rock engulfed in fire", "walks in heavy stomping steps, fire and smoke trailing", "swings a huge burning fist in a heavy punch forward, flames flying, then returns", "slams both fists on the ground, a ring of lava and fire erupting", "rises from a crouch as lava bursts from the cracks, then rears back and roars with arms spread wide"),
}
def jobs(k):
    s, wk, at, sl, it = B[k]
    return {
     "idle": (f"breathing and idling in a menacing stance, subtle body sway, small secondary motions, glowing parts pulsing", 12),
     "walk": (wk, 12), "attack": (at, 12), "slam": (sl, 12),
     "hurt": ("recoils from a heavy hit, flinching back, then recovers", 8),
     "death": ("staggers, loses its strength, then collapses and fades away, lying still", 12),
     "intro": (it, 12)}
def run(k, only=None):
    d = os.path.join(OUT, k); os.makedirs(d, exist_ok=True); s = B[k][0]
    src = os.path.join(d, "src.png")
    if not os.path.exists(src):
        im = Image.open(os.path.join(ROOT, f"assets/pixel-art/bosses/boss-{k}.png")).convert("RGBA").crop((0, 128, 128, 256)).resize((F, F), Image.NEAREST)
        r = images_of(job(post("/create-image-pixflux", {"description": s + ", full body, highly detailed pixel art, dark fantasy", "image_size": {"width": F, "height": F}, "no_background": True, "init_image": b64(im), "init_image_strength": 900})))
        r[0].save(src); print(k, "base", flush=True)
    base = Image.open(src).convert("RGBA"); J = jobs(k)
    def one(n):
        dst = os.path.join(d, n + ".png")
        if os.path.exists(dst): return
        desc, c = J[n]
        try:
            fr = images_of(job(post("/animate-pixminimax", {"first_frame": b64(base), "description": desc, "frame_count": c, "no_background": True, "drift_threshold": 0, "subject_description": s})))
        except SystemExit as e: print(k, n, "ERRO", e, flush=True); return
        st = Image.new("RGBA", (F * len(fr), F))
        for i, f in enumerate(fr): st.paste(f.resize((F, F), Image.NEAREST) if f.size != (F, F) else f, (i * F, 0))
        st.save(dst); print(k, n, len(fr), flush=True)
    with ThreadPoolExecutor(3) as ex: list(ex.map(one, only or list(J)))
if __name__ == "__main__":
    for k in sys.argv[1:] or list(B): run(k)
