// Objetos que deben verse reales: teléfono con chat, papel y hoja de cálculo.
// Todo se dibuja a su tamaño natural y se escala; tipografía del sistema, no la de la marca.
const fs = require('fs'), path = require('path');
const SIS = "-apple-system,BlinkMacSystemFont,'SF Pro Text',sans-serif";
const ruido = (f = .8) => 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="300" height="300"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency="${f}" numOctaves="3" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="300" height="300" filter="url(#n)"/></svg>`);
const ic = (d, w, color, extra = '', vb = '0 0 24 24') => `<svg width="${w}" height="${w}" viewBox="${vb}" fill="none" stroke="${color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="display:block;flex:none;${extra}">${d}</svg>`;

// ---------- iPhone 393 × 852 ----------
const barra = hora => `<div style="position:relative;height:54px;display:flex;align-items:center;justify-content:space-between;padding:4px 26px 0 38px;font-size:17px;font-weight:600;color:#000">
<span>${hora}</span><div style="display:flex;gap:7px;align-items:center">
<svg width="19" height="12" viewBox="0 0 19 12" fill="#000"><rect x="0" y="8" width="3.4" height="4" rx="1"/><rect x="5" y="5.6" width="3.4" height="6.4" rx="1"/><rect x="10" y="3" width="3.4" height="9" rx="1"/><rect x="15" y="0" width="3.4" height="12" rx="1"/></svg>
<svg width="17" height="12" viewBox="0 0 17 12" fill="#000"><path d="M8.5 0c3.2 0 6.2 1.2 8.4 3.3l-1.6 1.7C13.5 3.3 11.1 2.3 8.5 2.3S3.500 3.300 1.700 5L.1 3.3C2.3 1.2 5.3 0 8.5 0zm0 4.4c2 0 3.8.8 5.2 2l-1.6 1.7a5.3 5.3 0 0 0-7.200 0L3.3 6.4c1.4-1.200 3.2-2 5.2-2zm0 4.300c.9 0 1.700.3 2.3.9L8.5 12 6.2 9.6c.6-.6 1.400-.9 2.3-.9z"/></svg>
<svg width="28" height="13" viewBox="0 0 28 13"><rect x=".5" y=".5" width="23" height="12" rx="3.800" fill="none" stroke="#0006"/><rect x="2" y="2" width="17" height="9" rx="2.500" fill="#000"/><path d="M25 4.500c1.200.4 1.200 3.600 0 4z" fill="#0006"/></svg></div></div>`;

function iphone(x, y, escala, pantalla, giro = -7) {
  const boton = (izq, t, h) => `<i style="position:absolute;${izq ? 'left:-3px' : 'right:-3px'};top:${t}px;width:4px;height:${h}px;border-radius:2px;background:linear-gradient(90deg,#6d6f73,#c9cbce 45%,#55575b)"></i>`;
  return `<div style="position:absolute;left:${x}px;top:${y}px;width:${421 * escala}px;height:${880 * escala}px">
<div style="position:absolute;left:0;top:0;width:421px;height:880px;transform-origin:0 0;transform:scale(${escala})">
<div style="position:relative;width:421px;height:880px;transform:perspective(2200px) rotateY(${giro}deg);border-radius:70px;padding:4px;background:linear-gradient(145deg,#e4e5e7 0,#7c7e82 12%,#3c3e42 30%,#8f9195 52%,#34363a 74%,#b9bbbe 92%,#5a5c60);box-shadow:-34px 50px 60px rgba(0,0,0,.62),-8px 14px 22px rgba(0,0,0,.55),0 2px 4px rgba(0,0,0,.6)">
${boton(1, 150, 34)}${boton(1, 214, 66)}${boton(1, 296, 66)}${boton(0, 244, 104)}
<div style="width:413px;height:872px;border-radius:66px;background:#050506;padding:10px;box-shadow:inset 0 0 3px 1px #3a3b3f">
<div style="position:relative;width:393px;height:852px;border-radius:56px;overflow:hidden;background:#fff;font-family:${SIS};color:#000;letter-spacing:-.01em">
${pantalla}
<i style="position:absolute;left:134px;top:11px;width:125px;height:36px;border-radius:20px;background:#000"></i>
<i style="position:absolute;left:227px;top:23px;width:11px;height:11px;border-radius:50%;background:radial-gradient(circle,#1d2a4a 0,#07080c 60%)"></i>
<i style="position:absolute;inset:0;background:linear-gradient(118deg,rgba(255,255,255,.10) 0,rgba(255,255,255,.04) 30%,rgba(255,255,255,0) 30.4%);pointer-events:none"></i>
</div></div></div></div></div>`;
}

