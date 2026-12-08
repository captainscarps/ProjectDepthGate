# Mapa do código do DEPTHGATE (p216.287)

O jogo roda de um arquivo só: `assets/index-D6qIWtA7-p209.js` (o "bundle", ~5,6 MB). Não existe mais o projeto
original que gerou esse arquivo; tudo o que foi feito depois entra nele por **scripts de patch** (`scripts/patch_*.py`).

## Como o bundle é montado

Cada recurso novo vive num arquivo em `scripts/source/*.js` e entra no bundle **entre dois marcadores iguais**
(ex.: `/*__AJUSTES__*/ … /*__AJUSTES__*/`). O script do recurso troca o que está entre os marcadores pelo arquivo-fonte.

| Script | Marcadores | Fontes | Pode rodar de novo? |
|---|---|---|---|
| `patch_book_ui.py` | 96 blocos (`BOOKUI`, `HUDKIT`, `OLIVIA`, `VALDRAK`, …) | um arquivo por bloco (lista `BLOCKS`) | **sim** (troca no lugar) |
| `patch_ajustes.py` | `AJUSTES` | `ajustes.js` | **sim** — é o arquivo de ganchos: mudanças novas entram aqui |
| `patch_endless_trees.py` | `ENDLESSTREES`, `ETKEY` | `et-*.js`, `elyndra.js`, `quests.js`, `witch-quest.js`, `temple.js`, … (lista `PARTS`) | **sim, a partir da p216.287** (ver abaixo) |
| `patch_arctic_prologue.py` | `ARC` | `arctic-prologue.js` | sim (o bloco vai para o fim do bundle a cada execução: código do AJUSTES que usa `__ArcticPrologue` precisa de `setTimeout`) |
| `patch_voice_webaudio.py` | `VWA` | `voice-webaudio.js` | sim |

Os outros ~100 `patch_*.py` são de uma vez só (procuram um trecho exato do bundle e trocam). Rodar de novo
geralmente falha com `assert` — não precisa, a mudança já está no bundle.

### Conferir se as fontes batem com o jogo

```
python3 scripts/verificar_fontes.py          # resumo
python3 scripts/verificar_fontes.py --diff   # mostra as diferenças
```

"DIFERENTE" = alguém mexeu direto no bundle ou na fonte sem rodar o patch; rodar o patch desfaria a mudança. O
`build_asset_versions.py` (passo 3 da publicação) roda essa conferência e avisa.

### patch_endless_trees.py agora é seguro

Até a p216.286 a regra era "NÃO rodar": o script apagava o bloco e o recolocava no fim do bundle, levando junto quatro
blocos de outros scripts que tinham ido parar dentro dele (`DORF_CAVES`, `NAVIO`, `NEW_NPCS_REGISTRY`, `QUESTS2`) e
mudando a ordem do código. Além disso as fontes tinham mudanças que nunca chegaram ao jogo.

Na p216.287:
- as fontes foram igualadas ao jogo publicado (o que estava só nas fontes ficou guardado em
  `scripts/fontes-divergentes/endless-trees-mudancas-nunca-aplicadas.diff`);
- o script troca o bloco **no lugar** e devolve cada bloco aninhado logo depois do mesmo trecho de código;
- `python3 scripts/patch_endless_trees.py --verificar` diz se rodar mudaria algo (hoje: "sem mudanças").

## Código que só existe no bundle (sem fonte)

Partes antigas foram editadas direto no bundle e não têm arquivo-fonte. Para mexer nelas use (ou crie) um script de
patch idempotente que edite o bundle, como estes:

| Área | Onde mexer |
|---|---|
| Bestiário (classe `__BookScene`, páginas) | `patch_bestiario_rodape.py` |
| Códice (classe `__CodexScene`) | `patch_codice_visual.py` (`scripts/standardized_codex.js` é uma cópia antiga, não usada) |
| Desfecho do castelo (`__finale`, `__choice`, `__guardFight` antigo) | `patch_escolha_final.py`; ganchos em `ajustes.js` |
| Missões da Cripta | `patch_missao_cerbero.py` (edita bundle e fontes) |

Para comportamento novo, prefira **ganchos em `ajustes.js`** (envolver `Sd.prototype.*`, `hh.prototype.*`, reatribuir
funções como `__finale`) em vez de editar o bundle.

## Outros arquivos que o jogo carrega à parte

`assets/castle-floors.js` (andares do castelo), `cloud-save.js`, `user-auth.js`, `friends.js`, `abyss-*.js`,
`network-coop.js`, `hall-of-fame-ui.js`, `environmental-interactions.js` — arquivos comuns, editados direto.

## Versão e novidades

- `scripts/build_versao.py` (chamado pelo `build_asset_versions.py`) lê a versão do cabeçalho do `LEIA-ME.txt`, grava
  `version.json` e a `<meta name="dg-version">` do `index.html`.
- `assets/novidades.json`: textos para o jogador no botão "Novidades" do menu (as 10 primeiras). Se a versão nova não
  tiver texto, entra uma linha automática com o título do LEIA-ME — vale reescrever para o jogador.
