# Окремий street/graffiti дизайн сторінки BRANDING & MARKETING (UA/EN/CZ).
# Референс: TIME FOR ART — темна стіна, графіті-теги, рвані краї, нахилені фото, «шоурум».
import os, json, random
BASE = os.path.join(os.path.dirname(__file__), '..', 'public')
SITE = 'https://mmediax.space'
SLUG = 'branding-marketing'
LG = {'ua': dict(html='uk', pre='', home='/'), 'en': dict(html='en', pre='/en', home='/en/'), 'cz': dict(html='cs', pre='/cz', home='/cz/')}

SUBS = [
 ('Brand Identity', '/img/fork-cover.jpg', dict(ua='Логотип, кольори, шрифти й правила — система, яку впізнають.', en='Logo, colours, typefaces and rules — a system people recognise.', cz='Logo, barvy, písma a pravidla — systém, který lidé poznají.')),
 ('Graphic Design', '/img/lu-poster-winter.jpg', dict(ua='Поліграфія, банери, прайси, вітрини, наліпки й дизайн для соцмереж.', en='Print, banners, price lists, shop windows, stickers and social design.', cz='Tiskoviny, bannery, ceníky, výlohy, samolepky a grafika pro sociální sítě.')),
 ('Marketing Strategy', '/img/lu-social-cover.jpg', dict(ua='Позиціонування, контент-план і канали, через які бренд знаходить клієнтів.', en='Positioning, content plan and the channels where a brand finds its clients.', cz='Positioning, obsahový plán a kanály, přes které značka najde zákazníky.')),
 ('Advertising', '/img/stories-ny.jpg', dict(ua='Рекламні кампанії й креативи для Instagram, TikTok і Meta.', en='Ad campaigns and creatives for Instagram, TikTok and Meta.', cz='Reklamní kampaně a kreativy pro Instagram, TikTok a Meta.')),
 ('Packaging Design', '/img/lu-label-med.jpg', dict(ua='Етикетки й упаковка, які виділяються на полиці.', en='Labels and packaging that stand out on the shelf.', cz='Etikety a obaly, které vyniknou v regálu.')),
 ('Art Direction', '/img/mariia-visual.jpg', dict(ua='Візуальна концепція зйомок і кампаній — від мудборду до фінального кадру.', en='Visual concept for shoots and campaigns — from moodboard to final frame.', cz='Vizuální koncept focení a kampaní — od moodboardu po finální záběr.')),
]
# (case id, image, vertical label, name, sub)
WORKS = [
 ('c-lesni', '/img/lu-product-trio.jpg', dict(ua='Пакування', en='Packaging', cz='Obaly'), 'Lesní Údolí', dict(ua='3 етикетки · вітрини · ваучер', en='3 labels · windows · voucher', cz='3 etikety · výlohy · voucher')),
 ('c-beauty', '/img/asiya-concept.jpg', dict(ua='Beauty', en='Beauty', cz='Beauty'), 'Beauty IDs', dict(ua='4 салони · лого · прайси', en='4 salons · logos · price lists', cz='4 salony · loga · ceníky')),
 ('c-fork', '/img/fork-folder.jpg', dict(ua='Айдентика', en='Identity', cz='Identita'), 'Forkozado Work', dict(ua='знак · папка А4 · сторіз', en='mark · A4 folder · stories', cz='značka · složka A4 · stories')),
 ('c-mx', '/img/mx-price-main.jpg', dict(ua='Свій бренд', en='Own brand', cz='Vlastní značka'), 'MAKER.MEDIAX', dict(ua='знак MX · прайси 2026', en='MX mark · 2026 price lists', cz='značka MX · ceníky 2026')),
 ('c-promo', '/img/deni-valentine.jpg', dict(ua='Промо', en='Promo', cz='Promo'), 'HoReCa', dict(ua='акції · наліпки · ваучери', en='promos · stickers · vouchers', cz='akce · samolepky · vouchery')),
]
LOGOS = [('mx-logo.png', 'Maker.MediaX', 'dk'), ('lu-logo-white.png', 'Lesní Údolí', 'gr'), ('asiya-logo.jpg', 'Asiya Pink Studio', ''), ('logo-fork.jpg', 'Forkozado Work', 'dk wide'),
         ('stay-logo.jpg', 'Stay Beauty Studio', ''), ('logo-vassago.jpg', 'Vassago', ''), ('mariia-logo.jpg', 'Mariiassmakeup', ''), ('rm-mark.png', 'RM / Maker.RM', 'dk wide'), ('olami.jpg', 'Olami studio', 'wide')]
HERO_CARDS = [('c-lesni', '/img/lu-product-trio.jpg', 'tl'), ('c-fork', '/img/fork-folder.jpg', 'bl'), ('c-beauty', '/img/asiya-concept.jpg', 'tr'), ('c-mx', '/img/mx-price-main.jpg', 'br')]
CONTACTS = [('Telegram', 'https://t.me/makermediaa', '@makermediaa'), ('WhatsApp', 'https://wa.me/420728604363', '+420 728 604 363'), ('Instagram', 'https://instagram.com/maker.mediax', '@maker.mediax')]

