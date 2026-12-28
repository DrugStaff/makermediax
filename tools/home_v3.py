# Нова головна (v3: неон + 3D) у трьох мовах. Шаблон: tools/home_v3.html (UA-тексти).
# Старий головний з кейсами тепер живе на /works/ (портфоліо).
import os, json, re
BASE = os.path.join(os.path.dirname(__file__), '..', 'public')
SITE = 'https://mmediax.space'
LG = {'ua': dict(html='uk', pre='', loc='uk_UA'), 'en': dict(html='en', pre='/en', loc='en_US'), 'cz': dict(html='cs', pre='/cz', loc='cs_CZ')}
SEO = {
 'ua': ('Romko Tsubera — MAKER.MEDIAX · фото, відео, сайти, брендинг', 'Креативний продакшн у Чехії та Німеччині: фото й відео, сайти й цифрові системи, брендинг і маркетинг. Від першого кадру до готового бренду.'),
 'en': ('Romko Tsubera — MAKER.MEDIAX · photo, video, websites, branding', 'Creative production in Czechia and Germany: photo and video, websites and digital systems, branding and marketing. From the first frame to a finished brand.'),
 'cz': ('Romko Tsubera — MAKER.MEDIAX · foto, video, weby, branding', 'Kreativní produkce v Česku a Německu: foto a video, weby a digitální systémy, branding a marketing. Od prvního záběru po hotovou značku.'),
}
SAME_AS = ['https://instagram.com/maker.mediax', 'https://www.instagram.com/rmtsubera', 'https://www.tiktok.com/@rmtsubera', 'https://t.me/makermediaa', 'https://soundcloud.com/roma-czubera']
# (UA, EN, CZ) — довші фрази першими
TR = [
 ('Почав знімати в 16. Сьогодні — фото, відео, сайти й бренди для бізнесу та артистів. А ще я DJ NOREN.', 'Started shooting at 16. Today — photo, video, websites and brands for businesses and artists. And I am DJ NOREN too.', 'Fotit jsem začal v 16. Dnes — foto, video, weby a značky pro firmy i umělce. A taky jsem DJ NOREN.'),
 ('Роблю все під ключ — від першого кадру до готового бренду.', 'I do it all turnkey — from the first frame to a finished brand.', 'Dělám vše na klíč — od prvního záběru po hotovou značku.'),
 ('Реальна фотографія в основі, графіка й AI як інструмент.', 'Real photography at the core, graphics and AI as tools.', 'Základem je skutečná fotografie, grafika a AI jsou nástroje.'),
 ('Напиши пару слів про задачу — відповім сьогодні.', 'Write a few words about your task — I’ll reply today.', 'Napiš pár slov o zadání — odpovím ještě dnes.'),
 ('Сайти й системи, що працюють на тебе 24/7.', 'Websites and systems that work for you 24/7.', 'Weby a systémy, které pro tebe pracují 24/7.'),
 ('Бренд, який впізнають з першого погляду.', 'A brand people recognise at first glance.', 'Značka, kterou lidé poznají na první pohled.'),
 ('Фото й відео, які хочеться дивитись ще.', 'Photo and video people want to watch again.', 'Foto a video, na které se chce dívat znovu.'),
 ('Фото, відео, сайти<span class="l2 grad">і бренди, які помічають</span>', 'Photo, video, websites<span class="l2 grad">and brands that get noticed</span>', 'Foto, video, weby<span class="l2 grad">a značky, kterých si všimnou</span>'),
 ('креативний продакшн · CZ · DE', 'creative production · CZ · DE', 'kreativní produkce · CZ · DE'),
 ('Не просто картинка.<br><span class="m">Емоція,</span> <span class="grad">яка продає.</span>', 'Not just a picture.<br><span class="m">An emotion</span> <span class="grad">that sells.</span>', 'Ne jen obrázek.<br><span class="m">Emoce,</span> <span class="grad">která prodává.</span>'),
 ('<h2>Обери, що<br><span class="glitch">тобі потрібно</span></h2>', '<h2>Choose what<br><span class="glitch">you need</span></h2>', '<h2>Vyber, co<br><span class="glitch">potřebuješ</span></h2>'),
 ('<h2>Свіже з <span class="grad">продакшну</span></h2>', '<h2>Fresh from <span class="grad">production</span></h2>', '<h2>Čerstvě z <span class="grad">produkce</span></h2>'),
 ('Давай<br><span class="grad">зробимо це</span>', 'Let’s<br><span class="grad">make it happen</span>', 'Pojďme<br><span class="grad">to udělat</span>'),
 ('<span class="grad">засновник MAKER.MEDIAX</span>', '<span class="grad">founder of MAKER.MEDIAX</span>', '<span class="grad">zakladatel MAKER.MEDIAX</span>'),
 ('Обрати напрям', 'Choose a direction', 'Vybrat směr'),
 ('Дивитись роботи', 'See the work', 'Ukázat práce'),
 ('Відкрити напрям', 'Open direction', 'Otevřít směr'),
 ('НАПРЯМ 0', 'DIRECTION 0', 'SMĚR 0'),
 ('<li>Концерти й артисти</li>', '<li>Concerts & artists</li>', '<li>Koncerty a umělci</li>'),
 ('<b>Концерти й артисти</b>', '<b>Concerts & artists</b>', '<b>Koncerty a umělci</b>'),
 ('<li>Фото</li>', '<li>Photo</li>', '<li>Foto</li>'), ('<li>Відео</li>', '<li>Video</li>', '<li>Video</li>'), ('<li>Монтаж</li>', '<li>Editing</li>', '<li>Střih</li>'),
 ('<li>Сайти</li>', '<li>Websites</li>', '<li>Weby</li>'), ('<li>Платформи</li>', '<li>Platforms</li>', '<li>Platformy</li>'), ('<li>AI-рішення</li>', '<li>AI solutions</li>', '<li>AI řešení</li>'),
 ('<li>Айдентика</li>', '<li>Identity</li>', '<li>Identita</li>'), ('<li>Дизайн</li>', '<li>Design</li>', '<li>Design</li>'), ('<li>Реклама</li>', '<li>Advertising</li>', '<li>Reklama</li>'), ('<li>Пакування</li>', '<li>Packaging</li>', '<li>Obaly</li>'),
 ('ELYAPLUGG · промо', 'ELYAPLUGG · promo', 'ELYAPLUGG · promo'),
 ('Сайт Lesní Údolí', 'Lesní Údolí website', 'Web Lesní Údolí'),
 ('Forkozado · айдентика', 'Forkozado · identity', 'Forkozado · identita'),
 ('<b>Весілля</b>', '<b>Weddings</b>', '<b>Svatby</b>'), ('alt="Весілля"', 'alt="Wedding"', 'alt="Svatba"'),
 ('Портрет · fashion', 'Portrait · fashion', 'Portrét · fashion'),
 ('alt="Нічний портрет"', 'alt="Night portrait"', 'alt="Noční portrét"'),
 ('alt="Концерт UGLYSTEPHAN"', 'alt="UGLYSTEPHAN concert"', 'alt="Koncert UGLYSTEPHAN"'),
 ('Romko Tsubera за пультом', 'Romko Tsubera behind the decks', 'Romko Tsubera za pultem'),
 ('Бейдж Romko Tsubera', 'Romko Tsubera badge', 'Odznak Romko Tsubera'),
 ('<i>→</i>Усі роботи', '<i>→</i>All work', '<i>→</i>Všechny práce'),
 ('Усі контакти', 'All contacts', 'Všechny kontakty'),
 ('років у фото', 'years in photo', 'let ve fotce'),
 ('<span>напрями</span>', '<span>directions</span>', '<span>směry</span>'),
 ('проєктів', 'projects', 'projektů'),
 ('"що я роблю"', '"what I do"', '"co dělám"'), ('>що я роблю<', '>what I do<', '>co dělám<'),
 ('>мій підхід<', '>my approach<', '>můj přístup<'),
 ('>роботи<', '>work<', '>práce<'),
 ('Є ідея?', 'Got an idea?', 'Máš nápad?'),
 ('>Напрями<', '>Directions<', '>Směry<'), ('>Роботи<', '>Work<', '>Práce<'), ('>Про мене<', '>About<', '>O mně<'), ('>Портфоліо<', '>Portfolio<', '>Portfolio<'),
 ('>Написати<', '>Write me<', '>Napsat<'), ('>Контакти<', '>Contacts<', '>Kontakt<'),
 ('ЕМОЦІЯ', 'EMOTION', 'EMOCE'),
]

