// Botones de los README: Claude primero y ChatGPT al lado, mismo tamaño.
// Sin logotipos de Anthropic ni de OpenAI: sus reglas piden permiso escrito para usarlos.
// Uso: node botones.js <carpeta que contiene los repositorios>
const fs = require('fs'), path = require('path');
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const raiz = path.resolve(process.argv[2]);
const font = fs.readFileSync(path.join(raiz, 'diseno-con-tu-marca/diseno-con-tu-marca/assets/archivo-wdth.woff2')).toString('base64');
const COLOR = { 'boton-descargar.webp': ['#d97757', '#17181b'], 'boton-descargar-oro.webp': ['#d2ac5c', '#17181b'], 'boton-descargar-azul.webp': ['#2f5fd0', '#ffffff'] };
const ico = { bajar: '<path d="M12 4v11m0 0-4.5-4.5M12 15l4.5-4.5M5 20h14"/>', chat: '<path d="M20 12a8 7 0 0 1-8 7 9 9 0 0 1-3-.5L4 20l1.5-3.5A7 7 0 0 1 4 12a8 7 0 0 1 16 0z"/>', lista: '<path d="M9 7h11M9 12h11M9 17h11M4 7h.01M4 12h.01M4 17h.01"/>' };
const boton = (texto, icono, [fondo, tinta], borde) => `<style>@font-face{font-family:A;src:url(data:font/woff2;base64,${font}) format('woff2')}
body{margin:0;background:transparent}b{display:flex;align-items:center;justify-content:center;gap:10px;box-sizing:border-box;width:240px;height:52px;border-radius:26px;background:${fondo};color:${tinta};border:2px solid ${borde || fondo};font:700 17px A,sans-serif}</style>
<b><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">${ico[icono]}</svg>${texto}</b>`;
const OSCURO = ['#1d1f24', '#ffffff'];
(async () => {
  const nav = await chromium.launch();
  const p = await nav.newPage({ viewport: { width: 240, height: 52 }, deviceScaleFactor: 3 });
  const guarda = async (html, destino) => {
    await p.setContent(html); await p.evaluate(() => document.fonts.ready);
    const png = (await p.screenshot({ omitBackground: true })).toString('base64');
    const webp = await p.evaluate(async d => { const i = new Image(); i.src = 'data:image/png;base64,' + d; await i.decode();
      const c = document.createElement('canvas'); c.width = i.width; c.height = i.height; c.getContext('2d').drawImage(i, 0, 0); return c.toDataURL('image/webp', 0.95); }, png);
    fs.writeFileSync(destino, Buffer.from(webp.split(',')[1], 'base64'));
  };
  for (const repo of fs.readdirSync(raiz)) {
    const arte = path.join(raiz, repo, 'arte');
    if (!fs.existsSync(arte)) continue;
    for (const [nombre, color] of Object.entries(COLOR))
      if (fs.existsSync(path.join(arte, nombre))) await guarda(boton('Instalar en Claude', 'bajar', color), path.join(arte, nombre));
    if (fs.existsSync(path.join(arte, 'boton-copiar.webp'))) await guarda(boton('Usar en ChatGPT', 'chat', OSCURO, '#8b919c'), path.join(arte, 'boton-copiar.webp'));
    if (fs.existsSync(path.join(arte, 'boton-que-trae.webp'))) await guarda(boton('Ver qué trae', 'lista', OSCURO, '#8b919c'), path.join(arte, 'boton-que-trae.webp'));
  }
  await nav.close();
})();
