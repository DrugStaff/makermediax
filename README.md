# Romko Tsubera — MakerMediaX · портфоліо

Сайт на Cloudflare Workers: https://makermediax.tsuberaromko.workers.dev (UA), `/en/` (EN) і `/cz/` (CZ).
Редагується з MMX панелі → **Редактор портфоліо** (тексти, фото, відео, кейси, заявки, SEO).

## Як це працює
- `public/` — сторінки, фото (`img/`), відео (`vid/`). Кожен текст і кожне фото має ключ `data-k*`.
- `public/fields.json` — карта всіх полів для редактора (генерується `npm run fields`).
- `src/site.js` — воркер: бере сторінку, підставляє зміни з D1 `makermediax-site`, медіа з KV `makermediax-media` (`/m/<id>`), приймає заявки з брифу (`POST /api/lead`), віддає `robots.txt` і `sitemap.xml`.
- `public/edit.js` — інлайн-редактор, вмикається тільки в iframe панелі (`?edit=1`). Сам нічого не зберігає: зміни зберігає панель (за паролем).
- Нова заявка → сайт будить панель через service binding `PANEL` → Telegram-сповіщення.

## Деплой
Cloudflare → Workers & Pages → `makermediax` → Settings → Build: репозиторій DrugStaff/makermediax, гілка `main`, команда деплою `npx wrangler deploy`. Кожен пуш у `main` публікує сайт.
Вручну: `npm install && npx wrangler deploy`.

## Чеська версія
`public/cz/index.html` зібрана з англійської сторінки скриптом `python3 tools/build_cz.py` (тексти в `tools/cz_strings.py`). Далі тексти CZ правляться в панелі.

## Якщо міняєш верстку
Нові тексти/фото без `data-k` редактор не бачить. Додай атрибут вручну (наступний номер у секції, напр. `data-k="about.t12"`) і запусти `npm run fields`.