def head(k):
    L = LG[k]; title, desc = SEO[k]; url = f"{SITE}{L['pre']}/"
    alt = ''.join(f'<link rel="alternate" hreflang="{LG[x]["html"]}" href="{SITE}{LG[x]["pre"]}/">' for x in LG) + f'<link rel="alternate" hreflang="x-default" href="{SITE}/">'
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebSite', '@id': SITE + '/#website', 'url': SITE + '/', 'name': 'MAKER.MEDIAX', 'inLanguage': L['html'], 'publisher': {'@id': SITE + '/#studio'}},
        {'@type': 'WebPage', '@id': url + '#page', 'url': url, 'name': title, 'description': desc, 'inLanguage': L['html'], 'isPartOf': {'@id': SITE + '/#website'}, 'about': {'@id': SITE + '/#romko'}},
        {'@type': 'Person', '@id': SITE + '/#romko', 'name': 'Romko Tsubera', 'alternateName': 'DJ NOREN', 'jobTitle': 'Founder, Creative Director, Visual Artist', 'url': SITE + '/', 'sameAs': SAME_AS, 'worksFor': {'@id': SITE + '/#studio'}},
        {'@type': 'ProfessionalService', '@id': SITE + '/#studio', 'name': 'MAKER.MEDIAX', 'url': SITE + '/', 'logo': SITE + '/img/icon-512.png', 'image': SITE + '/img/og-mmediax.jpg', 'description': desc, 'founder': {'@id': SITE + '/#romko'}, 'areaServed': ['CZ', 'DE'], 'telephone': '+420728604363', 'sameAs': SAME_AS}]}
    return f'''<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">{alt}
<meta name="robots" content="index, follow, max-image-preview:large"><meta name="author" content="Romko Tsubera"><meta name="theme-color" content="#1A1233">
<meta property="og:type" content="website"><meta property="og:site_name" content="MAKER.MEDIAX"><meta property="og:url" content="{url}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:locale" content="{L['loc']}"><meta property="og:image" content="{SITE}/img/og-mmediax.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{SITE}/img/og-mmediax.jpg">
<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'''

