// «Xueves de fondos de pantalla» · Jueves de fondos de pantalla
// Portada + 5 fondos de pantalla 1080x1920 dibujados en SVG (sin fotos) y renderizados con Chromium.
// Uso: node scripts/jueves_fondos.js [AAAAMMDD]   -> images/fondos_<fecha>_*.jpg
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.dirname(__dirname);
const TAG = process.argv[2] || '20261217';
const OUT = n => path.join(ROOT, 'images', `fondos_${TAG}_${n}.jpg`);
const W = 1080, H = 1920;
const BLUE = '#163FA0', DARK = '#0C225C', NIGHT = '#071637', GOLD = '#F5B800', CREAM = '#FAF7F0', LIGHT = '#BECDF0';
const FOOT = 'Partíu ficticiu del xuegu Civoria · Partido ficticio del juego Civoria';
const LOGO = 'data:image/png;base64,' + fs.readFileSync(path.join(ROOT, 'brand/logo.png')).toString('base64');
const GEO = JSON.parse(fs.readFileSync(path.join(ROOT, 'brand/conceyos_asturies.json')));

// números pseudoaleatorios repetibles
function rng(seed) { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; }

function stars(seed, n, ymax, rmax = 2.6) {
  const r = rng(seed); let o = '';
  for (let i = 0; i < n; i++) {
    const x = r() * W, y = r() * ymax, rr = 0.6 + r() * r() * rmax, a = (0.35 + r() * 0.65).toFixed(2);
    o += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${rr.toFixed(2)}" fill="#fff" opacity="${a}"/>`;
  }
  return o;
}
// perfil de montes (desplazamiento del punto medio)
function ridge(seed, base, amp, rough, n = 7) {
  const r = rng(seed); let pts = [[0, base - r() * amp], [W, base - r() * amp]];
  let a = amp;
  for (let it = 0; it < n; it++) {
    const np = [];
    for (let i = 0; i < pts.length - 1; i++) {
      const [x1, y1] = pts[i], [x2, y2] = pts[i + 1];
      np.push(pts[i], [(x1 + x2) / 2 + (r() - 0.5) * (x2 - x1) * 0.3, (y1 + y2) / 2 + (r() - 0.5) * a]);
    }
    np.push(pts[pts.length - 1]); pts = np; a *= rough;
  }
  return 'M0,' + H + ' ' + pts.map(p => `L${p[0].toFixed(1)},${p[1].toFixed(1)}`).join(' ') + ` L${W},${H} Z`;
}
// logo curtiu: mapa d'Asturies + FA (recorte del logo grande)
function mark(x, y, w, color = BLUE, box = true) {
  const s = w / 790, h = 340 * s, fa = 300 * s;
  return `<g transform="translate(${x},${y})">
    ${box ? `<rect x="${-w * 0.12}" y="${-w * 0.12}" width="${w * 1.24}" height="${h + fa * 1.05 + w * 0.2}" rx="${w * 0.12}" fill="${CREAM}"/>` : ''}
    <svg x="0" y="0" width="${w}" height="${h}" viewBox="280 260 790 340" preserveAspectRatio="xMidYMid meet"><image href="${LOGO}" x="0" y="0" width="${1365}" height="${1365}" /></svg>
    <text x="${w / 2}" y="${h + fa * 0.9}" font-size="${fa}" font-weight="800" fill="${color}" text-anchor="middle">FA</text></g>`;
}
// pie común de los fondos: títulu en asturianu, castellanu debaxo, aviso de ficción
function pie(ast, cas, n) {
  return `<rect x="0" y="${H - 300}" width="${W}" height="300" fill="url(#pieG)"/>
  <text x="540" y="${H - 175}" font-size="40" font-weight="800" fill="#fff" text-anchor="middle" letter-spacing="1">${ast}</text>
  <text x="540" y="${H - 130}" font-size="28" font-weight="500" fill="${LIGHT}" text-anchor="middle">${cas}</text>
  <text x="540" y="${H - 72}" font-size="22" font-weight="600" fill="${GOLD}" text-anchor="middle" letter-spacing="2">XUEVES DE FONDOS · ${n}/5 · @fa_civoria</text>
  <text x="540" y="${H - 38}" font-size="20" font-weight="500" fill="#9fb0dc" text-anchor="middle">${FOOT}</text>`;
}
const DEFS = `<linearGradient id="pieG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${NIGHT}" stop-opacity="0"/><stop offset="0.45" stop-color="${NIGHT}" stop-opacity="0.85"/><stop offset="1" stop-color="${NIGHT}"/></linearGradient>
<filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="18"/></filter>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter>`;
const svg = (defs, body) => `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" font-family="Inter"><defs>${DEFS}${defs}</defs>${body}</svg>`;

