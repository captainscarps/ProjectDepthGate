# DEPTHGATE para computador (Windows) — Scarpille Games

Esta pasta transforma a versão web do jogo (a raiz do repositório) num programa instalável no Windows, com o
instalador de sempre: assistente "Avançar → Instalar", escolha da pasta, atalho no Menu Iniciar e na Área de
Trabalho, e desinstalador em "Adicionar ou remover programas". Editor: **Scarpille Games**.

## Gerar o instalador
**Pelo GitHub (recomendado):** aba *Actions* → *Instalador Windows* → *Run workflow*. Ao terminar, baixe
`DEPTHGATE-Setup-2.0.0.exe` em *Artifacts*.

**No seu Windows:** instale o Node.js 22, abra um terminal nesta pasta e rode:
```
npm install
npm run dist
```
O instalador sai em `desktop/release/`. Para só testar sem instalar: `npm start`.

## Como funciona
- `sync-game.cjs` copia só os arquivos do jogo (index.html, assets, icons…) para `desktop/game` antes de cada build.
  Toda atualização publicada na versão web entra no próximo instalador sem mudar nada aqui.
- `main.cjs` abre a janela do jogo (maximizada; **F11** ou **Alt+Enter** = tela cheia) e serve os arquivos por um
  servidor interno que só existe nesta máquina (127.0.0.1, porta 47265 — não abre o firewall).
- Os saves ficam em `%APPDATA%\DEPTHGATE` e **não** são apagados ao desinstalar.
- O co-op local por rede (LAN) não funciona nesta versão (o servidor só aceita a própria máquina).
- Versão do programa: campo `version` do `package.json` desta pasta (suba a cada lançamento).

## Aviso do Windows (SmartScreen)
- Pela **Steam** não aparece aviso (a Steam não marca os arquivos como "baixados da internet").
- Para baixar direto do site, assine o instalador com um certificado de código **OV** (DigiCert, Sectigo…).
  Coloque o arquivo .pfx (em base64) e a senha como *secrets* do repositório (`WIN_CSC_LINK`, `WIN_CSC_KEY_PASSWORD`)
  e descomente o `env:` no `.github/workflows/instalador-windows.yml`. Use sempre o mesmo certificado: a reputação
  do editor se acumula a cada versão. Nunca coloque o certificado ou a senha dentro do repositório.
