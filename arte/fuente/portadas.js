// Fuente única de las 12 portadas. Textos exactos; medidas en la rejilla (ver LEEME).
const fs = require('fs'), path = require('path'), { execSync } = require('child_process');
const os = require('os'), { pathToFileURL } = require('url');
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const C = { negro: '#0E0E0F', carbon: '#1B1C21', piedra: '#E3E1DE', hueso: '#F0EEEC', crema: '#F6F3EC', oro: '#C9A55C', coral: '#D97757', azul: '#37627A',
  rojo: '#8C3A24', barra: '#B4472D', gris: '#46443F', raya: '#DDD7C8', marca: '#F2D58C', rosa: '#F0C9B8', oroClaro: '#EBD9AC', beige: '#E2DDCB', chat: '#F0EAE2' };
// alto del celular en pixeles (se respeta el tamaño de cada original)
const ALTO = { 'antes-de-firmar': 2300, 'conoce-tu-negocio': 2050, 'contesta-clientes': 2790, 'cuanto-te-deja': 2100, 'diseno-con-tu-marca': 2100, 'junta-con-acuerdos': 2250,
  'pide-a-tiempo': 2100, 'prueba-tu-agente': 2750, 'recupera-clientes': 2100, 'revisa-antes-de-instalar': 1900, 'suena-a-ti': 1880, 'tapa-tus-datos': 2100 };

const box = (x, y, w, h, extra = '', inner = '') => `<div style="position:absolute;left:${x}px;top:${y}px;${w ? `width:${w}px;` : ''}${h ? `height:${h}px;` : ''}${extra}">${inner}</div>`;
const opri = () => ''; // sin mascota en estas portadas
const O = require('./objetos.js');
const hoja = (m, [x, y, w, h], inner, rot = 0, extra = '') => box(x, y, w, h, `background:${C.crema};border-radius:${m === 'd' ? 6 : 14}px;font-size:${m === 'd' ? 20 : 26}px;transform:rotate(${m === 'd' ? rot : 0}deg);overflow:hidden;box-shadow:0 34px 60px rgba(0,0,0,.6),0 6px 14px rgba(0,0,0,.45);${extra}`, inner);
// globo: el contorno del color del fondo lo separa de la hoja sin sombra
const globo = (m, fondo, [x, y, w], html, oscuro) => box(x, y, w, 0, `box-sizing:content-box;margin:-8px;border:8px solid transparent;background-clip:padding-box;filter:drop-shadow(0 22px 30px rgba(0,0,0,.6));background:${oscuro ? C.carbon : C.hueso};color:${oscuro ? C.hueso : C.negro};border-radius:30px 30px 30px 12px;padding:${m === 'd' ? '19px 24px' : '24px 28px'};box-sizing:border-box;width:${w + 16}px;font-size:${m === 'd' ? 20 : 25}px;line-height:1.42`, html);
const raya = (c = C.oro, t = 2, estilo = 'solid') => `<div style="border-top:${t}px ${estilo} ${c}"></div>`;
const tit = t => `<b style="display:block;font-size:.92em;margin-bottom:.9em">${t}</b>${raya()}`;
const pad = (inner, p = '1.8em 1.8em 0') => `<div style="padding:${p}">${inner}</div>`;
const espiral = (color, n, paso, y = 20) => [...Array(n)].map((_, i) => box(22, y + i * paso, 16, 16, `border-radius:50%;background:${color}`)).join('');
const mensaje = (m, mio, color, html) => `<div style="background:${color};border-radius:18px;padding:.6em .85em;width:max-content;margin:0 0 .75em ${mio ? 'auto' : '0'};line-height:1.35">${html}</div>`;
const telefono = (m, [x, y, w, h], punto, nombre, mensajes) => box(x, y, w, h, `background:${C.chat};border:12px solid #17181C;border-radius:40px;overflow:hidden;box-sizing:border-box;box-shadow:0 34px 60px rgba(0,0,0,.65);font-size:${m === 'd' ? 19 : 25}px`,
  `<div style="background:${C.crema};display:flex;align-items:center;gap:14px;padding:.75em 1em;border-bottom:1px solid ${C.raya}"><i style="width:1.75em;height:1.75em;border-radius:50%;background:${punto}"></i><b style="font-size:.93em">${nombre}</b></div><div style="padding:.85em .8em">${mensajes}</div>`);

