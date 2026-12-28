# Builds public/fields.json (editor manifest) from the annotated UA/EN pages.
import json, re, sys, html
sys.path.insert(0, 'tools')
from annotate import P, walk, N, text_of
def norm(src, lang):
    if not src or re.match(r'^(https?:|/|data:)', src): return src
    return '/' + (src[3:] if src.startswith('../') else src)
def collect(path):
    s = open(path, encoding='utf-8').read()
    p = P(s); p.feed(s)
    vals, secs, cases = {}, [], []
    for n in walk(p.root):
        a = n.attrs
        if n.tag == 'section':
            sid = a.get('id') or ('tools' if 'tools' in n.cls else '')
            secs.append({'id': sid, 'title': a.get('data-chap', ''), 'case': bool(a.get('data-case'))})
        for attr in ('data-k','data-ki','data-kp','data-kh','data-kn','data-kc','data-ka','data-kl'):
            if attr in a:
                k = a[attr]
                if attr == 'data-k': v = None  # filled below
                elif attr == 'data-ki': v = a.get('src')
                elif attr == 'data-kp': v = a.get('poster')
                elif attr == 'data-kh': v = a.get('data-img')
                elif attr == 'data-kn': v = a.get('data-count')
                elif attr == 'data-kc': v = a.get('data-copy')
                elif attr == 'data-ka': v = a.get('href')
                elif attr == 'data-kl':
                    items = [c for c in n.children if isinstance(c, N)]
                    if 'data-kld' in a: items = items[:len(items)//2]
                    v = [text_of(c).strip() for c in items]
                vals[k] = {'attr': attr, 'v': v, 'tag': n.tag, 'node': n}
    return s, vals, secs
ua_s, ua, secs_ua = collect('public/works/index.html')
en_s, en, secs_en = collect('public/en/works/index.html')
cz_s, cz, secs_cz = collect('public/cz/works/index.html')
from annotate import inner_html
TYPES = {'data-k':'t','data-ki':'i','data-kp':'i','data-kh':'i','data-kn':'n','data-kc':'c','data-ka':'a','data-kl':'l'}
fields = []
for k, f in ua.items():
    t = TYPES[f['attr']]
    if f['attr'] == 'data-ki' and f['tag'] == 'video': t = 'v'
    item = {'k': k, 't': t, 's': k.split('.')[0]}
    if t in ('t',):
        item['ua'] = inner_html(ua_s, f['node']); item['en'] = inner_html(en_s, en[k]['node']); item['cz'] = inner_html(cz_s, cz[k]['node'])
        item['tag'] = f['tag']
    elif t == 'l':
        item['ua'] = f['v']; item['en'] = en[k]['v']; item['cz'] = cz[k]['v']
    elif t in ('i','v'):
        item['v'] = norm(f['v'], 'ua')
        if f['attr'] == 'data-kh': item['hover'] = 1
        if f['attr'] == 'data-kp': item['poster'] = 1
        alt = f['node'].attrs.get('alt') if f['tag'] == 'img' else None
        if alt: item['alt'] = alt
    else:
        item['v'] = f['v']
    fields.append(item)
secs = []
for a, b, c in zip(secs_ua, secs_en, secs_cz):
    secs.append({'id': a['id'], 'ua': a['title'], 'en': b['title'], 'cz': c['title'], 'case': a['case']})
names = {'nav': ('Меню зверху', 'Top menu', 'Horní menu'), 'mnav': ('Мобільне меню', 'Mobile menu', 'Mobilní menu'), 'marq1': ('Біжучий рядок', 'Marquee', 'Běžící řádek')}
secs = [{'id': 'nav', 'ua': names['nav'][0], 'en': names['nav'][1], 'cz': names['nav'][2], 'case': False}, {'id': 'mnav', 'ua': names['mnav'][0], 'en': names['mnav'][1], 'cz': names['mnav'][2], 'case': False}] + secs
secs.insert(3, {'id': 'marq1', 'ua': names['marq1'][0], 'en': names['marq1'][1], 'cz': names['marq1'][2], 'case': False})
for s in secs:
    if s['id'] == 'tools': s['ua'], s['en'], s['cz'] = 'Техніка та софт', 'Gear & software', 'Technika a software'
    if s['id'] == 'gen': s['ua'], s['en'], s['cz'] = 'GENERAZIONE · фото', 'GENERAZIONE · photo', 'GENERAZIONE · foto'
    if s['id'] == 'touch': s['ua'], s['en'], s['cz'] = 'AI × Руки', 'AI × Hands', 'AI × Ruce'
# cases with cover (first image) and title
cases = []
for s in secs:
    if not s['case']: continue
    imgs = [f for f in fields if f['s'] == s['id'] and f['t'] == 'i' and not f.get('poster')]
    title = re.sub(r'^\d+\s*/\s*', '', s['ua'])
    cases.append({'id': s['id'], 'ua': title, 'en': re.sub(r'^\d+\s*/\s*', '', s['en']), 'cz': re.sub(r'^\d+\s*/\s*', '', s['cz']), 'cover': imgs[0]['v'] if imgs else ''})
json.dump({'v': 1, 'sections': secs, 'cases': cases, 'fields': fields}, open('public/fields.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(fields), 'fields,', len(cases), 'cases,', len(secs), 'sections')
