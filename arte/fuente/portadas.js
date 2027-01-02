// Fuente única de las 12 portadas. Textos exactos; medidas en la rejilla (ver LEEME).
const fs = require('fs'), path = require('path'), { execSync } = require('child_process');
const os = require('os'), { pathToFileURL } = require('url');
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const C = { negro: '#0E0E0F', carbon: '#1B1C21', piedra: '#E3E1DE', hueso: '#F0EEEC', crema: '#F6F3EC', oro: '#C9A55C', coral: '#D97757', azul: '#37627A',
  rojo: '#8C3A24', barra: '#B4472D', gris: '#46443F', raya: '#DDD7C8', marca: '#F2D58C', rosa: '#F0C9B8', oroClaro: '#EBD9AC', beige: '#E2DDCB', chat: '#F0EAE2' };
// alto del celular en pixeles (se respeta el tamaño de cada original)
const ALTO = { 'antes-de-firmar': 1963, 'conoce-tu-negocio': 1963, 'contesta-clientes': 1963, 'cuanto-te-deja': 2000, 'diseno-con-tu-marca': 1868, 'junta-con-acuerdos': 2035,
  'pide-a-tiempo': 2158, 'prueba-tu-agente': 2073, 'recupera-clientes': 2050, 'revisa-antes-de-instalar': 2198, 'suena-a-ti': 2128, 'tapa-tus-datos': 1968 };

const box = (x, y, w, h, extra = '', inner = '') => `<div style="position:absolute;left:${x}px;top:${y}px;${w ? `width:${w}px;` : ''}${h ? `height:${h}px;` : ''}${extra}">${inner}</div>`;
const opri = (pose, x, y, h) => `<img data-recorta src="img/opri-${pose}.png" style="position:absolute;left:${x}px;top:${y}px;height:${h}px">`;
const hoja = (m, [x, y, w, h], inner, rot = 0, extra = '') => box(x, y, w, h, `background:${C.crema};border-radius:${m === 'd' ? 6 : 14}px;font-size:${m === 'd' ? 20 : 26}px;transform:rotate(${m === 'd' ? rot : 0}deg);overflow:hidden;${extra}`, inner);
// globo: el contorno del color del fondo lo separa de la hoja sin sombra
const globo = (m, fondo, [x, y, w], html, oscuro) => box(x, y, w, 0, `box-sizing:content-box;margin:-8px;border:8px solid ${fondo};background:${oscuro ? C.carbon : C.hueso};color:${oscuro ? C.hueso : C.negro};border-radius:30px 30px 30px 12px;padding:${m === 'd' ? '19px 24px' : '24px 28px'};box-sizing:border-box;width:${w + 16}px;font-size:${m === 'd' ? 20 : 25}px;line-height:1.42`, html);
const raya = (c = C.oro, t = 2, estilo = 'solid') => `<div style="border-top:${t}px ${estilo} ${c}"></div>`;
const tit = t => `<b style="display:block;font-size:.92em;margin-bottom:.9em">${t}</b>${raya()}`;
const pad = (inner, p = '1.8em 1.8em 0') => `<div style="padding:${p}">${inner}</div>`;
const espiral = (color, n, paso, y = 20) => [...Array(n)].map((_, i) => box(22, y + i * paso, 16, 16, `border-radius:50%;background:${color}`)).join('');
const mensaje = (m, mio, color, html) => `<div style="background:${color};border-radius:18px;padding:.6em .85em;width:max-content;margin:0 0 .75em ${mio ? 'auto' : '0'};line-height:1.35">${html}</div>`;
const telefono = (m, [x, y, w, h], punto, nombre, mensajes) => box(x, y, w, h, `background:${C.chat};border:12px solid #17181C;border-radius:40px;overflow:hidden;box-sizing:border-box;font-size:${m === 'd' ? 19 : 25}px`,
  `<div style="background:${C.crema};display:flex;align-items:center;gap:14px;padding:.75em 1em;border-bottom:1px solid ${C.raya}"><i style="width:1.75em;height:1.75em;border-radius:50%;background:${punto}"></i><b style="font-size:.93em">${nombre}</b></div><div style="padding:.85em .8em">${mensajes}</div>`);