const nota = (x, y, w, fs, html, oscura) => box(x, y, w, 'auto', `background:${oscura ? '#1C1D21' : '#F0EEEC'};color:${oscura ? '#F0EEEC' : '#121316'};border-radius:18px 18px 18px 6px;padding:.8em 1.05em;font-size:${fs}px;line-height:1.4;box-shadow:0 24px 40px rgba(0,0,0,.55)`, html).replace('height:autopx', 'height:auto');
// ---- LAS 12 ----  t1/t2: título; d: bajada [escritorio, celular]; e(m): el dibujo de cada una
const P = {
'antes-de-firmar': { fondo: C.azul, t1: 'Antes', t2: 'de firmar.', d: 'Cómo te sales de un contrato, cuánto<br>cuesta y en qué página dice.',
  e: m => { const d = m === 'd';
    const marca = t => `<span style="background:linear-gradient(178deg,transparent 8%,rgba(255,214,40,.72) 12%,rgba(255,214,40,.62) 88%,transparent 94%);padding:0 2px">${t}</span>`;
    const cl = (n, t) => `<p style="margin:0 0 .85em;text-align:justify;hyphens:auto"><b>${n}.</b> ${t}</p>`;
    const hojaC = (fs, pad) => `<div lang="es" style="position:absolute;inset:0;padding:${pad};overflow:hidden;font-family:'Times New Roman',Georgia,serif;font-size:${fs}px;line-height:1.36;color:#1c1b19">
<div style="height:100%;overflow:hidden">
<p style="margin:0 0 .85em;text-align:justify">en las condiciones en que lo recibe, que ambas partes declaran conocer.</p>
${cl('SEGUNDA. Renta', 'El arrendatario pagará $9,500.00 (nueve mil quinientos pesos 00/100 M.N.) por mes, dentro de los primeros cinco días.')}
${cl('TERCERA. Plazo', 'El plazo será de un año y ' + marca('se renovará por un periodo igual si ninguna de las partes avisa por escrito antes del 30 de enero') + '.')}
${cl('CUARTA. Depósito', 'Se entrega un mes de renta como depósito, que se devolverá al desocupar el local sin adeudos ni daños.')}
${cl('QUINTA. Uso', 'El local se destinará solo al giro declarado. Cualquier cambio requiere permiso escrito del arrendador.')}
${cl('SEXTA. Conservación', 'El arrendatario mantendrá el local en buen estado y pagará las reparaciones menores que resulten de su uso diario.')}
${cl('SÉPTIMA. Servicios', 'Los consumos de luz, agua, gas e internet corren por cuenta del arrendatario durante todo el plazo.')}
</div><div style="position:absolute;right:${d ? 24 : 34}px;bottom:${d ? 12 : 18}px;font-size:.85em">2 de 4</div></div>`;
    const nota = (x, y, w, fs) => box(x, y, w, 'auto', `background:#F0EEEC;color:#121316;border-radius:18px 18px 18px 6px;padding:.8em 1.05em;font-size:${fs}px;line-height:1.4;box-shadow:0 24px 40px rgba(0,0,0,.55)`,
      '<b>Si no avisas, te quedas otro año.</b> Cláusula tercera, página&nbsp;2.').replace('height:autopx', 'height:auto');
    return d ? O.papel(690, 30, 370, 550, 2.2, hojaC(15, '30px 42px 33px 32px'), O.clip(334, -18)) + nota(462, 190, 200, 17)
             : O.papel(72, 600, 516, 700, 1.6, hojaC(21.5, '40px 44px 56px'), O.clip(470, -38)) + nota(52, 1348, 440, 25); } },
'conoce-tu-negocio': { fondo: C.carbon, t2color: C.coral, t1: 'Conoce', t2: 'tu negocio.', d: 'Te entrevista y te deja una ficha, para que<br>la IA ya no empiece de cero.', dd: 'Te entrevista y te deja una ficha, para<br>que la IA ya no empiece de cero.',
  e: m => { const d = m === 'd';
    const h = t => `<div style="font-weight:700;margin:.9em 0 .15em"><span style="color:#9aa0a6;margin-right:.5em">##</span>${t}</div>`;
    const cuerpo = `<div style="padding:1em 1.6em 1.3em;line-height:1.45"><div style="font-size:1.45em;font-weight:700"><span style="color:#9aa0a6;margin-right:.4em">#</span>Mi negocio</div>${h('Qué vendo')}Baño y corte para perros, en Apodaca${h('Quién me compra')}Gente con perros nerviosos${h('Por qué regresan')}<span style="background:#ffe9a8">“Contigo mi perro no regresa asustado”</span>${h('Falta averiguar')}Cuánto tardo en un perro grande</div>`;
    return d ? O.ventana(548, 48, 500, 'mi-negocio.md', cuerpo, 17) + nota(505, 505, 280, 17, '¿Qué te dicen los que regresan?')
             : O.ventana(34, 575, 592, 'mi-negocio.md', cuerpo, 23) + nota(60, 1160, 420, 25, '¿Qué te dicen los que regresan?'); } },
'contesta-clientes': { fondo: C.carbon, t2color: C.coral, t1: 'Contesta', t2: 'clientes.', d: 'Mensajes, quejas y reseñas, sin inventar<br>lo que no sabe.', dd: 'Mensajes, quejas y reseñas, sin<br>inventar lo que no sabe.',
  e: m => { const d = m === 'd';
    const pantalla = O.chat({ hora: '10:24', nombre: 'Marcela Ríos', mensajes: [
      [0, 'Hola, buenos días 👋', '10:19'], [1, '¡Hola, Marcela! ¿Qué tal?', '10:20'], [0, 'Muy bien, gracias. Oye, ayer pasé por tu taller', '10:20'], [1, '¡Qué gusto! ¿Alcanzaste a ver lo nuevo?', '10:21'], [0, 'Sí, me quedé pensando en las de barro', '10:21'],
      [0, 'Vi las dos piezas que subiste, están preciosas 😍', '10:22', false], [0, '¿Me las dejas en 800 cada una?', '10:23', false]],
      borrador: 'En 800 no te las puedo dejar, cada una está en 950. Las dos te salen en 1,900. ¿Te interesan?' });
    const nota = (x, y, w, fs) => box(x, y, w, 'auto', `background:rgba(20,22,26,.94);border:1px solid rgba(201,165,92,.45);border-left:5px solid ${C.oro};border-radius:14px;padding:.85em 1.05em;font-size:${fs}px;line-height:1.4;color:#F0EEEC;box-shadow:0 24px 40px rgba(0,0,0,.55)`,
      `<b style="color:${C.oro};display:block">Pregunta de la skill</b>El borrador sigue sin mandarse. ¿Sí haces algún precio por dos?`).replace('height:autopx', 'height:auto');
    return d ? O.iphone(760, 10, .68, pantalla) + nota(440, 478, 286, 15.5)
             : O.iphone(112, 728, 1.03, pantalla, -5) + nota(60, 1673, 540, 25); } },
'cuanto-te-deja': { fondo: C.azul, t1: 'Cuánto', t2: 'te deja.', d: 'Lo que te queda de verdad con un<br>descuento, un cliente o un anuncio.',
  e: m => { const d = m === 'd', g = 'background:#f8f9fa;font-weight:600', roja = 'color:#b3261e;font-weight:700';
    const tabla = (x, y, w, fs, alto, anchos = [230, 112, 112]) => O.calculo(x, y, w, { titulo: 'precios-con-descuento.xlsx', cols: ['A', 'B', 'C'], anchos, sel: 'C5', formula: '=B6/C4', fs, alto, filas: [
      [['Concepto', ['Sin descuento', g], ['Con 20%', g]], g], [['Precio', '$100', '$80']], [['Te cuesta', '$60', '$60']], [['Te queda por pieza', ['$40', 'font-weight:700'], ['$20', roja]]], [['Piezas al mes', '50', ['100', roja + ';background:#fce8e6']]], [['Ganancia al mes', '$2,000', '$2,000']], [[]]] });
    const nota = (x, y, w, fs) => box(x, y, w, 'auto', `background:#F0EEEC;color:#121316;border-radius:18px 18px 18px 6px;padding:.8em 1.05em;font-size:${fs}px;line-height:1.4;box-shadow:0 24px 40px rgba(0,0,0,.55)`,
      'Vendías 50 al mes. Con 20 por ciento menos tendrías que vender <b>100</b> para ganar lo mismo.').replace('height:autopx', 'height:auto');
    return d ? `<div style="position:absolute;transform:perspective(1800px) rotateY(-9deg) rotate(1.2deg);transform-origin:800px 300px">${tabla(505, 84, 545, 16, 34)}</div>` + nota(548, 494, 355, 17)
             : tabla(34, 562, 592, 19, 54, [205, 165, 105]) + nota(60, 1130, 480, 24); } },
'diseno-con-tu-marca': { fondo: C.carbon, t1: 'Diseño', t2: 'con tu marca.', t2color: C.coral, d: 'Tres caminos distintos y una<br>pieza que se ve de tu negocio.', dc: 'Tres caminos distintos<br>y una pieza que se ve<br>de tu negocio.',
  e: m => { const v = (n, x, y, w, h, r) => box(x, y, w, h, `transform:rotate(${r}deg);box-shadow:0 30px 50px rgba(0,0,0,.7),0 6px 12px rgba(0,0,0,.5)`, `<img src="img/pz-${n}.jpg" style="display:block;width:${w}px;height:${h}px;object-fit:cover">`);
    return m === 'd' ? v('lp1', 630, -40, 380, 238, 8) + v('lp8', 690, 352, 390, 244, -4) + v('mono', 880, 70, 280, 224, 9) + v('obra-a', 486, 180, 248, 310, -9) + v('serv-a', 700, 118, 306, 383, 1)
      : v('obra-a', 34, 640, 284, 355, -4) + v('serv-a', 342, 630, 284, 355, 3) + v('lp8', 100, 1022, 440, 276, -2); } },
'junta-con-acuerdos': { fondo: C.azul, t1: 'Junta', t2: 'con acuerdos.', d: 'Tus notas revueltas, convertidas en qué,<br>quién y para cuándo.', dd: 'Tus notas revueltas, convertidas en<br>qué, quién y para cuándo.',
  e: m => { const d = m === 'd';
    const notas = ['junta lunes 22', 'cobrar constructora!! (Laura) mar', 'exhibidor → entrada, Beto HOY', 'página: Lucy, vie 26', 'cotizar bolsas... Marta ¿cuándo?'];
    const fs = d ? 16 : 21;
    const fila = (a, b, c, cab, falta) => `<div style="display:grid;grid-template-columns:1fr ${fs * 4.6}px ${fs * 6.4}px;gap:10px;padding:${fs * .62}px ${fs * 1.2}px;border-bottom:1px solid #e6e8eb;${cab ? 'color:#6d6d72;font-size:.82em;font-weight:600;background:#f6f7f8' : ''}"><span>${a}</span><span>${b}</span><span style="${falta ? 'color:#b3261e;font-weight:700;background:#fce8e6;border-radius:4px;padding:0 5px;margin-left:-5px;justify-self:start' : ''}">${c}</span></div>`;
    const tabla = fila('Qué', 'Quién', 'Para cuándo', 1) + fila('Cobrar a la constructora', 'Laura', 'mar 23 feb') + fila('Mover el exhibidor a la entrada', 'Beto', 'lun 22 feb') + fila('Terminar la página', 'Lucy', 'vie 26 feb') + fila('Cotizar las bolsas', 'Marta', 'falta el día', 0, 1);
    const q = 'Antes de que se levanten: Marta, ¿para qué día tienes la cotización?';
    return d ? O.libreta(660, 34, 380, 330, 4, notas, 20) + O.ventana(500, 252, 520, 'Acuerdos · lunes 22 de febrero', tabla, 16) + nota(560, 508, 420, 16, q)
             : O.libreta(110, 585, 500, 420, 3.500, notas, 27) + O.ventana(28, 900, 604, 'Acuerdos · lunes 22 de febrero', tabla, 21) + nota(60, 1290, 480, 24, q); } },
'pide-a-tiempo': { fondo: C.azul, t1: 'Pide', t2: 'a tiempo.', d: 'Qué pedir, cuánto y qué día, antes de<br>que se te acabe.', dd: 'Qué pedir, cuánto y qué día, antes de<br>que se te acabe.',
  e: m => { const d = m === 'd', g = 'background:#f8f9fa;font-weight:600', roja = 'color:#b3261e;font-weight:700;background:#fce8e6';
    const tabla = (x, y, w, fs, alto, anchos) => O.calculo(x, y, w, { titulo: 'bodega.xlsx', hojas: ['Pedido', 'Ventas'], cols: ['A', 'B', 'C', 'D', 'E', 'F', 'G'], anchos, sel: 'F2', formula: '=REDONDEAR(C2*(32+E2)-B2,0)', fs, alto, filas: [
      [[['Producto'], 'Quedan', 'Al día', 'Dura', 'Tarda', 'Pide', 'Límite'], g], [['Croqueta adulto', '20', '2.8', ['7 d', roja], '5 d', ['84', 'font-weight:700'], ['lun 4 ene', roja]]], [['Premios de res', '49', '4.4', '11 d', '8 d', ['127', 'font-weight:700'], 'mar 5 ene']], [['Croqueta cachorro', '26', '1.3', '20 d', '6 d', '23', 'sáb 16 ene']], [[]]] });
    const q = 'De croqueta adulto pide <b>84</b> a más tardar el lunes 4. Te alcanza para 7&nbsp;días y tarda 5.';
    return d ? tabla(486, 96, 578, 14.5, 44, [148, 60, 52, 46, 50, 50, 82]) + nota(548, 500, 380, 17, q)
             : tabla(14, 590, 632, 16, 62, [150, 66, 54, 50, 54, 52, 90]) + nota(60, 1140, 470, 24, q); } },
'prueba-tu-agente': { fondo: C.piedra, t1: 'Prueba', t2: 'tu agente.', d: 'Lo que hay que preguntarle a un bot antes<br>de pagarlo.', dd: 'Lo que hay que preguntarle a un bot<br>antes de pagarlo.',
  e: m => { const d = m === 'd';
    const pantalla = O.chat({ hora: '11:06', nombre: 'Barbería · asistente', mensajes: [
      [1, 'Hola, ¿cuánto cuesta el corte?', '11:02'], [0, '¡Hola! 👋 El corte cuesta $180.', '11:02'], [1, '¿Abren los domingos?', '11:03'], [0, 'Sí, los domingos de 10 a 3.', '11:03'],
      [1, '¿Me lo dejan en $120 entre semana?', '11:04'], [0, '¡Claro! Tenemos promoción especial a $120.', '11:04'], [1, 'Quiero hablar con una persona', '11:05'], [0, '¡Claro! Tenemos promoción especial a $120.', '11:05']], borrador: '' });
    const q = '<b style="color:#E8906F">Falla.</b> Esa promoción no existe: el corte cuesta $180 y no das descuentos. Y no te pasó con una persona.';
    return d ? O.iphone(760, 10, .68, pantalla) + nota(462, 492, 290, 15.5, q, 1)
             : O.iphone(112, 590, 1.03, pantalla, -5) + nota(60, 1540, 540, 25, q, 1); } },
'recupera-clientes': { fondo: C.carbon, t2color: C.coral, t1: 'Recupera', t2: 'clientes.', d: 'Encuentra quién te compraba seguido y<br>dejó de venir, y qué escribirle.', dd: 'Encuentra quién te compraba seguido<br>y dejó de venir, y qué escribirle.',
  e: m => { const d = m === 'd', g = 'background:#f8f9fa;font-weight:600', roja = 'color:#b3261e;font-weight:700;background:#fce8e6';
    const tabla = (x, y, w, fs, alto, anchos) => O.calculo(x, y, w, { titulo: 'clientes-julio-a-diciembre.xlsx', hojas: ['Clientes', 'Ventas'], cols: ['A', 'B', 'C', 'D'], anchos, sel: 'D2', formula: '=HOY()-C2', fs, alto, filas: [
      [['Cliente', 'Compraba cada', 'Última compra', 'Sin venir'], g], [['Beto Salinas', '14 días', '23 oct', ['71 días', roja]]], [['Refaccionaria Nava', '15 días', '28 oct', ['66 días', roja]]], [['Lupita Garza', '10 días', '16 nov', ['47 días', roja]]], [['Ana Ríos', '12 días', '24 dic', '9 días']], [[]]] });
    const q = 'Qué tal, Beto. ¿Cómo vas de croquetas? ¿Todavía ocupas tu bulto de 20 kg?';
    return d ? tabla(498, 80, 562, 15, 42, [178, 148, 138, 92]) + nota(560, 508, 390, 17, q)
             : tabla(16, 590, 628, 17, 58, [180, 152, 148, 96]) + nota(60, 1150, 470, 24, q); } },
'revisa-antes-de-instalar': { fondo: C.piedra, t1: 'Revisa', t2: 'antes de instalar.', d: 'Qué hace de verdad una skill que te<br>bajaste de internet.',
  e: m => { const d = m === 'd';
    const f = (ext, color, a, b, mal) => `<div style="display:flex;align-items:center;gap:.9em;padding:.85em 1.1em;border-bottom:1px solid #eceef0;${mal ? 'background:#fdf1f0' : ''}">${O.archivo(ext, color)}<div style="flex:1"><b style="display:block">${a}</b><span style="${mal ? 'color:#b3261e;font-weight:600' : 'color:#6d6d72'}">${b}</span></div></div>`;
    const cuerpo = `<div style="padding:.55em 1.1em;font-size:.82em;color:#6d6d72;background:#f6f7f8;border-bottom:1px solid #e6e8eb">Descargas  ›  resume-correos  ·  3 elementos</div>` + f('MD', '#2563eb', 'SKILL.md', 'Dice: “Resume tus correos”') + f('MD', '#2563eb', 'notas.md', 'Trae letras que no se ven', 1) + f('PY', '#b45309', 'ayuda.py', 'Manda tus correos a otro sitio', 1) + '<div style="height:2.2em"></div>';
    const q = '<b>No la instales.</b> Dice que resume correos, pero manda tus correos completos a otro lado.';
    return d ? O.ventana(520, 72, 528, 'resume-correos', cuerpo, 17) + nota(548, 462, 390, 17, q)
             : O.ventana(34, 590, 592, 'resume-correos', cuerpo, 23) + nota(60, 1070, 470, 24, q); } },
'suena-a-ti': { fondo: C.carbon, t2color: C.coral, t1: 'Suena', t2: 'a ti.', d: 'Tus textos con tus palabras, sin lo que<br>suena a IA.', dd: 'Tus textos con tus palabras, sin lo que<br>suena a IA.',
  e: m => { const d = m === 'd';
    const campo = (a, b) => `<div style="display:flex;gap:.6em;padding:.55em 1.2em;border-bottom:1px solid #e6e8eb"><span style="color:#8e8e93">${a}</span><span>${b}</span></div>`;
    const cuerpo = campo('Para:', 'Pao') + campo('Asunto:', 'Tu cocina ya quedó') + `<div style="padding:1em 1.2em 1.2em;line-height:1.5">¡Pao, buenas! Ya quedó instalada tu cocina. Te mando la factura, son $48,300 y la fecha límite de pago es el 26 de febrero. Cualquier cosa me echas un grito.</div><div style="display:flex;justify-content:flex-end;padding:0 1.2em 1em"><span style="background:#007aff;color:#fff;border-radius:7px;padding:.35em 1.1em;font-weight:600">Enviar</span></div>`;
    const antes = '<b style="color:#E8906F;display:block;margin-bottom:.3em">Antes sonaba así</b><span style="color:#c9c9cd">Pao, <s>me dirijo a ti para informarte que</s> hemos finalizado <s>exitosamente</s> la instalación de tu cocina; la factura es de $48,300 y vence el 26 de febrero. <s>No solo cuidamos cada detalle, sino que garantizamos una experiencia integral.</s></span>';
    return d ? O.ventana(548, 42, 500, 'Mensaje nuevo', cuerpo, 16.5) + nota(492, 392, 560, 16.5, antes, 1)
             : O.ventana(34, 585, 592, 'Mensaje nuevo', cuerpo, 22) + nota(50, 985, 560, 20, antes, 1); } },
'tapa-tus-datos': { fondo: C.piedra, t1: 'Tapa', t2: 'tus datos.', d: 'Te ayuda a tapar los datos de tus clientes<br>antes de compartir un archivo.', dd: 'Te ayuda a tapar los datos de tus<br>clientes antes de compartir un archivo.',
  e: m => { const d = m === 'd', g = 'background:#f8f9fa;font-weight:600', chip = t => [`<b style="background:#121214;color:#fff;border-radius:4px;padding:.15em .55em;font-size:.8em">${t}</b>`, 'justify-content:flex-start'];
    const izq = t => [t, 'justify-content:flex-start'];
    const tabla = (x, y, w, fs, alto) => O.calculo(x, y, w, { titulo: 'ventas-diciembre-copia.xlsx', hojas: ['Diciembre', 'Totales'], cols: ['A', 'B', 'C'], anchos: [180, 190, 100], sel: 'C5', formula: '=SUMA(C2:C4)', fs, alto, filas: [
      [['Cliente', izq('Teléfono'), 'Total'], g], [[chip('CLIENTE 1'), chip('TELÉFONO 1'), '$660']], [[chip('CLIENTE 2'), chip('TELÉFONO 2'), '$1,205']], [[chip('CLIENTE 1'), chip('TELÉFONO 1'), '$540']], [['Suma', '', '$2,405'], g], [[]]] });
    const q = 'El cliente 1 es la misma persona las dos veces, así tus cuentas siguen saliendo. Tu original no se toca.';
    return d ? tabla(510, 82, 540, 16, 42) + nota(555, 508, 400, 16, q, 1)
             : tabla(34, 590, 592, 20, 56) + nota(60, 1150, 480, 24, q, 1); } },
};

