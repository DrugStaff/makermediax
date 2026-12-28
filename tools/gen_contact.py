import json, segno, os
BASE='/home/claude/makermediax/public'
SITE='https://mmediax.space'
qr=segno.make(SITE+'/contact/',error='m')
QR=qr.svg_inline(scale=1,border=0,dark='#0A0A0C',light=None).replace('<svg ','<svg viewBox="0 0 %d %d" '%((qr.symbol_size(border=0))),1)
import re
QR=re.sub(r' (width|height)="\d+"','',QR,count=2)
IC={
'tg':'<path d="M21 4 3 11l6 2 2 6 3-4 5 4 2-15Z"/><path d="m9 13 9-6"/>',
'wa':'<path d="M4 20l1.3-4A8 8 0 1 1 8 18.7L4 20Z"/><path d="M9 9c0 3 2.5 6 6 6l1-1.5-2-1-1 1c-1-.5-2-1.5-2.5-2.5l1-1-1-2L9 9Z"/>',
'ig':'<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".8" fill="currentColor"/>',
'tt':'<path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5"/><path d="M14 3c.5 2.5 2.5 4.5 5 4.5"/>',
'fb':'<path d="M14 21v-8h3l.5-3.5H14V7.5c0-1 .4-1.8 1.8-1.8H18V2.6c-.6-.1-1.7-.2-2.9-.2-2.8 0-4.6 1.7-4.6 4.8v2.3H7.5V13h3v8"/>',
'th':'<path d="M16.5 11.2c-.3-3-2-4.6-4.6-4.6-2.4 0-4 1.4-4.4 3.3"/><path d="M19 12c0 5-3 8-7 8s-7-3-7-8 3-8 7-8c3.3 0 5.7 1.7 6.6 4.7"/><path d="M16.6 11.5c-1-.4-2.2-.6-3.4-.5-2.3.1-3.6 1.2-3.5 2.6.1 1.3 1.4 2.1 3 2 2.2-.1 3.6-1.6 3.9-4.1Z"/>',
'sc':'<path d="M3 15v-3M6 16v-6M9 16V8M12 16V7c4-1.5 6.5.5 7 3a3 3 0 0 1 .5 6H12"/>',
'ph':'<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2Z"/>',
'vc':'<rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="11" r="2.5"/><path d="M5.5 17c.6-2 2-3 3.5-3s2.9 1 3.5 3M14 9h4M14 12.5h4"/>',
'br':'<path d="M5 4h10l4 4v12H5Z"/><path d="M9 12h6M9 16h6M14 4v4h4"/>',
}
def ic(k): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{IC[k]}</svg>'
L={
'ua':dict(html='uk',path='/contact/',home='/',title='Контакти — Romko Tsubera | MAKER.MEDIAX',desc='Зв’язатися з Romko Tsubera — MAKER.MEDIAX: Telegram, WhatsApp, Instagram, TikTok. Фото й відео для івентів, концертів і брендів у Чехії та Німеччині.',
  back='← На головну',kick='Контакти',h1='Давай створимо<br>щось <em>сильне</em>',lead='Відеограф і фотограф у Чехії. Івенти, концерти, приватні зйомки й техно-ночі, візуальний контент для брендів і людей. Відкритий до замовлень і колаборацій.',
  geo='Чехія · Німеччина · Європа',tg='Написати в Telegram',wa='WhatsApp',work='Робота й зв’язок',soc='Соцмережі',mus='Музика',
  igw='Instagram · робота',igp='Instagram · особистий',ttl='TikTok',fbl='Facebook',thl='Threads',scl='SoundCloud · DJ-сет',phl='Телефон',copy='Копіювати',copied='Скопійовано ✓',
  vcf='Зберегти контакт',vcfs='Додати в телефон одним дотиком',brief='Заповнити бриф',briefs='Опиши задачу — відповім швидко',qr='Скануй, щоб відкрити цю сторінку',ft='Пишіть у будь-який зручний месенджер — відповідаю особисто.'),
'en':dict(html='en',path='/en/contact/',home='/en/',title='Contact — Romko Tsubera | MAKER.MEDIAX',desc='Get in touch with Romko Tsubera — MAKER.MEDIAX: Telegram, WhatsApp, Instagram, TikTok. Photo and video for events, concerts and brands in Czechia and Germany.',
  back='← Home',kick='Contact',h1='Let’s create<br>something <em>bold</em>',lead='Videographer and photographer based in Czechia. Events, concerts, private shoots and techno nights, visual content for brands and people. Open to bookings and collaborations.',
  geo='Czechia · Germany · Europe',tg='Message on Telegram',wa='WhatsApp',work='Work & contact',soc='Social',mus='Music',
  igw='Instagram · work',igp='Instagram · personal',ttl='TikTok',fbl='Facebook',thl='Threads',scl='SoundCloud · DJ set',phl='Phone',copy='Copy',copied='Copied ✓',
  vcf='Save contact',vcfs='Add to your phone in one tap',brief='Fill in the brief',briefs='Describe your project — I reply fast',qr='Scan to open this page',ft='Write in any messenger you like — I reply personally.'),
'cz':dict(html='cs',path='/cz/contact/',home='/cz/',title='Kontakt — Romko Tsubera | MAKER.MEDIAX',desc='Spojte se s Romko Tsubera — MAKER.MEDIAX: Telegram, WhatsApp, Instagram, TikTok. Foto a video pro akce, koncerty a značky v Česku a Německu.',
  back='← Domů',kick='Kontakt',h1='Pojďme vytvořit<br>něco <em>silného</em>',lead='Kameraman a fotograf v Česku. Akce, koncerty, soukromá focení a techno noci, vizuální obsah pro značky i lidi. Otevřený zakázkám a spolupracím.',
  geo='Česko · Německo · Evropa',tg='Napsat na Telegram',wa='WhatsApp',work='Práce a kontakt',soc='Sociální sítě',mus='Hudba',
  igw='Instagram · práce',igp='Instagram · osobní',ttl='TikTok',fbl='Facebook',thl='Threads',scl='SoundCloud · DJ set',phl='Telefon',copy='Kopírovat',copied='Zkopírováno ✓',
  vcf='Uložit kontakt',vcfs='Přidat do telefonu jedním dotykem',brief='Vyplnit brief',briefs='Popište projekt — odpovím rychle',qr='Naskenuj a otevři tuto stránku',ft='Pište do jakéhokoli messengeru — odpovídám osobně.'),
}
LINKS=dict(tg='https://t.me/makermediaa',wa='https://wa.me/420728604363',igw='https://www.instagram.com/maker.mediax',igp='https://www.instagram.com/rmtsubera',tt='https://www.tiktok.com/@rmtsubera',fb='https://www.facebook.com/rmtsubera/',th='https://www.threads.net/@rmtsubera',sc='https://soundcloud.com/roma-czubera/dj-set-samuel-moriero-ashtii')
def card(cls,href,icon,label,handle):
    return f'<a class="cd {cls}" href="{href}" target="_blank" rel="noopener"><span class="ic">{ic(icon)}</span><span class="tx"><small>{label}</small><b>{handle}</b></span><i class="ar">↗</i></a>'