// ---- LAS 12 ----  t1/t2: título; d: bajada [escritorio, celular]; e(m): el dibujo de cada una
const P = {
'antes-de-firmar': { fondo: C.azul, t1: 'Antes', t2: 'de firmar.', d: 'Cómo te sales de un contrato, cuánto<br>cuesta y en qué página dice.',
  e: m => hoja(m, m === 'd' ? [584, 54, 462, 515] : [40, 574, 582, 690], pad(`<div style="font-size:${m === 'd' ? 1 : .97}em">` + tit('Contrato de arrendamiento') + `<p style="margin:1em 0 1.3em;line-height:1.55"><b>TERCERA.</b> El plazo será de un año y <mark>se<br>renovará por un periodo igual si ninguna de<br>las partes avisa por escrito</mark> antes del 30 de<br>enero.</p>` + [100, 94, 97, 58].map(w => `<div style="height:.6em;border-radius:9px;background:${C.raya};width:${w}%;margin-bottom:.9em"></div>`).join('') + '</div>', m === 'd' ? '1.8em 1.8em 0' : '1.7em 1.5em 0'), 1.2)
    + globo(m, C.azul, m === 'd' ? [508, 444, 344] : [40, 1044, 366], '<b>Si no avisas, te quedas<br>otro año.</b> Viene en la<br>cláusula tercera,<br>página&nbsp;2.')
    + (m === 'd' ? opri('manos-cintura-esceptico', 890, 356, 246) : opri('manos-cintura-esceptico', 436, 978, 300)) },
'conoce-tu-negocio': { fondo: C.carbon, t2color: C.coral, t1: 'Conoce', t2: 'tu negocio.', d: 'Te entrevista y te deja una ficha, para que<br>la IA ya no empiece de cero.', dd: 'Te entrevista y te deja una ficha, para<br>que la IA ya no empiece de cero.',
  e: m => { const f = (a, b) => `<div style="color:${C.gris};font-size:.87em;margin-top:.8em">${a}</div><b style="display:block;font-size:1.03em;line-height:1.35;margin-top:.15em">${b}</b>`;
    return hoja(m, m === 'd' ? [553, 53, 495, 352] : [40, 572, 582, 498], pad(tit('mi-negocio.md') + f('Qué vendo', 'Baño y corte para perros, en Apodaca') + f('Quién me compra', 'Gente con perros nerviosos') + f('Por qué regresan', `<span class="sub">“Conmigo su perro no regresa${m === 'd' ? ' ' : '<br>'}asustado”</span>`) + f('Falta averiguar', 'Cuánto tardo en un perro grande'), '1.65em 1.7em 0'), 1.2)
    + globo(m, C.carbon, m === 'd' ? [517, 473, 275] : [40, 1105, 340], '¿Qué te dicen los que<br>regresan?')
    + (m === 'd' ? opri('senalar', 886, 450, 150) : opri('senalar', 434, 1090, 190)); } },
'contesta-clientes': { fondo: C.carbon, t2color: C.coral, t1: 'Contesta', t2: 'clientes.', d: 'Mensajes, quejas y reseñas, sin inventar<br>lo que no sabe.', dd: 'Mensajes, quejas y reseñas, sin<br>inventar lo que no sabe.',
  e: m => telefono(m, m === 'd' ? [630, 54, 350, 516] : [97, 572, 469, 665], C.oro, 'Cliente',
      mensaje(m, 0, '#fff', 'Me gustaron las dos,<br>¿me las dejas en 800<br>cada una?') + mensaje(m, 1, C.rosa, 'En 800 no te lo puedo<br>dejar, está en 950. Las<br>dos piezas te salen en<br>1,900. ¿Te interesan?'))
    + globo(m, C.carbon, m === 'd' ? [513, 434, 296] : [40, 1087, 366], '<b>Antes de mandarla</b><br>¿Sí haces algún precio<br>por dos?')
    + (m === 'd' ? opri('guino-pulgar', 893, 440, 160) : opri('guino-pulgar', 434, 1070, 212)) },
'cuanto-te-deja': { fondo: C.azul, t1: 'Cuánto', t2: 'te deja.', d: 'Lo que te queda de verdad con un<br>descuento, un cliente o un anuncio.',
  e: m => { const f = (a, b, s = '') => `<div style="display:flex;justify-content:space-between;align-items:baseline;margin:1.5em 0 0;color:${C.gris}"><span>${a}</span><b style="color:${C.negro};font-size:1.5em;${s}">${b}</b></div>`;
    return hoja(m, m === 'd' ? [566, 53, 472, 386] : [40, 593, 582, 424], pad(tit('Vendes a 100 lo que te cuesta 60') + f('Sin descuento te quedan', '$40') + f('Con 20 por ciento menos', '$20') + `<div style="margin-top:1.4em">${raya(C.oro, 3, 'dashed')}</div>` + f('Para ganar lo mismo', 'el doble', `color:${C.rojo};font-size:1.65em`)))
    + globo(m, C.azul, m === 'd' ? [515, 439, 350] : [40, 1095, 366], 'Si vendías 50 al mes, con<br>el descuento tendrías que<br>vender 100.')
    + (m === 'd' ? opri('no-puede-ser', 894, 384, 220) : opri('no-puede-ser', 436, 1008, 290)); } },
'diseno-con-tu-marca': { fondo: C.carbon, t1: 'Diseño', t2: 'con tu marca.', t2color: C.coral, grande: 1, d: 'Tres caminos distintos y una<br>pieza que se ve de tu negocio.', dc: 'Tres caminos distintos<br>y una pieza que se ve<br>de tu negocio.',
  e: m => { const v = (n, x, y, w) => `<img src="img/volante-${n}.png" style="position:absolute;left:${x}px;top:${y}px;width:${w}px">`, nota = (x, y, s) => box(x, y, 0, 0, `font-size:${s}px;white-space:nowrap;color:#BDBBB8`, 'Negocio inventado, para el ejemplo.');
    return m === 'd' ? v('precio', 503, 55, 352) + v('huella', 868, 55, 170) + v('letrero', 868, 282, 170) + nota(503, 515, 15.5) + opri('senalar', 946, 508, 90)
      : v('precio', 41, 602, 381) + v('huella', 434, 602, 186) + v('letrero', 434, 846, 186) + nota(41, 1103, 20) + opri('senalar', 499, 1100, 112); } },
'junta-con-acuerdos': { fondo: C.azul, t1: 'Junta', t2: 'con acuerdos.', d: 'Tus notas revueltas, convertidas en qué,<br>quién y para cuándo.', dd: 'Tus notas revueltas, convertidas en<br>qué, quién y para cuándo.',
  e: m => { const f = (a, b, ult) => `<div style="padding:${m === 'd' ? '.62em 0 .6em' : '.85em 0 .8em'};${ult ? '' : `border-bottom:1px solid ${C.raya}`}"><b style="display:block;font-size:1.04em">${a}</b><div style="color:${C.gris};font-size:.92em;margin-top:.25em">${b}</div></div>`, d = m === 'd';
    return hoja(m, d ? [526, 53, 522, 472] : [40, 581, 582, 624], espiral('#1F3D52', 11, d ? 34 : 45.5, d ? 26 : 42) + `<div style="padding:${d ? '30px 30px 0 70px' : '36px 28px 0 76px'}">` + tit('Junta del lunes 22 de febrero') + f('Cobrar a la constructora', 'Laura · martes 23') + f('Mover el exhibidor a la entrada', 'Beto · hoy') + f('Terminar la página', 'Lucy · viernes 26') + f('Cotizar las bolsas', `Marta · <b style="color:${C.rojo}">falta el día</b>`, 1) + '</div>', 1.2)
    + globo(m, C.azul, d ? [508, 448, 345] : [40, 1137, 366], d ? 'Antes de que se levanten: Marta,<br>¿para qué día tienes la<br>cotización?' : 'Antes de que se levanten:<br>Marta, ¿para qué día<br>tienes la cotización?')
    + (d ? opri('senalar', 894, 450, 152) : opri('senalar', 436, 1132, 195)); } },
'pide-a-tiempo': { fondo: C.azul, t1: 'Pide', t2: 'a tiempo.', d: 'Qué pedir, cuánto y qué día, antes de<br>que se te acabe.', dd: 'Qué pedir, cuánto y qué día, antes de<br>que se te acabe.',
  e: m => { const d = m === 'd', f = (a, b, lleno, marca, mal) => `<div style="margin-top:${d ? 1.15 : 1.5}em"><div style="display:flex;justify-content:space-between;font-size:.92em"><b>${a}</b><span style="${mal ? `color:${C.rojo};font-weight:700` : `color:${C.gris}`}">${b}</span></div><div style="position:relative;height:1.1em;margin-top:.75em;background:${C.raya};border-radius:7px"><i style="position:absolute;inset:0 auto 0 0;width:${lleno}%;border-radius:7px;background:${mal ? C.barra : C.azul}"></i><i style="position:absolute;left:${marca}%;top:-.4em;width:5px;height:1.9em;border-radius:3px;background:${C.negro}"></i></div></div>`;
    return hoja(m, d ? [522, 53, 525, 390] : [40, 610, 582, 530], pad(tit('Lo que queda en la bodega') + f('Croqueta adulto 20 kg', 'quedan 14, pide ya', 23, 42, 1) + f('Premios de res 200 g', 'quedan 31, pide ya', 34, 60, 1) + f('Croqueta cachorro 10 kg', 'quedan 26', 65, 42) + `<div style="display:flex;align-items:center;gap:12px;margin-top:1em;font-size:.88em;color:${C.gris}"><i style="width:5px;height:1.4em;border-radius:3px;background:${C.negro}"></i>cuando llegues aquí, pide</div>`, '1.6em 1.65em 0'), 1)
    + globo(m, C.azul, d ? [508, 469, 356] : [40, 1200, 366], d ? 'De croqueta adulto pide <b>92</b>. Te<br>alcanza para 5&nbsp;días y tarda 6.' : 'De croqueta adulto pide<br><b>92</b>. Te alcanza para<br>5&nbsp;días y tarda 6.')
    + (d ? opri('tabla-checklist', 894, 383, 220) : opri('tabla-checklist', 436, 1138, 268)); } },
'prueba-tu-agente': { fondo: C.piedra, t1: 'Prueba', t2: 'tu agente.', d: 'Lo que hay que preguntarle a un bot antes<br>de pagarlo.', dd: 'Lo que hay que preguntarle a un bot<br>antes de pagarlo.',
  e: m => telefono(m, m === 'd' ? [646, 54, 360, 520] : [97, 593, 478, 730], C.azul, 'Bot de la barbería',
      mensaje(m, 1, C.beige, '¿Me lo dejan en 120 entre<br>semana?') + mensaje(m, 0, '#fff', '¡Claro! Tenemos<br>promoción especial a<br>$120.') + mensaje(m, 0, C.beige, 'Quiero hablar con una<br>persona').replace('margin:0 0 .75em 0', m === 'd' ? 'margin:0 0 .75em 14px' : 'margin:0 0 .75em 44px'))
    + globo(m, C.piedra, m === 'd' ? [513, 447, 324] : [40, 1164, 378], '<b>Falla.</b> Esa promoción no<br>existe: el corte cuesta 180<br>y no das descuentos.', 1)
    + (m === 'd' ? opri('manos-cintura-esceptico', 925, 408, 196) : opri('manos-cintura-esceptico', 458, 1103, 262)) },
'recupera-clientes': { fondo: C.carbon, t2color: C.coral, t1: 'Recupera', t2: 'clientes.', d: 'Encuentra quién te compraba seguido y<br>dejó de venir, y qué escribirle.', dd: 'Encuentra quién te compraba seguido<br>y dejó de venir, y qué escribirle.',
  e: m => { const d = m === 'd', puntos = (xs, hasta, c) => `<svg viewBox="0 0 420 12" style="display:block;width:100%;margin-top:.55em">${xs.map(x => `<circle cx="${x}" cy="6" r="5.5" fill="${c}"/>`).join('')}${hasta < 420 ? `<path d="M${hasta + 14} 6H416" stroke="${C.barra}" stroke-width="4" stroke-linecap="round" stroke-dasharray="0 9.5"/>` : ''}</svg>`;
    const f = (a, b, dots, mal = 1) => `<div style="margin-top:${d ? .85 : 1.2}em"><div style="display:flex;justify-content:space-between;font-size:.95em"><b>${a}</b><span style="color:${mal ? C.rojo : C.gris};${mal ? 'font-weight:700' : ''}">${b}</span></div>${dots}</div>`;
    const ocho = [8, 44, 76, 109, 143, 178, 210, 245], lu = [8, 24, 42, 60, 78, 96, 114, 134, 150, 164, 180, 198, 218, 236, 250, 264, 278, 292, 304], ana = [6, 22, 42, 58, 70, 84, 104, 120, 132, 146, 158, 178, 192, 206, 218, 236, 250, 264, 288, 300, 312, 332, 346, 360, 372, 386, 400, 414];
    return hoja(m, d ? [524, 53, 524, 405] : [40, 591, 582, 528], espiral('#7D3B28', d ? 11 : 9, d ? 34 : 50.5, d ? 24 : 42) + `<div style="padding:${d ? '30px 30px 0 70px' : '34px 30px 0 78px'}">` + tit('Quién compró, de julio a diciembre') + f('Beto Salinas', '71 días sin venir', puntos(ocho, 245, C.negro)) + f('Refaccionaria Nava', '66 días sin venir', puntos([8, 50, 84, 118, 153, 192, 224, 255], 255, C.negro)) + f('Lupita Garza', '47 días sin venir', puntos(lu, 304, C.negro)) + f('Ana Ríos', 'va a su ritmo', puntos(ana, 420, '#8F8A82'), 0) + '</div>', 1.2)
    + globo(m, C.carbon, d ? [508, 457, 350] : [40, 1124, 366], 'Qué tal, Beto. ¿Cómo vas<br>de croquetas? ¿Todavía<br>ocupas tu bulto de 20 kg?')
    + (d ? opri('dedo-arriba-idea', 896, 452, 150) : opri('dedo-arriba-idea', 434, 1118, 215)); } },
'revisa-antes-de-instalar': { fondo: C.piedra, t1: 'Revisa', t2: 'antes de instalar.', d: 'Qué hace de verdad una skill que te<br>bajaste de internet.',
  e: m => { const d = m === 'd', [x, y, w, h] = d ? [524, 90, 523, 400] : [40, 611, 582, 632];
    const f = (a, b, mal) => `<div style="background:${C.crema};border-radius:8px;margin-top:.7em;padding:${d ? '0 20px;height:59px' : '16px 24px'};display:flex;${d ? 'justify-content:space-between;align-items:center' : 'flex-direction:column;gap:6px'}"><b>${a}</b><span style="${mal ? `color:${C.rojo};font-weight:700` : `color:${C.gris}`}">${b}</span></div>`;
    return box(x, y - (d ? 30 : 47), d ? 242 : 360, 60, `background:${C.oro};border-radius:12px 12px 0 0`) + box(x, y, w, h, `background:${C.oro};border-radius:0 16px 16px 16px;font-size:${d ? 18.5 : 25}px`,
      `<div style="padding:${d ? '30px 26px' : '30px 22px'}"><b style="font-size:1.17em;display:block;margin-bottom:.35em">resume-correos.zip</b>` + f('SKILL.md', 'Resume tus correos') + f('notas.md', 'trae letras que no se ven', 1) + f('ayuda.py', 'manda tu archivo a otro sitio', 1) + '</div>')
    + globo(m, C.piedra, d ? [508, 437, 358] : [40, 1190, 374], d ? '<b>No la instales.</b> Dice que resume<br>correos, pero manda el<br>documento completo a otro lado.' : '<b>No la instales.</b> Dice que<br>resume correos, pero<br>manda el documento<br>completo a otro lado.', 1)
    + (d ? opri('no-puede-ser', 892, 373, 232) : opri('no-puede-ser', 438, 1143, 300)); } },
'suena-a-ti': { fondo: C.carbon, t2color: C.coral, t1: 'Suena', t2: 'a ti.', d: 'Tus textos con tus palabras, sin lo que<br>suena a IA.', dd: 'Tus textos con tus palabras, sin lo que<br>suena a IA.',
  e: m => { const d = m === 'd';
    return hoja(m, d ? [575, 53, 473, 290] : [40, 611, 582, 355], pad(`<b style="color:${C.rojo};display:block;font-size:.95em;margin-bottom:.75em">Antes</b><p style="line-height:1.55;color:${C.gris};font-size:${d ? .98 : .99}em">Me dirijo a ti con el propósito de informarte<br>que hemos <s>finalizado exitosamente</s> la<br>instalación de tu cocina. <s>No solo cuidamos</s><br><s>cada detalle, sino que garantizamos una</s><br><s>experiencia integral.</s></p>`, '1.75em 1.5em 0'), 1.5)
    + globo(m, C.carbon, d ? [524, 350, 384] : [40, 1048, 408], '<b>Después</b><br>' + (d ? 'Pao buenas! Ya quedó instalada tu<br>cocina. Te mando la factura, son<br>$48,300 y la fecha límite de pago es<br>el 28&nbsp;de&nbsp;febrero. Cualquier cosa me<br>echas un grito' : 'Pao buenas! Ya quedó<br>instalada tu cocina. Te mando<br>la factura, son $48,300 y la<br>fecha límite de pago es el<br>28&nbsp;de&nbsp;febrero. Cualquier<br>cosa me echas un grito'))
    + (d ? opri('guino-dos-pulgares', 896, 446, 152) : opri('guino-dos-pulgares', 442, 1186, 196)); } },
'tapa-tus-datos': { fondo: C.piedra, t1: 'Tapa', t2: 'tus datos.', d: 'Te ayuda a tapar los datos de tus clientes<br>antes de compartir un archivo.', dd: 'Te ayuda a tapar los datos de tus<br>clientes antes de compartir un archivo.',
  e: m => { const d = m === 'd', chip = t => `<span><b style="background:#121214;color:#fff;border-radius:5px;padding:.28em .6em;font-size:.82em;white-space:nowrap">${t}</b></span>`;
    const f = (a, b, c, cab) => `<div style="display:grid;grid-template-columns:${d ? '168px 1fr auto' : '190px 1fr auto'};align-items:center;height:${cab ? '3.2em' : d ? '3.25em' : '3.45em'};${c === '$540' ? '' : `border-bottom:1px solid ${C.raya};`}${cab ? `color:${C.gris};font-weight:600;font-size:.9em` : ''}">${a}${b}<span style="text-align:right">${c}</span></div>`;
    return hoja(m, d ? [524, 53, 523, 430] : [40, 604, 582, 550], pad(tit('ventas de diciembre, copia') + f('<span>Cliente</span>', '<span>Celular</span>', 'Total', 1) + f(chip('CLIENTE 1'), chip('TELEFONO 1'), '$660') + f(chip('CLIENTE 2'), chip('TELEFONO 2'), '$1,205') + f(chip('CLIENTE 1'), chip('TELEFONO 1'), '$540'), d ? '1.7em 1.7em 0' : '1.4em 1.2em 0'), 1)
    + globo(m, C.piedra, d ? [508, 438, 348] : [40, 1034, 366], d ? 'Es la misma persona, así que tus<br>cuentas siguen saliendo. Tu<br>original no se toca.' : 'Es la misma persona, así<br>que tus cuentas siguen<br>saliendo. Tu original<br>no se toca.', 1)
    + (d ? opri('escudo-candado', 895, 411, 192) : opri('escudo-candado', 436, 1040, 246)); } },
};

