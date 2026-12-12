// DEPTHGATE — versão para computador (Windows). Scarpille Games.
// O jogo é a mesma versão web: um servidor interno (só nesta máquina, 127.0.0.1) entrega os arquivos de resources/game
// para a janela do jogo. A porta é fixa para o endereço não mudar — os saves (localStorage) ficam guardados pelo
// endereço, dentro de %APPDATA%\DEPTHGATE.
const { app, BrowserWindow, shell, session, Menu } = require("electron");
const http = require("http"), fs = require("fs"), path = require("path");
const PORT = 47265, HOST = "127.0.0.1";
const GAME = app.isPackaged ? path.join(process.resourcesPath, "game") : path.join(__dirname, "game");
const MIME = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".mjs": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8",
  ".json": "application/json; charset=utf-8", ".webmanifest": "application/manifest+json; charset=utf-8", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
  ".gif": "image/gif", ".webp": "image/webp", ".svg": "image/svg+xml", ".ico": "image/x-icon", ".mp3": "audio/mpeg", ".ogg": "audio/ogg", ".wav": "audio/wav",
  ".mp4": "video/mp4", ".webm": "video/webm", ".woff": "font/woff", ".woff2": "font/woff2", ".ttf": "font/ttf", ".otf": "font/otf" };
let signal = null; try { signal = require("./signal.cjs") } catch (e) {}

function startServer() {
  return new Promise((ok, fail) => {
    const srv = http.createServer((req, res) => {
      const u = new URL(req.url, `http://${HOST}:${PORT}`); let p = decodeURIComponent(u.pathname);
      if (p.startsWith("/api/signal/") && signal?.handleP2PSignal?.(req, res, p, u)) return;
      if (p.endsWith("/")) p += "index.html";
      const file = path.normalize(path.join(GAME, p));
      if (!file.startsWith(GAME)) { res.writeHead(403); return res.end() }
      fs.readFile(file, (err, data) => {
        if (err) { res.writeHead(404); return res.end("404") }
        res.writeHead(200, { "Content-Type": MIME[path.extname(file).toLowerCase()] || "application/octet-stream", "Cache-Control": "no-cache" });
        res.end(data);
      });
    });
    srv.on("error", fail); srv.listen(PORT, HOST, () => ok(srv));
  });
}

let win = null;
async function createWindow() {
  // cada versão nova instalada traz arquivos novos: limpa o cache do service worker (os saves continuam)
  try { await session.defaultSession.clearStorageData({ storages: ["serviceworkers", "cachestorage"] }) } catch (e) {}
  win = new BrowserWindow({
    width: 1280, height: 720, minWidth: 960, minHeight: 540, backgroundColor: "#000000", title: "DEPTHGATE",
    icon: path.join(GAME, "app_icon.ico"), autoHideMenuBar: true, show: false,
    webPreferences: { contextIsolation: true, nodeIntegration: false, sandbox: true, backgroundThrottling: false, devTools: !app.isPackaged },
  });
  Menu.setApplicationMenu(null);
  win.once("ready-to-show", () => { win.maximize(); win.show() });
  win.webContents.setWindowOpenHandler(({ url }) => { if (/^https?:/i.test(url) && !url.startsWith(`http://${HOST}:${PORT}`)) shell.openExternal(url); return { action: "deny" } });
  win.webContents.on("before-input-event", (e, i) => {   // F11 / Alt+Enter: tela cheia
    if (i.type === "keyDown" && (i.key === "F11" || (i.key === "Enter" && i.alt))) { win.setFullScreen(!win.isFullScreen()); e.preventDefault() }
  });
  win.loadURL(`http://${HOST}:${PORT}/index.html`);
}

if (!app.requestSingleInstanceLock()) app.quit();
else {
  app.on("second-instance", () => { if (win) { win.isMinimized() && win.restore(); win.focus() } });
  app.whenReady().then(async () => {
    try { await startServer() } catch (e) {
      const { dialog } = require("electron");
      dialog.showErrorBox("DEPTHGATE", `Não foi possível iniciar o jogo (porta ${PORT} ocupada por outro programa).\nFeche o outro programa e abra o DEPTHGATE de novo.`);
      return app.quit();
    }
    createWindow();
  });
  app.on("window-all-closed", () => app.quit());
}