T = {
 'ua': dict(title='Branding & Marketing — айдентика, дизайн, реклама | Romko Tsubera · MAKER.MEDIAX',
   desc='Брендинг і маркетинг: логотипи та айдентика, графічний дизайн, упаковка, рекламні кампанії й арт-дирекшн. Чехія та Німеччина.',
   back='← На головну', cta_top='Написати', dir='Напрям 03',
   hl='Бренди, які впізнають з першого погляду. Логотип, айдентика, упаковка й реклама — одна візуальна мова для всього.',
   hr='Від курорту в лісі до салонів краси й кадрової агенції: знаки, носії й кампанії для реального бізнесу в Чехії та Німеччині.',
   cards=dict(tl='Пакування', bl='Айдентика', tr='Beauty', br='Прайси'),
   uni=('Не просто', 'логотип'), uni_s='Система, яку пам’ятають',
   uni_p1='Створення брендів, візуальної ідентичності та маркетингової комунікації. Логотип, кольори, шрифти, носії, упаковка й реклама звучать як одне ціле.',
   uni_p2='Працюю на стику дизайну й маркетингу: спершу розбираюсь, хто клієнт і де він дивиться, потім роблю візуал, який працює щодня — на полиці, у вітрині й у стрічці.',
   more='Дивитись роботи', inc='Що входить', inc_s='шість інструментів',
   show='Роботи', show_p='Реальні проєкти для клієнтів і власного бренду. Натисни на картку — відкриється кейс на головній.', all='Усі кейси', view='Кейс',
   logos='Логотипи', logos_p='Знаки для власного бренду й клієнтів: курорт у лісі, салони краси, візажистка, кадрова агенція.', logos_a='Logofolio',
   stats=[('9', 'знаків у логофоліо'), ('4', 'beauty-салони'), ('3', 'етикетки Lesní Údolí'), ('2', 'мови прайсів')],
   steps_h='Як працюємо', steps=[('Бриф і ціль', 'Хто клієнт, що продаємо, де бренд має звучати.'), ('Стратегія', 'Позиціонування, тон і канали.'), ('Айдентика', 'Знак, кольори, шрифти й носії.'), ('Запуск', 'Друк, соцмережі й реклама.')],
   ct='Зв’язатися', ct_p='Розкажи про свій бренд — запропоную концепцію і план запуску.', brief='Заповнити бриф', allc='Усі контакти', phone='Телефон',
   other='Інші напрями', menu='Меню'),
 'en': dict(title='Branding & Marketing — identity, design, advertising | Romko Tsubera · MAKER.MEDIAX',
   desc='Branding and marketing: logos and identity, graphic design, packaging, ad campaigns and art direction. Czechia and Germany.',
   back='← Home', cta_top='Get in touch', dir='Direction 03',
   hl='Brands people recognise at first glance. Logo, identity, packaging and ads — one visual language for everything.',
   hr='From a forest resort to beauty salons and a staffing agency: marks, collateral and campaigns for real businesses in Czechia and Germany.',
   cards=dict(tl='Packaging', bl='Identity', tr='Beauty', br='Price lists'),
   uni=('Not just', 'a logo'), uni_s='A system people remember',
   uni_p1='Building brands, visual identity and marketing communication. Logo, colours, typefaces, collateral, packaging and ads all sound like one voice.',
   uni_p2='I work where design meets marketing: first I find out who the client is and where they look, then I make visuals that work every day — on the shelf, in the window and in the feed.',
   more='See the work', inc='What’s included', inc_s='six tools',
   show='Work', show_p='Real projects for clients and my own brand. Tap a card to open the case on the home page.', all='All cases', view='Case',
   logos='Logos', logos_p='Marks for my own brand and for clients: a forest resort, beauty salons, a make-up artist, a staffing agency.', logos_a='Logofolio',
   stats=[('9', 'marks in the logofolio'), ('4', 'beauty salons'), ('3', 'Lesní Údolí labels'), ('2', 'price-list languages')],
   steps_h='How we work', steps=[('Brief & goal', 'Who the client is, what we sell, where the brand should be heard.'), ('Strategy', 'Positioning, tone and channels.'), ('Identity', 'Mark, colours, type and collateral.'), ('Launch', 'Print, social media and ads.')],
   ct='Get in touch', ct_p='Tell me about your brand — I’ll suggest a concept and a launch plan.', brief='Fill in the brief', allc='All contacts', phone='Phone',
   other='Other directions', menu='Menu'),
 'cz': dict(title='Branding & Marketing — identita, design, reklama | Romko Tsubera · MAKER.MEDIAX',
   desc='Branding a marketing: loga a identita, grafický design, obaly, reklamní kampaně a art direction. Česko a Německo.',
   back='← Domů', cta_top='Napsat', dir='Směr 03',
   hl='Značky, které lidé poznají na první pohled. Logo, identita, obaly a reklama — jeden vizuální jazyk pro všechno.',
   hr='Od resortu v lese po kosmetické salony a personální agenturu: značky, tiskoviny a kampaně pro skutečné firmy v Česku a Německu.',
   cards=dict(tl='Obaly', bl='Identita', tr='Beauty', br='Ceníky'),
   uni=('Ne jen', 'logo'), uni_s='Systém, který si lidé pamatují',
   uni_p1='Tvorba značek, vizuální identity a marketingové komunikace. Logo, barvy, písma, tiskoviny, obaly i reklama znějí jako jeden hlas.',
   uni_p2='Pracuji na pomezí designu a marketingu: nejdřív zjistím, kdo je zákazník a kam se dívá, pak tvořím vizuál, který funguje každý den — v regálu, ve výloze i ve feedu.',
   more='Ukázat práce', inc='Co zahrnuje', inc_s='šest nástrojů',
   show='Práce', show_p='Skutečné projekty pro klienty i pro vlastní značku. Klepni na kartu a otevře se případová studie na hlavní stránce.', all='Všechny případy', view='Případ',
   logos='Loga', logos_p='Značky pro vlastní brand i klienty: resort v lese, kosmetické salony, vizážistka, personální agentura.', logos_a='Logofolio',
   stats=[('9', 'značek v logofoliu'), ('4', 'beauty salony'), ('3', 'etikety Lesní Údolí'), ('2', 'jazyky ceníků')],
   steps_h='Jak pracujeme', steps=[('Brief a cíl', 'Kdo je zákazník, co prodáváme, kde má značka znít.'), ('Strategie', 'Positioning, tón a kanály.'), ('Identita', 'Značka, barvy, písma a tiskoviny.'), ('Spuštění', 'Tisk, sociální sítě a reklama.')],
   ct='Kontakt', ct_p='Napiš mi o své značce — navrhnu koncept a plán spuštění.', brief='Vyplnit brief', allc='Všechny kontakty', phone='Telefon',
   other='Další směry', menu='Menu'),
}
OTHERS = [('visual-production', '01', 'Visual Production'), ('digital-development', '02', 'Digital Development')]

