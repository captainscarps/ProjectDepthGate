"""p216.296 — START do controle (ação PAUSE) na fase só abre/fecha o menu START.
Antes ele também confirmava o nome, fechava resultado, história, loja, árvore de habilidades e inventário.
Com o menu de Configurações aberto, não faz nada. Idempotente."""
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(R, "assets", "index-D6qIWtA7-p209.js")
s = open(B, encoding="utf-8").read()
OLD = ('d.justDown("PAUSE")&&(this.nameEntry?this.confirmNameEntry(this.padGrid?this.padName:this.nameInputEl?.value??""):'
       'this.result.isVisible()?this.result.handleKey("Escape"):this.storyPanel.visible?this.closeStory():this.blessingPanel.visible||'
       '(this.shopUI.open?this.shopUI.close():this.skillTree.open?this.skillTree.close():this.inventoryUI.open?this.inventoryUI.close():'
       'this.settingsPanel.open||this.pauseMenu.toggle()))')
NEW = ('d.justDown("PAUSE")&&/*__STARTMENU__*/(this.settingsPanel.open||(this.pauseMenu.open?this.pauseMenu.toggle():'
       '(this.nameEntry||this.result.isVisible()||this.storyPanel.visible||this.blessingPanel.visible||this.shopUI.open||'
       'this.skillTree.open||this.inventoryUI.open||this.pauseMenu.toggle())))')
if "/*__STARTMENU__*/" in s: print("já aplicado"); raise SystemExit(0)
assert s.count(OLD) == 1, s.count(OLD)
s = s.replace(OLD, NEW)
open(B, "w", encoding="utf-8").write(s)
print("OK — START só abre/fecha o menu START")
