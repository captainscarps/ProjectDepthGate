// Copia SÓ os arquivos do jogo (a versão web da raiz do repositório) para desktop/game e gera o signal.cjs
// (sinalização do co-op, tirada do server.cjs para continuar igual à versão web). Roda antes de cada build.
const fs = require("fs"), path = require("path");
const ROOT = path.resolve(__dirname, ".."), OUT = path.join(__dirname, "game");
const KEEP = ["index.html", "assets", "icons", "manifest.webmanifest", "sw.js", "version.json", "asset-versions.json", "app_icon.ico"];
fs.rmSync(OUT, { recursive: true, force: true }); fs.mkdirSync(OUT, { recursive: true });
let n = 0, bytes = 0;
function copy(src, dst) {
  const st = fs.statSync(src);
  if (st.isDirectory()) { fs.mkdirSync(dst, { recursive: true }); for (const f of fs.readdirSync(src)) copy(path.join(src, f), path.join(dst, f)); return }
  if (/\.(psd|aseprite|kra|xcf|blend|py|md)$/i.test(src)) return;   // arquivos de trabalho não vão para o jogo instalado
  fs.copyFileSync(src, dst); n++; bytes += st.size;
}
for (const k of KEEP) { const s = path.join(ROOT, k); if (fs.existsSync(s)) copy(s, path.join(OUT, k)); }
const sv = fs.readFileSync(path.join(ROOT, "server.cjs"), "utf8");
const a = sv.indexOf("// WebRTC P2P Signaling Store"), b = sv.indexOf("const server = http.createServer");
if (a < 0 || b < 0) throw new Error("server.cjs mudou: não achei a parte da sinalização do co-op");
fs.writeFileSync(path.join(__dirname, "signal.cjs"), "// GERADO por sync-game.cjs a partir do server.cjs — não editar aqui\n" + sv.slice(a, b) + "\nmodule.exports = { handleP2PSignal };\n");
console.log(`jogo copiado: ${n} arquivos, ${(bytes / 1048576).toFixed(0)} MB`);