def tear(seed, cls, fill):
    r = random.Random(seed); x = 0; pts = []
    while x < 1000:
        pts.append(f'{x:.0f},{r.uniform(4, 26):.1f}'); x += r.uniform(9, 26)
    pts.append('1000,14')
    d = 'M0,40 L0,16 L' + ' L'.join(pts) + ' L1000,40 Z'
    r2 = random.Random(seed + 7); x = 0; p2 = []
    while x < 1000:
        p2.append(f'{x:.0f},{r2.uniform(0, 18):.1f}'); x += r2.uniform(12, 34)
    p2.append('1000,8')
    d2 = 'M0,40 L0,10 L' + ' L'.join(p2) + ' L1000,40 Z'
    return f'<svg class="tear {cls}" viewBox="0 0 1000 40" preserveAspectRatio="none" aria-hidden="true"><path d="{d2}" fill="#d8d4cc"/><path d="{d}" fill="{fill}"/></svg>'

HEX = '<svg class="hx" viewBox="0 0 44 48" aria-hidden="true"><path class="h" d="M22 2 L41 13 V35 L22 46 L3 35 V13 Z"/><path class="a" d="M15 24 H29 M24 18 L30 24 L24 30"/></svg>'
ICON = {
 'Telegram': '<path d="M21 4 3 11l6 2 2 6 3-4 5 4 2-15Zm-12 9 9-6-7 8" />',
 'WhatsApp': '<path d="M4 20l1.3-4A8 8 0 1 1 8 18.7L4 20Z"/><path d="M9 9c0 3 3 6 6 6l1-1.5-2-1-1 1c-1-.5-2-1.5-2.5-2.5l1-1-1-2Z"/>',
 'Instagram': '<rect x="4" y="4" width="16" height="16" rx="5"/><circle cx="12" cy="12" r="3.6"/><circle cx="17" cy="7" r=".6"/>',
}

