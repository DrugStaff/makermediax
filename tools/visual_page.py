# Окремий кінематографічний дизайн сторінки VISUAL PRODUCTION (UA/EN/CZ).
import os, json, math
BASE = os.path.join(os.path.dirname(__file__), '..', 'public')
SITE = 'https://mmediax.space'
LG = {'ua': dict(html='uk', pre='', home='/'), 'en': dict(html='en', pre='/en', home='/en/'), 'cz': dict(html='cs', pre='/cz', home='/cz/')}
SUBS = [
 ('Photography', '/img/forest-1.jpg', None, dict(ua='Портрет, fashion, весілля, предметна й travel-зйомка в кінематографічному стилі.', en='Portrait, fashion, weddings, product and travel photography in a cinematic style.', cz='Portrét, fashion, svatby, produktová a travel fotografie ve filmovém stylu.')),
 ('Videography', '/vid/lesni-poster.jpg', '/vid/lesni.mp4', dict(ua='Рекламні ролики, трейлери, aftermovie, Reels і TikTok, зйомка з дрона.', en='Ads, trailers, aftermovies, Reels and TikTok, drone footage.', cz='Reklamní spoty, trailery, aftermovie, Reels a TikTok, záběry z dronu.')),
 ('Event & Artist Production', '/vid/kyslo-poster.jpg', '/vid/kyslo.mp4', dict(ua='Концерти, клуби, фестивалі й артисти: фото й відео зі сцени та бекстейджу.', en='Concerts, clubs, festivals and artists: photo and video from the stage and backstage.', cz='Koncerty, kluby, festivaly a umělci: foto a video z pódia i backstage.')),
 ('Commercial Content', '/img/deni-valentine.jpg', None, dict(ua='Контент для бізнесу: продукти, заклади й послуги — для сайту, реклами та соцмереж.', en='Content for business: products, venues and services — for websites, ads and social.', cz='Obsah pro firmy: produkty, podniky a služby — pro web, reklamu a sociální sítě.')),
 ('Editing & Post-production', '/vid/elya-poster.jpg', '/vid/elya.mp4', dict(ua='Монтаж, колорграфія, звук і титри; вертикальні й горизонтальні версії.', en='Editing, colour grading, sound and titles; vertical and horizontal versions.', cz='Střih, color grading, zvuk a titulky; vertikální i horizontální verze.')),
]
WORKS = [('c-live', '/img/ugly-1.jpg', 'CONCERT', dict(ua='Концерти та DJ-сцена', en='Concerts and the DJ scene', cz='Koncerty a DJ scéna')),
         ('c-elya', '/img/elya-1.jpg', 'ARTIST', dict(ua='ELYAPLUGG — Prague', en='ELYAPLUGG — Prague', cz='ELYAPLUGG — Praha')),
         ('c-wed', '/img/wed-2.jpg', 'WEDDING', dict(ua='Весілля', en='Weddings', cz='Svatby')),
         ('c-portrait', '/img/dk-3.jpg', 'PORTRAIT', dict(ua='Портрет і lifestyle', en='Portrait and lifestyle', cz='Portrét a lifestyle')),
         ('c-travel', '/img/venice-2.jpg', 'TRAVEL', dict(ua='Travel: Венеція · Мілан · Швейцарія', en='Travel: Venice · Milan · Switzerland', cz='Travel: Benátky · Milán · Švýcarsko')),
         ('c-promo', '/img/deni-valentine.jpg', 'COMMERCIAL', dict(ua='Промо та HoReCa', en='Promo and HoReCa', cz='Promo a HoReCa'))]