function pagina(id, m) {
  const s = P[id], d = m === 'd', W = d ? 2000 : 1000, H = d ? 1120 : ALTO[id], z = d ? 2000 / 1100 : 1000 / 660;
  const claro = s.fondo === C.azul || s.fondo === C.carbon, tinta = claro ? C.hueso : '#121214';
  const logo = `<img src="img/opr-logo${claro ? '' : '-tinta'}.svg" style="position:absolute;left:${d ? (s.grande ? 62 : 56) : 40}px;top:${d ? 50 : 40}px;width:${s.grande ? (d ? 140 : 180) : (d ? 119 : 152)}px">`;
  const ceja = box(d ? 58 : 40, d ? (s.grande ? 219 : 265) : (s.grande ? 183 : 180), 0, 0, `white-space:nowrap;font-weight:700;font-size:${d ? 18 : 23}px;color:${s.fondo === C.azul ? C.oroClaro : s.grande ? C.oro : tinta}`, 'Skill gratis de OPR');
    const cuerpo = s.grande ? (d ? 97 : 119) : (d ? 88 : 96);
  const titulo = box(d ? 56 : 38, d ? (s.grande ? 263 : 307) : (s.grande ? 228 : 225), 0, 0, `white-space:nowrap;font-size:${cuerpo}px;letter-spacing:-.04em;word-spacing:.08em;line-height:.92;font-weight:780`,
    `${s.t1}<div data-cabe="${d ? 400 : s.grande ? 478 : 448}" style="width:max-content;word-spacing:.02em;font-weight:330;margin-top:.04em;${s.t2color ? `color:${s.t2color}` : ''}">${s.t2}</div>`);
  const texto = d ? (s.dd || s.d) : (s.dc || s.d);
  const bajada = box(d ? 58 : 40, d ? (s.grande ? 457 : 494) : (s.grande ? 458 : 436), 0, 0, `white-space:nowrap;font-size:${d ? 23 : s.grande ? 30 : 29}px;line-height:1.48`, texto);
  return { W, H, html: `<!doctype html><html lang="es"><meta charset="utf-8"><base href="${pathToFileURL(__dirname)}/"><style>@font-face{font-family:Archivo;src:url(img/archivo-wdth.woff2) format("woff2");font-weight:100 900;font-stretch:62% 125%}
*{margin:0;padding:0;box-sizing:border-box}i{display:block;font-style:normal;flex:none}body{width:${W}px;height:${H}px;overflow:hidden;background:${s.fondo}}
#l{zoom:${z};position:relative;width:${W / z}px;height:${H / z}px;font-family:Archivo;color:${tinta}}#l .hoja,#l p{color:inherit}
mark{background:${C.marca};padding:.12em .1em}s{text-decoration:line-through 2px ${C.barra}}.sub{background:linear-gradient(${C.rosa},${C.rosa}) 0 88%/100% .4em no-repeat;-webkit-box-decoration-break:clone}</style><body><div id="l">${logo}${ceja}${titulo}${bajada}<div style="color:#121214">${s.e(m)}</div></div>` };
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
      }, ['data:image/png;base64,' + png.toString('base64'), m === 'd' ? 44 : 28]);
      fs.writeFileSync(path.join(out, `${id}-portada${m === 'c' ? '-cel' : ''}.webp`), Buffer.from(webp.split(',')[1], 'base64'));
      console.log(id, m, W + 'x' + H);
    }
  } finally { await b.close(); }
})();