CSS = r'''
:root{--wall:#0E0E0F;--ink:#F2F0EA;--mute:rgba(242,240,234,.58);--line:rgba(242,240,234,.14);--acid:#C6FF3D;--acid2:#A8E21C;--D:'Unbounded','Arial Black',sans-serif;--M:'JetBrains Mono',ui-monospace,monospace;--B:'Manrope','Helvetica Neue',Arial,sans-serif;--TAG:'Sedgwick Ave Display','Permanent Marker',cursive;--gut:clamp(16px,4vw,60px);color-scheme:dark}
*{box-sizing:border-box;min-width:0}html,body{overflow-x:clip}
body{margin:0;background:var(--wall);color:var(--ink);font:15px/1.6 var(--B);-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}button{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer}
img{display:block;max-width:100%}
:focus-visible{outline:2px solid var(--acid);outline-offset:3px}
::selection{background:var(--acid);color:#000}
.wall{position:relative;background-color:var(--wall);background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='240'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .09 0'/%3E%3C/filter%3E%3Crect width='240' height='240' filter='url(%23n)'/%3E%3C/svg%3E"),radial-gradient(120% 80% at 20% 10%,#1d1d20 0%,transparent 60%),radial-gradient(90% 70% at 90% 80%,#19191c 0%,transparent 60%)}
.mono{font:500 11px/1.7 var(--M);letter-spacing:.06em;text-transform:uppercase;color:var(--mute);text-align:justify;hyphens:auto}
.tag{font-family:var(--TAG);font-weight:400;letter-spacing:0;text-transform:none;line-height:.82}
.ac{color:var(--acid)}
.rv{opacity:0;transform:translateY(34px);transition:opacity 1s cubic-bezier(.16,1,.3,1),transform 1s cubic-bezier(.16,1,.3,1)}.rv.on{opacity:1;transform:none}
.hx{width:44px;height:48px;flex:none;overflow:visible}.hx .h{fill:none;stroke:var(--acid);stroke-width:1.6;transition:fill .35s}.hx .a{fill:none;stroke:var(--acid);stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;transition:stroke .35s,transform .35s}
a:hover .hx .h,button:hover .hx .h{fill:var(--acid)}a:hover .hx .a,button:hover .hx .a{stroke:#000;transform:translateX(2px)}
.hb{display:inline-flex;align-items:center;gap:14px;font:600 12px var(--M);letter-spacing:.14em;text-transform:uppercase}
.tear{position:absolute;left:0;width:100%;height:clamp(18px,3vw,38px);z-index:3;pointer-events:none}
.tear.t{top:-1px;transform:translateY(-99%)}.tear.b{bottom:-1px;transform:translateY(99%) scaleY(-1)}

/* top bar */
.top{position:fixed;inset:0 0 auto;z-index:60;display:flex;align-items:center;gap:18px;padding:14px var(--gut);background:linear-gradient(#0E0E0Fee,#0E0E0F00)}
.brand{font:800 13px var(--D);letter-spacing:.04em;display:flex;flex-direction:column;line-height:1.15}.brand small{font:500 9px var(--M);letter-spacing:.3em;color:var(--acid)}
.lg{display:flex;gap:2px;margin-left:auto;border:1px solid var(--line);border-radius:99px;padding:3px}
.lg a{font:600 10.5px var(--M);letter-spacing:.12em;padding:7px 10px;border-radius:99px;color:var(--mute)}.lg a.on{background:var(--acid);color:#000}
.tb{display:flex;gap:8px}.tb a{font:600 11px var(--M);letter-spacing:.12em;text-transform:uppercase;padding:10px 16px;border-radius:99px;background:var(--acid);color:#000}.tb a.gh{background:none;color:var(--ink);border:1px solid var(--line)}

/* hero */
.hero{min-height:100svh;padding:96px var(--gut) 70px;display:grid;grid-template-columns:1fr minmax(0,1.5fr) 1fr;grid-template-rows:auto 1fr auto;gap:18px 28px;overflow:hidden}
.hero .ttl{grid-column:1/-1;margin:0;text-align:center;font:800 clamp(28px,5.5vw,96px)/.9 var(--D);letter-spacing:-.02em;text-transform:uppercase;color:transparent;-webkit-text-stroke:1.4px rgba(242,240,234,.85);white-space:nowrap}
.hero .ttl b{color:var(--acid);-webkit-text-stroke:0;font-weight:800}
.hero .dir{grid-column:1/-1;display:flex;justify-content:space-between;font:600 10.5px var(--M);letter-spacing:.24em;color:var(--mute);text-transform:uppercase;margin-top:-4px}
.hero .dir i{font-style:normal;color:var(--acid)}
.stage{grid-column:2;grid-row:2/4;position:relative;display:grid;place-items:center;min-height:min(70vh,640px)}
.stage .sg{position:absolute;inset:-6% -18%;display:grid;place-items:center;text-align:center;font-size:clamp(84px,14vw,230px);color:var(--acid);transform:rotate(-9deg);text-shadow:0 0 34px rgba(198,255,61,.45),0 0 90px rgba(198,255,61,.25);pointer-events:none}
.stage .sg span{display:block;clip-path:inset(0 100% 0 0);animation:spray 1.6s cubic-bezier(.65,0,.35,1) forwards}
.stage .sg span+span{animation-delay:.55s;margin-left:.6em}
.stage .sg span{white-space:nowrap}@media (min-width:901px){.stage .sg{font-size:clamp(84px,11vw,190px)}.stage .sg span:first-child{margin:0 0 .62em -.4em}}
@keyframes spray{to{clip-path:inset(0 -10% 0 -10%)}}
.stage .drip{position:absolute;width:4px;border-radius:0 0 4px 4px;background:linear-gradient(var(--acid),rgba(198,255,61,.2));top:58%;height:0;animation:drip 2.8s 1.8s ease-in forwards;filter:drop-shadow(0 0 6px rgba(198,255,61,.6))}
@keyframes drip{to{height:var(--h)}}
.stage .mx{position:relative;z-index:2;width:min(56%,380px);aspect-ratio:1;filter:drop-shadow(0 30px 50px rgba(0,0,0,.75)) drop-shadow(0 0 2px rgba(255,255,255,.4));animation:float 7s ease-in-out infinite}
.stage .mx img{width:100%;height:100%;object-fit:contain}
.stage .mx::before{content:"";position:absolute;inset:8%;border-radius:50%;background:radial-gradient(circle,rgba(198,255,61,.18),transparent 65%);z-index:-1;filter:blur(20px)}
@keyframes float{50%{transform:translateY(-14px) rotate(2deg)}}
.side{display:flex;flex-direction:column;justify-content:space-between;gap:26px;grid-row:2/4;position:relative;z-index:3}
.side.l{grid-column:1}.side.r{grid-column:3}
.side .mono{max-width:250px}.side.r .mono{margin-left:auto}
.hc{position:relative;display:block;width:min(100%,230px);background:#151517;padding:7px 7px 34px;box-shadow:0 22px 40px -14px rgba(0,0,0,.8);transition:transform .6s cubic-bezier(.16,1,.3,1)}
.hc img{width:100%;aspect-ratio:4/3;object-fit:cover;filter:saturate(.9) contrast(1.05)}
.hc span{position:absolute;left:12px;right:12px;bottom:9px;display:flex;justify-content:space-between;font:600 10px var(--M);letter-spacing:.16em;text-transform:uppercase}
.hc span b{color:var(--acid);font-weight:600}
.hc::before,.hc::after{content:"";position:absolute;width:58px;height:18px;background:rgba(214,206,186,.72);top:-9px;mix-blend-mode:normal}
.hc::before{left:-14px;transform:rotate(-32deg)}.hc::after{right:-14px;transform:rotate(28deg)}
.hc.tl{transform:rotate(-7deg)}.hc.bl{transform:rotate(5deg);margin-left:12%}.hc.tr{transform:rotate(6deg);margin-left:auto}.hc.br{transform:rotate(-5deg);margin-left:auto;margin-right:10%}
.hc:hover{transform:rotate(0) scale(1.04)!important;z-index:5}
.hero .ghost{position:absolute;inset:auto -5% -6% auto;font-size:clamp(120px,22vw,360px);color:transparent;-webkit-text-stroke:1px rgba(242,240,234,.06);transform:rotate(-8deg);pointer-events:none}

/* unique */
.uni{padding:clamp(70px,10vw,140px) var(--gut);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:clamp(30px,5vw,80px);align-items:center;border-top:1px solid var(--line)}
.uni .art{position:relative;min-height:300px;display:grid;place-items:center}
.uni .art .tag{font-size:clamp(90px,13vw,200px);color:transparent;-webkit-text-stroke:2px var(--acid);transform:rotate(-12deg);text-align:center;filter:drop-shadow(0 0 18px rgba(198,255,61,.35))}
.uni .art .tag em{display:block;font-style:normal;margin-left:.8em}
.uni h2{margin:0 0 6px;font:800 clamp(30px,4.6vw,72px)/.95 var(--D);letter-spacing:-.02em;text-transform:uppercase;color:transparent;-webkit-text-stroke:1.2px var(--ink);text-align:right}
.uni h2 b{display:block;color:var(--ink);-webkit-text-stroke:0}
.uni .sub{display:block;text-align:right;font:600 11px var(--M);letter-spacing:.24em;text-transform:uppercase;color:var(--acid);margin-bottom:34px}
.uni .cols{display:grid;grid-template-columns:1fr 1fr;gap:26px}
.uni .cols p{margin:0;font:500 12px/1.75 var(--M);color:var(--mute);text-align:justify;hyphens:auto}
.uni .hb{margin-top:34px;float:right}

/* included: news-style list */
.inc{padding:clamp(60px,8vw,110px) var(--gut);border-top:1px solid var(--line)}
.hd{display:flex;align-items:flex-end;justify-content:space-between;gap:20px;margin-bottom:clamp(26px,4vw,50px)}
.hd h2{margin:0;font:800 clamp(34px,5.6vw,86px)/.9 var(--D);letter-spacing:-.02em;text-transform:uppercase;color:var(--acid)}
.hd small{font:600 11px var(--M);letter-spacing:.22em;text-transform:uppercase;color:var(--mute)}
.ix{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.9fr);gap:clamp(20px,4vw,60px);align-items:start}
.ix ol{list-style:none;margin:0;padding:0;background:#0A0A0B;border:1px solid var(--line)}
.ix li{position:relative;display:grid;grid-template-columns:auto 1fr auto;gap:6px 22px;align-items:center;padding:20px 24px;border-bottom:1px solid var(--line);cursor:pointer;transition:background .35s}
.ix li:last-child{border-bottom:0}
.ix li .n{grid-row:1/3;font:800 clamp(40px,4.6vw,66px)/.9 var(--D);color:transparent;-webkit-text-stroke:1.3px var(--acid);letter-spacing:-.04em;transition:color .35s}
.ix li h3{margin:0;font:700 clamp(15px,1.5vw,21px)/1.15 var(--D);text-transform:uppercase;letter-spacing:.01em}
.ix li p{margin:0;grid-column:2;font:500 12px/1.6 var(--M);color:var(--mute)}
.ix li i{grid-row:1/3;grid-column:3;font-style:normal;font-size:22px;color:var(--acid);transition:transform .35s}
.ix li.on{background:#151517}.ix li.on .n{color:var(--acid)}.ix li.on i{transform:translateX(6px)}
.ix li::before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:var(--acid);transform:scaleY(0);transition:transform .4s}.ix li.on::before{transform:none}
.ix .pv{position:sticky;top:90px;aspect-ratio:4/5;border:1px solid var(--line);overflow:hidden;background:#111;box-shadow:0 0 0 6px #0E0E0F,0 0 0 7px rgba(198,255,61,.35),0 30px 60px -20px rgba(0,0,0,.8)}
.ix .pv img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.06);transition:opacity .6s,transform 1.2s cubic-bezier(.16,1,.3,1)}
.ix .pv img.on{opacity:1;transform:none}
.ix .pv b{position:absolute;left:14px;bottom:12px;z-index:2;font:600 10px var(--M);letter-spacing:.2em;text-transform:uppercase;background:var(--acid);color:#000;padding:6px 9px}

/* showroom (acid) */
.show{position:relative;background:var(--acid);color:#0b0b0b;padding:clamp(70px,9vw,130px) var(--gut) clamp(60px,8vw,110px);margin-top:clamp(30px,4vw,50px)}
.show .top2{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:20px 40px;align-items:start}
.show h2{margin:0;font:800 clamp(34px,5.6vw,86px)/.9 var(--D);letter-spacing:-.02em;text-transform:uppercase}
.show .tag{font-size:clamp(80px,11vw,170px);color:#fff;-webkit-text-stroke:3px #0b0b0b;paint-order:stroke fill;transform:rotate(-10deg) translateY(10px);text-shadow:6px 6px 0 #0b0b0b}
.show .tag em{display:block;font-style:normal;margin-left:.7em}
.show .rt{max-width:300px;justify-self:end;display:flex;flex-direction:column;gap:18px;align-items:flex-end}
.show .rt p{margin:0;font:600 11.5px/1.7 var(--M);text-transform:uppercase;letter-spacing:.04em;text-align:justify;hyphens:auto}
.show .hb{color:#0b0b0b}.show .hx .h,.show .hx .a{stroke:#0b0b0b}.show a:hover .hx .h{fill:#0b0b0b}.show a:hover .hx .a{stroke:var(--acid)}
.show .line{height:2px;background:#0b0b0b;margin:clamp(30px,4vw,50px) 0}
.rack{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(12px,1.6vw,24px)}
.wc{position:relative;display:grid;grid-template-columns:minmax(0,1fr) 46px;background:#0b0b0b;color:var(--ink);height:clamp(340px,32vw,470px);overflow:hidden;transition:transform .5s cubic-bezier(.16,1,.3,1),box-shadow .5s}
.wc .im{position:relative;overflow:hidden}
.wc img{width:100%;height:100%;object-fit:cover;transition:transform 1.2s cubic-bezier(.16,1,.3,1),filter .6s;filter:grayscale(.25) contrast(1.05)}
.wc .vl{writing-mode:vertical-rl;transform:rotate(180deg);display:flex;align-items:center;justify-content:space-between;padding:14px 0;background:#d5ff6e;color:#0b0b0b;border-left:2px solid #0b0b0b}
.wc .vl b{font:800 15px var(--D);text-transform:uppercase;letter-spacing:.04em}
.wc .vl small{font:600 9px var(--M);letter-spacing:.18em;text-transform:uppercase;opacity:.75}
.wc .cap{position:absolute;left:0;right:46px;bottom:0;padding:40px 14px 14px;background:linear-gradient(transparent,rgba(0,0,0,.88))}
.wc .cap b{display:block;font:700 15px/1.15 var(--D);text-transform:uppercase}
.wc .cap span{font:500 10px var(--M);letter-spacing:.08em;color:var(--acid);text-transform:uppercase}
.wc .go{position:absolute;top:12px;left:12px;font:700 10px var(--M);letter-spacing:.16em;text-transform:uppercase;background:var(--acid);color:#000;padding:6px 9px;transform:translateY(-140%);transition:transform .4s}
.wc:hover{transform:translateY(-8px) rotate(-1deg);box-shadow:10px 10px 0 #0b0b0b}.wc:hover img{transform:scale(1.07);filter:none}.wc:hover .go{transform:none}

/* logo wall */
.lw{padding:clamp(80px,10vw,150px) var(--gut) clamp(70px,9vw,130px);overflow:hidden}
.lw .hd .hb{color:var(--ink)}
.lw .desc{max-width:520px;margin:-14px 0 40px}
.stk{display:flex;flex-wrap:wrap;justify-content:center;gap:clamp(14px,2.4vw,34px);padding:10px 0 20px}
.sk{margin:0;position:relative;width:clamp(130px,15vw,210px);aspect-ratio:1;padding:6px;background:#f4f2ec;border-radius:18px;box-shadow:0 18px 30px -12px rgba(0,0,0,.85),0 2px 0 rgba(255,255,255,.4) inset;transform:rotate(var(--r));transition:transform .5s cubic-bezier(.34,1.56,.64,1)}
.sk.wide{width:clamp(200px,24vw,330px);aspect-ratio:1.7}
.sk .in{width:100%;height:100%;border-radius:13px;overflow:hidden;background:#fff;display:grid;place-items:center}
.sk.dk .in{background:#0d0d0f}.sk.gr .in{background:#1c3a2a}
.sk img{width:100%;height:100%;object-fit:cover}.sk.dk img,.sk.gr img{object-fit:contain;padding:12%}
.sk::after{content:"";position:absolute;right:-1px;bottom:-1px;width:34px;height:34px;border-radius:0 0 18px 0;background:linear-gradient(135deg,transparent 48%,#bdb9ae 50%,#e9e6de 70%);opacity:0;transition:opacity .4s}
.sk:hover{transform:rotate(0) scale(1.08);z-index:3}.sk:hover::after{opacity:1}
.sk figcaption{position:absolute;left:50%;bottom:-26px;transform:translateX(-50%);white-space:nowrap;font:600 9.5px var(--M);letter-spacing:.14em;text-transform:uppercase;color:var(--mute);opacity:0;transition:opacity .3s}.sk:hover figcaption{opacity:1}
.sk.rv{transform:rotate(var(--r)) translateY(40px) scale(.9)}.sk.rv.on{transform:rotate(var(--r))}.sk.rv.on:hover{transform:rotate(0) scale(1.08)}
.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--line);margin-top:clamp(40px,6vw,80px)}
.stats div{padding:26px 18px 0 0;border-right:1px solid var(--line)}.stats div:last-child{border-right:0}
.stats b{display:block;font:800 clamp(54px,7vw,110px)/.9 var(--D);color:transparent;-webkit-text-stroke:1.5px var(--acid);letter-spacing:-.04em}
.stats div:first-child b{color:var(--acid)}
.stats span{font:500 11px var(--M);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}

/* steps */
.steps{padding:clamp(60px,8vw,110px) var(--gut);border-top:1px solid var(--line)}
.steps ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;counter-reset:s}
.steps li{position:relative;padding:22px 18px 22px;border:1px dashed rgba(198,255,61,.35);background:#121214}
.steps li span{display:inline-block;font:800 12px var(--M);background:var(--acid);color:#000;padding:4px 8px;margin-bottom:16px}
.steps li b{display:block;font:700 18px/1.15 var(--D);text-transform:uppercase;margin-bottom:8px}
.steps li p{margin:0;font:500 12px/1.6 var(--M);color:var(--mute)}
.steps li:not(:last-child)::after{content:"→";position:absolute;right:-16px;top:50%;transform:translateY(-50%);color:var(--acid);font-size:18px;z-index:2}

/* contact */
.ct{padding:clamp(70px,9vw,130px) var(--gut) 60px;border-top:1px solid var(--line)}
.ct .row{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:clamp(30px,5vw,80px);align-items:end}
.ct .big{display:block;font:800 clamp(26px,3.4vw,50px)/1 var(--D);letter-spacing:-.01em;margin:14px 0 8px}
.ct .big:hover{color:var(--acid)}
.ct .lab{font:600 10.5px var(--M);letter-spacing:.24em;text-transform:uppercase;color:var(--mute)}
.ct p.lead{margin:0 0 26px;font:500 13px/1.7 var(--M);color:var(--mute);max-width:440px}
.soc{display:flex;gap:12px;flex-wrap:wrap;margin-top:22px}
.soc a{position:relative;width:52px;height:56px;display:grid;place-items:center}
.soc a svg.bg{position:absolute;inset:0;width:100%;height:100%}.soc a svg.bg path{fill:none;stroke:var(--acid);stroke-width:1.4;transition:fill .3s}
.soc a svg.ic{position:relative;width:22px;height:22px;fill:none;stroke:var(--ink);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;transition:stroke .3s}
.soc a:hover svg.bg path{fill:var(--acid)}.soc a:hover svg.ic{stroke:#000}
.ct .acts{display:flex;flex-direction:column;align-items:flex-start;gap:20px}
.ct .acts .main{display:inline-flex;align-items:center;gap:16px;background:var(--acid);color:#000;padding:20px 26px;font:800 clamp(14px,1.4vw,18px) var(--D);text-transform:uppercase;clip-path:polygon(14px 0,100% 0,100% calc(100% - 14px),calc(100% - 14px) 100%,0 100%,0 14px);transition:transform .3s}
.ct .acts .main:hover{transform:translateX(6px)}
.oth{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--line);margin-top:clamp(50px,7vw,90px)}
.oth a{display:flex;align-items:center;gap:16px;padding:24px 0}.oth a+a{padding-left:24px;border-left:1px solid var(--line)}
.oth small{font:600 11px var(--M);color:var(--acid)}.oth b{font:700 clamp(14px,1.6vw,22px) var(--D);text-transform:uppercase}.oth i{margin-left:auto;font-style:normal;color:var(--acid);transition:transform .3s}.oth a:hover i{transform:translateX(6px)}
.ft{padding:30px var(--gut) 40px;display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:20px;border-top:1px solid var(--line)}
.ft .tag{font-size:clamp(46px,7vw,96px);color:var(--acid);transform:rotate(-5deg);text-shadow:0 0 24px rgba(198,255,61,.35)}
.ft nav{display:flex;flex-wrap:wrap;gap:6px 18px;font:600 10.5px var(--M);letter-spacing:.16em;text-transform:uppercase;color:var(--mute)}.ft nav a:hover{color:var(--acid)}

@media (max-width:1100px){.rack{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:900px){
 .top{gap:10px}.tb a.gh{display:none}.tb a{padding:9px 13px}.lg a{padding:6px 8px}
 .hero{grid-template-columns:1fr 1fr;grid-template-rows:auto auto auto auto;padding-top:84px;gap:14px}
 .hero .ttl{white-space:normal;font-size:clamp(30px,10.5vw,64px);-webkit-text-stroke:1.1px rgba(242,240,234,.85)}
 .hero .dir{font-size:9px;letter-spacing:.16em}
 .stage{grid-column:1/-1;grid-row:3;min-height:auto;aspect-ratio:1;margin:6px -8px}
 .stage .sg{font-size:clamp(66px,21vw,130px);inset:-4% -8%}
 .side{grid-row:4;gap:20px}.side.l{grid-column:1}.side.r{grid-column:2}
 .side .mono{font-size:9.5px;max-width:none}.side.r .mono{order:3}.side.l .mono{order:3}
 .hc{width:92%}.hc.bl,.hc.br{margin:0 auto 0 4%}.hc.tr{margin-left:auto}
 .uni{grid-template-columns:1fr}.uni .art{min-height:200px;order:-1}.uni h2,.uni .sub{text-align:left}.uni .cols{grid-template-columns:1fr}.uni .hb{float:none}
 .hd{flex-wrap:wrap;align-items:flex-start;gap:12px}
 .ix{grid-template-columns:1fr}.ix .pv{display:none}
 .ix li{padding:18px 16px;gap:4px 16px}.ix li .bgm{display:block}
 .show .top2{grid-template-columns:1fr}.show .rt{justify-self:start;align-items:flex-start;max-width:none}
 .show .tag{order:-1}
 .rack{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 calc(var(--gut)*-1);padding:6px var(--gut) 18px;gap:14px;scrollbar-width:none}.rack::-webkit-scrollbar{display:none}
 .wc{flex:0 0 74vw;height:118vw;max-height:520px;scroll-snap-align:center}
 .stats{grid-template-columns:1fr 1fr}.stats div:nth-child(2){border-right:0}.stats div{padding-bottom:22px}
 .steps ol{grid-template-columns:1fr 1fr}.steps li:not(:last-child)::after{display:none}
 .ct .row{grid-template-columns:1fr}
 .oth{grid-template-columns:1fr}.oth a+a{padding-left:0;border-left:0;border-top:1px solid var(--line)}
}
@media (max-width:420px){.brand{font-size:11.5px}.tb a{font-size:10px}}
.ix li .bgm{display:none;grid-column:1/-1;margin-top:12px;aspect-ratio:16/9;overflow:hidden;border:1px solid var(--line)}
.ix li .bgm img{width:100%;height:100%;object-fit:cover}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.stage .sg span{clip-path:none}.rv{opacity:1;transform:none}}
'''

