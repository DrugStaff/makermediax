// Romko Tsubera — MakerMediaX portfolio.
// Static page from ./public + overrides from D1 (texts, images, cases, SEO) edited in the MMX panel.
// Media uploaded in the panel live in KV (MEDIA) and are served from /m/<id>.

// Портфоліо з кейсами (колишня головна) живе на /works/; нова головна (/) — статична tools/home_v3.py.
const LANGS = { ua: { path: '/works/', file: '/works/index.html', html: 'uk' }, en: { path: '/en/works/', file: '/en/works/index.html', html: 'en' }, cz: { path: '/cz/works/', file: '/cz/works/index.html', html: 'cs' } };
// SEO за замовчуванням (панель → SEO може перекрити title/desc для кожної мови)
const SEO = {
  ua: { title: 'Romko Tsubera — фотограф, відеограф і дизайнер | MAKER.MEDIAX', desc: 'Фото, відео, сайти й брендинг у Чехії та Німеччині: концерти, артисти, портрети й реклама для бізнесу. Портфоліо Romko Tsubera — MAKER.MEDIAX.', locale: 'uk_UA' },
  en: { title: 'Romko Tsubera — Photographer, Videographer & Designer | MAKER.MEDIAX', desc: 'Photo, video, websites and branding in Czechia and Germany: concerts, artists, portraits and ads for business. Portfolio of Romko Tsubera — MAKER.MEDIAX.', locale: 'en_US' },
  cz: { title: 'Romko Tsubera — fotograf, kameraman a designér | MAKER.MEDIAX', desc: 'Fotografie, video, weby a branding v Česku a Německu: koncerty, umělci, portréty a reklama pro firmy. Portfolio Romko Tsubera — MAKER.MEDIAX.', locale: 'cs_CZ' }
};
const SAME_AS = ['https://instagram.com/maker.mediax', 'https://instagram.com/rmtsubera', 'https://www.tiktok.com/@rmtsubera', 'https://t.me/makermediaa'];
const T_TYPES = new Set(['t', 'l']); // per-language fields; the rest are shared by both languages

const SCHEMA = [
  `CREATE TABLE IF NOT EXISTS pf_text (k TEXT NOT NULL, lang TEXT NOT NULL, v TEXT, at TEXT, PRIMARY KEY (k, lang))`,
  `CREATE TABLE IF NOT EXISTS pf_case (id TEXT PRIMARY KEY, sort INTEGER, hidden INTEGER DEFAULT 0, custom INTEGER DEFAULT 0, data TEXT, at TEXT)`,
  `CREATE TABLE IF NOT EXISTS pf_media (id TEXT PRIMARY KEY, name TEXT, type TEXT, size INTEGER, w INTEGER, h INTEGER, at TEXT)`,
  `CREATE TABLE IF NOT EXISTS pf_lead (id INTEGER PRIMARY KEY AUTOINCREMENT, at TEXT, name TEXT, contact TEXT, message TEXT, kind TEXT, lang TEXT, src TEXT, ip TEXT, status TEXT DEFAULT 'new', notified INTEGER DEFAULT 0)`
];
let schemaReady = false;
async function ensureSchema(db) {
  if (schemaReady) return;
  await db.batch(SCHEMA.map(s => db.prepare(s)));
  schemaReady = true;
}

const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const pad = n => String(n).padStart(2, '0');

async function loadState(env) {
  const out = { text: {}, cases: [] };
  if (!env.DB) return out;
  try {
    const [t, c] = await env.DB.batch([
      env.DB.prepare('SELECT k, lang, v FROM pf_text'),
      env.DB.prepare('SELECT id, sort, hidden, custom, data FROM pf_case ORDER BY sort, id')
    ]);
    for (const r of t.results) (out.text[r.lang] ||= {})[r.k] = r.v;
    out.cases = c.results;
  } catch (e) {
    // tables are created by the panel on first save; until then the page is served as-is
    if (!/no such table/i.test(String(e.message))) console.log('state load failed', e);
  }
  return out;
}

// ── cases: order, hide, custom ──
function caseBlocks(html, tag) {
  const re = new RegExp(`<!--${tag}:([a-z0-9-]+)-->([\\s\\S]*?)<!--/${tag}:\\1-->`, 'g');
  const list = []; let m;
  while ((m = re.exec(html))) list.push({ id: m[1], start: m.index, end: m.index + m[0].length, body: m[0] });
  return list;
}

