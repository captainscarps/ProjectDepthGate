"""
Campanha: quarto espaço de save (SAVE 4), igual ao Modo Infinito. p216.427. Re-executável.
A limpeza do "Novo jogo" (jogo-novo.js) e a nuvem já tratam as chaves do espaço 4; aqui mudam só a lista de espaços e a
recuperação de heróis pela cópia de segurança, que parava no terceiro.
"""
import os
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "index-D6qIWtA7-p209.js")
s = open(B, encoding="utf-8").read()
for old, new in ((",__kC=[1,2,3],", ",__kC=[1,2,3,4],"),
                 ('for (let n = 1; n <= 3; n++) { const raw = localStorage.getItem(Wt("campaign", n));',
                  'for (const n of __kC) { const raw = localStorage.getItem(Wt("campaign", n));'),
                 # moldura com a largura dos quatro cartões (a mesma do Infinito) e o subtítulo que ficava em português no inglês
                 ('e-(i==="endless"?292:i==="campaign"?262:230),22,i==="endless"?584:i==="campaign"?524:460,318)', 'e-292,22,584,318)'),
                 ('t==="new"?W("sv.chooseWhere"):"ESCOLHA UM ESPAÇO PARA CONTINUAR"', 't==="new"?W("sv.chooseWhere"):__L3("ESCOLHA UM ESPAÇO PARA CONTINUAR","CHOOSE A SLOT TO CONTINUE","ELIGE UN ESPACIO PARA CONTINUAR")')):
    assert s.count(old) + s.count(new) == 1, old
    s = s.replace(old, new)
open(B, "w", encoding="utf-8").write(s)
print("campanha com 4 saves")