const fondoChat = () => {
  const formas = ['M-6 -5h12v8h-7l-5 4z', 'M0 -6a6 6 0 1 0 .1 0', 'M0 -7l2 4.5 5 .5-4 3.500 1.500 5-4.500-3-4.500 3 1.500-5-4-3.500 5-.5z', 'M-5 0c3-8 10 0 5 5-5-5-12-13-5-5', 'M-7 -5h14v11h-14zM-3-5v-3h6v3', 'M-6 5a6 6 0 0 1 12 0', 'M-5-5l10 10M5-5l-10 10', 'M-6 0h12M0-6v12', 'M-6 2c2-8 10-8 12 0z', 'M-4-7h8v14h-8z'];
  let n = 11; const az = () => (n = (n * 48271) % 2147483647) / 2147483647;
  let g = '';
  for (let y = 0; y < 21; y++) for (let x = 0; x < 11; x++) g += `<path transform="translate(${(x * 38 + (y % 2) * 19 + az() * 14).toFixed(1)} ${(y * 36 + az() * 14).toFixed(1)}) rotate(${(az() * 360).toFixed(0)}) scale(${(.65 + az() * .6).toFixed(2)})" d="${formas[Math.floor(az() * formas.length)]}"/>`;
  return 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="393" height="756" fill="none" stroke="#e0d6c8" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">${g}</svg>`);
};
const SIN_FOTO = 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="38" height="38"><rect width="38" height="38" fill="#c9ced2"/><circle cx="19" cy="15" r="7.500" fill="#fff"/><path d="M5 38c1-10 7-14 14-14s13 4 14 14z" fill="#fff"/></svg>');
const palomitas = '<svg width="17" height="11" viewBox="0 0 17 11" fill="none" stroke="#34a8eb" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-1px;margin-left:3px"><path d="M1 6l3 3 6-7.500M7 8l1 1 7-7.500"/></svg>';
function globoChat(mio, texto, hora, cola = true) {
  const c = mio ? '#d9fdd3' : '#fff';
  return `<div style="position:relative;max-width:300px;width:fit-content;margin:${cola ? 8 : 3}px 0 0 ${mio ? 'auto' : '0'};background:${c};border-radius:14px;${cola ? (mio ? 'border-top-right-radius:0' : 'border-top-left-radius:0') : ''};padding:7px 10px 6px 11px;font-size:17px;line-height:22px;box-shadow:0 1px 1px rgba(0,0,0,.13)">
${cola ? `<svg width="10" height="14" viewBox="0 0 10 14" style="position:absolute;top:0;${mio ? 'right:-8px' : 'left:-8px;transform:scaleX(-1)'}"><path d="M0 0h8.500c1.500 0 1.800 1.400.8 2.600L0 14z" fill="${c}"/></svg>` : ''}
${texto}<span style="float:right;font-size:11px;color:#667781;margin:9px 0 -2px 10px;line-height:14px">${hora}${mio ? palomitas : ''}</span></div>`;
}