const LBL = {
  ua: { client: 'Клієнт', role: 'Роль', what: 'Що є' },
  en: { client: 'Client', role: 'Role', what: 'Deliverables' },
  cz: { client: 'Klient', role: 'Role', what: 'Výstupy' }
};
const BENTO = ['s8 r32', 's4 r23', 's4 r23', 's4 r23', 's4 r23', 's6 r32', 's6 r32', 's7 r32', 's5 r11'];
function mediaTag(src, alt, cls, i) {
  if (/\.(mp4|webm|mov)(\?|$)/i.test(src)) {
    return `<div class="${cls.split(' ')[0]}"><div class="vtile"><figure class="ph ${cls.split(' ')[1] || 'r169'}" style="margin:0"><video src="${esc(src)}" autoplay muted loop playsinline preload="metadata" aria-label="${esc(alt)}"></video></figure></div></div>`;
  }
  return `<figure class="ph rv-img ${cls}" data-lb><img src="${esc(src)}" alt="${esc(alt)}" loading="lazy"></figure>`;
}
function renderCustom(c, lang) {
  const d = c.data || {}; const L = d[lang] || d.ua || {}; const U = d.ua || {};
  const pick = k => (L[k] ?? '') || (U[k] ?? '');
  const id = c.id, theme = d.theme === 'light' ? 'light' : 'dark';
  const bg = /^#[0-9a-f]{6}$/i.test(d.bg || '') ? d.bg : (theme === 'light' ? '#F1EEE8' : '#0A0A0C');
  const meta = [['client', pick('client')], ['role', pick('role')], ['what', pick('what')]].filter(x => x[1])
    .map(([k, v]) => `<div><dt>${LBL[lang][k]}</dt><dd style="margin:0">${esc(v)}</dd></div>`).join('');
  const tags = String(pick('tags')).split(',').map(s => s.trim()).filter(Boolean);
  const imgs = (d.images || []).filter(x => x && x.src);
  const title = pick('title') || 'Case';
  return `<!--case:${id}--><section data-case="${id}" data-custom class="ch ${theme}" id="${id}" data-bg="${bg}" data-chap="00 / ${esc(title)}" style="--sbg:${bg}">
  <div class="wrap">
    <div class="case-h">
      <div class="num mono"><span data-num>00 / 00</span><span>${esc(pick('year'))}</span></div>
      <h2 class="split">${esc(title)}${pick('sub') ? `<span class="serif">${esc(pick('sub'))}</span>` : ''}</h2>
      ${meta ? `<dl class="meta">${meta}</dl>` : ''}
      ${pick('lead') ? `<p class="lead" data-rv>${esc(pick('lead'))}</p>` : ''}
      ${tags.length ? `<div class="tags" data-rv>${tags.map(t => `<span>${esc(t)}</span>`).join('')}</div>` : ''}
    </div>
    ${imgs.length ? `<div class="bento">${imgs.map((m, i) => mediaTag(m.src, m.alt || title, m.size || BENTO[i % BENTO.length], i)).join('')}</div>` : ''}
  </div>
</section><!--/case:${id}-->`;
}
function renderCustomIdx(c, lang) {
  const d = c.data || {}; const L = d[lang] || d.ua || {}; const U = d.ua || {};
  const title = L.title || U.title || 'Case';
  const cover = (d.images || []).find(x => x && x.src && !/\.(mp4|webm|mov)/i.test(x.src));
  const line = (L.tags || U.tags || '').split(',').map(s => s.trim()).filter(Boolean).slice(0, 3).join(' · ');
  return `<!--idx:${c.id}--><li${cover ? ` data-img="${esc(cover.src)}"` : ''}><a href="#${c.id}"><span class="n" data-idxn>00</span><span class="t">${esc(title)}</span><span class="c">${esc(line)}</span></a></li><!--/idx:${c.id}-->`;
}

