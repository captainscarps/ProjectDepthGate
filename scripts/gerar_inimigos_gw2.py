"""Inimigos do cemitério refeitos (p216.188) — PixelLab animate-pixminimax em 128 px, movimentos completos.
Fonte: scripts/art-src/inimigos-gw2/<inimigo>/src.png (perfil olhando para a ESQUERDA: o quadro de perfil antigo; a Bruxa
ganhou desenho novo voando na vassoura, generate-image-v2 com a bruxa antiga como referência).
Saída: scripts/art-src/inimigos-gw2/<inimigo>/<anim>.png (tiras 128×128). Montagem: scripts/build_inimigos_gw.py.
Uso: PIXELLAB_API_KEY=... python3 scripts/gerar_inimigos_gw2.py <inimigo> [anim…]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixellab_api import post, job, images_of, b64
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 128
E = {
 "gw-zombie": ("a rotting zombie with grey-green skin, torn grey shirt and dark ragged trousers",
   {"walk": "shambling forward with a heavy limping walk, dragging one foot, legs stepping one after the other, arms hanging and swinging, head lolling",
    "idle": "standing in place swaying slowly, head lolling to the side, shoulders twitching, breathing with a hunched back",
    "attack": "lunges forward with both arms outstretched, grabs and bites savagely, then pulls back to the hunched stance"}),
 "gw-skeleton-gravedigger": ("a skeleton gravedigger with a wide brown hat, a tattered brown coat and a rusty shovel",
   {"walk": "walking forward with a rattling stride, bony legs stepping one after the other, the shovel carried in both hands, coat swaying",
    "idle": "standing in place leaning on the shovel, skull tilting, jaw clattering, coat swaying in the wind",
    "attack": "raises the shovel high over the head with both hands, then smashes it down hard in front of him, then lifts it back"}),
 "gw-sheet-ghost": ("a ghost covered by a tattered white sheet with dark hollow eyes, floating above the ground",
   {"walk": "floating forward smoothly, the sheet rippling and waving behind it, gently bobbing up and down in the air",
    "idle": "hovering in place, bobbing slowly up and down, the bottom of the sheet fluttering",
    "attack": "rears back, then lunges forward swiping with a long sheet arm and a wailing face, then floats back"}),
 "gw-pumpkin-scarecrow": ("a scarecrow with a carved glowing jack-o-lantern pumpkin head, a ragged brown coat and straw hands holding a rusty sickle",
   {"walk": "walking forward with a stiff jerky puppet-like stride, straw legs stepping, coat flapping, pumpkin head bobbing",
    "idle": "standing in place twitching like a puppet, pumpkin head tilting from side to side, straw sticking out of the sleeves",
    "attack": "raises the sickle, then slashes it forward in a wide arc, then returns to the stance"}),
 "gw-mummy": ("an ancient mummy wrapped in dirty pale bandages with loose strips hanging",
   {"walk": "walking forward slowly and stiffly with both arms stretched forward, legs stepping one after the other, loose bandages swaying",
    "idle": "standing in place swaying slightly, arms hanging, loose bandage strips fluttering",
    "attack": "pulls an arm back, then whips a long bandage strip forward like a lash, then pulls it back"}),
 "gw-witch": ("a creepy hunched old witch flying on a gnarled broomstick, crooked purple witch hat, stringy grey hair, glowing green eyes, ragged purple and black robes, a small green magic flame in her clawed hand",
   {"walk": "flying forward on her broomstick, robes and hair fluttering in the wind behind her, the broom bobbing smoothly up and down",
    "idle": "hovering in place on her broomstick, bobbing gently up and down, the green flame flickering in her hand, robes fluttering",
    "attack": "casts a spell: raises her clawed hand, the green flame grows big and bright, then she thrusts her arm forward hurling a green magic bolt, then settles back",
    "hurt": "recoils from a hit, wobbling on the broom and clutching the hat, then steadies herself",
    "death": "is struck, loses her balance, tumbles off the broomstick and falls to the ground, the broom drops beside her, she dissolves into green smoke"}),
 "gw-werewolf": ("a hulking grey-brown werewolf with shaggy fur, long claws and ragged olive trousers",
   {"walk": "prowling forward hunched over, legs striding powerfully, shoulders rolling, claws swinging",
    "idle": "standing in place hunched, breathing heavily with the chest heaving, snarling, claws twitching",
    "attack": "rears back, then lunges forward slashing with both claws, then lands back in the hunched stance"}),
 "gw-stitched-brute": ("a huge stitched flesh golem brute with pale pink stitched skin, dark trousers and enormous fists",
   {"walk": "stomping forward with heavy lumbering steps, legs stepping one after the other, huge arms swinging, body swaying",
    "idle": "standing in place breathing heavily, massive shoulders rising and falling, fists clenching",
    "attack": "stays in side view facing left the whole time: pulls the right fist back behind the shoulder, then throws a crushing punch straight forward to the left, then pulls back to the standing pose"}),
 "gw-vampire": ("a pale vampire lord with slicked black hair, a high-collared black cape with red lining and a dark suit",
   {"walk": "walking forward elegantly, legs stepping, the cape flowing and swaying behind him",
    "idle": "standing in place menacingly, the cape fluttering slightly, flexing clawed fingers",
    "attack": "sweeps the cape aside, then lunges forward slashing with long claws, then returns to the stance"}),
}
COMMON = {"hurt": ("flinches back from a heavy hit, head jerking back, then recovers to the standing pose", 4),
          "death": ("collapses and dies: staggers, falls down to the ground and lies still", 8)}
N = {"walk": 8, "idle": 8, "attack": 8}
k = sys.argv[1]; want = sys.argv[2:]; S = os.path.join(ROOT, "scripts/art-src/inimigos-gw2", k)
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
