// Imágenes para el Perfil de Negocio de Google: logo (1080x1080), portada (1920x1080) y publicaciones (1200x900).
// Uso: node google-negocio.js salida/
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const R = __dirname;
const F = p => 'data:font/woff2;base64,' + fs.readFileSync(path.join(R, 'node_modules/@fontsource', p)).toString('base64');
const IMG = f => 'data:image/png;base64,' + fs.readFileSync(path.join(R, 'marca', f)).toString('base64');
const ICON = (n, s, w = 1.6) => fs.readFileSync(path.join(R, 'node_modules/lucide-static/icons', n + '.svg'), 'utf8')
  .replace(/<!--[\s\S]*?-->/g, '').replace(/width="24"/, `width="${s}"`).replace(/height="24"/, `height="${s}"`).replace(/stroke-width="2"/, `stroke-width="${w}"`);
const md = t => t.replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/\*(.+?)\*/g, '<em>$1</em>');

const css = `
@font-face{font-family:IS;src:url(${F('instrument-serif/files/instrument-serif-latin-400-normal.woff2')})}
@font-face{font-family:IS;font-style:italic;src:url(${F('instrument-serif/files/instrument-serif-latin-400-italic.woff2')})}
@font-face{font-family:PJ;font-weight:400;src:url(${F('plus-jakarta-sans/files/plus-jakarta-sans-latin-400-normal.woff2')})}
@font-face{font-family:PJ;font-weight:700;src:url(${F('plus-jakarta-sans/files/plus-jakarta-sans-latin-700-normal.woff2')})}
@font-face{font-family:PX;src:url(${F('ibm-plex-mono/files/ibm-plex-mono-latin-500-normal.woff2')})}
*{box-sizing:border-box;margin:0}
body{overflow:hidden}
.s{position:relative;overflow:hidden;font-family:PJ;color:#cbd5e1;
 background:radial-gradient(900px 700px at 0% 0%,rgba(65,201,226,.10),transparent 62%),radial-gradient(900px 800px at 100% 100%,rgba(220,38,38,.20),transparent 60%),#0b1f33}
.s.light{color:#334155;background:radial-gradient(900px 700px at 0% 0%,rgba(65,201,226,.13),transparent 62%),radial-gradient(800px 700px at 100% 100%,rgba(220,38,38,.09),transparent 60%),#f4f0e8}
.dots{position:absolute;right:0;top:0;width:380px;height:380px;opacity:.3;background-image:radial-gradient(#ef4444 2px,transparent 2.4px);background-size:28px 28px;-webkit-mask-image:radial-gradient(circle at 100% 0%,#000 0%,transparent 70%)}
.kicker{font:500 24px/1.3 PX;letter-spacing:.16em;text-transform:uppercase;color:#f87171;display:flex;align-items:center;gap:16px}
.kicker::before{content:"";width:48px;height:2px;background:currentColor}
.light .kicker{color:#c81e1e}
h1{font:400 96px/1.0 IS;color:#fff;letter-spacing:-.01em}
h1 em{color:#f87171}.light h1{color:#0b1f33}.light h1 em{color:#c81e1e}
.b{font:400 32px/1.45 PJ}.b b{color:#fff}.light .b b{color:#0b1f33}
.rule{width:180px;height:3px;background:linear-gradient(90deg,#dc2626,transparent)}
.ring{border-radius:50%;display:grid;place-items:center;color:#fff;background:radial-gradient(circle at 35% 30%,#ef4444,#c81e1e 55%,#9b1515);box-shadow:0 0 0 12px #0b1f33,0 0 0 15px rgba(248,113,113,.55),0 0 0 28px #0b1f33,0 0 0 38px #f4f0e8}
.light .ring{box-shadow:0 0 0 12px #f4f0e8,0 0 0 15px rgba(200,30,30,.45),0 0 0 28px #f4f0e8,0 0 0 38px #0b1f33}
.foot{font:600 22px/1.4 PJ;color:#94a3b8;display:flex;justify-content:space-between;align-items:flex-end}
.foot b{color:#fff}.light .foot{color:#64748b}.light .foot b{color:#0b1f33}
.cta{display:inline-block;background:#dc2626;color:#fff;font:700 26px/1 PJ;padding:20px 26px;border-radius:3px}
`;