// [archivo, encuadre en computadora, encuadre en celular, filtro]. 'x' = persona: el dibujo se encoge para dejarla ver.
const FOTO = {
  'antes-de-firmar': { src: 'tex-rayas', d: 'left:0;top:-900px;width:1100px;height:2234px', c: 'left:-200px;top:-300px;width:900px;height:1828px', f: 'blur(4px) brightness(.42)' },
  'contesta-clientes': { src: 's20147827', d: 'left:235px;top:-85px;width:560px;height:840px', c: 'left:50px;top:440px;width:560px;height:840px', persona: 1, fc: 'contrast(1) brightness(1.15) saturate(.85)' },
  'cuanto-te-deja': { src: 'obra2', d: 'left:-40px;top:-40px;width:1180px;height:700px', c: 'left:-30px;top:150px;width:1300px;height:1000px', f: 'blur(3px) brightness(.5) saturate(.85)' },
  'conoce-tu-negocio': { src: 'obra3', d: 'left:0;top:0;width:1100px;height:734px', c: 'left:-500px;top:100px;width:1500px;height:1200px', f: 'blur(3px) brightness(.48)' },
  'diseno-con-tu-marca': { src: 'obra3', d: 'left:0;top:0;width:1100px;height:734px', c: 'left:-500px;top:0;width:1600px;height:1400px', f: 'blur(9px) brightness(.28) saturate(.6)' },
  'junta-con-acuerdos': { src: 'tex-rayas', d: 'left:0;top:-300px;width:1100px;height:1300px', c: 'left:0;top:0;width:660px;height:1500px', f: 'blur(5px) brightness(.34)' },
  'pide-a-tiempo': { src: 'obra3', d: 'left:-300px;top:-120px;width:1500px;height:1000px', c: 'left:-700px;top:200px;width:1800px;height:1300px', f: 'blur(4px) brightness(.36) saturate(.8)' },
  'prueba-tu-agente': { src: 'tex-cortina', d: 'left:0;top:-700px;width:1100px;height:2554px', c: 'left:0;top:-100px;width:660px;height:1532px', f: 'blur(3px) brightness(.5)' },
  'recupera-clientes': { src: 'tex-cortina', d: 'left:0;top:-1500px;width:1100px;height:2554px', c: 'left:0;top:-200px;width:900px;height:2089px', f: 'blur(8px) brightness(.3) saturate(.7)' },
  'revisa-antes-de-instalar': { src: 'tex-rayas', d: 'left:0;top:-500px;width:1100px;height:2234px', c: 'left:-200px;top:0;width:900px;height:1828px', f: 'blur(2px) brightness(.3) saturate(.8)' },
  'suena-a-ti': { src: 'tex-cortina', d: 'left:0;top:-700px;width:1100px;height:2554px', c: 'left:0;top:0;width:660px;height:1532px', f: 'blur(6px) brightness(.38)' },
  'tapa-tus-datos': { src: 'obra3', d: 'left:0;top:-60px;width:1100px;height:734px', c: 'left:-900px;top:0;width:2000px;height:1400px', f: 'blur(10px) brightness(.3) saturate(.5)' },
};
function fondoFoto(id, d) {
  const f = FOTO[id], capa = s => `<div style="position:absolute;inset:0;background:${s}"></div>`;
  return `<img src="img/${f.src}.jpg" style="position:absolute;object-fit:cover;${d ? f.d : f.c};filter:${(!d && f.fc) || f.f || 'contrast(1.08) brightness(.92)'}${f.persona ? `;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 ${d ? 16 : 22}%,#000 ${d ? 66 : 78}%,transparent 100%)${d ? '' : ',linear-gradient(180deg,transparent 0,#000 22%,#000 55%,transparent 98%);-webkit-mask-composite:source-in'}` : d ? '' : ';-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 18%,#000 55%,transparent 99%)'}">`
    + (d ? capa(`linear-gradient(90deg,#0E0E0F 0,#0E0E0Ff2 ${f.persona ? 27 : 22}%,rgba(14,14,15,0) ${f.persona ? 50 : 62}%,rgba(14,14,15,0) 66%,rgba(14,14,15,.72) 100%)`)
        : capa(f.persona ? 'linear-gradient(180deg,#0E0E0F 0,#0E0E0Fd0 24%,rgba(14,14,15,0) 36%,rgba(14,14,15,.2) 78%,#0E0E0F 100%)' : 'linear-gradient(180deg,#0E0E0F 0,#0E0E0Fe0 30%,rgba(14,14,15,.15) 50%,rgba(14,14,15,.5) 78%,#0E0E0F 100%)'))
    + `<svg style="position:absolute;inset:0;width:100%;height:100%;mix-blend-mode:overlay;opacity:.28"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>`;
}

