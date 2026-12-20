"""Menus em livro e armaduras da forja: coloca scripts/source/book-ui.js e forge-armor.js no fim dos dois bundles (entre marcadores, trocado
inteiro a cada execução) e a fonte Pixelify Sans do kit no index.html. Re-executável."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLOCKS = [("/*__BOOKUI__*/", "book-ui.js"), ("/*__FARMOR__*/", "forge-armor.js"), ("/*__HMODS__*/", "hero-mods.js"), ("/*__DGUARD__*/", "death-guard.js"), ("/*__QUESTS3__*/", "quests3.js"), ("/*__HUDTOUCH__*/", "hud-touch.js"), ("/*__PETS__*/", "pets.js"), ("/*__REFUGIO__*/", "refugio.js"), ("/*__REFUGIO2__*/", "refugio2.js"), ("/*__RFDOCK__*/", "refugio-dock.js"), ("/*__TAVERNA__*/", "taverna.js"), ("/*__OLIVIA__*/", "olivia.js"), ("/*__PESCA__*/", "pesca.js"), ("/*__ECOS__*/", "ecos.js"), ("/*__RFVOZ__*/", "refugio-voz.js"), ("/*__MOCHILA__*/", "mochila.js"), ("/*__ALCANCE__*/", "combate-alcance.js"), ("/*__MARTELO__*/", "martelo.js"), ("/*__INFRUN__*/", "infinito-run.js"), ("/*__PASSICONS__*/", "passivas-icones.js"), ("/*__ENCOMENDAS__*/", "encomendas.js"), ("/*__CFGVOLTAR__*/", "config-voltar.js"), ("/*__LUZ__*/", "luz.js"), ("/*__AMB__*/", "ambiente.js"), ("/*__OSSARIO__*/", "ossario.js"), ("/*__VENDAVAL__*/", "vendaval.js"), ("/*__SAQUEADOR__*/", "saqueador.js"), ("/*__TEMPLARIO__*/", "templario.js"), ("/*__PENAS__*/", "penas.js"), ("/*__ESMERALDA__*/", "esmeralda.js"), ("/*__ONI__*/", "oni.js"), ("/*__RONIN__*/", "ronin.js"), ("/*__CORVO__*/", "corvo.js"), ("/*__SELVAGEM__*/", "selvagem.js"), ("/*__LOBO__*/", "lobo.js"), ("/*__RUBRO__*/", "rubro.js"), ("/*__KYUDO__*/", "kyudo.js"), ("/*__HABICONS__*/", "habilidades-icones.js"), ("/*__ANTITRAVA__*/", "anti-trava.js"), ("/*__DRUIDAFORMAS__*/", "druida-formas.js"), ("/*__HEROISHD__*/", "herois-hd.js"), ("/*__HEROISSK__*/", "herois-skills.js"), ("/*__HEROISARM__*/", "herois-armaduras.js"), ("/*__FELINOS__*/", "druida-felinos.js"), ("/*__RESGATE__*/", "resgate-controle.js"), ("/*__ARMVAR__*/", "armaduras-variantes.js"), ("/*__CHEFES__*/", "chefes-golpes.js"), ("/*__GWV2__*/", "inimigos-gw.js"), ("/*__AMBSONS__*/", "ambiente-sons.js"), ("/*__TELAMORTE__*/", "tela-morte.js"), ("/*__SELHEROIS__*/", "selecao-herois.js"), ("/*__SAMFOCO__*/", "samurai-foco.js"), ("/*__GUERTEC__*/", "guerreiro-tecnicas.js"), ("/*__MEMHEROIS__*/", "memoria-herois.js"), ("/*__QESPADA__*/", "primeira-espada.js"), ("/*__RFFISICA__*/", "refugio-fisica.js"), ("/*__FOGO__*/", "fogo.js"), ("/*__DESEMP__*/", "desempenho.js"), ("/*__HUDBAR__*/", "hud-barras.js"), ("/*__HUDKIT__*/", "hud-kit.js"), ("/*__ARSENAL__*/", "arsenal.js"), ("/*__PTCLICK__*/", "point-click.js"), ("/*__SONSELEVEN__*/", "sons-eleven.js"), ("/*__HABPREVIA__*/", "habilidade-previa.js"), ("/*__DRAGOES__*/", "dragoes.js"), ("/*__MBV2__*/", "inimigos-vulcao.js"), ("/*__MKV2__*/", "inimigos-novos.js"), ("/*__SKV2__*/", "esqueletos.js"), ("/*__AMAZONIA__*/", "amazonia.js"), ("/*__BOIUNA__*/", "boiuna.js"), ("/*__FRENTE__*/", "frente-heroi.js"), ("/*__DESERTO__*/", "deserto-chefe.js"), ("/*__LIMITES__*/", "limites-cenario.js"), ("/*__CEMRAINHA__*/", "cemiterio-rainha.js"), ("/*__BHRAIO__*/", "beholder-raio.js"), ("/*__FISBAL__*/", "fisica-balanco.js"), ("/*__RUFLOR__*/", "ruinas-floresta.js"), ("/*__PORTAS3__*/", "portas.js"), ("/*__RUTEMPLO__*/", "ruinas-templo.js"), ("/*__REVISITA__*/", "revisita.js"), ("/*__INIESC__*/", "inimigos-escala.js"), ("/*__NPCTAM__*/", "npc-tamanho.js"), ("/*__VDPATIO__*/", "valdrak-patio.js"), ("/*__VDSALAS__*/", "valdrak-salas.js"), ("/*__VALDRAK__*/", "valdrak.js"), ("/*__MORTASAL__*/", "morta-salas.js"), ("/*__MCDADOS__*/", "morta-cena-dados.js"), ("/*__MORTACENA__*/", "morta-cena.js"), ("/*__RELICARIO__*/", "relicario.js"), ("/*__GAVIAO__*/", "gaviao-arai.js"), ("/*__CACFERAS__*/", "cacador-feras.js"), ("/*__MAPATRAS__*/", "mapas-atrasados.js"), ("/*__PAINEIS__*/", "paineis-escolha.js"), ("/*__BOSQUEAJ__*/", "bosque-ajustes.js"), ("/*__GORE__*/", "gore.js"), ("/*__PROFIC__*/", "proficiencias.js"), ("/*__HABNOVAS__*/", "habilidades-novas.js"), ("/*__SEMHUD__*/", "sem-hud.js"), ("/*__PROLSTART__*/", "prologo-start.js"), ("/*__CONQUISTAS__*/", "conquistas.js"), ("/*__HEROISINF__*/", "herois-infinito.js"), ("/*__HEROISINFARV__*/", "herois-infinito-arvores.js"), ("/*__INVAJUSTES__*/", "inventario-ajustes.js"), ("/*__SEMEMOJI__*/", "sem-emoji.js"), ("/*__LOJANOVA__*/", "loja-nova.js"), ("/*__CONTROLETOTAL__*/", "controle-total.js"), ("/*__GOLEMFERRO__*/", "golem-ferro.js"), ("/*__FERASSONS__*/", "feras-sons.js"), ("/*__PROGXP__*/", "progressao-xp.js"), ("/*__FINALNARR__*/", "final-narrado.js"), ("/*__DUBEN__*/", "dub-ingles.js"), ("/*__RFHEROIS__*/", "refugio-herois-fala.js"), ("/*__SPK__*/", "dialogo-espacial.js"), ("/*__BOSSFALA__*/", "chefes-fala.js"), ("/*__BOSSGATE__*/", "sala-chefe.js"), ("/*__DRGARRAS__*/", "druida-garras.js"), ("/*__RIOMARE__*/", "rio-mare.js")]   # menus em livro; armaduras da forja
FONT = '    @font-face { font-family: "PixelifySans"; src: url("./assets/fonts/PixelifySans.ttf") format("truetype"); font-display: swap; }\n'
for base in (ROOT, os.path.join(ROOT, "Projeto atualizado")):
    b = os.path.join(base, "assets", "index-D6qIWtA7-p209.js")
    if os.path.isfile(b):
        s = open(b, encoding="utf-8").read()
        for TAG, fn in BLOCKS:
            SRC = open(os.path.join(ROOT, "scripts", "source", fn), encoding="utf-8").read().strip()
            block = TAG + "\n" + SRC + "\n" + TAG
            if s.count(TAG) == 2:
                i, k = s.index(TAG), s.index(TAG, s.index(TAG) + 1) + len(TAG)
                s = s[:i] + block + s[k:]
            else:
                s = s.rstrip() + "\n" + block + "\n"
        open(b, "w", encoding="utf-8").write(s)
        print(os.path.relpath(b, ROOT), "ok")
    h = os.path.join(base, "index.html")
    if os.path.isfile(h):
        s = open(h, encoding="utf-8").read()
        if "PixelifySans" not in s:
            a = s.index('    @font-face { font-family: "NeoDunggeunmo"')
            s = s[:a] + FONT + s[a:]
            open(h, "w", encoding="utf-8").write(s)
            print(os.path.relpath(h, ROOT), "fonte ok")