// Publicaciones 1200x900
const posts = [
 { id: 'asesoria', dark: true, icon: 'coffee', kicker: 'Asesoría en León', title: 'Te atiendo *en persona*',
   body: 'Asesoría fiscal o contable y financiera de una hora, en una cafetería de tu zona o en tu domicilio. **Pagas al terminar.**', cta: 'Agenda en mi página' },
 { id: 'resico-2027', dark: false, icon: 'chart-line', kicker: 'RESICO 2027', title: 'El tope sube a *$5 millones*',
   body: 'Desde el 1 de enero de 2027. Las tasas siguen de **1% a 2.5%** y hay una opción nueva de **IVA al 7%**. Revisamos si te conviene.' },
 { id: 'declaracion-anual', dark: true, icon: 'calendar-check', kicker: 'Personas físicas', title: 'Tu anual de abril se prepara en *enero*',
   body: 'Revisamos facturas, retenciones y deducciones a tiempo para llegar a abril sin prisas y sin diferencias.' },
 { id: 'nomina-2027', dark: false, icon: 'users', kicker: 'Patrones', title: 'Enero cambia tu *nómina*',
   body: 'Jornada máxima de **46 horas**, nuevo salario mínimo y cálculo anual de ISR de tu equipo. Te ayudo a dejarlo en orden.' },
 { id: 'regularizacion', dark: true, icon: 'badge-percent', kicker: 'Ley de Ingresos 2027', title: 'Regularízate con *100%* en multas y recargos',
   body: 'Para adeudos de 2025 o antes, pagando en una sola exhibición a más tardar el **31 de diciembre de 2027**.' },
 { id: 'facturar', dark: false, icon: 'receipt-text', kicker: 'Facturación', title: '¿Tu negocio aún no *factura*?',
   body: 'Estás perdiendo clientes. Analizamos tu perfil y elegimos el régimen y la estrategia que optimicen tu carga tributaria, dentro de la ley.' },
];

const post = p => `<div class="s ${p.dark ? '' : 'light'}" style="width:1200px;height:900px;padding:64px 72px">
 <div class="dots"></div>
 <div style="position:relative;height:100%;display:flex;flex-direction:column">
  <img src="${IMG(p.dark ? 'logo_monograma_claro.png' : 'logo_monograma_oscuro.png')}" style="height:96px;width:auto;align-self:flex-start">
  <div style="flex:1;display:grid;grid-template-columns:1fr 300px;gap:56px;align-items:center">
   <div style="display:flex;flex-direction:column;gap:26px">
    <p class="kicker">${p.kicker}</p><h1>${md(p.title)}</h1><div class="rule"></div><p class="b">${md(p.body)}</p>
    ${p.cta ? `<span class="cta" style="align-self:flex-start">${p.cta}</span>` : ''}
   </div>
   <div class="ring" style="width:250px;height:250px;justify-self:center">${ICON(p.icon, 120)}</div>
  </div>
  <div class="foot"><span><b>L.C.F. Odet Romero</b> · León, Guanajuato</span><span>479 390 0639</span></div>
 </div></div>`;

const logo = `<div class="s" style="width:1080px;height:1080px;display:grid;place-items:center">
 <img src="${IMG('logo_monograma_claro.png')}" style="width:640px;height:auto"></div>`;

const portada = `<div class="s" style="width:1920px;height:1080px;padding:110px 140px">
 <div class="dots" style="width:600px;height:600px"></div>
 <div style="position:relative;height:100%;display:grid;grid-template-columns:1fr 640px;gap:90px;align-items:center">
  <div style="display:flex;flex-direction:column;gap:34px">
   <p class="kicker" style="font-size:28px">Contadora en León, Guanajuato</p>
   <h1 style="font-size:132px">Tus números en <em>orden</em>, tus impuestos <em>sin sorpresas</em></h1>
   <div class="rule" style="width:240px"></div>
   <p class="b" style="font-size:38px">RESICO · Personas físicas y morales · Nómina · Declaraciones · Defensa fiscal</p>
  </div>
  <img src="${IMG('logo_completo_claro.png')}" style="width:640px;height:auto">
 </div></div>`;