function arrangeCases(html, cases, lang) {
  const secs = caseBlocks(html, 'case'), idx = caseBlocks(html, 'idx');
  if (!secs.length) return { html, order: [] };
  const rows = Object.fromEntries(cases.map(r => [r.id, r]));
  const all = secs.map((s, i) => ({ id: s.id, sort: rows[s.id]?.sort ?? (i + 1) * 10, hidden: !!rows[s.id]?.hidden, body: s.body, idx: idx.find(x => x.id === s.id)?.body || '' }));
  for (const r of cases) {
    if (!r.custom) continue;
    let data = {}; try { data = JSON.parse(r.data || '{}'); } catch {}
    const c = { id: r.id, data };
    all.push({ id: r.id, sort: r.sort ?? 999, hidden: !!r.hidden, body: renderCustom(c, lang), idx: renderCustomIdx(c, lang) });
  }
  const order = all.filter(x => !x.hidden).sort((a, b) => a.sort - b.sort);
  const total = order.length;
  const num = new Map(order.map((x, i) => [x.id, i + 1]));
  const fix = (body, id) => body
    .replace(/(data-chap=")\d+( \/ )/, `$1${pad(num.get(id))}$2`)
    .replace(/(<span[^>]*data-num[^>]*>)[^<]*/, `$1${pad(num.get(id))} / ${pad(total)}`)
    .replace(/(<span[^>]*data-idxn[^>]*>)[^<]*/, `$1${pad(num.get(id))}`);
  // replace the whole run of case sections with the new order (they sit together in the page)
  const sStart = secs[0].start, sEnd = secs[secs.length - 1].end;
  const between = html.slice(sStart, sEnd).replace(/<!--case:([a-z0-9-]+)-->[\s\S]*?<!--\/case:\1-->/g, '');
  let out = html.slice(0, sStart) + order.map(x => fix(x.body, x.id)).join('\n\n') + between.replace(/^\s+$/, '') + html.slice(sEnd);
  const idx2 = caseBlocks(out, 'idx');
  if (idx2.length) {
    const iStart = idx2[0].start, iEnd = idx2[idx2.length - 1].end;
    out = out.slice(0, iStart) + order.map(x => fix(x.idx, x.id)).filter(Boolean).join('\n      ') + out.slice(iEnd);
  }
  return { html: out, order, total };
}

// ── sanitising stored HTML (only the owner writes it, but keep scripts and handlers out) ──
function cleanHtml(v) {
  return String(v ?? '')
    .replace(/<\s*(script|style|iframe|object|embed|link|meta)[\s\S]*?(<\s*\/\s*\1\s*>|$)/gi, '')
    .replace(/\son[a-z]+\s*=\s*("[^"]*"|'[^']*'|[^\s>]+)/gi, '')
    .replace(/(href|src)\s*=\s*(["'])\s*javascript:[^"']*\2/gi, '');
}
const safeUrl = v => {
  const s = String(v || '').trim();
  return /^(https?:\/\/|\/|mailto:|tel:|#|img\/|vid\/|\.\.\/)/i.test(s) ? s : '';
};

function rewriter(lang, st, env, url, edit, total) {
  const tx = { ...(st.text['*'] || {}), ...(st.text[lang] || {}) };
  const seo = k => tx['seo.' + k] || (SEO[lang] && SEO[lang][k]);
  const site = env.SITE_URL || url.origin;
  const panel = env.PANEL_URL || '';
  let rw = new HTMLRewriter()
    .on('[data-k]', { element(el) { const k = el.getAttribute('data-k'); if (tx[k] != null) el.setInnerContent(cleanHtml(tx[k]), { html: true }); } })
    .on('[data-ki]', { element(el) { const v = safeUrl(tx[el.getAttribute('data-ki')]); if (v) el.setAttribute('src', v); } })
    .on('[data-kp]', { element(el) { const v = safeUrl(tx[el.getAttribute('data-kp')]); if (v) el.setAttribute('poster', v); } })
    .on('[data-kh]', { element(el) { const v = safeUrl(tx[el.getAttribute('data-kh')]); if (v) el.setAttribute('data-img', v); } })
    .on('[data-kn]', { element(el) { const v = tx[el.getAttribute('data-kn')]; if (v != null && /^\d{1,6}$/.test(v)) el.setAttribute('data-count', v); } })
    .on('[data-kc]', { element(el) { const v = tx[el.getAttribute('data-kc')]; if (v) el.setAttribute('data-copy', String(v).slice(0, 200)); } })
    .on('[data-ka]', { element(el) { const v = safeUrl(tx[el.getAttribute('data-ka')]); if (v) el.setAttribute('href', v); } })
    .on('[data-kl]', {
      element(el) {
        const v = tx[el.getAttribute('data-kl')]; if (v == null) return;
        let items = []; try { items = JSON.parse(v); } catch { items = String(v).split('\n'); }
        items = items.map(s => String(s).trim()).filter(Boolean).slice(0, 40);
        if (!items.length) return;
        const tag = /^(b|span)$/.test(el.getAttribute('data-klt') || '') ? el.getAttribute('data-klt') : 'span';
        const cls = (el.getAttribute('data-klc') || '').split('|');
        const one = items.map((s, i) => { const c = cls[i % cls.length] || ''; const on = tag === 'b' && i === 0 ? ' on' : ''; const cl = (c + on).trim(); return `<${tag}${cl ? ` class="${esc(cl)}"` : ''}>${esc(s)}</${tag}>`; }).join('');
        el.setInnerContent(el.hasAttribute('data-kld') ? one + one : one, { html: true });
      }
    })
    .on('[data-count]', { element(el) { if (el.getAttribute('data-kn') === 'about.n3' && tx['about.n3'] == null && total) el.setAttribute('data-count', String(total)); } })
    .on('head > title', { element(el) { if (seo('title')) el.setInnerContent(seo('title')); } })
    .on('meta[name="description"]', { element(el) { if (seo('desc')) el.setAttribute('content', seo('desc')); } })
    .on('meta[property="og:title"]', { element(el) { if (seo('title')) el.setAttribute('content', seo('title')); } })
    .on('head', {
      element(el) {
        const og = safeUrl(seo('og')) || '/img/og-mmediax.jpg';
        const abs = og.startsWith('http') ? og : site + og;
        const desc = seo('desc'), title = seo('title'), loc = SEO[lang].locale;
        const page = site + LANGS[lang].path;
        const ld = { '@context': 'https://schema.org', '@graph': [
          { '@type': 'WebSite', '@id': site + '/#website', url: site + '/', name: 'MAKER.MEDIAX', inLanguage: LANGS[lang].html, publisher: { '@id': site + '/#studio' } },
          { '@type': 'WebPage', '@id': page + '#page', url: page, name: title, description: desc, inLanguage: LANGS[lang].html, isPartOf: { '@id': site + '/#website' }, about: { '@id': site + '/#romko' }, primaryImageOfPage: abs },
          { '@type': 'Person', '@id': site + '/#romko', name: 'Romko Tsubera', alternateName: 'DJ NOREN', jobTitle: 'Founder, Creative Director, Visual Artist', url: site + '/', sameAs: SAME_AS, worksFor: { '@id': site + '/#studio' }, knowsAbout: ['Photography', 'Videography', 'Video editing', 'Graphic design', 'Branding', 'Web development', 'DJing'] },
          { '@type': 'ProfessionalService', '@id': site + '/#studio', name: 'MAKER.MEDIAX', url: site + '/', logo: site + '/img/icon-512.png', image: abs, description: desc, founder: { '@id': site + '/#romko' }, sameAs: SAME_AS, areaServed: [{ '@type': 'Country', name: 'Czechia' }, { '@type': 'Country', name: 'Germany' }], knowsAbout: ['Photography', 'Video production', 'Websites', 'Branding', 'Social media design'] }
        ] };
        el.append(`
<link rel="canonical" href="${page}">
<link rel="alternate" hreflang="uk" href="${site}/works/"><link rel="alternate" hreflang="en" href="${site}/en/works/"><link rel="alternate" hreflang="cs" href="${site}/cz/works/"><link rel="alternate" hreflang="x-default" href="${site}/works/">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="author" content="Romko Tsubera">
<meta name="theme-color" content="#0A0A0C">
<meta property="og:type" content="website"><meta property="og:site_name" content="MAKER.MEDIAX"><meta property="og:url" content="${page}">
<meta property="og:locale" content="${loc}">${Object.keys(SEO).filter(l => l !== lang).map(l => `<meta property="og:locale:alternate" content="${SEO[l].locale}">`).join('')}
<meta property="og:image" content="${esc(abs)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="MAKER.MEDIAX — Romko Tsubera">
${desc ? `<meta property="og:description" content="${esc(desc)}">` : ''}
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="${esc(title || '')}">${desc ? `<meta name="twitter:description" content="${esc(desc)}">` : ''}<meta name="twitter:image" content="${esc(abs)}">
<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<script type="application/ld+json">${JSON.stringify(ld).replace(/</g, '\\u003c')}</script>`, { html: true });
        if (edit) el.append('<script>window.__EDIT=1</script>', { html: true });
      }
    })
    .on('body', {
      element(el) {
        if (edit) el.append('<script src="/edit.js?v=1" defer></script>', { html: true });
        else if (panel) el.append(`<script defer src="${esc(panel)}/t.js" data-site="mmx"></script>`, { html: true });
      }
    });
  return rw;
}

async function renderPage(req, env, url, lang) {
  const asset = await env.ASSETS.fetch(new Request(new URL(LANGS[lang].file, url), { headers: req.headers }));
  if (!asset.ok) return asset;
  const edit = url.searchParams.has('edit');
  const [src, st] = await Promise.all([asset.text(), loadState(env)]);
  const { html, total } = arrangeCases(src, st.cases, lang);
  const res = new Response(html, {
    headers: {
      'content-type': 'text/html; charset=utf-8',
      'cache-control': edit ? 'no-store' : 'public, max-age=0, must-revalidate',
      'x-content-type-options': 'nosniff',
      'referrer-policy': 'strict-origin-when-cross-origin',
      ...(env.SITE_URL && url.origin !== env.SITE_URL ? { 'x-robots-tag': 'noindex' } : {})
    }
  });
  return rewriter(lang, st, env, url, edit, total).transform(res);
}

// ── media from KV, with Range support (Safari needs it for video) ──
async function media(req, env, id) {
  if (!env.MEDIA || !/^[a-z0-9]{8,40}(\.[a-z0-9]{2,5})?$/i.test(id)) return new Response('Not found', { status: 404 });
  const { value, metadata } = await env.MEDIA.getWithMetadata('m/' + id, { type: 'arrayBuffer', cacheTtl: 3600 });
  if (!value) return new Response('Not found', { status: 404 });
  const type = metadata?.type || 'application/octet-stream';
  const size = value.byteLength;
  const h = { 'content-type': type, 'accept-ranges': 'bytes', 'cache-control': 'public, max-age=31536000, immutable', 'access-control-allow-origin': '*' };
  const range = req.headers.get('range');
  const m = range && /bytes=(\d*)-(\d*)/.exec(range);
  if (m) {
    let start = m[1] === '' ? Math.max(0, size - Number(m[2])) : Number(m[1]);
    let end = m[1] !== '' && m[2] !== '' ? Math.min(Number(m[2]), size - 1) : size - 1;
    if (start >= size || start > end) return new Response(null, { status: 416, headers: { 'content-range': `bytes */${size}` } });
    return new Response(req.method === 'HEAD' ? null : value.slice(start, end + 1), { status: 206, headers: { ...h, 'content-range': `bytes ${start}-${end}/${size}`, 'content-length': String(end - start + 1) } });
  }
  return new Response(req.method === 'HEAD' ? null : value, { headers: { ...h, 'content-length': String(size) } });
}

// ── leads from the brief form ──
async function sha(t) { const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)); return [...new Uint8Array(b)].slice(0, 10).map(x => x.toString(16).padStart(2, '0')).join(''); }
const jres = (d, status = 200) => new Response(JSON.stringify(d), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
async function lead(req, env, ctx) {
  const origin = req.headers.get('origin');
  if (origin && origin !== new URL(req.url).origin) return jres({ error: 'forbidden' }, 403);
  let b = {}; try { b = await req.json(); } catch { return jres({ error: 'bad request' }, 400); }
  if (b.company) return jres({ ok: true }); // honeypot
  const s = (v, n) => String(v ?? '').replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, '').trim().slice(0, n);
  const row = { name: s(b.name, 120), contact: s(b.contact, 200), message: s(b.message, 3000), kind: s(b.kind, 200), lang: b.lang === 'en' ? 'en' : b.lang === 'cs' || b.lang === 'cz' ? 'cz' : 'ua', src: s(b.src, 200) };
  if (!row.contact) return jres({ error: 'contact required' }, 400);
  await ensureSchema(env.DB);
  const ip = await sha((req.headers.get('cf-connecting-ip') || '') + '|mmx-lead');
  const recent = await env.DB.prepare("SELECT COUNT(*) n FROM pf_lead WHERE ip = ? AND at >= ?").bind(ip, new Date(Date.now() - 3600e3).toISOString()).first();
  if (Number(recent?.n) >= 5) return jres({ error: 'too many requests' }, 429);
  await env.DB.prepare('INSERT INTO pf_lead (at, name, contact, message, kind, lang, src, ip) VALUES (?, ?, ?, ?, ?, ?, ?, ?)')
    .bind(new Date().toISOString(), row.name, row.contact, row.message, row.kind, row.lang, row.src, ip).run();
  // the panel sends the Telegram notification (it holds the bot token)
  if (env.PANEL) ctx.waitUntil(env.PANEL.fetch('https://panel/pf/ping', { method: 'POST' }).catch(e => console.log('panel ping failed', e)));
  return jres({ ok: true });
}

// ── party tickets: the MMX panel renders them, guests see them on this domain ──
// /<short>, /e/<event>, /q/<ticket>, /pr/<promoter> + their logos. Nothing else of the panel is reachable from here.
const TICKET = /^\/(?:e\/[a-z0-9-]{2,48}|q\/[a-z0-9]{10,40}|pr\/[a-z0-9]{10,40})\/?$/;
// living posters: /ar/<code>, its files and the page's scripts
const AR = /^\/ar\/(?:(?:scene|live|mind)\.js|[a-z0-9]{6}(?:\/(?:hit|[a-f0-9]{16}\.(?:jpg|mind|mp4|mp3)))?)\/?$/;
async function ticketPage(req, env, url, path = url.pathname) {
  const to = new URL(path + url.search, url.origin);
  return env.PANEL.fetch(new Request(to, req), { redirect: 'manual' });
}

export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    const p = url.pathname;
    // www.mmediax.space → mmediax.space
    if (url.hostname.startsWith('www.') && env.SITE_URL) return Response.redirect(env.SITE_URL + p + url.search, 301);
    // Старі посилання на галереї wfolio (mmediax.space/disk/...) → піддомен галерей
    if (p === '/disk' || p.startsWith('/disk/')) {
      const gh = env.GALLERY_HOST || 'gallery.mmediax.space';
      return Response.redirect('https://' + gh + p + url.search, 301);
    }
    for (const lg of ['ua', 'en', 'cz']) {
      const b = lg === 'ua' ? '/works' : `/${lg}/works`;
      if ((p === b + '/' || p === b || p === b + '/index.html') && (req.method === 'GET' || req.method === 'HEAD')) {
        if (p === b) return Response.redirect(url.origin + b + '/' + url.search, 301);
        return renderPage(req, env, url, lg);
      }
    }
    if (p.startsWith('/m/') && (req.method === 'GET' || req.method === 'HEAD')) return media(req, env, p.slice(3));
    if (p === '/api/lead' && req.method === 'POST') {
      try { return await lead(req, env, ctx); } catch (e) { console.log('lead failed', e); return jres({ error: 'server error' }, 500); }
    }
    if (p === '/fields.json') {
      const r = await env.ASSETS.fetch(req); const o = new Response(r.body, r);
      o.headers.set('access-control-allow-origin', '*'); o.headers.set('cache-control', 'no-cache'); return o;
    }
    if (p === '/robots.txt') return new Response(`User-agent: *\nAllow: /\nDisallow: /api/\nSitemap: ${env.SITE_URL || url.origin}/sitemap.xml\n`, { headers: { 'content-type': 'text/plain' } });
    const O = env.SITE_URL || url.origin;
    if (p === '/sitemap.xml') {
      const day = new Date().toISOString().slice(0, 10);
      const grp = slug => { const p = ['/', '/en/', '/cz/'].map(x => x + slug); const al = `<xhtml:link rel="alternate" hreflang="uk" href="${O}${p[0]}"/><xhtml:link rel="alternate" hreflang="en" href="${O}${p[1]}"/><xhtml:link rel="alternate" hreflang="cs" href="${O}${p[2]}"/><xhtml:link rel="alternate" hreflang="x-default" href="${O}${p[0]}"/>`; return p.map(x => `<url><loc>${O}${x}</loc><lastmod>${day}</lastmod>${al}</url>`).join(''); };
      const u = ['', 'works/', 'contact/', 'visual-production/', 'digital-development/', 'branding-marketing/'].map(grp).join('');
      return new Response(`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">${u}</urlset>`, { headers: { 'content-type': 'application/xml' } });
    }
    if (env.PANEL && ['GET', 'HEAD', 'POST'].includes(req.method)) {
      if (TICKET.test(p) || AR.test(p) || (/^\/brand\/clients\/(montana|noren)[a-z-]*\.(webp|png|jpg)$/.test(p) && req.method !== 'POST')) return ticketPage(req, env, url);
      // short party address, e.g. /bila-tma; an unknown one falls through to the site's own 404
      const short = /^\/([a-z0-9][a-z0-9-]{2,47})\/?$/.exec(p);
      if (short) {
        const r = await ticketPage(req.method === 'POST' ? req.clone() : req, env, url, '/e/' + short[1]).catch(e => { console.log('panel unreachable', e); return null; });
        if (r && r.status !== 404) return r;
      }
    }
    return env.ASSETS.fetch(req);
  }
};