// mensajes: [mio, texto, hora, conCola]; borrador: lo escrito sin enviar
function chat({ hora, nombre, estado = 'en línea', dia = 'Hoy', mensajes, borrador }) {
  const azul = '#007aff';
  const cab = `<div style="background:#f6f5f3;border-bottom:.5px solid #c9c7c3">${barra(hora)}<div style="display:flex;align-items:center;gap:8px;padding:4px 14px 9px 6px">
${ic('<path d="M15 4l-8 8 8 8"/>', 30, azul)}<div style="width:38px;height:38px;border-radius:50%;flex:none;background:url('${SIN_FOTO}') center/cover"></div>
<div style="flex:1;min-width:0"><div style="font-size:17px;font-weight:600;line-height:21px">${nombre}</div><div style="font-size:12px;color:#6d6d72">${estado}</div></div>
${ic('<rect x="2" y="6" width="13" height="12" rx="3"/><path d="M15 11l7-4v10l-7-4z"/>', 27, azul, 'margin-right:14px')}${ic('<path d="M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>', 23, azul)}</div></div>`;
  const cuerpo = `<div style="flex:1;overflow:hidden;background:#efe7de url('${fondoChat()}');padding:10px 16px;display:flex;flex-direction:column;justify-content:flex-end">
<div style="margin:0 auto 4px;background:#fffc;border-radius:8px;padding:4px 12px;font-size:12px;font-weight:600;color:#54656f;box-shadow:0 1px 1px #0001">${dia}</div>
${mensajes.map(([mio, t, h, cola]) => globoChat(mio, t, h, cola !== false)).join('')}</div>`;
  const sendBtn = `<div style="width:38px;height:38px;border-radius:50%;background:#1fa855;display:grid;place-items:center;flex:none">${ic('<path d="M4 20l17-8L4 4v6l11 2-11 2z" fill="#fff" stroke="none"/>', 22, '#fff', 'margin-left:3px')}</div>`, micBtn = `${ic('<rect x="9" y="3" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>', 27, azul, 'margin:0 5px 5px')}`;
  const pie = `<div style="background:#f6f5f3;border-top:.5px solid #c9c7c3;padding:7px 10px 30px;display:flex;align-items:flex-end;gap:8px">
${ic('<path d="M12 5v14M5 12h14"/>', 28, azul, 'margin-bottom:5px')}
<div style="flex:1;background:#fff;border:.5px solid #d4d2ce;border-radius:20px;padding:7px 13px;font-size:17px;line-height:22px;min-height:38px">${borrador ? `${borrador}` : '<span style="color:#a2a2a7">Mensaje</span>'}</div>
${borrador ? sendBtn : micBtn}</div>
<i style="position:absolute;left:127px;bottom:8px;width:139px;height:5px;border-radius:3px;background:#000"></i>`;
  return `<div style="position:absolute;inset:0;display:flex;flex-direction:column">${cab}${cuerpo}${pie}</div>`;
}

// ---------- Papel ----------
// hoja tamaño carta, con grano, dobleces, luz y una segunda hoja debajo
function papel(x, y, w, h, giro, contenido, extra = '') {
  const grano = `url('${ruido(.9)}')`;
  const cara = (g, dy, brillo) => `position:absolute;left:0;top:0;width:${w}px;height:${h}px;transform:translate(0,${dy}px) rotate(${g}deg);background:#f4f1e9;border-radius:2px;filter:brightness(${brillo});box-shadow:0 30px 40px rgba(0,0,0,.55),0 8px 14px rgba(0,0,0,.35),0 1px 2px rgba(0,0,0,.5)`;
  const capa = (s, modo, op = 1) => `<i style="position:absolute;inset:0;background:${s};mix-blend-mode:${modo};opacity:${op};pointer-events:none"></i>`;
  return `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;transform:rotate(${giro}deg)">
<div style="${cara(3.2, 6, .82)}">${capa(grano, 'multiply', .16)}</div>
<div style="${cara(0, 0, 1)};overflow:hidden">${contenido}
${capa(grano, 'multiply', .17)}
${capa('linear-gradient(180deg,transparent 31.6%,rgba(0,0,0,.10) 33%,rgba(255,255,255,.75) 33.5%,transparent 36%,transparent 65%,rgba(0,0,0,.09) 66.4%,rgba(255,255,255,.7) 66.9%,transparent 69%)', 'soft-light')}
${capa('linear-gradient(180deg,rgba(255,255,255,0) 20%,rgba(70,50,20,.07) 33%,rgba(255,255,255,0) 33.3%,rgba(255,255,255,0) 55%,rgba(70,50,20,.07) 66%,rgba(255,255,255,0) 66.3%)', 'multiply')}
${capa('linear-gradient(112deg,rgba(255,255,255,.35) 0,rgba(255,255,255,0) 38%,rgba(60,40,10,.14) 100%)', 'normal', .8)}
</div>${extra}</div>`;
}
const clip = (x, y) => `<svg style="position:absolute;left:${x}px;top:${y}px;filter:drop-shadow(2px 4px 3px rgba(0,0,0,.4))" width="34" height="92" viewBox="0 0 34 92" fill="none" stroke-width="4" stroke-linecap="round"><path d="M25 22v48a9 9 0 0 1-18 0V16a12 12 0 0 1 24 0v56" stroke="#9a9da3"/><path d="M25 22v48a9 9 0 0 1-18 0V16a12 12 0 0 1 24 0v56" stroke="#e8eaee" stroke-width="1.4"/></svg>`;