// 1 · Picos d'Europa de nueche
function picos() {
  // [semilla, base, amplitud, rugosidá, color, cota de la nieve]
  const layers = [[11, 1120, 640, 0.62, '#1f4396', 900], [23, 1280, 460, 0.6, '#14326f', 1060], [37, 1420, 260, 0.55, '#0d2458', 0]];
  let body = `<rect width="${W}" height="${H}" fill="url(#sky)"/>${stars(5, 260, 1000)}
  <circle cx="780" cy="560" r="170" fill="#7f9cf0" opacity="0.35" filter="url(#glow)"/>
  <mask id="moon"><circle cx="780" cy="560" r="78" fill="#fff"/><circle cx="814" cy="536" r="70" fill="#000"/></mask>
  <circle cx="780" cy="560" r="78" fill="${GOLD}" mask="url(#moon)"/>`;
  layers.forEach(([s, b, a, r, c, snow], i) => {
    const d = ridge(s, b, a, r, 6);
    if (snow) body += `<clipPath id="sn${i}"><rect x="0" y="0" width="${W}" height="${snow}"/></clipPath><path d="${d}" fill="${CREAM}" clip-path="url(#sn${i})"/><path d="${d}" fill="${c}" transform="translate(0,34)"/>`;
    else body += `<path d="${d}" fill="${c}"/>`;
  });
  body += `<rect x="0" y="1480" width="${W}" height="440" fill="#0a1d4a"/>
  <rect x="0" y="1470" width="${W}" height="60" fill="#c9d6f5" opacity="0.10" filter="url(#soft)"/>
  ${[0, 1, 2, 3, 4, 5].map(i => `<rect x="${740 + (i % 2) * 20 - i * 4}" y="${1500 + i * 26}" width="${80 - i * 10}" height="5" rx="2.5" fill="${GOLD}" opacity="${0.7 - i * 0.1}"/>`).join('')}
  ${pie("Picos d'Europa", 'Picos de Europa', 1)}`;
  return svg(`<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${NIGHT}"/><stop offset="0.55" stop-color="${DARK}"/><stop offset="0.8" stop-color="${BLUE}"/></linearGradient>`, body);
}