// Servicios (1080x1080), uno por servicio del sitio
const servicios = [
 { id: 'contabilidad-resico', icon: 'calculator', kicker: 'Personas físicas', title: 'Contabilidad y *RESICO*',
   items: ['Contabilidad mensual y cálculo de ISR e IVA', 'Declaraciones de RESICO y actividad empresarial', 'Revisión para evitar discrepancias con el SAT'] },
 { id: 'personas-morales', icon: 'building-2', kicker: 'Empresas', title: 'Personas *morales*',
   items: ['Contabilidad y declaraciones de tu empresa', 'Coeficiente de utilidad y pagos provisionales', 'Asesoría corporativa para decidir con números'] },
 { id: 'nomina-imss', icon: 'users', kicker: 'Patrones', title: 'Nómina e *IMSS*',
   items: ['Nómina timbrada y cálculo anual de ISR', 'Cuotas patronales con SUA y SIPARE', 'Aguinaldo, finiquitos y prima de riesgo'] },
 { id: 'defensa-fiscal', icon: 'shield-check', kicker: 'Blindaje fiscal', title: 'Defensa y *materialidad*',
   items: ['Expedientes de materialidad de tus operaciones', 'Atención a requerimientos y revisiones del SAT', 'Trámites ante SATEG, IMSS y licencias en León'] },
 { id: 'declaracion-anual', icon: 'calendar-check', kicker: 'Personas físicas', title: 'Declaración *anual*',
   items: ['Asalariados, actividad empresarial y arrendamiento', 'Revisión de deducciones personales y retenciones', 'Preparación desde enero, sin prisas en abril'] },
 { id: 'llc-estados-unidos', icon: 'globe', kicker: 'Expansión global', title: 'LLC en *Estados Unidos*',
   items: ['Constitución, EIN y cuenta bancaria empresarial', 'Reportes Form 1120 y 5472 ante el IRS', 'Estrategia para evitar doble tributación'] },
 { id: 'comercio-exterior', icon: 'ship', kicker: 'Importación y exportación', title: 'Comercio *exterior*',
   items: ['Alta en el Padrón de Importadores', 'Validación de pedimentos e Incoterms', 'Acreditamiento de IVA en importaciones'] },
 { id: 'asesoria-presencial', icon: 'coffee', kicker: 'Asesoría en León', title: 'Asesoría fiscal *presencial*',
   items: ['Una hora, en una cafetería de tu zona o en tu domicilio', 'Fiscal, contable o financiera, según lo que necesites', 'Pagas al terminar; agenda en mi página'] },
];
const CHK = ICON('circle-check', 40, 1.8);
const servicio = (s, i) => { const dark = i % 2 === 0; return `<div class="s ${dark ? '' : 'light'}" style="width:1080px;height:1080px;padding:72px 76px">
 <div class="dots"></div>
 <div style="position:relative;height:100%;display:flex;flex-direction:column">
  <div style="display:flex;justify-content:space-between;align-items:flex-start">
   <img src="${IMG(dark ? 'logo_monograma_claro.png' : 'logo_monograma_oscuro.png')}" style="height:104px;width:auto">
   <div class="ring" style="width:200px;height:200px;margin:38px 38px 0 0">${ICON(s.icon, 96)}</div>
  </div>
  <div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:28px">
   <p class="kicker">${s.kicker}</p><h1 style="font-size:104px">${md(s.title)}</h1><div class="rule"></div>
   <div style="display:grid;gap:22px">${s.items.map(t => `<div style="display:flex;gap:20px;align-items:center;font:400 34px/1.35 PJ"><span style="color:${dark ? '#f87171' : '#c81e1e'};flex:none;display:flex">${CHK}</span><span>${t}</span></div>`).join('')}</div>
  </div>
  <div class="foot"><span><b>L.C.F. Odet Romero</b> · León, Guanajuato</span><span>479 390 0639</span></div>
 </div></div>`; };

(async () => {
  const out = process.argv[2]; fs.mkdirSync(out, { recursive: true });
  if (process.argv[3] === 'servicios') {
    const b = await chromium.launch();
    for (const [i, s] of servicios.entries()) {
      const p = await b.newPage({ viewport: { width: 1080, height: 1080 } });
      await p.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${servicio(s, i)}</body></html>`);
      await p.evaluate(() => document.fonts.ready);
      await p.screenshot({ path: path.join(out, `servicio-${i + 1}-${s.id}.png`) }); await p.close();
    }
    await b.close(); console.log('ok'); return;
  }
  const b = await chromium.launch();
  const shot = async (html, w, h, name) => {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${html}</body></html>`);
    await p.evaluate(() => document.fonts.ready);
    const over = await p.evaluate(() => { const r = document.body.firstElementChild; return r.scrollHeight > r.clientHeight + 1; });
    if (over) console.log('DESBORDA', name);
    await p.screenshot({ path: path.join(out, name) }); await p.close();
  };
  await shot(logo, 1080, 1080, 'google-logo.png');
  await shot(portada, 1920, 1080, 'google-portada.png');
  for (const [i, p] of posts.entries()) await shot(post(p), 1200, 900, `google-publicacion-${i + 1}-${p.id}.png`);
  await b.close(); console.log('ok');
})();
