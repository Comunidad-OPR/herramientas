// Revisa la página ya pintada y deja el resultado en <html data-revision="...">.
(async () => {
  await new Promise(r => document.readyState === "complete" ? r() : addEventListener("load", r));
  await document.fonts.ready;
  const fallas = new Set(), nombre = s => s.replace(/["']/g, "").trim().toLowerCase();
  const caras = [...document.fonts];
  const cargada = f => caras.some(c => nombre(c.family) === nombre(f) && c.status === "loaded");
  JSON.parse(document.body.dataset.letras || "[]").forEach(f => { if (!cargada(f)) fallas.add(`La letra ${f} no cargó.`); });
  const textos = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n; (n = w.nextNode());) {
    const el = n.parentElement, t = n.textContent.trim();
    if (!t || el.closest("script,style,title,defs")) continue;
    const s = getComputedStyle(el);
    if (s.display === "none" || s.visibility === "hidden") continue;
    const fam = s.fontFamily.split(",")[0];
    if (!cargada(fam)) fallas.add(`"${t.slice(0, 30)}" sale con letra del sistema (${nombre(fam)}).`);
    const r = document.createRange(); r.selectNodeContents(n);
    for (const c of r.getClientRects()) if (c.width > 1) textos.push({ el, t: t.slice(0, 30), c });
  }
  const pagina = document.body.getBoundingClientRect();
  for (const { el, t, c } of textos) {
    if (c.right > pagina.right + 2 || c.left < pagina.left - 2 || c.top < pagina.top - 2) fallas.add(`"${t}" se sale de la página.`);
    for (let a = el; a && a !== document.body; a = a.parentElement) {
      const svg = a.tagName.toLowerCase() === "svg";
      if (!svg && !/hidden|clip/.test(getComputedStyle(a).overflow)) continue;
      const m = a.getBoundingClientRect();
      if (c.right > m.right + 2 || c.left < m.left - 2 || c.bottom > m.bottom + c.height * .2 || c.top < m.top - c.height * .2) fallas.add(`"${t}" queda cortado.`);
    }
  }
  for (let i = 0; i < textos.length; i++) for (let j = i + 1; j < textos.length; j++) {
    const a = textos[i], b = textos[j];
    if (a.el === b.el || a.el.contains(b.el) || b.el.contains(a.el) || a.el.closest(".mal")) continue;
    const x = Math.min(a.c.right, b.c.right) - Math.max(a.c.left, b.c.left);
    const y = Math.min(a.c.bottom - a.c.height * .18, b.c.bottom - b.c.height * .18) - Math.max(a.c.top + a.c.height * .18, b.c.top + b.c.height * .18);
    if (x > 3 && y > 3) fallas.add(`"${a.t}" y "${b.t}" se enciman.`);
  }
  const dibujos = [...document.querySelectorAll("svg,img")].filter(d => !d.parentElement.closest("svg"));
  for (const { el, t, c } of textos) {
    if (el.closest("svg,.mal")) continue;
    for (const d of dibujos) {
      const m = d.getBoundingClientRect();
      if (m.width >= innerWidth * .95 && m.height >= c.height * 12) continue; // fondo de la pieza
      const x = Math.min(c.right, m.right) - Math.max(c.left, m.left), y = Math.min(c.bottom, m.bottom) - Math.max(c.top, m.top);
      if (x > 0 && y > 0 && x * y > c.width * c.height * .2) fallas.add(`"${t}" se monta sobre un dibujo.`);
    }
  }
  document.querySelectorAll("img").forEach(i => { if (!i.naturalWidth) fallas.add("Hay una imagen que no cargó."); });
  if (document.documentElement.scrollWidth > innerWidth + 2) fallas.add("La página se desborda hacia un lado.");
  document.documentElement.dataset.alto = document.documentElement.scrollHeight;
  document.documentElement.dataset.revision = JSON.stringify([...fallas].slice(0, 20));
})();
