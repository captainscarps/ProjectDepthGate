/* ══ Jogo sem emoji (p216.321) ═════════════════════════════════════════════════════════════════════════════════════
   O celular desenha certos caracteres como emoji colorido (▶, ⚔, 🔒, 💀, 🎒…). Todo texto do jogo passa por aqui
   antes de ser desenhado: as setas e marcas viram sinais tipográficos comuns (►, ◄, ✓, ×, †) e os demais emojis
   saem do texto. As conquistas usam ícones desenhados (ui/icon-trofeu.png, icon-cadeado.png). */
const __SE_MAP = { "▶": "►", "◀": "◄", "✔": "✓", "✅": "✓", "☑": "✓", "✖": "×", "❌": "×", "⚠": "!", "☠": "†", "⏸": "||", "⭐": "★", "🔶": "◆" }, __SE_ONE = { "🔒": "—" };
const __SE_TXT = "▶◀✔✖⚒♥⚔☠⚓⚠❄⚙❤⏸☀✂✈☎☑✏✒✳✴❇‼⁉〰〽㊗㊙♠♣♦♨⚕⚖⚗⚛⚜⚰⚱☢☣☯☮✝✡☸☪☦☘♀♂⚧";
const __SE_RX = new RegExp(`(?:\\p{Emoji_Presentation}|[${__SE_TXT}]|[\\u{1F5E1}\\u{1F6E1}\\u{1F441}\\u{1F5E3}\\u{1F3F9}])[\\u{FE0E}\\u{FE0F}\\u{200D}]* ?`, "gu");
const __SE_Q = /[←-⯿〰〽㊗㊙\u{1F000}-\u{1FAFF}]/u;
function __semEmoji(t) {
  if (typeof t !== "string" || !__SE_Q.test(t)) return t;
  const one = t.trim();
  let o = t.replace(__SE_RX, m => { const c = [...m][0], r = __SE_MAP[c]; return r == null ? "" : r + (m.endsWith(" ") ? " " : "") });
  if (o !== t) { o = o.replace(/ {2,}/g, " ").replace(/ +$/gm, ""); if (!o.trim() && one) { const c = [...one][0]; o = __SE_MAP[c] ?? __SE_ONE[c] ?? "" } }
  return o;
}
window.__semEmoji = __semEmoji;
{const T = j.GameObjects.Text.prototype, S0 = T.setText;
  T.setText = function (v) { try { v = Array.isArray(v) ? v.map(__semEmoji) : __semEmoji(v) } catch (e) {} return S0.call(this, v) }}