JS = r'''
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}}),{threshold:.12});$$('.rv').forEach(el=>io.observe(el));
// included list -> preview
const pv=$$('.ix .pv img'),rows=$$('.ix li');
function act(i){rows.forEach((r,j)=>r.classList.toggle('on',i===j));pv.forEach((p,j)=>p.classList.toggle('on',i===j));const b=$('.ix .pv b');if(b&&rows[i])b.textContent=rows[i].dataset.t}
rows.forEach((r,i)=>{r.addEventListener('mouseenter',()=>act(i));r.addEventListener('click',()=>act(i))});act(0);
// count-up
const cio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const b=e.target,n=+b.dataset.n;let t0=null;const st=ts=>{t0??=ts;const k=Math.min(1,(ts-t0)/1100);b.textContent=Math.round(n*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(st)};requestAnimationFrame(st);cio.unobserve(b)}),{threshold:.6});$$('.stats b').forEach(b=>cio.observe(b));
// hero parallax (pointer) + scroll drift
const cards=$$('.hc'),mx=$('.stage .mx');
if(matchMedia('(pointer:fine)').matches&&!matchMedia('(prefers-reduced-motion:reduce)').matches){addEventListener('pointermove',e=>{const x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5;cards.forEach((c,i)=>{const d=(i%2?14:-10);c.style.translate=`${x*d}px ${y*d}px`});if(mx)mx.style.translate=`${x*-18}px ${y*-12}px`},{passive:true})}
const gh=$('.hero .ghost');addEventListener('scroll',()=>{if(gh)gh.style.translate=`0 ${scrollY*.25}px`},{passive:true});
'''

