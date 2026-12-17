// Inline editor for the MMX panel. Loaded only with ?edit=1 inside the panel's iframe.
// It never saves anything itself: it sends changes to the parent window (the panel), which saves them.
(() => {
  if (window.top === window) {
    // opened directly: just show a hint, no editing
    const n = document.createElement('div');
    n.textContent = 'Режим редактора працює тільки всередині MMX панелі';
    n.style.cssText = 'position:fixed;left:50%;top:16px;transform:translateX(-50%);z-index:9999;background:#F1EEE8;color:#0A0A0C;padding:10px 18px;border-radius:99px;font:600 14px system-ui';
    document.body.appendChild(n); return;
  }
  const parent = window.parent;
  const hl = document.documentElement.lang; const lang = hl === 'en' ? 'en' : hl === 'cs' ? 'cz' : 'ua';
  const send = m => parent.postMessage(Object.assign({ mmx: 'pf' }, m), '*');

  const css = document.createElement('style');
  css.textContent = `
  body.has-cursor,body.has-cursor *{cursor:auto!important}.cur,.cur-ring,.preview,.loader{display:none!important}
  [data-k]{outline:1px dashed transparent;outline-offset:4px;transition:outline-color .2s,background-color .2s;border-radius:2px}
  [data-k]:hover{outline-color:rgba(139,61,255,.85);cursor:text!important}
  [data-k][contenteditable=true]{outline:2px solid #8B3DFF;background:rgba(139,61,255,.08);cursor:text!important}
  [data-k].pf-saved{outline-color:#22c37a!important}
  img[data-ki],video[data-ki],img[data-kp]{transition:filter .25s}
  .pf-media-hover{filter:brightness(.75) saturate(1.1);cursor:pointer!important}
  .pf-badge{position:absolute;z-index:60;display:inline-flex;align-items:center;gap:6px;padding:6px 11px;border-radius:99px;border:0;background:#8B3DFF;color:#fff;font:700 12px/1 system-ui,sans-serif;letter-spacing:.02em;cursor:pointer!important;box-shadow:0 6px 20px rgba(0,0,0,.35);white-space:nowrap}
  .pf-badge:hover{background:#6d5dfc}
  .pf-badge.alt{background:#F1EEE8;color:#0A0A0C}
  .pf-tip{position:fixed;z-index:9999;pointer-events:none;background:#8B3DFF;color:#fff;font:700 12px system-ui;padding:6px 10px;border-radius:8px;opacity:0;transition:opacity .15s}
  section[data-case]{position:relative}
  .pf-case{top:14px;right:14px}
  `;
  document.head.appendChild(css);

  const tip = document.createElement('div'); tip.className = 'pf-tip'; document.body.appendChild(tip);
  const showTip = (t, x, y) => { tip.textContent = t; tip.style.left = (x + 14) + 'px'; tip.style.top = (y + 14) + 'px'; tip.style.opacity = 1; };
  const hideTip = () => { tip.style.opacity = 0; };

  function badge(host, label, msg, cls = '', pos = '') {
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'pf-badge ' + cls; b.textContent = label; b.dataset.pf = '1';
    if (pos) b.style.cssText = pos;
    b.addEventListener('click', e => { e.preventDefault(); e.stopPropagation(); send(msg); }, true);
    if (getComputedStyle(host).position === 'static') host.style.position = 'relative';
    host.appendChild(b); return b;
  }

  // non-text fields get badges
  document.querySelectorAll('section[data-case]').forEach(s => badge(s, s.hasAttribute('data-custom') ? '✎ Редагувати кейс' : '⚙ Кейс: порядок / сховати', { type: 'case', id: s.id }, 'pf-case', 'top:14px;right:14px'));
  document.querySelectorAll('[data-kl]').forEach(el => { const host = el.closest('.marq,.roles') || el.parentElement; badge(host, '✎ Список', { type: 'field', k: el.dataset.kl }, '', 'top:6px;right:10px'); });
  document.querySelectorAll('[data-kh]').forEach(el => badge(el, '🖼 Фото при наведенні', { type: 'field', k: el.dataset.kh }, 'alt', 'top:50%;right:56px;transform:translateY(-50%)'));
  document.querySelectorAll('[data-kc]').forEach(el => badge(el, '✎ Що копіювати', { type: 'field', k: el.dataset.kc }, 'alt', 'bottom:6px;right:6px'));
  document.querySelectorAll('[data-ka]').forEach(el => badge(el, '🔗 Посилання', { type: 'field', k: el.dataset.ka }, 'alt', 'bottom:6px;right:6px'));
  document.querySelectorAll('[data-kn]').forEach(el => { el.title = 'Клікни, щоб змінити число'; el.style.cursor = 'pointer'; });
  // hero poster image sits under the video: give it a badge instead of a click target
  document.querySelectorAll('video[data-kp]').forEach(v => { const host = v.closest('.vtile,figure,section') || v.parentElement; badge(host, '🖼 Обкладинка відео', { type: 'field', k: v.dataset.kp }, 'alt', 'left:10px;bottom:10px'); });

  let editing = null, before = '';
  function startEdit(el) {
    if (editing === el) return;
    if (editing) finish(true);
    editing = el; before = el.innerHTML;
    el.setAttribute('contenteditable', 'true'); el.spellcheck = true; el.focus();
    hideTip();
  }
  function finish(save) {
    const el = editing; if (!el) return;
    editing = null; el.removeAttribute('contenteditable');
    if (!save) { el.innerHTML = before; return; }
    const v = el.innerHTML.replace(/&nbsp;/g, ' ').replace(/\s+$/, '').replace(/<br>$/, '');
    if (v !== before) {
      send({ type: 'text', k: el.dataset.k, lang, v });
      el.classList.add('pf-saved'); setTimeout(() => el.classList.remove('pf-saved'), 1200);
    }
  }

  window.addEventListener('click', e => {
    const t = e.target;
    if (t.closest('[data-pf]')) return;
    const link = t.closest('a,button,label,[data-lb],li[data-img]');
    if (link) e.preventDefault();
    if (editing && editing.contains(t)) { e.stopPropagation(); return; }
    const media = t.closest('img[data-ki],video[data-ki]') || (t.closest('[data-lb],.ph,.logo-t,.tilt,.vtile') && t.closest('[data-lb],.ph,.logo-t,.tilt,.vtile').querySelector('img[data-ki],video[data-ki]'));
    const txt = t.closest('[data-k]');
    const num = t.closest('[data-kn]');
    e.stopPropagation();
    if (num) { send({ type: 'field', k: num.dataset.kn }); return; }
    if (txt) { startEdit(txt); return; }
    if (media) { const k = media.dataset.ki; send({ type: 'field', k, poster: media.dataset.kp || '' }); return; }
    if (editing) finish(true);
  }, true);
  window.addEventListener('submit', e => e.preventDefault(), true);
  document.addEventListener('keydown', e => {
    if (!editing) return;
    if (e.key === 'Escape') { e.preventDefault(); finish(false); }
    else if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); editing.blur(); }
  });
  document.addEventListener('focusout', e => { if (editing && e.target === editing) setTimeout(() => { if (editing && document.activeElement !== editing) finish(true); }, 0); });
  document.addEventListener('paste', e => {
    if (!editing) return;
    e.preventDefault();
    const text = (e.clipboardData || window.clipboardData).getData('text/plain');
    document.execCommand('insertText', false, text);
  });
  document.addEventListener('mouseover', e => {
    const m = e.target.closest && (e.target.closest('img[data-ki],video[data-ki]'));
    document.querySelectorAll('.pf-media-hover').forEach(x => x !== m && x.classList.remove('pf-media-hover'));
    if (m) { m.classList.add('pf-media-hover'); }
  });
  document.addEventListener('mousemove', e => {
    if (editing) return hideTip();
    const t = e.target.closest && e.target;
    if (!t) return hideTip();
    if (t.closest('[data-pf]')) return hideTip();
    if (t.closest('[data-kn]')) return showTip('Змінити число', e.clientX, e.clientY);
    if (t.closest('[data-k]')) return showTip('Клікни й пиши', e.clientX, e.clientY);
    if (t.closest('img[data-ki],video[data-ki]')) return showTip('Замінити фото / відео', e.clientX, e.clientY);
    hideTip();
  });

  // live updates from the panel after a save
  window.addEventListener('message', e => {
    if (e.source !== parent || !e.data || e.data.mmx !== 'pf') return;
    const d = e.data;
    if (d.type === 'set') {
      const q = s => document.querySelectorAll(s);
      q(`[data-k="${CSS.escape(d.k)}"]`).forEach(el => { el.innerHTML = d.v ?? ''; });
      q(`[data-ki="${CSS.escape(d.k)}"]`).forEach(el => el.setAttribute('src', d.v || el.getAttribute('src')));
      q(`[data-kp="${CSS.escape(d.k)}"]`).forEach(el => el.setAttribute('poster', d.v || ''));
      q(`[data-kh="${CSS.escape(d.k)}"]`).forEach(el => el.setAttribute('data-img', d.v || ''));
      q(`[data-kn="${CSS.escape(d.k)}"]`).forEach(el => { el.setAttribute('data-count', d.v); el.textContent = d.v; });
    }
    if (d.type === 'scrollTo') window.scrollTo(0, d.y || 0);
    if (d.type === 'scrollToId') { const el = document.getElementById(d.id); if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });

  let st = 0;
  addEventListener('scroll', () => { clearTimeout(st); st = setTimeout(() => send({ type: 'scroll', y: Math.round(scrollY) }), 150); }, { passive: true });
  const y = Number((location.hash.match(/y=(\d+)/) || [])[1] || 0);
  const go = () => { if (y) window.scrollTo(0, y); send({ type: 'ready', lang }); };
  if (document.readyState === 'complete') go(); else addEventListener('load', go);
})();
