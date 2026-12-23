/* p216.387: nomes de teclas que saíam cortados ou em código ("NUM", "Numpad5"). Curto na barra de habilidades, por extenso nas opções e dicas. */
try {
  const OP = { Add: "+", Subtract: "-", Multiply: "*", Divide: "/", Decimal: ".", Enter: "↵" };
  const SHORT = { Tab: "TAB", Enter: "ENT", Backspace: "BKS", CapsLock: "CAP", ControlLeft: "CTL", ControlRight: "CTL", AltLeft: "ALT", AltRight: "ALT", Backquote: "'", Minus: "-", Equal: "=", BracketLeft: "[", BracketRight: "]", Semicolon: ";", Quote: "'", Comma: ",", Period: ".", Slash: "/", Backslash: "\\", IntlBackslash: "\\", IntlRo: "/", Insert: "INS", Delete: "DEL", Home: "HOM", End: "END", PageUp: "PGU", PageDown: "PGD" };
  const LONG = { ArrowUp: ["SETA ACIMA", "UP ARROW"], ArrowDown: ["SETA ABAIXO", "DOWN ARROW"], ArrowLeft: ["SETA ESQUERDA", "LEFT ARROW"], ArrowRight: ["SETA DIREITA", "RIGHT ARROW"], Space: ["ESPAÇO", "SPACE"], Tab: ["TAB", "TAB"], Enter: ["ENTER", "ENTER"], Backspace: ["BACKSPACE", "BACKSPACE"], ControlLeft: ["CTRL", "CTRL"], ControlRight: ["CTRL DIREITO", "RIGHT CTRL"], AltLeft: ["ALT", "ALT"], AltRight: ["ALT DIREITO", "RIGHT ALT"], PageUp: ["PAGE UP", "PAGE UP"], PageDown: ["PAGE DOWN", "PAGE DOWN"], CapsLock: ["CAPS LOCK", "CAPS LOCK"] };
  const np = c => { const m = /^Numpad(.+)$/.exec(c || ""); return m ? OP[m[1]] ?? m[1] : null };
  { const K0 = __keyLabel; __keyLabel = function (c) { const n = np(c); return n != null ? "N" + n : SHORT[c] ?? K0(c) } }
  { const Q0 = qr; qr = function (c) { const n = np(c); return n != null ? "NUM " + n : LONG[c] ? __L3(LONG[c][0], LONG[c][1], LONG[c][1]) : SHORT[c] ?? Q0(c) } }
} catch (e) { console.warn("[teclas]", e) }