def page(k):
    t=L[k]; alt=''.join(f'<link rel="alternate" hreflang="{L[x]["html"]}" href="{SITE}{L[x]["path"]}">' for x in L)+f'<link rel="alternate" hreflang="x-default" href="{SITE}/contact/">'
    langs=''.join(f'<a href="{L[x]["path"]}"{" class=on" if x==k else ""}>{ {"ua":"UA","en":"EN","cz":"CZ"}[x]}</a>' for x in L)
    ld=json.dumps({"@context":"https://schema.org","@type":"ContactPage","url":SITE+t['path'],"name":t['title'],"inLanguage":t['html'],"about":{"@type":"Person","@id":SITE+"/#romko","name":"Romko Tsubera","telephone":"+420728604363","sameAs":[LINKS[x] for x in ['igw','igp','tt','fb','th','tg']]}},ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="{t['html']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{SITE}{t['path']}">
{alt}
<meta name="robots" content="index, follow, max-image-preview:large"><meta name="theme-color" content="#0A0A0C">
<meta property="og:type" content="website"><meta property="og:site_name" content="MAKER.MEDIAX"><meta property="og:url" content="{SITE}{t['path']}"><meta property="og:title" content="{t['title']}"><meta property="og:description" content="{t['desc']}">
<meta property="og:image" content="{SITE}/img/og-mmediax.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@300;500;700;900&family=Manrope:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root{{--ink:#0A0A0C;--ivory:#F1EEE8;--blue:#3D7BFF;--red:#FF3B30;--violet:#8B3DFF;--mute:rgba(241,238,232,.62);--line:rgba(241,238,232,.14);--D:'Unbounded','Arial Black',sans-serif;--B:'Manrope','Helvetica Neue',Arial,sans-serif;--M:'JetBrains Mono',ui-monospace,monospace;--gut:clamp(18px,4vw,64px);color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--ink);color:var(--ivory);font:17px/1.6 var(--B);overflow-x:hidden;-webkit-font-smoothing:antialiased}}
a{{color:inherit;text-decoration:none}}button{{font:inherit;color:inherit;background:none;border:0;cursor:pointer;padding:0}}
:focus-visible{{outline:2px solid var(--violet);outline-offset:3px;border-radius:8px}}
.glow{{position:fixed;inset:-20vmax;z-index:-1;background:radial-gradient(40vmax 30vmax at 15% 10%,rgba(61,123,255,.22),transparent 60%),radial-gradient(40vmax 30vmax at 90% 20%,rgba(139,61,255,.22),transparent 60%),radial-gradient(35vmax 25vmax at 60% 100%,rgba(255,59,48,.14),transparent 60%);animation:dr 18s ease-in-out infinite alternate}}
@keyframes dr{{to{{transform:translate(3vmax,-2vmax) rotate(6deg)}}}}
.grain{{position:fixed;inset:0;z-index:-1;opacity:.06;background:radial-gradient(rgba(255,255,255,.7) 1px,transparent 1.2px) 0 0/4px 4px;pointer-events:none}}
.top{{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:22px var(--gut)}}
.brand{{font:700 15px var(--D);letter-spacing:.08em;text-transform:uppercase}}.brand small{{display:block;font:500 10px var(--M);letter-spacing:.3em;color:var(--mute);margin-top:4px}}
.lg{{display:flex;gap:4px;font:500 12px var(--M)}}.lg a{{padding:8px 10px;border-radius:99px;color:var(--mute)}}.lg a.on{{color:var(--ivory);border:1px solid var(--line)}}
.back{{font:500 12px var(--M);letter-spacing:.12em;color:var(--mute);padding:10px 16px;border:1px solid var(--line);border-radius:99px;transition:.3s}}.back:hover{{color:var(--ivory);border-color:var(--ivory)}}
main{{max-width:1240px;margin:0 auto;padding:clamp(30px,6vh,70px) var(--gut) 60px}}
.kick{{font:500 12px var(--M);letter-spacing:.32em;text-transform:uppercase;color:var(--mute)}}
h1{{margin:14px 0 22px;font:900 clamp(38px,7vw,96px)/.98 var(--D);letter-spacing:-.03em;text-transform:uppercase}}
h1 em{{font-style:normal;background:linear-gradient(90deg,var(--blue),var(--violet) 55%,var(--red));-webkit-background-clip:text;background-clip:text;color:transparent}}
.lead{{max-width:56ch;margin:0;color:var(--mute);font-size:clamp(16px,1.6vw,19px)}}
.geo{{display:inline-flex;align-items:center;gap:10px;margin-top:18px;font:500 12px var(--M);letter-spacing:.16em;text-transform:uppercase}}
.geo i{{width:8px;height:8px;border-radius:50%;background:#2bd67b;box-shadow:0 0 0 0 rgba(43,214,123,.6);animation:pu 2s infinite}}
@keyframes pu{{70%{{box-shadow:0 0 0 10px rgba(43,214,123,0)}}100%{{box-shadow:0 0 0 0 rgba(43,214,123,0)}}}}
.cta{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:38px 0 56px}}
.big{{position:relative;display:flex;align-items:center;gap:16px;padding:22px 24px;border-radius:22px;font:700 clamp(16px,1.8vw,20px) var(--D);overflow:hidden;isolation:isolate;transition:transform .4s cubic-bezier(.16,1,.3,1)}}
.big svg{{width:30px;height:30px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;flex:none}}
.big .ar{{margin-left:auto;font-style:normal;font-size:22px;transition:transform .4s}}
.big::after{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(110deg,transparent 30%,rgba(255,255,255,.35) 50%,transparent 70%);transform:translateX(-120%);transition:transform .8s}}
.big:hover{{transform:translateY(-3px)}}.big:hover::after{{transform:translateX(120%)}}.big:hover .ar{{transform:translate(4px,-4px)}}
.big.tg{{background:linear-gradient(120deg,#2a6dff,#5b3dff);color:#fff}}.big.wa{{background:var(--ivory);color:var(--ink)}}
h2{{margin:0 0 16px;font:500 12px var(--M);letter-spacing:.3em;text-transform:uppercase;color:var(--mute);display:flex;align-items:center;gap:14px}}
h2::after{{content:"";flex:1;height:1px;background:var(--line)}}
.grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-bottom:44px}}
.cd{{position:relative;display:flex;align-items:center;gap:14px;padding:18px;border-radius:18px;background:rgba(241,238,232,.04);border:1px solid var(--line);transition:background .4s,border-color .4s,transform .4s cubic-bezier(.16,1,.3,1)}}
.cd:hover{{background:rgba(241,238,232,.08);border-color:rgba(241,238,232,.35);transform:translateY(-3px)}}
.ic{{display:grid;place-items:center;width:46px;height:46px;border-radius:14px;flex:none;background:var(--c,rgba(255,255,255,.08))}}
.ic svg{{width:24px;height:24px;fill:none;stroke:#fff;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}}
.tx{{display:flex;flex-direction:column;min-width:0}}.tx small{{font:500 11px var(--M);letter-spacing:.1em;color:var(--mute);text-transform:uppercase}}.tx b{{font:600 16px var(--B);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}}
.cd .ar{{margin-left:auto;font-style:normal;color:var(--mute);transition:transform .4s,color .4s}}.cd:hover .ar{{color:var(--ivory);transform:translate(3px,-3px)}}
.igw{{--c:linear-gradient(135deg,#feda75,#fa7e1e 30%,#d62976 60%,#962fbf 85%)}}.igp{{--c:linear-gradient(135deg,#962fbf,#4f5bd5)}}.ttk{{--c:linear-gradient(135deg,#25f4ee,#000 50%,#fe2c55)}}.fbk{{--c:#1877f2}}.thr{{--c:#222}}.scl{{--c:linear-gradient(135deg,#ff8800,#ff3300)}}.phn{{--c:#2bd67b}}.vcd{{--c:var(--violet)}}.brf{{--c:var(--red)}}
.cd.btn{{width:100%;text-align:left;cursor:pointer}}
.row2{{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:12px;align-items:stretch}}
.qr{{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding:20px;border-radius:18px;background:var(--ivory);color:var(--ink);text-align:center}}
.qr svg{{width:min(170px,100%);height:auto}}.qr small{{font:500 11px var(--M);letter-spacing:.08em}}
.stack{{display:grid;gap:12px}}
.ft{{margin-top:50px;padding-top:26px;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;justify-content:space-between;gap:14px;font:500 12px var(--M);color:var(--mute)}}
.rv{{opacity:0;transform:translateY(24px);transition:opacity .9s cubic-bezier(.16,1,.3,1),transform .9s cubic-bezier(.16,1,.3,1)}}.rv.on{{opacity:1;transform:none}}
.toast{{position:fixed;left:50%;bottom:26px;transform:translate(-50%,120px);opacity:0;padding:12px 20px;border-radius:99px;background:var(--ivory);color:var(--ink);font:600 14px var(--B);transition:transform .4s cubic-bezier(.16,1,.3,1);z-index:9}}.toast.on{{transform:translate(-50%,0);opacity:1}}
@media(max-width:900px){{.grid{{grid-template-columns:repeat(2,minmax(0,1fr))}}.row2{{grid-template-columns:minmax(0,1fr)}}}}
@media(max-width:600px){{.cta,.grid{{grid-template-columns:minmax(0,1fr)}}.lg{{display:none}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}.rv{{opacity:1;transform:none}}}}
</style>
</head>
<body>
<div class="glow" aria-hidden="true"></div><div class="grain" aria-hidden="true"></div>
<header class="top"><a class="brand" href="{t['home']}">Romko Tsubera<small>MAKER.MEDIAX</small></a><nav class="lg" aria-label="Language">{langs}</nav><a class="back" href="{t['home']}">{t['back']}</a></header>
<main>
  <div class="kick rv">{t['kick']}</div>
  <h1 class="rv">{t['h1']}</h1>
  <p class="lead rv">{t['lead']}</p>
  <div class="geo rv"><i></i>{t['geo']}</div>
  <div class="cta rv">
    <a class="big tg" href="{LINKS['tg']}" target="_blank" rel="noopener">{ic('tg')}<span>{t['tg']}<br><small style="font:500 13px var(--M);opacity:.8">@makermediaa</small></span><i class="ar">↗</i></a>
    <a class="big wa" href="{LINKS['wa']}" target="_blank" rel="noopener">{ic('wa')}<span>{t['wa']}<br><small style="font:500 13px var(--M);opacity:.7">+420 728 604 363</small></span><i class="ar">↗</i></a>
  </div>
  <h2 class="rv">{t['soc']}</h2>
  <div class="grid">
    {card('igw rv',LINKS['igw'],'ig',t['igw'],'@maker.mediax')}
    {card('igp rv',LINKS['igp'],'ig',t['igp'],'@rmtsubera')}
    {card('ttk rv',LINKS['tt'],'tt',t['ttl'],'@rmtsubera')}
    {card('fbk rv',LINKS['fb'],'fb',t['fbl'],'rmtsubera')}
    {card('thr rv',LINKS['th'],'th',t['thl'],'@rmtsubera')}
    {card('scl rv',LINKS['sc'],'sc',t['scl'],'roma-czubera')}
  </div>
  <h2 class="rv">{t['work']}</h2>
  <div class="row2">
    <div class="stack">
      <button class="cd btn phn rv" id="cp" type="button" data-copy="+420728604363"><span class="ic">{ic('ph')}</span><span class="tx"><small>{t['phl']}</small><b>+420 728 604 363</b></span><i class="ar" id="cpl">{t['copy']}</i></button>
      <a class="cd vcd rv" href="/romko-tsubera.vcf" download><span class="ic">{ic('vc')}</span><span class="tx"><small>{t['vcfs']}</small><b>{t['vcf']}</b></span><i class="ar">↓</i></a>
      <a class="cd brf rv" href="{t['home']}works/#contact"><span class="ic">{ic('br')}</span><span class="tx"><small>{t['briefs']}</small><b>{t['brief']}</b></span><i class="ar">→</i></a>
    </div>
    <div class="qr rv">{QR}<small>{t['qr']}</small></div>
  </div>
  <footer class="ft"><span>{t['ft']}</span><span>© 2026 MAKER.MEDIAX</span></footer>
</main>
<div class="toast" id="toast" role="status"></div>
<script>
{{
const io=new IntersectionObserver(es=>es.forEach((e,i)=>{{if(e.isIntersecting){{setTimeout(()=>e.target.classList.add('on'),i*60);io.unobserve(e.target);}}}}),{{threshold:.12}});
document.querySelectorAll('.rv').forEach(el=>io.observe(el));
const cp=document.getElementById('cp'),cpl=document.getElementById('cpl'),toast=document.getElementById('toast');
cp.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(cp.dataset.copy);cpl.textContent='{t['copied']}';toast.textContent='{t['copied']}';toast.classList.add('on');setTimeout(()=>{{toast.classList.remove('on');cpl.textContent='{t['copy']}';}},1800);}}catch(e){{location.href='tel:'+cp.dataset.copy;}}}});
}}
</script>
<script defer src="https://mmx-panel.tsuberaromko.workers.dev/t.js" data-site="mmx"></script>
</body>
</html>
'''
for k in L:
    d=BASE+L[k]['path']; os.makedirs(d,exist_ok=True); open(d+'index.html','w').write(page(k))
open(BASE+'/romko-tsubera.vcf','w',newline='\r\n').write('\n'.join(['BEGIN:VCARD','VERSION:3.0','N:Tsubera;Romko;;;','FN:Romko Tsubera','ORG:MAKER.MEDIAX','TITLE:Founder · Creative Director · Visual Artist','TEL;TYPE=CELL:+420728604363','URL:https://mmediax.space','X-SOCIALPROFILE;TYPE=instagram:https://www.instagram.com/maker.mediax','X-SOCIALPROFILE;TYPE=tiktok:https://www.tiktok.com/@rmtsubera','X-SOCIALPROFILE;TYPE=telegram:https://t.me/makermediaa','NOTE:Photo · Video · Design · Web — MAKER.MEDIAX','END:VCARD',''])) 
print('ok')
