# Regras do projeto DEPTHGATE (para qualquer agente, app ou conta)

Estas regras valem para quem for mexer neste repositório — Claude, Gemini, Codex, Cursor ou outro app, em qualquer conta.
Leia antes de publicar.

## REGRA OBRIGATÓRIA: notas de atualização do menu

**Toda vez que publicar uma versão nova, atualize SEMPRE as notas de atualização mostradas no botão "✦ NOVIDADES" do menu.**

- Arquivo: `assets/novidades.json`.
- Adicione a versão nova **no topo** da lista `itens`:
  ```json
  {"v": "p216.NNN", "data": "DD/MM/AAAA", "titulo": "Resumo curto", "linhas": ["O que mudou, para o jogador.", "…"]}
  ```
- `v` = a mesma versão do cabeçalho do `LEIA-ME.txt` (`(versão p216.NNN · cache …)`).
- Escreva **para o jogador**, em português simples: o que mudou no jogo, sem nomes de arquivos, funções ou termos técnicos.
  Detalhe técnico vai no `LEIA-ME.txt`, não aqui.
- O menu mostra as 10 primeiras; não precisa apagar as antigas.
- A verificação (`verify-all.js`, etapa 5) **falha** se a versão atual não estiver no topo de `novidades.json` com título e
  pelo menos uma linha, ou se `version.json`/`index.html` estiverem com outra versão. Não publique sem `[SUCESSO]`.
- Se `scripts/build_versao.py` criar uma entrada automática (só com o título), ela vem **sem linhas** e a verificação
  falha de propósito: escreva as linhas.

## Rotina de publicação

1. Suba a versão: `CACHE` em `sw.js` e `?v=` em `index.html` (todas as ocorrências).
2. Adicione a seção nova no topo do `LEIA-ME.txt` (antes da anterior) e atualize o cabeçalho
   `(versão p216.NNN · cache …)`.
3. **Escreva as notas do jogador em `assets/novidades.json`** (regra acima).
4. `python3 scripts/build_asset_versions.py` — gera `asset-versions.json`, `version.json`, a `<meta name="dg-version">` do
   `index.html` e confere se as fontes batem com o bundle (`scripts/verificar_fontes.py`).
5. `node --experimental-vm-modules .agents/skills/verify-and-publish/scripts/verify-all.js` → precisa dar `[SUCESSO]`.
6. Confira que nenhuma chave de API foi parar em arquivo do repositório (chaves só em variável de ambiente / `.env`, que
   está no `.gitignore`; nunca commitar arquivos de teste).
7. `git fetch` e confira que não há commits novos no remoto (`git rev-list --count HEAD..origin/main` = 0); depois
   `git push origin HEAD:main` e `git push origin HEAD:atualizacoes-valdrak-refugio`.

## REGRA OBRIGATÓRIA: gente bem desenhada (pedido repetido do Rafael)

1. **Ninguém desproporcional.** Personagem novo do PixelLab costuma vir com a cabeça grande (1/5 do corpo; os heróis têm 1/6,5).
   Registre o personagem em `scripts/proporcao-tabela.json` e rode `python3 -I scripts/proporcao.py <região>` (ou
   `proporcao_refugio.py`). No jogo: adulto de 41 a 50 px de altura, criança de 30 a 38 px, sempre conferido AO LADO do herói.
2. **Ninguém anda de costas.** Quem anda precisa de lado, costas e frente. Descubra para que lado a folha original olha antes de
   espelhar. Inimigos, chefes e companheiros usam `scripts/source/direcoes.js` (arte: `gerar_direcoes.py` → `build_direcoes.py`).
3. `scripts/validar_gente.py` confere as duas coisas e roda dentro do `verify-all.js`: sem ele verde, não publica.

## Outras regras do projeto

- O jogo roda do bundle `assets/index-D6qIWtA7-p209.js`. Como ele é montado, o que pode ser re-executado e onde mexer
  em cada parte: `scripts/MAPA-DO-CODIGO.md`. Comportamento novo vai de preferência em `scripts/source/ajustes.js`
  (`python3 scripts/patch_ajustes.py`).
- Nunca coloque segredos (Supabase, Google Client Secret, chaves PixelLab/ElevenLabs) em código, commits ou conversas.
- Dublagem: reutilize a voz que cada personagem já usa (`scripts/gravar_valdrak.py`, elenco `CAST`).

## Tamanho do site (limite de 1 GB do GitHub Pages)

- O site publica só o jogo: `_config.yml` deixa de fora `scripts/`, `art-src/` e as outras pastas de trabalho. Pasta nova na raiz que não seja do jogo entra nessa lista.
- Depois de criar imagens, rode `python3 scripts/otimizar_png.py <pasta>` (sem perda, conferido pixel a pixel).
- A dublagem em português (desligada) fica em `scripts/art-src/voz-pt/`, com o manifesto completo; para religar, devolva a pasta a `assets/audio/voice/pt` e as entradas `pt` ao manifesto.