def build():
    tpl = open(os.path.join(os.path.dirname(__file__), 'home_v3.html'), encoding='utf-8').read()
    for i, k in enumerate(['ua', 'en', 'cz']):
        L = LG[k]; s = tpl
        w = open(os.path.join(BASE, L['pre'].strip('/'), 'works', 'index.html'), encoding='utf-8').read()
        def g(key):
            m = re.search(r'<(\w+)[^>]*data-k="%s"[^>]*>(.*?)</\1>' % re.escape(key), w, re.S); return m.group(2).strip()
        roles = re.search(r'data-kl="top.l1">(.*?)</span>', w, re.S).group(1)
        role_i = re.search(r'<div class="roles"[^>]*><span>(.*?)</span>', w).group(1)
        rep = {'{ROLE_I}': role_i, '{ROLES}': roles, '{ABOUT_LAB}': g('about.t1'), '{STATEMENT}': g('about.t2'),
               '{SIG}': re.search(r'data-k="about.t3">(.*?)</span></div>', w, re.S).group(1),
               '{T4}': g('about.t4'), '{T5}': g('about.t5'), '{T12}': g('about.t12'), '{T6}': g('about.t6'), '{T7}': g('about.t7'),
               '{MX_LEAD}': g('c-mx.t3'), '{MX_QUOTE}': g('c-mx.t8'), '{FAN_HINT}': g('c-mx.t10')}
        for a2, b2 in rep.items(): s = s.replace(a2, b2)
        if k != 'ua':
            for row in TR:
                if row[0] not in s: print("  (no match)", k, row[0][:40])
                s = s.replace(row[0], row[i])
        langs = ''.join(f'<a href="{LG[x]["pre"]}/" hreflang="{LG[x]["html"]}"{" class=on" if x == k else ""}>{ {"ua":"UA","en":"EN","cz":"CZ"}[x]}</a>' for x in LG)
        s = s.replace('{HEAD}', head(k)).replace('{HTML}', L['html']).replace('{PRE}', L['pre']).replace('{LANGS}', langs)
        d = os.path.join(BASE, L['pre'].strip('/')); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)
    print('home v3 ok')

if __name__ == '__main__':
    build()