T = {
 'ua': dict(title='Visual Production — фото й відео | Romko Tsubera · MAKER.MEDIAX', desc='Фото, відео та візуальний контент: портрет, весілля, концерти й артисти, реклама, монтаж і колір. Чехія та Німеччина.', back='← На головну', cta_top='Написати', presents='MAKER.MEDIAX представляє', quote='«Make them feel it.»', by='Romko Tsubera · засновник MAKER.MEDIAX', badges=[('8 років', 'у фотографії'), ('Live', 'концерти й артисти'), ('Drone', 'DJI Mavic 3 Pro')], syn_l='Що це', syn_h='Не просто <s>картинка</s>.<br>Емоція, яку відчуваєш.', syn_p='Фото, відео та створення візуального контенту. Портрет, весілля, концерти й артисти, комерційний контент і повний пост-продакшн — від першого кадру до готового ролика. Один автор, один стиль.', split=('Фото', 'Відео'), split_c=('Один автор · один стиль', 'зйомка, монтаж і колір в одних руках'), drag='тягни', inc='Що входить', play='Дивитись', orb=('Від ідеї', 'до кадру'), steps=['Бриф', 'Концепція', 'Зйомка', 'Монтаж і колір'], corners=('Чехія', 'Німеччина'), works='Роботи', view='Дивитись кейс', cta='Знімемо твою історію?', ctas='Розкажи, що задумав — запропоную ідею й формат.', contact='Контакти', other='Інші напрями', close='Закрити'),
 'en': dict(title='Visual Production — photo & video | Romko Tsubera · MAKER.MEDIAX', desc='Photo, video and visual content: portraits, weddings, concerts and artists, ads, editing and colour. Czechia and Germany.', back='← Home', cta_top='Get in touch', presents='MAKER.MEDIAX presents', quote='“Make them feel it.”', by='Romko Tsubera · founder of MAKER.MEDIAX', badges=[('8 years', 'in photography'), ('Live', 'concerts & artists'), ('Drone', 'DJI Mavic 3 Pro')], syn_l='Synopsis', syn_h='Not just <s>a picture</s>.<br>A feeling you live.', syn_p='Photo, video and visual content creation. Portraits, weddings, concerts and artists, commercial content and full post-production — from the first frame to the final cut. One author, one style.', split=('Photo', 'Video'), split_c=('One author · one style', 'shoot, edit and colour in one pair of hands'), drag='drag', inc='What’s included', play='Watch', orb=('From idea', 'to frame'), steps=['Brief', 'Concept', 'Shoot', 'Edit & colour'], corners=('Czechia', 'Germany'), works='Work', view='View case', cta='Shall we film your story?', ctas='Tell me your idea — I’ll suggest a concept and format.', contact='Contact', other='Other directions', close='Close'),
 'cz': dict(title='Visual Production — foto a video | Romko Tsubera · MAKER.MEDIAX', desc='Foto, video a vizuální obsah: portréty, svatby, koncerty a umělci, reklama, střih a barvy. Česko a Německo.', back='← Domů', cta_top='Napsat', presents='MAKER.MEDIAX uvádí', quote='„Make them feel it.“', by='Romko Tsubera · zakladatel MAKER.MEDIAX', badges=[('8 let', 've fotografii'), ('Live', 'koncerty a umělci'), ('Drone', 'DJI Mavic 3 Pro')], syn_l='O čem to je', syn_h='Nejen <s>obrázek</s>.<br>Emoce, kterou cítíš.', syn_p='Foto, video a tvorba vizuálního obsahu. Portréty, svatby, koncerty a umělci, komerční obsah a kompletní postprodukce — od prvního záběru po hotový spot. Jeden autor, jeden styl.', split=('Foto', 'Video'), split_c=('Jeden autor · jeden styl', 'natáčení, střih a barvy v jedněch rukou'), drag='táhni', inc='Co zahrnuje', play='Přehrát', orb=('Od nápadu', 'k záběru'), steps=['Brief', 'Koncept', 'Natáčení', 'Střih a barvy'], corners=('Česko', 'Německo'), works='Práce', view='Zobrazit', cta='Natočíme tvůj příběh?', ctas='Napiš, co máš v plánu — navrhnu nápad i formát.', contact='Kontakt', other='Další směry', close='Zavřít'),
}
OTHERS = [('digital-development', '02', 'Digital Development'), ('branding-marketing', '03', 'Branding & Marketing')]

def laurel():
    leaves = ''
    for side in (-1, 1):
        for i in range(7):
            a = math.radians(200 - i * 22) if side < 0 else math.radians(-20 + i * 22)
            a = math.radians(120 + i * 20) if side < 0 else math.radians(60 - i * 20)
            x = 50 + side * 0 + 40 * math.cos(a); y = 52 + 40 * math.sin(a)
            rot = math.degrees(a) + (90 if side < 0 else -90) + side * 25
            leaves += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="3.2" ry="7" transform="rotate({rot:.0f} {x:.1f} {y:.1f})"/>'
    return f'<svg class="lau" viewBox="0 0 100 100" aria-hidden="true"><g fill="currentColor">{leaves}</g></svg>'