// ---------- Ventana ----------
function ventana(x, y, w, titulo, cuerpo, fs = 15, extra = '') {
  return `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;border-radius:11px;overflow:hidden;background:#fff;color:#1d1d1f;font-family:${SIS};font-size:${fs}px;box-shadow:0 44px 60px rgba(0,0,0,.6),0 10px 18px rgba(0,0,0,.4),0 0 0 1px rgba(255,255,255,.18);${extra}">
<div style="height:40px;background:linear-gradient(#ecedef,#e2e3e6);display:flex;align-items:center;gap:8px;padding:0 13px;border-bottom:1px solid #cfd1d5">${['#ff5f57', '#febc2e', '#28c840'].map(c => `<i style="width:12px;height:12px;border-radius:50%;background:${c}"></i>`).join('')}<b style="flex:1;text-align:center;font-size:13px;margin-right:52px;color:#3c4043">${titulo}</b></div>${cuerpo}</div>`;
}
const archivo = (ext, color) => `<svg width="30" height="36" viewBox="0 0 30 36" style="flex:none;filter:drop-shadow(0 1px 1px rgba(0,0,0,.25))"><path d="M2 1h18l9 9v24a1 1 0 0 1-1 1H2a1 1 0 0 1-1-1V2a1 1 0 0 1 1-1z" fill="#fff" stroke="#c7c9ce"/><path d="M20 1v9h9z" fill="#e4e6ea" stroke="#c7c9ce"/><text x="15" y="28" font-size="8" font-weight="700" text-anchor="middle" fill="${color}" font-family="sans-serif">${ext}</text></svg>`;

// ---------- Libreta ----------
function libreta(x, y, w, h, giro, lineas, fs) {
  const paso = fs * 1.75;
  const aros = [...Array(Math.floor((w - 30) / 34))].map((_, i) => `<svg style="position:absolute;left:${22 + i * 34}px;top:-17px;filter:drop-shadow(2px 3px 2px rgba(0,0,0,.4))" width="20" height="40" viewBox="0 0 20 40" fill="none" stroke-linecap="round"><ellipse cx="10" cy="31" rx="6" ry="5" fill="#3a3a3d"/><path d="M12 31C2 30 1 4 9 3s9 14 4 20" stroke="#8b8f96" stroke-width="3.500"/><path d="M8 27C3 20 3 5 9 4" stroke="#eef0f3" stroke-width="1.200"/></svg>`).join('');
  return `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;transform:rotate(${giro}deg);background:#f7f4ea;border-radius:4px 4px 10px 10px;box-shadow:0 34px 44px rgba(0,0,0,.6),0 8px 14px rgba(0,0,0,.4)">
<div style="position:absolute;inset:38px 0 0;background:repeating-linear-gradient(180deg,transparent 0,transparent ${paso - 1}px,#a9c3dd ${paso - 1}px,#a9c3dd ${paso}px)"></div><i style="position:absolute;left:40px;top:0;bottom:0;width:1px;background:#e08b86"></i>
<div style="position:absolute;left:52px;top:38px;right:12px;font-family:'Bradley Hand','Noteworthy',cursive;font-size:${fs}px;line-height:${paso}px;color:#23325c;white-space:nowrap">${lineas.join('<br>')}</div>
<i style="position:absolute;inset:0;background:url('${ruido(.9)}');mix-blend-mode:multiply;opacity:.12"></i>${aros}</div>`;
}