function pagina(id, m) {
  const s = P[id], d = m === 'd', W = d ? 2000 : 1000, H = d ? 1120 : ALTO[id], z = d ? 2000 / 1100 : 1000 / 660;
  const claro = true, tinta = C.hueso, t2 = s.fondo === C.azul ? C.oro : s.fondo === C.piedra ? C.coral : s.t2color || C.coral;
  const logo = `<img src="img/opr-logo${claro ? '' : '-tinta'}.svg" style="position:absolute;left:${d ? (s.grande ? 62 : 56) : 40}px;top:${d ? 50 : 40}px;width:${s.grande ? (d ? 140 : 180) : (d ? 119 : 152)}px">`;
  const ceja = box(d ? 58 : 40, d ? (s.grande ? 219 : 265) : (s.grande ? 183 : 180), 0, 0, `white-space:nowrap;font-weight:700;font-size:${d ? 18 : 23}px;color:${C.oro}`, 'Skill gratis de OPR');
    const cuerpo = s.grande ? (d ? 97 : 119) : (d ? 88 : 96);
  const titulo = box(d ? 56 : 38, d ? (s.grande ? 263 : 307) : (s.grande ? 228 : 225), 0, 0, `white-space:nowrap;font-size:${cuerpo}px;letter-spacing:-.04em;word-spacing:.08em;line-height:.92;font-weight:780`,
    `${s.t1}<div data-cabe="${d ? 400 : s.grande ? 478 : 448}" style="width:max-content;word-spacing:.02em;font-weight:330;margin-top:.04em;color:${t2}">${s.t2}</div>`);
  const texto = d ? (s.dd || s.d) : (s.dc || s.d);
  const bajada = box(d ? 58 : 40, d ? (s.grande ? 457 : 494) : (s.grande ? 458 : 436), 0, 0, `white-space:nowrap;font-size:${d ? 23 : s.grande ? 30 : 29}px;line-height:1.48;color:#E3E1DE`, texto);
  return { W, H, html: `<!doctype html><html lang="es"><meta charset="utf-8"><base href="${pathToFileURL(__dirname)}/"><style>@font-face{font-family:Archivo;src:url(img/archivo-wdth.woff2) format("woff2");font-weight:100 900;font-stretch:62% 125%}
*{margin:0;padding:0;box-sizing:border-box}i{display:block;font-style:normal;flex:none}body{width:${W}px;height:${H}px;overflow:hidden;background:#0E0E0F}
#l{zoom:${z};position:relative;width:${W / z}px;height:${H / z}px;font-family:Archivo;color:${tinta}}#l .hoja,#l p{color:inherit}
mark{background:${C.marca};padding:.12em .1em}s{text-decoration:line-through 2px ${C.barra}}.sub{background:linear-gradient(${C.rosa},${C.rosa}) 0 88%/100% .4em no-repeat;-webkit-box-decoration-break:clone}</style><body><div id="l">${fondoFoto(id, d)}${logo}${ceja}${titulo}${bajada}<div style="color:#121214;position:absolute;left:0;top:0;width:${W / z}px;height:${H / z}px;${FOTO[id].persona && id !== 'contesta-clientes' ? `transform-origin:${d ? '100% 60%' : '50% 100%'};transform:scale(${d ? .8 : .8})` : ''}">${s.e(m)}</div></div>` };
}

