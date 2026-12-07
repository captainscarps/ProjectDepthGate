"""p216.277 — Códice: gravuras dos biomas mais bonitas e heróis que não apareciam.
- Biomas: a imagem passa a preencher a moldura sem esticar (recorte "cover"), moldura de couro + filete dourado
  duplo, cravos nos cantos, sombra interna e faixa com o título da região. Saem a "VISTA TOPOGRÁFICA", a rosa dos
  ventos e a barra "50 braças" (não combinavam com gravuras). Subtítulo sem "Topografia •".
- Heróis: as folhas mk4b-<classe> são carregadas sob demanda no jogo; o Códice só mostrava "[ Nome ]" quando a folha
  ainda não tinha sido carregada. Agora o Códice carrega a folha base do herói da página e redesenha.
  O quadro do herói ganhou fundo em degradê, chão com sombra e o retrato do rosto ao lado.
- Toda a tipografia do livro em Georgia (o Courier caía em fontes diferentes conforme o aparelho).
Idempotente."""
import os, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "assets", "index-D6qIWtA7-p209.js")
s = open(B, encoding="utf-8").read()
if "/*cx-visual*/" in s: print("já aplicado"); raise SystemExit(0)
i = s.index("class __CodexScene"); j = s.index("\n}\n", i)
c = s[i:j]

def rep(old, new, n=1):
    global c
    assert c.count(old) == n, (c.count(old), old[:80]); c = c.replace(old, new)

# ---- biomas: moldura nova
a = c.index("    // Canvas do Mapa Topográfico"); b = c.index("    L.add(fg);\n", a) + len("    L.add(fg);\n")
c = c[:a] + r'''    /*cx-visual*/ const mapX = LX + 8, mapY = 68, mapW = PW - 16, mapH = 116;
    const mapKey = `codex-map-${b.id}`;
    const mg = this.add.graphics();
    mg.fillStyle(0x2a1a0c, 0.35).fillRoundedRect(mapX + 2, mapY + 3, mapW, mapH, 4);          // sombra no papel
    mg.fillStyle(0x3a2412, 1).fillRoundedRect(mapX, mapY, mapW, mapH, 4);                     // couro
    mg.fillStyle(0x120c07, 1).fillRect(mapX + 5, mapY + 5, mapW - 10, mapH - 10);
    L.add(mg);
    const ix = mapX + 6, iy = mapY + 6, iw = mapW - 12, ih = mapH - 12;
    if (this.textures.exists(mapKey)) {
      const src = this.textures.get(mapKey).getSourceImage(), sw = src.width, sh = src.height;
      const k = Math.max(iw / sw, ih / sh), cw = iw / k, ch = ih / k;
      const im = this.add.image(ix, iy, mapKey).setOrigin(0, 0);
      im.setCrop((sw - cw) / 2, (sh - ch) * 0.45, cw, ch); im.setScale(k);
      im.x = ix - ((sw - cw) / 2) * k; im.y = iy - ((sh - ch) * 0.45) * k;
      L.add(im);
    } else {
      L.add(this.add.text(ix + iw / 2, iy + ih / 2, "…", { fontFamily: "Georgia, serif", fontSize: "16px", color: "#8a6a40" }).setOrigin(.5));
      try {
        this.load.image(mapKey, `assets/images/codex_maps/map_${b.id}.jpg?v=5.72`);
        this.load.once("complete", () => { if (this.sys?.isActive?.() && this.spread === (this.BIOMES_START + idx)) this.render() });
        this.load.start();
      } catch (err) {}
    }
    const fg = this.add.graphics();
    for (let q = 0; q < 9; q++) {                                                              // sombra interna (vinheta)
      const al = 0.30 * (1 - q / 9);
      fg.fillStyle(0x000000, al).fillRect(ix + q, iy + q, iw - 2 * q, 1).fillRect(ix + q, iy + ih - 1 - q, iw - 2 * q, 1)
        .fillRect(ix + q, iy + q, 1, ih - 2 * q).fillRect(ix + iw - 1 - q, iy + q, 1, ih - 2 * q);
    }
    fg.fillStyle(0x0a0603, 0.62).fillRect(ix, iy + ih - 15, iw, 15);                           // faixa do título
    fg.lineStyle(1, 0xc9a24a, 0.55).lineBetween(ix + 10, iy + ih - 15, ix + iw - 10, iy + ih - 15);
    fg.lineStyle(1.5, 0xc9a24a, 0.95).strokeRect(mapX + 3.5, mapY + 3.5, mapW - 7, mapH - 7);   // filete dourado duplo
    fg.lineStyle(1, 0xe8c873, 0.55).strokeRect(ix - .5, iy - .5, iw + 1, ih + 1);
    for (const [px, py] of [[mapX + 3.5, mapY + 3.5], [mapX + mapW - 3.5, mapY + 3.5], [mapX + 3.5, mapY + mapH - 3.5], [mapX + mapW - 3.5, mapY + mapH - 3.5]]) {
      fg.fillStyle(0x6b4a1c, 1).fillCircle(px, py, 3.6); fg.fillStyle(0xe8c873, 1).fillCircle(px, py, 2.4); fg.fillStyle(0xfff0c0, .9).fillCircle(px - .7, py - .7, .8);
    }
    for (const [px, py] of [[mapX + mapW / 2, mapY + 3.5], [mapX + mapW / 2, mapY + mapH - 3.5]])
      fg.fillStyle(0xe8c873, 1).fillTriangle(px - 4, py, px, py - 2.6, px + 4, py).fillTriangle(px - 4, py, px, py + 2.6, px + 4, py);
    L.add(fg);
    L.add(this.add.text(ix + iw / 2, iy + ih - 7.5, `✦  ${b.title}  ✦`, { fontFamily: "Georgia, serif", fontStyle: "italic", fontSize: "8px", color: "#ecd79b" }).setOrigin(.5).setResolution(2));
''' + c[b:]
rep("`Topografia • ${b.title}`", "b.danger ? `${__L3('Grau de perigo', 'Danger', 'Peligro')}  ${b.danger}` : b.title")
rep("const legY = 188;", "const legY = 192;")