def page(k):
    t, L = T[k], LG[k]
    url = f"{SITE}{L['pre']}/{SLUG}/"
    alt = ''.join(f'<link rel="alternate" hreflang="{LG[x]["html"]}" href="{SITE}{LG[x]["pre"]}/{SLUG}/">' for x in LG) + f'<link rel="alternate" hreflang="x-default" href="{SITE}/{SLUG}/">'
    langs = ''.join(f'<a href="{LG[x]["pre"]}/{SLUG}/" hreflang="{LG[x]["html"]}"{" class=on" if x == k else ""}>{ {"ua":"UA","en":"EN","cz":"CZ"}[x]}</a>' for x in LG)
    H = L['home']
    hc = {pos: f'<a class="hc {pos} rv" href="{H}works/#{cid}"><img src="{img}" alt="{t["cards"][pos]}" loading="eager"><span><b>{t["cards"][pos]}</b>→</span></a>' for cid, img, pos in HERO_CARDS}
    drips = ''.join(f'<i class="drip" style="left:{x}%;--h:{h}px"></i>' for x, h in [(22, 70), (41, 120), (63, 54), (78, 96)])
    rows = ''.join(f'<li class="rv" data-t="{nm}"><span class="n">{i+1:02d}</span><h3>{nm}</h3><p>{d[k]}</p><i>→</i><div class="bgm"><img src="{img}" alt="{nm}" loading="lazy"></div></li>' for i, (nm, img, d) in enumerate(SUBS))
    pvs = ''.join(f'<img src="{img}" alt="" loading="lazy">' for _, img, _ in SUBS)
    rack = ''.join(f'<a class="wc rv" href="{H}works/#{cid}" style="transition-delay:{i*.07:.2f}s"><div class="im"><img src="{img}" alt="{nm}" loading="lazy"><span class="go">{t["view"]} ↗</span><div class="cap"><b>{nm}</b><span>{sub[k]}</span></div></div><div class="vl"><b>{lab[k]}</b><small>MMX {i+1:02d}</small></div></a>' for i, (cid, img, lab, nm, sub) in enumerate(WORKS))
    rnd = random.Random(5)
    stk = ''.join(f'<figure class="sk {c} rv" style="--r:{rnd.uniform(-9, 9):.1f}deg;transition-delay:{i*.06:.2f}s"><div class="in"><img src="/img/{f}" alt="{n}" loading="lazy"></div><figcaption>{n}</figcaption></figure>' for i, (f, n, c) in enumerate(LOGOS))
    stats = ''.join(f'<div class="rv"><b data-n="{n}">{n}</b><span>{s}</span></div>' for n, s in t['stats'])
    steps = ''.join(f'<li class="rv"><span>{i+1:02d}</span><b>{a}</b><p>{b}</p></li>' for i, (a, b) in enumerate(t['steps']))
    hexbg = '<svg class="bg" viewBox="0 0 52 56" aria-hidden="true"><path d="M26 2 L49 15 V41 L26 54 L3 41 V15 Z"/></svg>'
    soc = ''.join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n} {h}">{hexbg}<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICON[n]}</svg></a>' for n, u, h in CONTACTS)
    others = ''.join(f'<a href="{L["pre"]}/{s}/"><small>{n}</small><b>{name}</b><i>→</i></a>' for s, n, name in OTHERS)
    ld = json.dumps({"@context": "https://schema.org", "@type": "Service", "name": "Branding & Marketing", "description": t['desc'], "url": url, "inLanguage": L['html'], "provider": {"@id": SITE + "/#studio"}, "areaServed": ["CZ", "DE"], "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Branding & Marketing", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": nm, "description": d[k]}} for nm, _, d in SUBS]}}, ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="{L['html']}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{url}">{alt}
<meta name="robots" content="index, follow, max-image-preview:large"><meta name="theme-color" content="#0E0E0F">
<meta property="og:type" content="website"><meta property="og:site_name" content="MAKER.MEDIAX"><meta property="og:url" content="{url}"><meta property="og:title" content="{t['title']}"><meta property="og:description" content="{t['desc']}"><meta property="og:image" content="{SITE}/img/og-mmediax.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@400;700;800&family=JetBrains+Mono:wght@500;600;800&family=Manrope:wght@400;500;600&family=Sedgwick+Ave+Display&display=swap" rel="stylesheet">
<link rel="preload" as="image" href="/img/mx-logo.png">
<style>{CSS}</style>
</head>
<body>
<header class="top"><a class="brand" href="{H}">Romko Tsubera<small>MAKER.MEDIAX</small></a><nav class="lg" aria-label="Language">{langs}</nav><div class="tb"><a class="gh" href="{H}#dirs">{t['back']}</a><a href="{L['pre']}/contact/">{t['cta_top']}</a></div></header>
<main>
<section class="hero wall" id="top">
  <h1 class="ttl">Branding <b>&amp;</b> Marketing</h1>
  <div class="dir"><span>MAKER.MEDIAX</span><i>{t['dir']}</i><span>CZ · DE · EU</span></div>
  <div class="side l">{hc['tl']}<p class="mono">{t['hl']}</p>{hc['bl']}</div>
  <div class="stage"><div class="sg tag" aria-hidden="true"><span>Make them</span><span>remember</span></div>{drips}<div class="mx"><img src="/img/mx-logo.png" alt="MAKER.MEDIAX — знак MX"></div></div>
  <div class="side r">{hc['tr']}<p class="mono">{t['hr']}</p>{hc['br']}</div>
  <span class="ghost tag" aria-hidden="true">MMX</span>
</section>
<section class="uni wall">
  <div class="art rv"><span class="tag" aria-hidden="true">Brand<em>Lab</em></span></div>
  <div class="rv"><h2>{t['uni'][0]}<b>{t['uni'][1]}</b></h2><span class="sub">{t['uni_s']}</span>
  <div class="cols"><p>{t['uni_p1']}</p><p>{t['uni_p2']}</p></div>
  <a class="hb" href="#works">{t['more']}{HEX}</a></div>
</section>
<section class="inc wall">
  <div class="hd rv"><h2>{t['inc']}</h2><small>{t['inc_s']} · 06</small></div>
  <div class="ix"><ol>{rows}</ol><div class="pv">{pvs}<b></b></div></div>
</section>
<section class="show" id="works">
  {tear(11, 't', '#C6FF3D')}
  <div class="top2"><h2 class="rv">{t['show']}</h2><span class="tag rv" aria-hidden="true">Show<em>Room</em></span><div class="rt rv"><p>{t['show_p']}</p><a class="hb" href="{H}works/#works">{t['all']}{HEX}</a></div></div>
  <div class="line"></div>
  <div class="rack">{rack}</div>
  {tear(23, 'b', '#C6FF3D')}
</section>
<section class="lw wall">
  <div class="hd rv"><h2>{t['logos']}</h2><a class="hb" href="{H}works/#c-logos">{t['logos_a']}{HEX}</a></div>
  <p class="mono desc rv">{t['logos_p']}</p>
  <div class="stk">{stk}</div>
  <div class="stats">{stats}</div>
</section>
<section class="steps wall">
  <div class="hd rv"><h2>{t['steps_h']}</h2><small>01 → 04</small></div>
  <ol>{steps}</ol>
</section>
<section class="ct wall" id="contact">
  <div class="hd rv"><h2>{t['ct']}</h2></div>
  <div class="row">
    <div class="rv"><span class="lab">{t['phone']}</span><a class="big" href="tel:+420728604363">+420 728 604 363</a><span class="lab">Telegram</span><a class="big" href="https://t.me/makermediaa" target="_blank" rel="noopener">@makermediaa</a><div class="soc">{soc}</div></div>
    <div class="acts rv"><p class="lead">{t['ct_p']}</p><a class="main" href="{H}works/#contact">{t['brief']} →</a><a class="hb" href="{L['pre']}/contact/">{t['allc']}{HEX}</a></div>
  </div>
  <nav class="oth" aria-label="{t['other']}">{others}</nav>
</section>
</main>
<footer class="ft wall"><span class="tag" aria-hidden="true">Maker.MediaX</span><nav><a href="{H}">MAKER.MEDIAX</a><a href="{H}works/#works">Portfolio</a><a href="{L['pre']}/visual-production/">Visual</a><a href="{L['pre']}/digital-development/">Digital</a><a href="{L['pre']}/contact/">{t['allc']}</a><span>© 2026 Romko Tsubera</span></nav></footer>
<script>{JS}</script>
<script defer src="https://mmx-panel.tsuberaromko.workers.dev/t.js" data-site="mmx"></script>
</body>
</html>'''

def build():
    for k in LG:
        p = os.path.join(BASE, LG[k]['pre'].strip('/'), SLUG)
        os.makedirs(p, exist_ok=True)
        open(os.path.join(p, 'index.html'), 'w', encoding='utf-8').write(page(k))
    print('brand ok')

if __name__ == '__main__':
    build()
