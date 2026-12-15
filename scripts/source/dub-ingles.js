/* DUBLAGEM SÓ EM INGLÊS (p216.351): a dublagem em português fica oculta até ser finalizada (arquivos em assets/audio/voice/pt continuam no projeto).
   - o ajuste "Dublagem" só oferece English / Desligado (ver scripts/patch_dub_en.py);
   - qualquer valor salvo "pt" vira "en"; o manifesto é limpo das entradas "pt" ao carregar, então nem o fallback toca português.
   Para reativar depois: remover este bloco (__DUBEN__) e reverter patch_dub_en.py. */
{ const __k0 = Kt; Kt = function () { const s = __k0(); if (s && s.voiceLang === "pt") s.voiceLang = "en"; return s };
  __dubLang = function () { try { const v = Kt().voiceLang || "en"; return v === "off" ? "off" : "en" } catch (e) { return "en" } };
  window.__dubLang = __dubLang;
  const strip = () => { const m = __DUB.m; if (m && m.d && !m.__en && Object.keys(m.d).length) { for (const id in m.d) { const D = m.d[id]; delete D.pt; if (D.byClass) delete D.byClass.pt } m.__en = 1 } };
  setInterval(strip, 400); strip(); }