# ---- heróis: carrega a folha base e quadro novo
a = c.index("    // Moldura do Retrato / Sprite"); b = c.index("    // Painel de Origem Cósmica", a)
c = c[:a] + r'''    // Moldura do herói (p216.277)
    const fx = LX + 8, fy = 68, fw = PW - 16, fh = 96, fBox = this.add.graphics();
    fBox.fillStyle(0x1c2a3a, 0.35).fillRoundedRect(fx + 2, fy + 3, fw, fh, 5);
    for (let q = 0; q < 24; q++) { const t = q / 23; fBox.fillStyle(Phaser.Display.Color.GetColor(14 + 30 * t | 0, 20 + 34 * t | 0, 30 + 40 * t | 0), 1).fillRect(fx, fy + fh * q / 24, fw, fh / 24 + 1) }
    fBox.fillStyle(0x000000, 0.35).fillEllipse(fx + fw * 0.62, fy + fh - 11, 70, 10);
    fBox.lineStyle(1.5, 0xc9a24a, 0.9).strokeRoundedRect(fx, fy, fw, fh, 5);
    fBox.lineStyle(1, 0xe8c873, 0.35).strokeRoundedRect(fx + 3, fy + 3, fw - 6, fh - 6, 4);
    L.add(fBox);
    const cls = String(h.id || "").toLowerCase(), pKey = `codex-hh-${cls}`;
    if (this.textures.exists(pKey)) {                                     // retrato do rosto
      const pr = this.add.image(fx + 50, fy + fh / 2, pKey).setDisplaySize(72, 72);
      const rg = this.add.graphics(); rg.lineStyle(1.5, 0xc9a24a, .8).strokeCircle(fx + 50, fy + fh / 2, 36.5);
      L.add([pr, rg]);
    }
    const sKey = h.spriteKey;
    if (this.textures.exists(sKey)) {
      const layout = this.cache?.json?.get?.(`${sKey}-layout`);
      const footY = (layout?.footY ?? 119) / 128;
      const sp = this.add.sprite(fx + fw * 0.62, fy + fh - 10, sKey, layout?.map?.idle?.[0] ?? 0)
        .setScale(1.25 * (layout?.hires ?? 1)).setOrigin(0.5, footY);
      if (!this.anims.exists(`${sKey}-idle`) && layout?.map?.idle) try { this.anims.create({ key: `${sKey}-idle`, frames: layout.map.idle.map(f => ({ key: sKey, frame: f })), frameRate: 4, repeat: -1 }) } catch (e) {}
      this.anims.exists(`${sKey}-idle`) && sp.play(`${sKey}-idle`);
      L.add(sp);
    }
    if (!this.textures.exists(sKey) || !this.textures.exists(pKey)) {
      if (!this.textures.exists(sKey)) L.add(this.add.text(fx + fw * 0.62, fy + fh / 2, "…", { fontFamily: "Georgia, serif", fontSize: "16px", color: "#a8c0d8" }).setOrigin(0.5));
      try {
        let n = 0;
        if (!this.textures.exists(sKey)) { const d = typeof __HDEF !== "undefined" && __HDEF.get(sKey);
          if (d) { __hBypass++; try { d.type === "spritesheet" ? this.load.spritesheet(sKey, d.url, d.cfg) : this.load.image(sKey, d.url) } finally { __hBypass-- } n++ } }
        if (!this.textures.exists(pKey) && cls) { this.load.image(pKey, `assets/pixel-art/heroes-p/${cls}-hud.png`); n++ }
        if (n && !this.__hLoad?.[idx]) { (this.__hLoad ||= {})[idx] = 1;
          this.load.once("complete", () => { if (this.sys?.isActive?.() && this.spread === this.HEROES_START + idx) this.render() }); this.load.start() }
      } catch (e) {}
    }

''' + c[b:]
c = c.replace("'Courier New', monospace", "Georgia, serif")
s = s[:i] + c + s[j:]
open(B, "w", encoding="utf-8").write(s)
M = os.path.join(ROOT, "Projeto atualizado", "assets", "index-D6qIWtA7-p209.js")
os.path.isdir(os.path.dirname(M)) and shutil.copyfile(B, M)
print("OK — códice")
