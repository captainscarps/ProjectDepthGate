# Instruções do projeto DEPTHGATE

As regras completas estão em [AGENTS.md](AGENTS.md) — leia antes de publicar.

## REGRA OBRIGATÓRIA (resumo)

**Toda vez que publicar uma versão nova, atualize SEMPRE as notas de atualização do botão "✦ NOVIDADES" do menu**
(`assets/novidades.json`): a versão nova no topo, com data, título e linhas escritas para o jogador. A verificação
(`.agents/skills/verify-and-publish/scripts/verify-all.js`) falha se isso faltar. Vale para qualquer app ou conta que
mexer neste repositório.
