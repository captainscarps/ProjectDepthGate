# O Último Portão (Dunmere): de onde vem cada recurso

Missão exclusiva do Draven (Guerreiro), p216.431. As folhas compradas nunca entram no repositório: só a arte já composta
(`assets/pixel-art/dunmere/`). Para refazer o mapa: `DUN_PACK=/pasta/dos/pacotes python3 -I scripts/build_dunmere.py`.

## 1. Reaproveitado dos três pacotes comprados
206 recortes, retirados das folhas e catalogados por nome em `scripts/build_dunmere.py` (dicionário `P`).

| Pacote | Onde aparece |
|---|---|
| Medieval Siege Castle, folhas de 2048 px | muralhas, torres, portaria monumental, torre da família, casas, forja, taverna, estábulo, bancas de mercado, bandeiras |
| Medieval Siege Castle, folhas de 768 px | tendas, paliçadas, torres de vigia, jaula, escadas, catapultas, balista, armas, sacos, caixas, barris, rochas, hortas, poço, bonecos de treino, braseiros e corvos |
| Medieval War Ruins | cavalos, carroças, muros quebrados, árvores queimadas, elmos, tochas, entulho |
| Viking | barcos menores, remos, âncora, redes, choupanas, cercas, pedras de runa, palheiros, lareira e todos os móveis dos sete interiores (camas, mesas, bancos, tapetes, baús, prateleiras, caldeirões, louça) |
| Os três | pisos e texturas do chão: grama, terra, laje, areia, madeira |

Recortes catalogados que ficaram fora do mapa (27): repetidos ou parecidos com os já usados. São `blocos2 muroR0 caldF palicQ sacos0 sacos1
flam0 flam1 guincho2 entul2 cavalet escudoG tendaC tendaE barrAg rochaF vigiaV abrigo pocoV pratC bauA bancoF biombo2 caldB sacoV sacoW` e o
`ariete` lateral (só aparece de costas, por isso foi trocado pelo do item 2).

## 2. Já existia no jogo
Draven (folhas originais sem alteração), esqueletos e fantasma da cripta, ovelha, minimapa, caixas de diálogo, portal, sangue, luz, clima e sombras.

## 3. Criado com o PixelLab
- Gente (128 px, com andar, parado, falar e ofício): Alasdair, Maud, Ishbel, Ewan, Duncan, Morag, Fergus, Eirik, três refugiados, milícia, arqueiro,
  o padeiro e o pastor da taverna. Treze deles andam também de costas e de frente.
- Corvos de Ferro: saqueador, parede de escudo, arqueiro de fogo, fúria (andar, parado, golpe, dano, queda, costas e frente).
- Jarl Hrafn (192 px, 16 linhas): fase com escudo e fase com dois machados.
- Rostos de diálogo, barcos longos inteiros e queimados, farol, tenda do Jarl, grade do portão, sino, aríete visto de costas, broche.

## 4. Som
ElevenLabs: ambiente, mais de 30 efeitos, duas músicas e as vozes em inglês. Draven e a Guardiã usam a mesma voz Kokoro do resto do jogo.

## 5. Produzido depois (p216.432)
Draven com o balde, com o saco no ombro (lado, frente e costas) e lutando com os punhos: `characters/warrior-dun.png`, a partir dos quadros que o
jogo já usava. Duncan, Morag, Fergus e o arqueiro andando de frente e de costas. O desenho do Jarl Hrafn é o definitivo.

## 6. Revisão de acabamento (p216.435)
- Chão: lajes, seixos, rocha e tábuas geradas por código (`mosaico` e `tabuas` em `build_dunmere.py`), sem ladrilho repetido; terra, grama e areia por paleta e ruído.
- Muralha: seção única com parapeitos; o da frente é objeto e entra na profundidade. `invisiveis()` em `build_dunmere_grava.py` lista todo bloqueio ao lado do caminho sem nada desenhado em cima.
- Escala: barracas, cavalos, carroças, pedras, poço e torres de vigia vêm agora das folhas de 2048 px (`HD`).
- PixelLab (`scripts/gerar_dunmere2.py`): corvo e gaivota em voo, casa de pedra das Terras Altas.
- Sombras: `scripts/sombra_chao.py` (mapas pintados), `cenario-vivo.js` (objetos) e `sombras-chao.js` (quem anda).

## 7. Profundidade (p216.436)
- Escadas: `escadaN` (muralha) e `escadaP` (falésia), montadas com `degraus` + `guarda`. O nível alto vai em `alto` (dunmere-data.js).
- Camadas: parapeito de trás é objeto (`TRAS`); parapeito lateral e mureta (`parV*`) mudam de camada conforme o herói esteja em cima ou no chão (dunmere.js).
- Casas: `monta` (corpo contínuo + portal que avança), `volume` (beiral, telhado, pé da parede). Terreno: `rodeiras`, `pisado`, `lama`, `espalha`.
- PixelLab: varal, secador de peixe, manta de cerco, cruz celta, estátua do antepassado e tapeçaria.

## 8. Paredes invisíveis e carga (p216.438)
- O mapa de base só tem chão dentro dos retângulos de `SET`; o que sobra entre eles é parede sem desenho. `VIAS` (build_dunmere_grava.py) abre esses trechos e `base32()` lista qualquer lugar livre sem chão: a lista tem de sair vazia.
- `warrior-dun.png`: alfa 254 marca o que o herói carrega (não recebe a cor da armadura). Armadura lendária (`-nh`) usa as cores da folha de elmo.

## 9. Entradas e saídas de gente (p216.439)
- À vista do jogador ninguém nasce nem é apagado: `__upChega` traz a pessoa andando (de onde estava, da beira da tela ou de uma porta) e `N.some()` a leva embora do mesmo jeito. `N.some(1)` apaga na hora: só com a tela escura.
- Na missão: `poe` muda uma pessoa de lugar, `troca` muda um grupo inteiro, `encara` vira as duplas uma para a outra.
- Costa: `costa` é uma curva contínua; a borda oeste da areia e a terra do campo usam ruído com distância, nunca retângulo.

## 10. Finais, brecha e chefe (p216.440)
- Escolha em `upE.p.esc` (1 abre de manhã, 2 fechado com guarda), lida por `__UP.esc(S)`. Falas: `fim1/2`, `pos/pos2`, `volta1/2`, `hub1/2`, `castelo1/2`, `rei/reiSela/reiLuta`.
- `gente-*.png`: TODAS as folhas olham para a esquerda. Quem foi desenhado para a direita leva 1 em `GENTE` (build_dunmere_gente.py); conferir a linha de caminhada ao acrescentar alguém.
- Brecha: `brecha()` em build_dunmere_grava.py gera o remendo de chão `brecha` e as cargas `entB1..3`; `corteV` corta os parapeitos laterais enquanto ela existe.
- Piso que termina: `soleira()` (laje inteira ou nenhuma). Jarl: golpes em `Z.dbg.golpes`.