// ---------- Hoja de cálculo ----------
// filas: [[celdas], estiloFila]; sel: 'B4'; formula: lo que se ve arriba
function calculo(x, y, w, { titulo, cols, anchos, filas, sel, formula, fs = 15, alto = 30, hojas = ['Precios', 'Ventas'] }) {
  const borde = '#d9dce1', cab = 'background:#f1f3f5;color:#5f6368;font-size:12px;display:flex;align-items:center;justify-content:center';
  const total = anchos.reduce((a, b) => a + b, 0), f = (w - 40) / total;
  const fila = (i, celdas, estilo = '') => `<div style="display:flex;height:${alto}px;border-bottom:1px solid ${borde}">
<div style="width:40px;${cab};border-right:1px solid ${borde};${sel && +sel.slice(1) === i ? 'background:#d8e7d9;color:#0f6b37;font-weight:600' : ''}">${i}</div>
${cols.map((c, k) => { const [txt, est = ''] = [].concat(celdas[k] ?? ''); const es = sel === c + i;
    return `<div style="position:relative;width:${anchos[k] * f}px;border-right:1px solid ${borde};padding:0 9px;display:flex;align-items:center;white-space:nowrap;${k ? 'justify-content:flex-end;' : ''}${estilo};${est};${es ? 'box-shadow:inset 0 0 0 2px #107c41' : ''}">${txt}${es ? `<i style="position:absolute;right:${k === cols.length - 1 ? 0 : -4}px;bottom:-4px;width:7px;height:7px;background:#107c41;border:1px solid #fff;z-index:2"></i>` : ''}</div>`; }).join('')}</div>`;
  return `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;border-radius:11px;overflow:hidden;background:#fff;color:#202124;font-family:${SIS};font-size:${fs}px;box-shadow:0 44px 60px rgba(0,0,0,.6),0 10px 18px rgba(0,0,0,.4),0 0 0 1px rgba(255,255,255,.18)">
<div style="height:38px;background:linear-gradient(#ecedef,#e2e3e6);display:flex;align-items:center;gap:8px;padding:0 13px;border-bottom:1px solid #cfd1d5">${['#ff5f57', '#febc2e', '#28c840'].map(c => `<i style="width:12px;height:12px;border-radius:50%;background:${c}"></i>`).join('')}<b style="flex:1;text-align:center;font-size:13px;margin-right:52px;color:#3c4043">${titulo}</b></div>
<div style="height:34px;display:flex;align-items:center;gap:14px;padding:0 13px;border-bottom:1px solid ${borde};color:#444;font-size:13px"><b>N</b><i>K</i><u>S</u><span style="width:1px;height:18px;background:${borde}"></span><span>$</span><span>%</span><span>.00</span><span style="width:1px;height:18px;background:${borde}"></span>${ic('<path d="M4 6h16M4 12h10M4 18h16"/>', 15, '#444')}${ic('<path d="M4 4h16v16H4zM4 12h16M12 4v16"/>', 15, '#444')}<span>Σ</span></div>
<div style="height:28px;display:flex;align-items:center;border-bottom:1px solid ${borde};font-size:13px"><span style="width:52px;text-align:center;border-right:1px solid ${borde}">${sel}</span><i style="padding:0 10px;color:#777">fx</i><span>${formula}</span></div>
<div style="display:flex;height:22px;border-bottom:1px solid ${borde}"><div style="width:40px;${cab};border-right:1px solid ${borde}"></div>${cols.map((c, k) => `<div style="width:${anchos[k] * f}px;${cab};border-right:1px solid ${borde};${sel && sel[0] === c ? 'background:#d8e7d9;color:#0f6b37;font-weight:600' : ''}">${c}</div>`).join('')}</div>
${filas.map(([c, e], i) => fila(i + 1, c, e)).join('')}
<div style="height:32px;background:#f1f3f5;display:flex;align-items:stretch;padding-left:40px;font-size:12px;color:#5f6368"><span style="background:#fff;padding:0 16px;display:flex;align-items:center;color:#0f6b37;font-weight:600;border-bottom:2px solid #107c41">${hojas[0]}</span><span style="padding:0 16px;display:flex;align-items:center">${hojas[1]}</span><span style="padding:0 12px;display:flex;align-items:center;font-size:17px">+</span></div></div>`;
}

module.exports = { iphone, chat, papel, clip, calculo, ventana, archivo, libreta, ruido };
