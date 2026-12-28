# Генерує 3 сторінки напрямів × 3 мови і блок «Що я роблю» на головних.
import os, re, json
BASE = os.path.join(os.path.dirname(__file__), '..', 'public')
SITE = 'https://mmediax.space'
LG = {'ua': dict(html='uk', pre='', home='/'), 'en': dict(html='en', pre='/en', home='/en/'), 'cz': dict(html='cs', pre='/cz', home='/cz/')}
D = [
 dict(slug='visual-production', no='01', name='Visual Production', acc='#FF3B30', img='/img/ugly-1.jpg', hov='img/elya-art2.jpg', slogan='MAKE THEM FEEL IT',
  desc=dict(ua='Фото, відео та створення візуального контенту.', en='Photo, video and visual content creation.', cz='Foto, video a tvorba vizuálního obsahu.'),
  subs=[('Photography', dict(ua='Портрет, fashion, весілля, предметна й travel-зйомка. Обробка в кінематографічному стилі.', en='Portrait, fashion, weddings, product and travel photography, edited in a cinematic style.', cz='Portrét, fashion, svatby, produktová a travel fotografie v filmovém stylu.')),
        ('Videography', dict(ua='Рекламні ролики, трейлери, aftermovie, Reels і TikTok, зйомка з дрона.', en='Ads, trailers, aftermovies, Reels and TikTok, drone footage.', cz='Reklamní spoty, trailery, aftermovie, Reels a TikTok, záběry z dronu.')),
        ('Event & Artist Production', dict(ua='Концерти, клуби, фестивалі й артисти: фото й відео зі сцени та бекстейджу.', en='Concerts, clubs, festivals and artists: photo and video from the stage and backstage.', cz='Koncerty, kluby, festivaly a umělci: foto a video z pódia i backstage.')),
        ('Commercial Content', dict(ua='Контент для бізнесу: продукти, заклади й послуги — для сайту, реклами та соцмереж.', en='Content for business: products, venues and services — for websites, ads and social.', cz='Obsah pro firmy: produkty, podniky a služby — pro web, reklamu a sociální sítě.')),
        ('Editing & Post-production', dict(ua='Монтаж, колорграфія, звук і титри; вертикальні й горизонтальні версії.', en='Editing, colour grading, sound and titles; vertical and horizontal versions.', cz='Střih, color grading, zvuk a titulky; vertikální i horizontální verze.'))],
  works=[('c-live', '/img/ugly-1.jpg', dict(ua='Концерти та DJ-сцена', en='Concerts and the DJ scene', cz='Koncerty a DJ scéna')), ('c-elya', '/img/elya-1.jpg', dict(ua='ELYAPLUGG — Prague', en='ELYAPLUGG — Prague', cz='ELYAPLUGG — Praha')), ('c-wed', '/img/wed-2.jpg', dict(ua='Весілля', en='Weddings', cz='Svatby')), ('c-portrait', '/img/forest-1.jpg', dict(ua='Портрет і lifestyle', en='Portrait and lifestyle', cz='Portrét a lifestyle')), ('c-travel', '/img/venice-2.jpg', dict(ua='Travel', en='Travel', cz='Travel')), ('c-promo', '/img/deni-valentine.jpg', dict(ua='Промо та HoReCa', en='Promo and HoReCa', cz='Promo a HoReCa'))]),
 dict(slug='digital-development', no='02', name='Digital Development', acc='#3D7BFF', img='/img/site-lesni-d.webp', hov='img/site-lesni-d.webp', slogan='MAKE IT WORK SMARTER',
  desc=dict(ua='Розробка цифрових продуктів і систем.', en='Development of digital products and systems.', cz='Vývoj digitálních produktů a systémů.'),
  subs=[('Website Development', dict(ua='Сайти й лендінги під ключ: швидкі, адаптивні, з SEO та мовними версіями.', en='Turnkey websites and landing pages: fast, responsive, with SEO and language versions.', cz='Weby a landing pages na klíč: rychlé, responzivní, s SEO a jazykovými verzemi.')),
        ('UI/UX Design', dict(ua='Структура, прототипи й інтерфейси, зручні на телефоні та комп’ютері.', en='Structure, prototypes and interfaces that work on phone and desktop.', cz='Struktura, prototypy a rozhraní pohodlná na mobilu i počítači.')),
        ('Digital Platforms', dict(ua='Портфоліо, каталоги, онлайн-бронювання й особисті кабінети.', en='Portfolios, catalogues, online booking and user accounts.', cz='Portfolia, katalogy, online rezervace a uživatelské účty.')),
        ('Business Systems', dict(ua='Адмінпанелі, редактори контенту, заявки й облік для бізнесу.', en='Admin panels, content editors, lead handling and records for business.', cz='Administrace, editory obsahu, poptávky a evidence pro firmy.')),
        ('Automation & AI Solutions', dict(ua='Telegram-боти, AI-асистенти, автоматичні сповіщення й обробка заявок.', en='Telegram bots, AI assistants, automatic notifications and lead processing.', cz='Telegram boti, AI asistenti, automatická upozornění a zpracování poptávek.'))],
  works=[],
  sites=[dict(id='lesni', name='Lesní Údolí', url='https://www.lesni-udoli.cz', host='lesni-udoli.cz', d='/img/site-lesni-d.webp', m='/img/site-lesni-m.webp', case='c-lesni',
     tag=dict(ua='Сайт · бронювання · AI-помічниця', en='Website · booking · AI assistant', cz='Web · rezervace · AI asistentka'),
     about=dict(ua='Сайт приватних котеджів у лісі: від пошуку вільного терміну до бронювання. Брендинг, фото й відео для цього сайту теж мої.', en='A website for private forest cottages: from finding a free date to booking. The branding, photos and video on it are mine too.', cz='Web soukromých chat v lese: od hledání volného termínu po rezervaci. Branding, fotky i video na webu jsou také moje.'),
     pts=dict(ua=['Пошук вільного терміну й бронювання онлайн', 'AI-помічниця «Elfka» радить шале й дати', 'Мобільна панель: дзвінок, чат і бронювання в один дотик', 'Сторінки котеджів, пансіону й галерея', 'Сезонна атмосфера: зимовий сніг на сайті'], en=['Online availability search and booking', 'AI assistant “Elfka” suggests chalets and dates', 'Mobile bar: call, chat and booking in one tap', 'Cottage and guesthouse pages, gallery', 'Seasonal mood: winter snow on the site'], cz=['Online hledání volného termínu a rezervace', 'AI asistentka „Elfka“ poradí chatu i termín', 'Mobilní lišta: hovor, chat a rezervace jedním dotykem', 'Stránky chat, penzionu a galerie', 'Sezónní atmosféra: zimní sníh na webu'])),
   dict(id='vykup', name='Výkup Express', url='https://vykupexpress24.cz', host='vykupexpress24.cz', d='/img/site-vykup24-d.webp', m='/img/site-vykup24-m.webp', case='',
     tag=dict(ua='Сайт · заявки · 3 мови', en='Website · leads · 3 languages', cz='Web · poptávky · 3 jazyky'),
     about=dict(ua='Сайт викупу й заставної 24/7: золото, авто, електроніка, годинники й нерухомість. Головне — швидка заявка з телефону.', en='A 24/7 buyout and pawn website: gold, cars, electronics, watches and real estate. The focus: a fast request from the phone.', cz='Web výkupu a zastavárny 24/7: zlato, auta, elektronika, hodinky i nemovitosti. Hlavní je rychlá poptávka z mobilu.'),
     pts=dict(ua=['Преміальний чорно-золотий дизайн', 'Три мови: CZ · DE · RU', 'Заявка «Chci nabídku», WhatsApp і дзвінок', 'Адаптивна версія з кнопкою WhatsApp'], en=['Premium black-and-gold design', 'Three languages: CZ · DE · RU', '“Chci nabídku” request, WhatsApp and call', 'Responsive version with a WhatsApp button'], cz=['Prémiový černo-zlatý design', 'Tři jazyky: CZ · DE · RU', 'Poptávka „Chci nabídku“, WhatsApp a hovor', 'Responzivní verze s tlačítkem WhatsApp'])),
   dict(id='superclub', name='SUPER CLUB', url='https://www.ssuperclub.org', host='ssuperclub.org', d='/img/site-superclub-d.webp', m='/img/site-superclub-m.webp', case='',
     tag=dict(ua='Сайт клубу · 2 зони · 3 мови', en='Club website · 2 zones · 3 languages', cz='Web klubu · 2 zóny · 3 jazyky'),
     about=dict(ua='Сайт нічного клубу SUPER CLUB у Hora Svatého Šebestiána (18+). Гість одразу обирає свою зону, а далі — клуб, приватні кімнати, оренда, галерея й контакти.', en='A website for SUPER CLUB, a night club in Hora Svatého Šebestiána (18+). Guests pick their zone right at the entrance, then the club, private rooms, rentals, gallery and contacts.', cz='Web nočního klubu SUPER CLUB v Hoře Svatého Šebestiána (18+). Host si hned na vstupu vybere svou zónu, dál klub, privátní pokoje, pronájem, galerie a kontakty.'),
     pts=dict(ua=['Екран вибору зони на вході', 'Три мови: DE · CS · RU', 'Розділи: клуб, приватні кімнати, оренда, галерея, FAQ', 'Темний неоновий дизайн у кольорах клубу', 'Мобільне меню й кнопка «Kontakt» завжди під рукою'], en=['Zone picker at the entrance', 'Three languages: DE · CS · RU', 'Sections: club, private rooms, rentals, gallery, FAQ', 'Dark neon design in the club’s colours', 'Mobile menu with the “Kontakt” button always at hand'], cz=['Výběr zóny hned na vstupu', 'Tři jazyky: DE · CS · RU', 'Sekce: klub, privátní pokoje, pronájem, galerie, FAQ', 'Tmavý neonový design v barvách klubu', 'Mobilní menu a tlačítko „Kontakt“ vždy po ruce'])),
   dict(id='biben', name='Skupina BIBEN', url='https://biben-web.tsuberaromko.workers.dev', host='biben · koncept', d='/img/site-biben-d.webp', m='/img/site-biben-m.webp', case='',
     tag=dict(ua='Концепт сайту · група компаній', en='Website concept · group of companies', cz='Koncept webu · skupina firem'),
     about=dict(ua='Новий сайт для групи BIBEN з Chomutova. На вході — живе відео будинку й три скляні картки: будівельна компанія, персональна агенція та покрівлі. Кожна фірма відкриває власну сторінку.', en='A new website for the BIBEN group from Chomutov. At the entrance: a live video of a building and three glass cards — the construction company, the staffing agency and roofing. Each company opens its own page.', cz='Nový web pro skupinu BIBEN z Chomutova. Na vstupu živé video domu a tři skleněné karty: stavební společnost, personální agentura a střechy. Každá firma otevírá vlastní stránku.'),
     pts=dict(ua=['Вхід у групу: відвідувач одразу обирає потрібну фірму', 'Три компанії — три окремі сторінки', 'Живе відео будинку на фоні', 'Скляні картки в стилі liquid glass', 'Кнопка дзвінка завжди під рукою'], en=['Group entrance: visitors pick the right company at once', 'Three companies — three separate pages', 'Live video of a building in the background', 'Liquid-glass cards', 'Call button always at hand'], cz=['Vstup do skupiny: návštěvník hned vybere správnou firmu', 'Tři firmy — tři samostatné stránky', 'Živé video domu na pozadí', 'Skleněné karty ve stylu liquid glass', 'Tlačítko hovoru vždy po ruce'])),
   dict(id='forkozado', name='Forkozado Work', url='https://forkozadowork0.wixsite.com/mysite', host='forkozado work', d='/img/site-forkozado-d.webp', m='/img/site-forkozado-m.webp', case='c-fork',
     tag=dict(ua='Сайт агенції · Wix', en='Agency website · Wix', cz='Web agentury · Wix'),
     about=dict(ua='Сайт персональної агенції Forkozado Work: хто вони, послуги для фірм і працівників, партнери й контакти. Логотип і фірмовий стиль агенції теж мої.', en='A website for the staffing agency Forkozado Work: who they are, services for companies and workers, partners and contacts. The agency’s logo and identity are mine too.', cz='Web personální agentury Forkozado Work: kdo jsou, služby pro firmy i pracovníky, partneři a kontakty. Logo a vizuální styl agentury jsou také moje.'),
     pts=dict(ua=['Перший екран «Pracujte s námi»', 'Послуги: працевлаштування, логістика, адміністрація, склад, будівництво, житло', 'Блок партнерів і цифри агенції', 'Фірмові чорний і золотий', 'Зроблено на Wix'], en=['“Pracujte s námi” hero screen', 'Services: employment, logistics, admin, warehouse, construction, housing', 'Partners block and agency figures', 'Brand black and gold', 'Built on Wix'], cz=['Úvodní obrazovka „Pracujte s námi“', 'Služby: zaměstnání, logistika, administrativa, sklad, stavebnictví, ubytování', 'Blok partnerů a čísla agentury', 'Firemní černá a zlatá', 'Postaveno na Wixu']))]),
 dict(slug='branding-marketing', no='03', name='Branding & Marketing', acc='#8B3DFF', img='/img/lu-product-trio.jpg', hov='img/lu-product-trio.jpg', slogan='MAKE THEM REMEMBER YOU',
  desc=dict(ua='Створення брендів, візуальної ідентичності та маркетингової комунікації.', en='Building brands, visual identity and marketing communication.', cz='Tvorba značek, vizuální identity a marketingové komunikace.'),
  subs=[('Brand Identity', dict(ua='Логотип, кольори, шрифти й правила — система, яку впізнають.', en='Logo, colours, typefaces and rules — a system people recognise.', cz='Logo, barvy, písma a pravidla — systém, který lidé poznají.')),
        ('Graphic Design', dict(ua='Поліграфія, банери, прайси, вітрини, наліпки й дизайн для соцмереж.', en='Print, banners, price lists, shop windows, stickers and social design.', cz='Tiskoviny, bannery, ceníky, výlohy, samolepky a grafika pro sociální sítě.')),
        ('Marketing Strategy', dict(ua='Позиціонування, контент-план і канали, через які бренд знаходить клієнтів.', en='Positioning, content plan and the channels where a brand finds its clients.', cz='Positioning, obsahový plán a kanály, přes které značka najde zákazníky.')),
        ('Advertising', dict(ua='Рекламні кампанії й креативи для Instagram, TikTok і Meta.', en='Ad campaigns and creatives for Instagram, TikTok and Meta.', cz='Reklamní kampaně a kreativy pro Instagram, TikTok a Meta.')),
        ('Packaging Design', dict(ua='Етикетки й упаковка, які виділяються на полиці.', en='Labels and packaging that stand out on the shelf.', cz='Etikety a obaly, které vyniknou v regálu.')),
        ('Art Direction', dict(ua='Візуальна концепція зйомок і кампаній — від мудборду до фінального кадру.', en='Visual concept for shoots and campaigns — from moodboard to final frame.', cz='Vizuální koncept focení a kampaní — od moodboardu po finální záběr.'))],
  works=[('c-lesni', '/img/lu-product-trio.jpg', dict(ua='Lesní Údolí', en='Lesní Údolí', cz='Lesní Údolí')), ('c-beauty', '/img/asiya-concept.jpg', dict(ua='Beauty-айдентики', en='Beauty identities', cz='Beauty identity')), ('c-fork', '/img/fork-folder.jpg', dict(ua='Forkozado Work', en='Forkozado Work', cz='Forkozado Work')), ('c-logos', '/img/mx-logo.png', dict(ua='Логотипи', en='Logos', cz='Loga')), ('c-mx', '/img/mx-price-main.jpg', dict(ua='MAKER.MEDIAX', en='MAKER.MEDIAX', cz='MAKER.MEDIAX')), ('c-promo', '/img/deni-valentine.jpg', dict(ua='Промо та HoReCa', en='Promo and HoReCa', cz='Promo a HoReCa'))]),
]
TX = {
 'ua': dict(sites='Сайти, які я зробив', open='Відкрити сайт', brand='Брендинг цього клієнта', mine='Ще один приклад — цей сайт: портфоліо з власним редактором у панелі й заявками в Telegram.', back='← На головну', dirs='Напрями', what='Що входить', works='Пов’язані роботи', cta='Обговорити проєкт', ctas='Розкажи про задачу — запропоную рішення.', contact='Контакти', other='Інші напрями', soon='Кейси з сайтами й системами скоро з’являться тут. Приклад уже перед тобою: цей сайт з власним редактором у панелі та заявками в Telegram.', steps='Як працюємо', st=['Бриф і ціль', 'Концепція', 'Продакшн', 'Запуск і підтримка'], title='{n} — Romko Tsubera | MAKER.MEDIAX', menu='Послуги'),
 'en': dict(sites='Websites I built', open='Open the site', brand='Branding for this client', mine='One more example is this very site: a portfolio with its own editor panel and leads sent to Telegram.', back='← Home', dirs='Directions', what='What’s included', works='Related work', cta='Discuss a project', ctas='Tell me about your task — I’ll propose a solution.', contact='Contact', other='Other directions', soon='Website and system case studies are coming here soon. One example is right in front of you: this site, with its own editor panel and leads sent to Telegram.', steps='How we work', st=['Brief and goal', 'Concept', 'Production', 'Launch and support'], title='{n} — Romko Tsubera | MAKER.MEDIAX', menu='Services'),
 'cz': dict(sites='Weby, které jsem vytvořil', open='Otevřít web', brand='Branding tohoto klienta', mine='Další příklad je tento web: portfolio s vlastním editorem v panelu a poptávkami do Telegramu.', back='← Domů', dirs='Směry', what='Co zahrnuje', works='Související práce', cta='Probrat projekt', ctas='Popište úkol — navrhnu řešení.', contact='Kontakt', other='Další směry', soon='Případové studie webů a systémů sem brzy přibudou. Jeden příklad máte před sebou: tento web s vlastním editorem v panelu a poptávkami do Telegramu.', steps='Jak pracujeme', st=['Brief a cíl', 'Koncept', 'Produkce', 'Spuštění a podpora'], title='{n} — Romko Tsubera | MAKER.MEDIAX', menu='Služby'),
}
ARR = '<svg class="arr" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def page(d, k):
    t, L = TX[k], LG[k]
    url = f"{SITE}{L['pre']}/{d['slug']}/"
    alt = ''.join(f'<link rel="alternate" hreflang="{LG[x]["html"]}" href="{SITE}{LG[x]["pre"]}/{d["slug"]}/">' for x in LG) + f'<link rel="alternate" hreflang="x-default" href="{SITE}/{d["slug"]}/">'
    langs = ''.join(f'<a href="{LG[x]["pre"]}/{d["slug"]}/"{" class=on" if x == k else ""}>{ {"ua":"UA","en":"EN","cz":"CZ"}[x]}</a>' for x in LG)
    title = t['title'].format(n=d['name']); desc = d['desc'][k] + ' ' + ', '.join(s for s, _ in d['subs']) + '.'
    subs = ''.join(f'<li class="rv"><span class="n">{i+1:02d}</span><h3>{s}</h3><p>{tx[k]}</p></li>' for i, (s, tx) in enumerate(d['subs']))
    sites = ''
    for st in d.get('sites', []):
        pts = ''.join(f'<li>{x}</li>' for x in st['pts'][k])
        bl = f'<a class="lk2" href="{L["home"]}works/#{st["case"]}">{t["brand"]} →</a>' if st['case'] else ''
        sites += f'<article class="site rv"><div class="dev"><div class="dk"><i></i><i></i><i></i><span>{st["host"]}</span><img src="{st["d"]}" alt="{st["name"]} — {st["host"]}" loading="lazy"></div><div class="ph"><img src="{st["m"]}" alt="" loading="lazy"></div></div><div class="sx"><small>{st["tag"][k]}</small><h3>{st["name"]}</h3><p>{st["about"][k]}</p><ul>{pts}</ul><div class="lks"><a class="lk" href="{st["url"]}" target="_blank" rel="noopener">{t["open"]} ↗</a>{bl}</div></div></article>'
    if sites: sites = f'<h2 class="rv">{t["sites"]}</h2>{sites}<p class="soon rv">{t["mine"]}</p>'
    if d['works']:
        works = '<div class="wk">' + ''.join(f'<a class="w rv" href="{L["home"]}works/#{cid}"><img src="{img}" alt="" loading="lazy"><span>{nm[k]}</span><i>↗</i></a>' for cid, img, nm in d['works']) + '</div>'
    else:
        works = f'<p class="soon rv">{t["soon"]}</p>'
    others = ''.join(f'<a class="o rv" href="{L["pre"]}/{o["slug"]}/" style="--a:{o["acc"]}"><small>{o["no"]}</small><b>{o["name"]}</b><i>→</i></a>' for o in D if o is not d)
    steps = ''.join(f'<li class="rv"><span>{i+1:02d}</span>{s}</li>' for i, s in enumerate(t['st']))
    ld = json.dumps({"@context": "https://schema.org", "@type": "Service", "name": d['name'], "description": desc, "url": url, "inLanguage": L['html'], "provider": {"@id": SITE + "/#studio"}, "areaServed": ["CZ", "DE"], "hasOfferCatalog": {"@type": "OfferCatalog", "name": d['name'], "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s, "description": tx[k]}} for s, tx in d['subs']]}}, ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="{L['html']}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">{alt}
<meta name="robots" content="index, follow, max-image-preview:large"><meta name="theme-color" content="#0A0A0C">
<meta property="og:type" content="website"><meta property="og:site_name" content="MAKER.MEDIAX"><meta property="og:url" content="{url}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{SITE}/img/og-mmediax.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@300;500;700;900&family=Manrope:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root{{--ink:#0A0A0C;--ivory:#F1EEE8;--acc:{d['acc']};--mute:rgba(241,238,232,.62);--line:rgba(241,238,232,.14);--D:'Unbounded','Arial Black',sans-serif;--B:'Manrope','Helvetica Neue',Arial,sans-serif;--M:'JetBrains Mono',ui-monospace,monospace;--gut:clamp(18px,4vw,64px);color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}html,body{{overflow-x:clip}}
body{{margin:0;background:var(--ink);color:var(--ivory);font:17px/1.6 var(--B);-webkit-font-smoothing:antialiased}}
a{{color:inherit;text-decoration:none}}:focus-visible{{outline:2px solid var(--acc);outline-offset:3px;border-radius:8px}}
.top{{position:absolute;left:0;right:0;top:0;z-index:5;display:flex;align-items:center;justify-content:space-between;gap:16px;padding:22px var(--gut)}}
.brand{{font:700 15px var(--D);letter-spacing:.08em;text-transform:uppercase}}.brand small{{display:block;font:500 10px var(--M);letter-spacing:.3em;color:var(--mute);margin-top:4px}}
.lg{{display:flex;gap:4px;font:500 12px var(--M)}}.lg a{{padding:8px 10px;border-radius:99px;color:var(--mute)}}.lg a.on{{color:var(--ivory);border:1px solid var(--line)}}
.back{{font:500 12px var(--M);letter-spacing:.12em;color:var(--mute);padding:10px 16px;border:1px solid var(--line);border-radius:99px;transition:.3s;background:rgba(10,10,12,.4);backdrop-filter:blur(8px)}}.back:hover{{color:var(--ivory);border-color:var(--ivory)}}
.hero{{position:relative;min-height:92svh;display:flex;align-items:flex-end;padding:140px var(--gut) clamp(40px,8vh,90px);overflow:hidden;isolation:isolate}}
.hero img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2;filter:brightness(.42) saturate(.9);transform:scale(1.08);animation:hz 14s ease-out forwards}}
@keyframes hz{{to{{transform:scale(1)}}}}
.hero::after{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(10,10,12,.2),rgba(10,10,12,.3) 40%,var(--ink) 96%),radial-gradient(60% 50% at 15% 80%,color-mix(in srgb,var(--acc) 35%,transparent),transparent 70%)}}
.hi{{max-width:1240px;width:100%;margin:0 auto}}
.no{{font:500 13px var(--M);letter-spacing:.3em;color:var(--acc)}}
h1{{margin:14px 0 18px;font:900 clamp(40px,8.4vw,120px)/.92 var(--D);letter-spacing:-.04em;text-transform:uppercase}}
.hero p{{margin:0;max-width:44ch;font-size:clamp(17px,1.8vw,22px);color:rgba(241,238,232,.85)}}
.sl{{display:inline-block;margin-top:22px;font:700 12px var(--D);letter-spacing:.18em;padding:9px 14px;border:1px solid var(--acc);color:var(--acc);border-radius:99px}}
main{{max-width:1240px;margin:0 auto;padding:30px var(--gut) 40px}}
h2{{margin:70px 0 22px;font:500 12px var(--M);letter-spacing:.3em;text-transform:uppercase;color:var(--mute);display:flex;align-items:center;gap:14px}}h2::after{{content:"";flex:1;height:1px;background:var(--line)}}
.subs{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}}
.subs li{{position:relative;padding:26px;border:1px solid var(--line);border-radius:22px;background:rgba(241,238,232,.03);overflow:hidden;transition:border-color .4s,transform .5s cubic-bezier(.16,1,.3,1)}}
.subs li::before{{content:"";position:absolute;left:0;top:0;width:100%;height:3px;background:var(--acc);transform:scaleX(0);transform-origin:left;transition:transform .6s cubic-bezier(.16,1,.3,1)}}
.subs li:hover{{border-color:rgba(241,238,232,.35);transform:translateY(-4px)}}.subs li:hover::before{{transform:scaleX(1)}}
.subs .n{{font:500 12px var(--M);color:var(--acc)}}.subs h3{{margin:10px 0 8px;font:700 clamp(20px,2.2vw,28px)/1.1 var(--D);letter-spacing:-.02em}}.subs p{{margin:0;color:var(--mute);font-size:16px}}
.steps{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}}
.steps li{{padding:18px;border-top:2px solid var(--acc);font:600 16px var(--B)}}.steps span{{display:block;font:500 12px var(--M);color:var(--mute);margin-bottom:6px}}
.wk{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}}
.w{{position:relative;aspect-ratio:4/3;border-radius:18px;overflow:hidden;isolation:isolate;display:flex;align-items:flex-end;padding:16px;font:700 16px var(--D)}}
.w img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2;transition:transform 1s cubic-bezier(.16,1,.3,1),filter .6s;filter:brightness(.7)}}
.w::after{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,transparent 45%,rgba(10,10,12,.85))}}
.w:hover img{{transform:scale(1.07);filter:brightness(.9)}}.w i{{margin-left:auto;font-style:normal;color:var(--acc)}}
.site{{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:clamp(20px,4vw,56px);align-items:center;margin-bottom:56px}}
.dev{{position:relative;padding-bottom:40px}}
.dk{{position:relative;border-radius:14px;overflow:hidden;border:1px solid var(--line);background:#16161a;box-shadow:0 30px 80px rgba(0,0,0,.5);transition:transform .8s cubic-bezier(.16,1,.3,1)}}
.dk>i{{display:inline-block;width:9px;height:9px;border-radius:50%;background:#3a3a40;margin:12px 0 0 6px}}.dk>i:first-child{{margin-left:14px}}
.dk span{{position:absolute;left:50%;top:7px;transform:translateX(-50%);font:500 11px var(--M);color:var(--mute);padding:3px 14px;border-radius:99px;background:rgba(255,255,255,.06)}}
.dk img{{display:block;width:100%;margin-top:10px}}
.ph{{position:absolute;right:-10px;bottom:0;width:26%;border-radius:22px;overflow:hidden;border:5px solid #1c1c21;box-shadow:0 20px 50px rgba(0,0,0,.6);transition:transform .8s cubic-bezier(.16,1,.3,1)}}.ph img{{display:block;width:100%}}
.site:hover .dk{{transform:translateY(-6px)}}.site:hover .ph{{transform:translateY(-14px) rotate(-2deg)}}
.sx small{{font:500 12px var(--M);letter-spacing:.14em;text-transform:uppercase;color:var(--acc)}}.sx h3{{margin:8px 0 12px;font:900 clamp(26px,3.4vw,44px)/1 var(--D);letter-spacing:-.03em;text-transform:uppercase}}
.sx p{{margin:0 0 16px;color:var(--mute)}}.sx ul{{margin:0 0 22px;padding:0;list-style:none;display:grid;gap:8px}}.sx li{{position:relative;padding-left:22px;font-size:15px}}.sx li::before{{content:"";position:absolute;left:0;top:.6em;width:10px;height:2px;background:var(--acc)}}
.lks{{display:flex;flex-wrap:wrap;gap:10px}}.lk{{padding:13px 20px;border-radius:99px;background:var(--ivory);color:var(--ink);font:700 14px var(--D)}}.lk2{{padding:13px 20px;border-radius:99px;border:1px solid var(--line);font:600 14px var(--B)}}.lk2:hover{{border-color:var(--ivory)}}
.soon{{max-width:60ch;color:var(--mute);padding:22px;border:1px dashed var(--line);border-radius:18px;margin:0}}
.cta{{margin-top:70px;padding:clamp(28px,5vw,60px);border-radius:28px;background:linear-gradient(120deg,color-mix(in srgb,var(--acc) 85%,#000),#1a1a20);display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:20px}}
.cta b{{display:block;font:900 clamp(26px,4vw,52px)/1 var(--D);text-transform:uppercase;letter-spacing:-.03em}}.cta span{{color:rgba(255,255,255,.85)}}
.cta a{{padding:18px 28px;border-radius:99px;background:var(--ivory);color:var(--ink);font:700 15px var(--D);transition:transform .4s}}.cta a:hover{{transform:translateY(-3px)}}
.ot{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}
.o{{display:flex;align-items:center;gap:14px;padding:22px;border:1px solid var(--line);border-radius:20px;transition:.4s}}.o small{{font:500 12px var(--M);color:var(--a)}}.o b{{font:700 clamp(16px,1.8vw,22px) var(--D);text-transform:uppercase}}.o i{{margin-left:auto;font-style:normal;transition:transform .4s}}
.o:hover{{border-color:var(--a)}}.o:hover i{{transform:translateX(5px)}}
.ft{{margin-top:50px;padding-top:24px;border-top:1px solid var(--line);display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;font:500 12px var(--M);color:var(--mute)}}
.rv{{opacity:0;transform:translateY(26px);transition:opacity .9s cubic-bezier(.16,1,.3,1),transform .9s cubic-bezier(.16,1,.3,1)}}.rv.on{{opacity:1;transform:none}}
@media(max-width:900px){{.site{{grid-template-columns:minmax(0,1fr)}}.ph{{width:30%;right:0}}.subs,.wk,.ot{{grid-template-columns:minmax(0,1fr)}}.steps{{grid-template-columns:repeat(2,minmax(0,1fr))}}.lg{{display:none}}.wk{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media(max-width:520px){{.wk{{grid-template-columns:minmax(0,1fr)}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}.rv{{opacity:1;transform:none}}}}
</style>
</head>
<body>
<header class="top"><a class="brand" href="{L['home']}">Romko Tsubera<small>MAKER.MEDIAX</small></a><nav class="lg" aria-label="Language">{langs}</nav><a class="back" href="{L['home']}#dirs">{t['back']}</a></header>
<section class="hero"><img src="{d['img']}" alt="" fetchpriority="high"><div class="hi"><div class="no">{d['no']} / 03 · {t['dirs']}</div><h1>{d['name']}</h1><p>{d['desc'][k]}</p><span class="sl">{d['slogan']}</span></div></section>
<main>
  <h2 class="rv">{t['what']}</h2>
  <ul class="subs">{subs}</ul>
  {sites}
  {'' if not d['works'] else '<h2 class="rv">' + t['works'] + '</h2>' + works}
  <h2 class="rv">{t['steps']}</h2>
  <ol class="steps">{steps}</ol>
  <div class="cta rv"><div><b>{t['cta']}</b><span>{t['ctas']}</span></div><a href="{L['pre']}/contact/">{t['contact']} ↗</a></div>
  <h2 class="rv">{t['other']}</h2>
  <div class="ot">{others}</div>
  <footer class="ft"><span>MAKER.MEDIAX · {d['name']}</span><span>© 2026 Romko Tsubera</span></footer>
</main>
<script>{{const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('on');io.unobserve(e.target)}}}}),{{threshold:.12}});document.querySelectorAll('.rv').forEach((el,i)=>{{el.style.transitionDelay=(i%4)*60+'ms';io.observe(el)}});}}</script>
<script defer src="https://mmx-panel.tsuberaromko.workers.dev/t.js" data-site="mmx"></script>
</body>
</html>
'''
for d in D:
    if d['slug'] in ('visual-production', 'branding-marketing'): continue  # свій дизайн: tools/visual_page.py, tools/brand_page.py
    for k, L in LG.items():
        p = os.path.join(BASE, L['pre'].lstrip('/'), d['slug']); os.makedirs(p, exist_ok=True)
        open(os.path.join(p, 'index.html'), 'w').write(page(d, k))
# homepage block
HOME = {'ua': 'works/index.html', 'en': 'en/works/index.html', 'cz': 'cz/works/index.html'}
CSS = '\n.svc a.r{text-decoration:none;color:inherit}.svc .nm p{margin:10px 0 0;color:var(--mute);font-size:15px;max-width:42ch;line-height:1.5}.svc .r .tags{grid-column:auto;display:flex;flex-wrap:wrap;gap:6px;align-content:center}.svc .tags span{padding:5px 10px;border:1px solid var(--line);border-radius:99px;font-size:12px;line-height:1.3;white-space:nowrap}.svc li:hover .tags span{border-color:rgba(241,238,232,.35)}@media(max-width:900px){.svc .r .tags{grid-column:2/3}}\n'
for k, f in HOME.items():
    fp = os.path.join(BASE, f); h = open(fp).read()
    items = ''
    for i, d in enumerate(D):
        n = i + 1
        tags = ''.join(f'<span>{s}</span>' for s, _ in d['subs'])
        items += f'      <li data-img="/{d["hov"]}" data-kh="services.xi{n}"><a class="r" href="{LG[k]["pre"]}/{d["slug"]}/" data-ext><span class="mono" data-k="services.xn{n}">{d["no"]}</span><div class="nm"><h3 data-k="services.xt{n}">{d["name"]}</h3><p data-k="services.xd{n}">{d["desc"][k]}</p></div><span class="it tags" data-kl="services.xl{n}" data-klt="span">{tags}</span>{ARR}</a></li>\n'
    h = re.sub(r'(<ul class="svc">\n)(.*?)(    </ul>)', lambda m: m.group(1) + items + m.group(3), h, count=1, flags=re.S)
    if '.svc a.r{' not in h: h = h.replace('.svc li{border-bottom:1px solid var(--line)}', '.svc li{border-bottom:1px solid var(--line)}' + CSS, 1)
    open(fp, 'w').write(h)
print('ok')

import sys; sys.path.insert(0, os.path.dirname(__file__)); import visual_page, brand_page; visual_page.build(); brand_page.build()