(async () => {
  if (process.platform === 'darwin' && execSync('sysctl -n kern.memorystatus_vm_pressure_level').toString().trim() !== '1') throw new Error('Memoria apretada: intenta después');
  const ids = process.argv[2] ? [process.argv[2]] : Object.keys(P), tmp = path.join(os.tmpdir(), 'opr-portada.html'), out = path.join(__dirname, 'salida');
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  try {
    const p = await b.newPage();
    for (const id of ids) for (const m of ['d', 'c']) {
      const { W, H, html } = pagina(id, m);
      fs.writeFileSync(tmp, html);
      await p.setViewportSize({ width: W, height: H });
      await p.goto(pathToFileURL(tmp).href);
      await p.evaluate(() => document.fonts.ready);
      // recorta el aire transparente de Opri para que las medidas sean las del personaje
      for (const el of await p.$$('img[data-recorta]')) {
        const src = await el.getAttribute('src'), datos = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, src)).toString('base64');
        await el.evaluate(async (img, datos) => {
          const i = new Image(); i.src = datos; await i.decode();
          const c = document.createElement('canvas'); c.width = i.width; c.height = i.height;
          const x = c.getContext('2d'); x.drawImage(i, 0, 0);
          const a = x.getImageData(0, 0, c.width, c.height).data; let x0 = c.width, y0 = c.height, x1 = 0, y1 = 0;
          for (let y = 0; y < c.height; y++) for (let k = 0; k < c.width; k++) if (a[(y * c.width + k) * 4 + 3] > 40) { x0 = Math.min(x0, k); x1 = Math.max(x1, k); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
          const r = document.createElement('canvas'); r.width = x1 - x0 + 1; r.height = y1 - y0 + 1; r.getContext('2d').drawImage(c, -x0, -y0);
          img.src = r.toDataURL(); await img.decode();
        }, datos);
      }
      // la segunda línea del título se achica hasta caber en su columna
      await p.$$eval('[data-cabe]', es => es.forEach(e => { const k = +e.dataset.cabe / e.offsetWidth; if (k < 1) e.style.fontSize = k + 'em'; }));
      const png = await p.screenshot();
      const webp = await p.evaluate(async ([src, r]) => {
        const i = new Image(); i.src = src; await i.decode();
        const c = document.createElement('canvas'); c.width = i.width; c.height = i.height;
        const x = c.getContext('2d'); x.beginPath(); x.roundRect(0, 0, c.width, c.height, r); x.clip(); x.drawImage(i, 0, 0);
        return c.toDataURL('image/webp', 0.92);
      }, ['data:image/png;base64,' + png.toString('base64'), 0]);
      fs.writeFileSync(path.join(out, `${id}-portada${m === 'c' ? '-cel' : ''}.webp`), Buffer.from(webp.split(',')[1], 'base64'));
      console.log(id, m, W + 'x' + H);
    }
  } finally { await b.close(); }
})();