def page(k):
    t, L = T[k], LG[k]
    url = f"{SITE}{L['pre']}/visual-production/"
    alt = ''.join(f'<link rel="alternate" hreflang="{LG[x]["html"]}" href="{SITE}{LG[x]["pre"]}/visual-production/">' for x in LG) + f'<link rel="alternate" hreflang="x-default" href="{SITE}/visual-production/">'
    langs = ''.join(f'<a href="{LG[x]["pre"]}/visual-production/"{" class=on" if x == k else ""}>{ {"ua":"UA","en":"EN","cz":"CZ"}[x]}</a>' for x in LG)
    badges = ''.join(f'<div class="bd">{laurel()}<b>{a}</b><small>{b}</small></div>' for a, b in t['badges'])
    slides = ''
    for i, (nm, img, vid, d) in enumerate(SUBS):
        pl = f'<button class="pl" data-v="{vid}" aria-label="{t["play"]}: {nm}"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></button>' if vid else ''
        slides += f'<figure class="sl" data-i="{i}"><img src="{img}" alt="{nm}" loading="lazy">{pl}<figcaption><span>{i+1:02d} / 05</span><b>{nm}</b><p>{d[k]}</p></figcaption></figure>'
    steps = ''.join(f'<li class="st s{i}"><span>{i+1:02d}</span>{s}</li>' for i, s in enumerate(t['steps']))
    works = ''.join(f'<a class="wc rv" href="{L["home"]}#{cid}"><div class="im"><img src="{img}" alt="" loading="lazy"></div><span class="tg"><em>{tag}</em> MAKER.MEDIAX</span><b>{nm[k]}</b><i>{t["view"]} ↗</i></a>' for cid, img, tag, nm in WORKS)
    others = ''.join(f'<a class="ot" href="{L["pre"]}/{s}/"><small>{n}</small><b>{name}</b><i>→</i></a>' for s, n, name in OTHERS)
    phases = ''.join(f'<i class="ph" style="--a:{a}deg"><s></s></i>' for a in range(0, 360, 45))
    ld = json.dumps({"@context": "https://schema.org", "@type": "Service", "name": "Visual Production", "description": t['desc'], "url": url, "inLanguage": L['html'], "provider": {"@id": SITE + "/#studio"}, "areaServed": ["CZ", "DE"], "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Visual Production", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": nm, "description": d[k]}} for nm, _, _, d in SUBS]}}, ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="{L['html']}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{url}">{alt}
<meta name="robots" content="index, follow, max-image-preview:large"><meta name="theme-color" content="#0B0B0B">
<meta property="og:type" content="website"><meta property="og:site_name" content="MAKER.MEDIAX"><meta property="og:url" content="{url}"><meta property="og:title" content="{t['title']}"><meta property="og:description" content="{t['desc']}"><meta property="og:image" content="{SITE}/img/og-mmediax.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@200;300;500;700&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{{--bk:#0B0B0B;--ink:#EDE6DA;--mute:rgba(237,230,218,.6);--line:rgba(237,230,218,.14);--gold1:#8a6a3b;--gold2:#f1d9a8;--mus:#E0A526;--teal:#2fb6a6;--O:'Oswald','Arial Narrow',sans-serif;--B:'Manrope','Helvetica Neue',Arial,sans-serif;--gut:clamp(18px,4vw,64px);color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}html,body{{overflow-x:clip}}
body{{margin:0;background:var(--bk);color:var(--ink);font:16px/1.65 var(--B);-webkit-font-smoothing:antialiased}}
a{{color:inherit;text-decoration:none}}button{{font:inherit;color:inherit;background:none;border:0;cursor:pointer;padding:0}}
:focus-visible{{outline:2px solid var(--mus);outline-offset:3px}}
.gold{{background:linear-gradient(100deg,var(--gold1) 0%,var(--gold2) 22%,#b48a4f 38%,#f6e2b9 55%,#9c7442 72%,#e8cd97 88%,var(--gold1) 100%);background-size:220% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:sh 9s linear infinite}}
@keyframes sh{{to{{background-position:220% 0}}}}
.lbl{{font:500 11px var(--B);letter-spacing:.32em;text-transform:uppercase;color:var(--mute)}}
.rv{{opacity:0;transform:translateY(30px);transition:opacity 1.1s cubic-bezier(.16,1,.3,1),transform 1.1s cubic-bezier(.16,1,.3,1)}}.rv.on{{opacity:1;transform:none}}
/* header */
.top{{position:absolute;left:0;right:0;top:0;z-index:10;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;padding:22px var(--gut)}}
.brand{{font:500 15px var(--O);letter-spacing:.22em;text-transform:uppercase}}
.lg{{display:flex;gap:18px;font:500 11px var(--B);letter-spacing:.2em}}.lg a{{color:var(--mute);padding:4px 0}}.lg a.on{{color:var(--mus);border-bottom:1px solid var(--mus)}}
.tb{{justify-self:end;display:flex;gap:10px;align-items:center}}
.tb a{{font:500 12px var(--B);letter-spacing:.14em;text-transform:uppercase;padding:10px 16px;border:1px solid var(--ink)}}.tb a.ghost{{border-color:transparent;color:var(--mute)}}.tb a:hover{{background:var(--ink);color:var(--bk)}}
/* hero */
.hero{{position:relative;height:100svh;min-height:640px;overflow:hidden;isolation:isolate;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding-top:clamp(80px,11vh,120px)}}
.hero video,.hero .po{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-3;transform:scale(1.08)}}
.hero::before{{content:"";position:absolute;inset:0;z-index:-2;background:linear-gradient(180deg,rgba(11,11,11,.55),rgba(11,11,11,.1) 35%,rgba(11,11,11,.25) 70%,var(--bk)),radial-gradient(70% 60% at 30% 70%,rgba(47,182,166,.22),transparent 70%),radial-gradient(50% 50% at 80% 30%,rgba(224,165,38,.18),transparent 70%)}}
.hero::after{{content:"";position:absolute;inset:0;z-index:-1;opacity:.18;mix-blend-mode:overlay;background:repeating-radial-gradient(circle at 30% 40%,rgba(255,255,255,.5) 0 1px,transparent 1px 3px)}}
.pre{{font:500 12px var(--B);letter-spacing:.3em;text-transform:uppercase}}
.ttl{{margin:6px 0 0;text-align:center;line-height:.8;text-transform:uppercase;filter:url(#rough) drop-shadow(0 10px 40px rgba(0,0,0,.5))}}
.ttl .a{{display:block;font:700 clamp(96px,22vw,320px)/.82 var(--O);letter-spacing:-.01em}}
.ttl .b{{display:block;margin-top:.12em;font:200 clamp(30px,6.2vw,92px)/1 var(--O);letter-spacing:.42em;padding-left:.42em;color:var(--ink)}}
.ttl .ch{{display:inline-block;opacity:0;transform:translateY(60%);transition:opacity .9s cubic-bezier(.16,1,.3,1),transform 1.2s cubic-bezier(.16,1,.3,1)}}.ttl.on .ch{{opacity:1;transform:none}}
.hq{{position:absolute;right:var(--gut);bottom:clamp(30px,8vh,80px);max-width:420px;text-align:left}}
.hq q{{display:block;quotes:none;font:500 clamp(24px,2.6vw,36px)/1.1 var(--O);text-transform:uppercase;color:var(--mus)}}
.hq small{{display:block;margin:10px 0 22px;font-size:13px;color:var(--mute)}}
.bds{{display:flex;gap:18px}}
.bd{{position:relative;width:96px;height:96px;display:grid;place-content:center;text-align:center;color:var(--ink)}}
.bd .lau{{position:absolute;inset:0;width:100%;height:100%;color:rgba(237,230,218,.75)}}
.bd b{{font:700 15px/1 var(--O);text-transform:uppercase;letter-spacing:.04em}}.bd small{{font:500 8.5px/1.2 var(--B);letter-spacing:.12em;text-transform:uppercase;max-width:56px;margin:4px auto 0}}
.scroll{{position:absolute;left:var(--gut);bottom:clamp(30px,8vh,80px);font:500 11px var(--B);letter-spacing:.3em;writing-mode:vertical-rl;transform:rotate(180deg);color:var(--mute);display:flex;align-items:center;gap:14px}}
.scroll::before{{content:"";width:1px;height:70px;background:linear-gradient(var(--mus),transparent)}}
/* synopsis */
.syn{{max-width:1180px;margin:0 auto;padding:clamp(90px,14vh,160px) var(--gut);display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(30px,6vw,100px);align-items:end}}
.syn h2{{margin:12px 0 0;font:300 clamp(34px,4.6vw,64px)/1.04 var(--O);text-transform:uppercase}}
.syn h2 s{{text-decoration:none;position:relative;color:var(--mute)}}
.syn h2 s::after{{content:"";position:absolute;left:-4%;right:-4%;top:52%;height:3px;background:var(--mus);transform:scaleX(0) rotate(-3deg);transform-origin:left;transition:transform 1s .5s cubic-bezier(.7,0,.2,1)}}
.syn.on h2 s::after{{transform:scaleX(1) rotate(-3deg)}}
.syn p{{margin:0;color:var(--mute);font-size:16px;max-width:46ch}}
/* split */
.split{{position:relative;height:min(92svh,820px);margin:0 auto;max-width:1400px;overflow:hidden;cursor:ew-resize;--x:50%;touch-action:pan-y}}
.split .L,.split .R{{position:absolute;inset:0}}
.split .L{{background:#1a1a1a}}.split .R{{background:#000;clip-path:inset(0 0 0 var(--x))}}
.split img{{position:absolute;left:50%;bottom:0;height:96%;transform:translateX(-50%);object-fit:contain}}
.split .L img{{filter:blur(22px) saturate(.7) brightness(.85);transform:translateX(-50%) scale(1.04)}}
.split .w{{position:absolute;top:50%;transform:translateY(-50%);font:200 clamp(44px,8vw,120px)/1 var(--O);text-transform:uppercase;letter-spacing:-.01em;z-index:3;pointer-events:none}}
.split .L .w{{right:calc(100% - var(--x) + 3vw)}}.split .R .w{{left:calc(var(--x) + 3vw)}}
.split .cn{{position:absolute;z-index:4;font:500 12px var(--B);letter-spacing:.16em;color:var(--ink)}}
.cn.a{{left:4%;top:6%}}.cn.b{{right:4%;top:6%}}.cn.c{{left:4%;bottom:6%}}.cn.d{{right:4%;bottom:6%}}
.split .mid{{position:absolute;left:50%;bottom:6%;transform:translateX(-50%);z-index:4;text-align:center;font-size:13px}}.split .mid b{{display:block;font-weight:700}}
.split .hd{{position:absolute;top:0;bottom:0;left:var(--x);width:1px;background:rgba(237,230,218,.5);z-index:5}}
.split .hd span{{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:58px;height:58px;border-radius:50%;border:1px solid var(--ink);display:grid;place-items:center;font:500 9px var(--B);letter-spacing:.2em;text-transform:uppercase;background:rgba(11,11,11,.4);backdrop-filter:blur(6px)}}
/* carousel */
.inc{{padding:clamp(90px,14vh,150px) 0 40px}}
.inc .hdr{{max-width:1180px;margin:0 auto 34px;padding:0 var(--gut);display:flex;justify-content:space-between;align-items:end;gap:20px}}
.inc h2{{margin:10px 0 0;font:300 clamp(34px,4.6vw,64px)/1 var(--O);text-transform:uppercase}}
.nav{{display:flex;gap:10px}}.nav button{{width:52px;height:52px;border:1px solid var(--line);border-radius:50%;font-size:18px;transition:.3s}}.nav button:hover{{border-color:var(--mus);color:var(--mus)}}
.car{{position:relative;height:min(64vw,620px);max-height:72svh}}
.sl{{position:absolute;top:0;left:50%;margin:0;width:min(64vw,860px);height:100%;overflow:hidden;transition:transform 1s cubic-bezier(.16,1,.3,1),filter 1s,opacity 1s;cursor:pointer}}
.sl img{{width:100%;height:100%;object-fit:cover;filter:saturate(1.05) contrast(1.05)}}
.sl::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 50%,rgba(0,0,0,.75))}}
.sl figcaption{{position:absolute;left:clamp(16px,2.4vw,32px);right:clamp(16px,2.4vw,32px);bottom:clamp(16px,2.4vw,28px);z-index:2;transition:opacity .6s}}
.sl figcaption span{{font:500 11px var(--B);letter-spacing:.24em;color:var(--mus)}}.sl figcaption b{{display:block;margin:6px 0 6px;font:500 clamp(22px,2.6vw,34px)/1.05 var(--O);text-transform:uppercase}}.sl figcaption p{{margin:0;max-width:52ch;font-size:14px;color:rgba(237,230,218,.8)}}
.pl{{position:absolute;right:clamp(16px,2.4vw,28px);top:clamp(16px,2.4vw,28px);z-index:3;width:60px;height:60px;border-radius:50%;border:1px solid var(--ink);display:grid;place-items:center;transition:.4s}}.pl svg{{width:20px;fill:var(--ink);margin-left:3px}}.pl:hover{{background:var(--mus);border-color:var(--mus)}}
.sl:not(.c) figcaption,.sl:not(.c) .pl{{opacity:0;pointer-events:none}}
.dots{{display:flex;justify-content:center;gap:8px;margin-top:22px}}.dots i{{width:24px;height:2px;background:var(--line);transition:.4s}}.dots i.on{{width:48px;background:var(--mus)}}
/* orbit */
.orb{{position:relative;max-width:1180px;margin:0 auto;padding:clamp(90px,14vh,150px) var(--gut);display:grid;place-items:center}}
.os{{position:relative;width:min(84vw,720px);aspect-ratio:1.8}}
.os .line{{position:absolute;left:0;right:0;top:50%;height:1px;background:rgba(237,230,218,.45)}}
.os .line::before,.os .line::after{{content:"";position:absolute;top:-4px;width:9px;height:9px;border-radius:50%;background:var(--ink)}}.os .line::before{{left:0}}.os .line::after{{right:0}}
.os .ring{{position:absolute;top:50%;aspect-ratio:1;border:1px solid rgba(237,230,218,.4);border-radius:50%;transform:translateY(-50%)}}
.os .r1{{left:9%;width:30%}}.os .r2{{right:9%;width:30%}}.os .r3{{left:16%;width:14%;border-color:rgba(237,230,218,.25)}}.os .r4{{right:16%;width:14%;border-color:rgba(237,230,218,.25)}}
.os .knob{{position:absolute;top:50%;width:28px;height:28px;border-radius:50%;transform:translate(-50%,-50%);background:radial-gradient(circle at 35% 30%,#fff,#888 45%,#222 90%);box-shadow:0 4px 14px rgba(0,0,0,.6)}}
.os .k1{{left:19%}}.os .k2{{left:81%}}
.ce{{position:absolute;left:50%;top:50%;width:46%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%}}
.ce .ph-wrap{{position:absolute;inset:-9%;animation:rot 40s linear infinite}}
@keyframes rot{{to{{transform:rotate(360deg)}}}}
.ce .ph{{position:absolute;left:50%;top:50%;width:26px;height:26px;margin:-13px;border-radius:50%;background:#e8dcc6;transform:rotate(var(--a)) translateY(calc(-1 * min(23vw,198px)));overflow:hidden}}
.ce .ph s{{position:absolute;inset:0;border-radius:50%;background:#0b0b0b;transform:translateX(calc((var(--a) / 360deg) * 100% - 50%))}}
.ce .pic{{position:absolute;inset:0;border-radius:50%;overflow:hidden;border:1px solid rgba(237,230,218,.6)}}
.ce .pic img{{width:100%;height:100%;object-fit:cover;filter:grayscale(.4) brightness(.55)}}
.ce .ot2{{position:absolute;inset:0;display:grid;place-content:center;text-align:center;z-index:2}}
.ce .ot2 b{{font:300 clamp(30px,5vw,70px)/.9 var(--O);text-transform:uppercase;color:#efe3cc}}.ce .ot2 small{{font:300 clamp(16px,2vw,28px)/1.1 var(--O);text-transform:uppercase;letter-spacing:.08em;color:#efe3cc}}
.steps{{list-style:none;margin:0;padding:0;position:absolute;inset:0;pointer-events:none}}
.st{{position:absolute;font:500 12px var(--B);letter-spacing:.18em;text-transform:uppercase}}.st span{{display:block;color:var(--mus);font-size:11px}}
.s0{{left:0;top:4%}}.s1{{right:0;top:4%;text-align:right}}.s2{{left:0;bottom:4%}}.s3{{right:0;bottom:4%;text-align:right}}
.ocn{{position:absolute;font:500 12px var(--B);letter-spacing:.16em;color:var(--mute)}}.ocn.a{{left:var(--gut);top:60px}}.ocn.b{{right:var(--gut);top:60px}}
/* works */
.wk{{max-width:1180px;margin:0 auto;padding:40px var(--gut) 60px}}
.wk h2{{margin:0 0 26px;font:500 12px var(--B);letter-spacing:.32em;text-transform:uppercase;color:var(--mute)}}
.wg{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}}
.wc{{display:block}}.wc .im{{aspect-ratio:16/10;overflow:hidden}}.wc img{{width:100%;height:100%;object-fit:cover;transition:transform 1.2s cubic-bezier(.16,1,.3,1),filter .8s;filter:saturate(.95)}}
.wc:hover img{{transform:scale(1.06);filter:saturate(1.2)}}
.wc .tg{{display:block;margin:16px 0 6px;font:600 10px var(--B);letter-spacing:.16em}}.wc .tg em{{font-style:normal;background:var(--ink);color:var(--bk);padding:2px 6px;margin-right:6px}}
.wc b{{display:block;font:500 clamp(20px,2vw,26px)/1.15 var(--O);text-transform:uppercase}}.wc i{{display:inline-block;margin-top:8px;font:600 12px var(--B);font-style:normal;color:var(--mus)}}
/* cta */
.cta{{position:relative;margin:80px auto 0;max-width:1180px;padding:0 var(--gut)}}
.cta .in{{position:relative;overflow:hidden;padding:clamp(40px,7vw,90px) clamp(24px,5vw,70px);border:1px solid var(--line);isolation:isolate}}
.cta .in::before{{content:"";position:absolute;inset:0;z-index:-1;background:url(/vid/melfi-poster.jpg) center/cover;filter:brightness(.3) saturate(1.1)}}
.cta h2{{margin:0 0 12px;font:300 clamp(36px,5.6vw,80px)/1 var(--O);text-transform:uppercase}}.cta p{{margin:0 0 28px;color:var(--mute)}}
.cta a{{display:inline-block;padding:16px 28px;background:var(--mus);color:#120c00;font:500 14px var(--O);letter-spacing:.18em;text-transform:uppercase}}
.oth{{max-width:1180px;margin:70px auto 0;padding:0 var(--gut);display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}
.ot{{display:flex;align-items:center;gap:14px;padding:22px 0;border-top:1px solid var(--line);font:400 clamp(18px,2vw,26px) var(--O);text-transform:uppercase}}.ot small{{font:500 12px var(--B);color:var(--mus)}}.ot i{{margin-left:auto;font-style:normal;transition:transform .4s}}.ot:hover i{{transform:translateX(6px)}}
.ft{{max-width:1180px;margin:60px auto 0;padding:24px var(--gut) 40px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;font:500 11px var(--B);letter-spacing:.2em;text-transform:uppercase;color:var(--mute)}}
/* lightbox */
.lb{{position:fixed;inset:0;z-index:50;background:rgba(0,0,0,.92);display:grid;place-items:center;opacity:0;pointer-events:none;transition:opacity .4s}}.lb.on{{opacity:1;pointer-events:auto}}
.lb video{{max-width:92vw;max-height:84vh}}.lb button{{position:absolute;top:20px;right:24px;font:500 12px var(--B);letter-spacing:.2em;text-transform:uppercase;padding:10px 16px;border:1px solid var(--ink)}}
@media(max-width:900px){{.top{{grid-template-columns:1fr auto}}.lg{{display:none}}.tb a.ghost{{display:none}}
 .hq{{left:var(--gut);right:var(--gut);max-width:none}}.bds{{gap:6px}}.bd{{width:84px;height:84px}}.scroll{{display:none}}
 .syn{{grid-template-columns:minmax(0,1fr);align-items:start}}.wg,.oth{{grid-template-columns:minmax(0,1fr)}}
 .sl{{width:82vw}}.car{{height:112vw}}.os{{aspect-ratio:1}}.os .ring,.os .knob,.os .line{{display:none}}.ce{{width:78%}}.ce .ph{{transform:rotate(var(--a)) translateY(-38vw)}}
 .s0,.s1{{top:-2%}}.s2,.s3{{bottom:-2%}}.split .w{{font-size:13vw}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}.rv,.ttl .ch{{opacity:1;transform:none}}}}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.2"/></filter></svg>
<header class="top"><a class="brand" href="{L['home']}">MAKER.MEDIAX</a><nav class="lg" aria-label="Language">{langs}</nav><div class="tb"><a class="ghost" href="{L['home']}#services">{t['back']}</a><a href="{L['pre']}/contact/">{t['cta_top']}</a></div></header>
<section class="hero">
  <img class="po" src="/vid/hero-poster.jpg" alt="">
  <video id="hv" src="/vid/hero.mp4" poster="/vid/hero-poster.jpg" autoplay muted loop playsinline preload="metadata"></video>
  <div class="pre rv">{t['presents']} · 01 / 03</div>
  <h1 class="ttl" id="ttl"><span class="a gold">VISUAL</span><span class="b">PRODUCTION</span></h1>
  <div class="hq rv"><q>{t['quote']}</q><small>{t['by']}</small><div class="bds">{badges}</div></div>
  <div class="scroll">SCROLL</div>
</section>
<section class="syn rv" id="syn"><div><div class="lbl">{t['syn_l']}</div><h2>{t['syn_h']}</h2></div><p>{t['syn_p']}</p></section>
<section class="split rv" id="split" aria-label="{t['split'][0]} / {t['split'][1]}">
  <div class="L"><img src="/img/dk-3.jpg" alt=""><span class="w">{t['split'][0]}</span></div>
  <div class="R"><img src="/img/dk-3.jpg" alt="Портрет — MAKER.MEDIAX"><span class="w">{t['split'][1]}</span></div>
  <span class="cn a">01 / 05</span><span class="cn b">MMX</span><span class="cn c">photo · video</span><span class="cn d">2026</span>
  <div class="mid"><b>{t['split_c'][0]}</b>{t['split_c'][1]}</div>
  <div class="hd"><span>{t['drag']}</span></div>
</section>
<section class="inc"><div class="hdr"><div><div class="lbl">Visual Production</div><h2>{t['inc']}</h2></div><div class="nav"><button id="pv" aria-label="Prev">←</button><button id="nx" aria-label="Next">→</button></div></div>
  <div class="car" id="car">{slides}</div><div class="dots" id="dots">{''.join('<i></i>' for _ in SUBS)}</div></section>
<section class="orb rv"><span class="ocn a">02 / 05</span><span class="ocn b">{t['corners'][0]} · {t['corners'][1]}</span>
  <div class="os"><i class="line"></i><i class="ring r1"></i><i class="ring r2"></i><i class="ring r3"></i><i class="ring r4"></i><i class="knob k1"></i><i class="knob k2"></i>
    <div class="ce"><div class="ph-wrap">{phases}</div><div class="pic"><img src="/img/concert-crowd.jpg" alt="" loading="lazy"></div><div class="ot2"><b>{t['orb'][0]}</b><small>{t['orb'][1]}</small></div></div>
    <ol class="steps">{steps}</ol></div></section>
<section class="wk"><h2 class="rv">{t['works']}</h2><div class="wg">{works}</div></section>
<section class="cta rv"><div class="in"><h2>{t['cta']}</h2><p>{t['ctas']}</p><a href="{L['pre']}/contact/">{t['contact']} ↗</a></div></section>
<nav class="oth" aria-label="{t['other']}">{others}</nav>
<footer class="ft"><span>MAKER.MEDIAX · Visual Production</span><span>© 2026 Romko Tsubera</span></footer>
<div class="lb" id="lb" role="dialog" aria-modal="true"><video id="lbv" controls playsinline></video><button id="lbx">{t['close']}</button></div>
<script>
{{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
// title letters
const ttl=$('#ttl');ttl.querySelectorAll('span').forEach(sp=>{{const tx=sp.textContent;sp.innerHTML=[...tx].map((c,i)=>`<span class="ch" style="transition-delay:${{(i*0.06).toFixed(2)}}s">${{c}}</span>`).join('');}});
requestAnimationFrame(()=>setTimeout(()=>ttl.classList.add('on'),150));
// reveal
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('on');io.unobserve(e.target)}}}}),{{threshold:.15}});$$('.rv').forEach(el=>io.observe(el));
// hero parallax
const hv=$('#hv'),po=$('.hero .po');addEventListener('scroll',()=>{{const y=scrollY;if(y<innerHeight*1.2){{const tr=`translateY(${{y*.25}}px) scale(1.08)`;hv.style.transform=tr;po.style.transform=tr;ttl.style.transform=`translateY(${{y*.12}}px)`;}}}},{{passive:true}});
if(RM)hv.pause();
// split drag
const sp=$('#split');let drag=false;const setX=cx=>{{const r=sp.getBoundingClientRect();const p=Math.max(8,Math.min(92,(cx-r.left)/r.width*100));sp.style.setProperty('--x',p+'%')}};
sp.addEventListener('pointermove',e=>{{if(e.pointerType==='mouse'||drag)setX(e.clientX)}});sp.addEventListener('pointerdown',e=>{{drag=true;setX(e.clientX)}});addEventListener('pointerup',()=>drag=false);
sp.addEventListener('pointerleave',e=>{{if(e.pointerType==='mouse')sp.style.setProperty('--x','50%')}});
// carousel
const sl=$$('.sl'),dots=$$('#dots i');let ci=0;const N=sl.length;
function lay(){{const w=sl[0].offsetWidth,gap=innerWidth<900?16:40;sl.forEach((s,i)=>{{let d=((i-ci)%N+N)%N;if(d>N/2)d-=N;const x=-w/2+d*(w+gap);s.classList.toggle('c',d===0);s.style.transform=`translateX(${{x}}px) scale(${{d===0?1:.86}})`;s.style.filter=d===0?'none':'blur(4px) brightness(.45)';s.style.opacity=Math.abs(d)>1?0:1;s.style.zIndex=d===0?2:1;}});dots.forEach((d,i)=>d.classList.toggle('on',i===ci))}}
const go=s=>{{ci=(ci+s+N)%N;lay()}};$('#nx').onclick=()=>go(1);$('#pv').onclick=()=>go(-1);sl.forEach((s,i)=>s.addEventListener('click',e=>{{if(e.target.closest('.pl'))return;if(i!==ci){{ci=i;lay()}}}}));
let tx=null;const car=$('#car');car.addEventListener('touchstart',e=>tx=e.touches[0].clientX,{{passive:true}});car.addEventListener('touchend',e=>{{if(tx===null)return;const dx=e.changedTouches[0].clientX-tx;if(Math.abs(dx)>40)go(dx<0?1:-1);tx=null}});
addEventListener('keydown',e=>{{if(e.key==='ArrowRight')go(1);if(e.key==='ArrowLeft')go(-1);if(e.key==='Escape')closeLb()}});addEventListener('resize',lay);lay();
// lightbox
const lb=$('#lb'),lbv=$('#lbv');function closeLb(){{lb.classList.remove('on');lbv.pause();lbv.removeAttribute('src');lbv.load()}}
$$('.pl').forEach(b=>b.addEventListener('click',()=>{{lbv.src=b.dataset.v;lb.classList.add('on');lbv.play().catch(()=>{{}})}}));$('#lbx').onclick=closeLb;lb.addEventListener('click',e=>{{if(e.target===lb)closeLb()}});
}}
</script>
<script defer src="https://mmx-panel.tsuberaromko.workers.dev/t.js" data-site="mmx"></script>
</body>
</html>
'''
def build():
    for k, L in LG.items():
        p = os.path.join(BASE, L['pre'].lstrip('/'), 'visual-production'); os.makedirs(p, exist_ok=True)
        open(os.path.join(p, 'index.html'), 'w').write(page(k))
if __name__ == '__main__':
    build(); print('visual ok')