// 2 · Hórreo baxo les estrelles
function horreo() {
  const cx = 540, gy = 1420; // suelu
  let slats = ''; for (let i = 0; i < 11; i++) slats += `<rect x="${cx - 270 + i * 50}" y="${gy - 470}" width="6" height="200" fill="#0a1a44" opacity="0.6"/>`;
  let tiles = ''; for (let i = 0; i < 9; i++) tiles += `<line x1="${cx - 360 + i * 40}" y1="${gy - 480 - i * 18}" x2="${cx + 360 - i * 40}" y2="${gy - 480 - i * 18}" stroke="#7a2f1d" stroke-width="5" opacity="0.55"/>`;
  const peg = x => `<path d="M${x - 26},${gy} L${x - 16},${gy - 190} L${x + 16},${gy - 190} L${x + 26},${gy} Z" fill="#26314f"/>
    <rect x="${x - 44}" y="${gy - 214}" width="88" height="26" rx="6" fill="#3a4466"/>`;
  const body = `<rect width="${W}" height="${H}" fill="url(#sky2)"/>${stars(9, 220, 950)}
  <circle cx="540" cy="1150" r="420" fill="#5b7fe0" opacity="0.45" filter="url(#glow)"/>
  <path d="${ridge(71, 1250, 260, 0.5)}" fill="#1a3a86"/>
  <path d="${ridge(83, 1360, 180, 0.5)}" fill="#11296a"/>
  <rect x="0" y="${gy}" width="${W}" height="${H - gy}" fill="#0b1f50"/>
  <path d="M0,${gy} Q540,${gy - 60} ${W},${gy} L${W},${H} L0,${H} Z" fill="#0b1f50"/>
  <ellipse cx="${cx}" cy="${gy + 10}" rx="420" ry="30" fill="#000" opacity="0.35"/>
  ${peg(cx - 240)}${peg(cx - 80)}${peg(cx + 80)}${peg(cx + 240)}
  <rect x="${cx - 300}" y="${gy - 280}" width="600" height="22" fill="#5a3a22"/>
  <rect x="${cx - 285}" y="${gy - 480}" width="570" height="205" fill="#8a5a32"/>
  ${slats}
  <rect x="${cx - 60}" y="${gy - 450}" width="120" height="165" rx="4" fill="#4a2e18"/>
  <circle cx="${cx + 38}" cy="${gy - 370}" r="7" fill="${GOLD}"/>
  <path d="M${cx - 380},${gy - 470} L${cx},${gy - 660} L${cx + 380},${gy - 470} Z" fill="#a3432a"/>
  ${tiles}
  <path d="M${cx - 380},${gy - 470} L${cx},${gy - 660} L${cx + 380},${gy - 470}" fill="none" stroke="${GOLD}" stroke-width="5" opacity="0.8"/>
  <rect x="${cx - 6}" y="${gy - 700}" width="12" height="50" fill="#26314f"/>
  ${[[180, 1340], [900, 1300], [960, 1380], [120, 1250], [760, 1360], [300, 1380]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="5" fill="${GOLD}"/><circle cx="${x}" cy="${y}" r="16" fill="${GOLD}" opacity="0.25"/>`).join('')}
  ${pie("L'horru", 'El hórreo', 2)}`;
  return svg(`<linearGradient id="sky2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${NIGHT}"/><stop offset="0.45" stop-color="${DARK}"/><stop offset="0.68" stop-color="${BLUE}"/><stop offset="0.75" stop-color="#d9932a"/></linearGradient>`, body);
}

// 3 · Mapa: los nuesos tres conceyos
function mapa() {
  const FA = { 'Castrillón': 'Castrillón', 'Las Regueras': 'Les Regueres', 'Taramundi': 'Taramundi' };
  const all = Object.values(GEO).flat(3); const xs = all.map(p => p[0]), ys = all.map(p => p[1]);
  const k = Math.cos(43.3 * Math.PI / 180), minx = Math.min(...xs), maxx = Math.max(...xs), miny = Math.min(...ys), maxy = Math.max(...ys);
  const w = 1000, h = 700, s = Math.min(w / ((maxx - minx) * k), h / (maxy - miny));
  const ox = 40 + (w - (maxx - minx) * k * s) / 2, oy = 820 + (h - (maxy - miny) * s) / 2;
  const P = ([lon, lat]) => [ox + (lon - minx) * k * s, oy + (maxy - lat) * s];
  let base = '', hi = '', lab = ''; const cent = {};
  for (const [name, m] of Object.entries(GEO)) for (const poly of m) {
    const d = 'M' + poly[0].map(p => P(p).map(v => v.toFixed(1)).join(',')).join('L') + 'Z';
    if (FA[name]) hi += `<path d="${d}"/>`; else base += `<path d="${d}"/>`;
    if (FA[name]) { const big = m.reduce((a, b) => b[0].length > a[0].length ? b : a)[0]; cent[name] = big.map(P).reduce((a, p) => [a[0] + p[0] / big.length, a[1] + p[1] / big.length], [0, 0]); }
  }
  const lbl = { 'Castrillón': [-40, -170], 'Las Regueras': [80, 200], 'Taramundi': [70, -150] };
  for (const [n, [x, y]] of Object.entries(cent)) {
    const [dx, dy] = lbl[n], tx = x + dx, ty = y + dy;
    lab += `<line x1="${x}" y1="${y}" x2="${tx}" y2="${ty + (dy < 0 ? 12 : -42)}" stroke="${GOLD}" stroke-width="3"/>
      <circle cx="${x}" cy="${y}" r="9" fill="#fff" stroke="${GOLD}" stroke-width="4"/>
      <text x="${tx}" y="${ty}" font-size="38" font-weight="800" fill="#fff" text-anchor="middle">${FA[n]}</text>`;
  }
  let topo = ''; for (let i = 0; i < 14; i++) topo += `<ellipse cx="${540 + Math.sin(i) * 40}" cy="${1150}" rx="${140 + i * 70}" ry="${90 + i * 55}" fill="none" stroke="#2a4fa8" stroke-width="2" opacity="${0.35 - i * 0.018}"/>`;
  const body = `<rect width="${W}" height="${H}" fill="url(#bg3)"/>${topo}${stars(17, 90, 700, 1.8)}
  <g fill="#1b3c8c" stroke="#3a62c0" stroke-width="1.5" stroke-linejoin="round">${base}</g>
  <g fill="${GOLD}" opacity="0.6" filter="url(#glow)">${hi}</g>
  <g fill="${GOLD}" stroke="#fff3c4" stroke-width="2" stroke-linejoin="round">${hi}</g>
  ${lab}
  <text x="540" y="760" font-size="30" font-weight="700" fill="${GOLD}" text-anchor="middle" letter-spacing="6">MAR CANTÁBRICU</text>
  ${pie('Asturies · los nuesos tres conceyos', 'Asturias · nuestros tres concejos', 3)}`;
  return svg(`<radialGradient id="bg3" cx="0.5" cy="0.6" r="0.8"><stop offset="0" stop-color="${BLUE}"/><stop offset="0.6" stop-color="${DARK}"/><stop offset="1" stop-color="${NIGHT}"/></radialGradient>`, body);
}

// 4 · Too por Asturies (fondu del partíu)
function lema() {
  let pat = ''; for (let r = 0; r < 22; r++) for (let c = 0; c < 10; c++) {
    const x = c * 120 + (r % 2) * 60, y = r * 100;
    pat += `<path d="M${x},${y + 50} L${x + 60},${y} L${x + 120},${y + 50} L${x + 60},${y + 100} Z" fill="none" stroke="#1f47a8" stroke-width="2"/>`;
  }
  const body = `<rect width="${W}" height="${H}" fill="${DARK}"/>${pat}
  <rect width="${W}" height="${H}" fill="url(#vig)"/>
  <rect x="90" y="770" width="12" height="560" fill="${GOLD}"/>
  <text font-size="128" font-weight="800" fill="#fff" letter-spacing="-3">
    <tspan x="140" y="880">Too por</tspan><tspan x="140" y="1010" fill="${GOLD}">Asturies,</tspan>
    <tspan x="140" y="1140">too pola</tspan><tspan x="140" y="1270" fill="${GOLD}">xente.</tspan></text>
  <text x="142" y="1340" font-size="36" font-weight="500" fill="${LIGHT}">Todo por Asturias, todo por la gente.</text>
  ${mark(470, 1440, 140)}
  ${pie('Fuerza Asturiana', 'Lema del partido', 4)}`;
  return svg(`<radialGradient id="vig" cx="0.5" cy="0.6" r="0.75"><stop offset="0" stop-color="${DARK}" stop-opacity="0.2"/><stop offset="1" stop-color="${NIGHT}" stop-opacity="0.95"/></radialGradient>`, body);
}

// 5 · La mar de Castrillón al atapecer
function mar() {
  const hz = 1180; let waves = '';
  for (let i = 0; i < 9; i++) {
    const y = hz + 40 + i * i * 9 + i * 18, a = 6 + i * 2, l = 90 + i * 30; let d = `M0,${y}`;
    for (let x = 0; x <= W + l; x += l) d += ` q${l / 4},${-a} ${l / 2},0 t${l / 2},0`;
    waves += `<path d="${d}" fill="none" stroke="#c9d6f5" stroke-width="${1.5 + i * 0.5}" opacity="${0.12 + i * 0.03}"/>`;
  }
  let glint = ''; const r = rng(29);
  for (let i = 0; i < 26; i++) { const y = hz + 15 + i * 13, ww = 160 - i * 4 + r() * 60; glint += `<rect x="${540 - ww / 2 + (r() - 0.5) * 40}" y="${y}" width="${ww}" height="4" rx="2" fill="${GOLD}" opacity="${(0.85 - i * 0.03).toFixed(2)}"/>`; }
  const body = `<rect width="${W}" height="${H}" fill="url(#sky5)"/>${stars(41, 120, 650, 2)}
  <circle cx="540" cy="${hz}" r="320" fill="${GOLD}" opacity="0.35" filter="url(#glow)"/>
  <clipPath id="sun"><rect x="0" y="0" width="${W}" height="${hz}"/></clipPath>
  <circle cx="540" cy="${hz}" r="150" fill="url(#sunG)" clip-path="url(#sun)"/>
  ${[0, 1, 2].map(i => `<rect x="${390 + i * 5}" y="${hz - 60 - i * 34}" width="${300 - i * 10}" height="${12 - i * 2}" fill="url(#sky5)" opacity="0.7"/>`).join('')}
  <rect x="0" y="${hz}" width="${W}" height="${H - hz}" fill="url(#sea)"/>${glint}${waves}
  <path d="M0,${hz - 260} L70,${hz - 270} L130,${hz - 230} L190,${hz - 200} L215,${hz - 120} L260,${hz - 60} L300,${hz + 30} L330,${H} L0,${H} Z" fill="#0a1a44"/>
  <path d="M${W},${hz - 150} L${W - 80},${hz - 140} L${W - 140},${hz - 90} L${W - 175},${hz - 20} L${W - 190},${hz + 60} L${W - 160},${H} L${W},${H} Z" fill="#0a1a44"/>
  <path d="M60,700 q20,-18 40,0 q20,-18 40,0" fill="none" stroke="${NIGHT}" stroke-width="5"/>
  <path d="M190,640 q14,-12 28,0 q14,-12 28,0" fill="none" stroke="${NIGHT}" stroke-width="4"/>
  ${pie('La mar de Castrillón', 'El mar de Castrillón', 5)}`;
  return svg(`<linearGradient id="sky5" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${NIGHT}"/><stop offset="0.3" stop-color="${DARK}"/><stop offset="0.5" stop-color="${BLUE}"/><stop offset="0.61" stop-color="#e8a23a"/></linearGradient>
  <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d3f8f"/><stop offset="1" stop-color="${NIGHT}"/></linearGradient>
  <linearGradient id="sunG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe27a"/><stop offset="1" stop-color="${GOLD}"/></linearGradient>`, body);
}

// 0 · Portada (usa los fondos 1 y 3 dentro de dos móviles)
function portada() {
  const img = n => 'data:image/jpeg;base64,' + fs.readFileSync(OUT(n)).toString('base64');
  let rays = ''; for (let i = 0; i < 24; i++) { const a = i * 15 * Math.PI / 180, b = (i * 15 + 7.5) * Math.PI / 180; rays += `<path d="M540,1180 L${540 + 2200 * Math.cos(a)},${1180 + 2200 * Math.sin(a)} L${540 + 2200 * Math.cos(b)},${1180 + 2200 * Math.sin(b)} Z" fill="${i % 2 ? BLUE : '#1b48b5'}"/>`; }
  const phone = (x, y, rot, src) => `<g transform="translate(${x},${y}) rotate(${rot})">
    <rect x="-180" y="-340" width="360" height="680" rx="52" fill="${NIGHT}" stroke="${GOLD}" stroke-width="6"/>
    <clipPath id="c${rot}"><rect x="-162" y="-322" width="324" height="644" rx="40"/></clipPath>
    <image href="${src}" x="-162" y="-322" width="324" height="644" preserveAspectRatio="xMidYMid slice" clip-path="url(#c${rot})"/>
    <rect x="-50" y="-308" width="100" height="22" rx="11" fill="${NIGHT}"/>
    <text x="0" y="-200" font-size="74" font-weight="300" fill="#fff" text-anchor="middle">12:00</text></g>`;
  let conf = ''; const r = rng(77); const cols = [GOLD, CREAM, '#ffd84d'];
  for (let i = 0; i < 40; i++) { const x = r() * W, y = 300 + r() * 1350, c = cols[i % 3]; conf += i % 2 ? `<circle cx="${x}" cy="${y}" r="${4 + r() * 8}" fill="${c}" opacity="0.8"/>` : `<rect x="${x}" y="${y}" width="${10 + r() * 14}" height="${6 + r() * 6}" fill="${c}" transform="rotate(${r() * 180} ${x} ${y})" opacity="0.8"/>`; }
  const body = `<rect width="${W}" height="${H}" fill="${BLUE}"/>${rays}
  <rect width="${W}" height="${H}" fill="url(#vig0)"/>${conf}
  ${mark(470, 170, 140)}
  <text text-anchor="middle" font-weight="800" fill="#fff" font-size="118" letter-spacing="-2">
    <tspan x="540" y="520" fill="${GOLD}">XUEVES</tspan><tspan x="540" y="630" font-size="84">DE FONDOS</tspan><tspan x="540" y="725" font-size="84">DE PANTALLA</tspan></text>
  <text x="540" y="790" font-size="40" font-weight="500" fill="${LIGHT}" text-anchor="middle">Jueves de fondos de pantalla</text>
  ${phone(330, 1200, -9, img('1_picos'))}${phone(750, 1200, 9, img('3_mapa'))}
  <rect x="140" y="1590" width="800" height="120" rx="60" fill="${GOLD}"/>
  <text x="540" y="1645" font-size="40" font-weight="800" fill="${DARK}" text-anchor="middle">Fai captura y pónlu de fondu 📲</text>
  <text x="540" y="1688" font-size="28" font-weight="500" fill="${DARK}" text-anchor="middle">Haz captura y póntelo de fondo</text>
  <text x="540" y="1780" font-size="36" font-weight="800" fill="#fff" text-anchor="middle">5 fondos 👉  ·  @civoria.es</text>
  <text x="540" y="${H - 50}" font-size="22" font-weight="500" fill="${LIGHT}" text-anchor="middle">${FOOT}</text>`;
  return svg(`<radialGradient id="vig0" cx="0.5" cy="0.6" r="0.75"><stop offset="0.3" stop-color="${DARK}" stop-opacity="0"/><stop offset="1" stop-color="${NIGHT}" stop-opacity="0.9"/></radialGradient>`, body);
}

(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  const render = async (name, s) => {
    await p.setContent(`<html><body style="margin:0">${s}</body></html>`); await p.waitForTimeout(150);
    await p.screenshot({ path: OUT(name), type: 'jpeg', quality: 92 }); console.log(OUT(name));
  };
  await render('1_picos', picos()); await render('2_horru', horreo()); await render('3_mapa', mapa());
  await render('4_lema', lema()); await render('5_mar', mar()); await render('0_portada', portada());
  await b.close();
})();
