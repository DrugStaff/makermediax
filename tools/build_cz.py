# Builds public/cz/index.html from the EN page + tools/cz_strings.py. Run: python3 tools/build_cz.py
import sys, re, os
sys.path.insert(0, 'tools')
from annotate import P, walk, N, inner_html
from cz_strings import KEYED, LISTS, ALT, ARIA, CHAP, MISC

def add_lang_links():
    # second language link in UA and EN pages (keys nav.t7 / mnav.t6)
    for path, a7, m6 in (('public/index.html', ('cz/', 'CZ'), ('cz/', 'Čeština')), ('public/en/index.html', ('../cz/', 'CZ'), ('../cz/', 'Čeština'))):
        s = open(path, encoding='utf-8').read()
        if 'data-k="nav.t7"' in s: continue
        s = re.sub(r'(<li><a href="[^"]*" data-ext data-k="nav.t6">[^<]*</a></li>)', lambda m: m.group(1) + f'\n    <li><a href="{a7[0]}" data-ext data-k="nav.t7">{a7[1]}</a></li>', s, count=1)
        s = re.sub(r'(<a href="[^"]*" data-k="mnav.t5">[^<]*</a>)', lambda m: m.group(1) + f'<a href="{m6[0]}" data-k="mnav.t6">{m6[1]}</a>', s, count=1)
        assert 'data-k="nav.t7"' in s and 'data-k="mnav.t6"' in s, path
        open(path, 'w', encoding='utf-8').write(s)

def build():
    s = open('public/en/index.html', encoding='utf-8').read()
    p = P(s); p.feed(s)
    reps = []
    for n in walk(p.root):
        k = n.attrs.get('data-k')
        if k and k in KEYED:
            inner = inner_html(s, n)
            start = s.index(inner, n.tag_end) if inner else n.tag_end
            reps.append((start, start + len(inner), KEYED[k]))
        kl = n.attrs.get('data-kl')
        if kl and kl in LISTS:
            # rebuild items between the start tag and its close tag
            end = s.index('</' + n.tag + '>', n.tag_end)
            tag = n.attrs.get('data-klt', 'span'); cls = (n.attrs.get('data-klc') or '').split('|')
            items = LISTS[kl]
            one = ''.join(f'<{tag}{(" class=\"" + (cls[i % len(cls)] + (" on" if tag == "b" and i == 0 else "")).strip() + "\"") if (cls[i % len(cls)] or (tag == "b" and i == 0)) else ""}>{t}</{tag}>' for i, t in enumerate(items))
            reps.append((n.tag_end, end, one + one if 'data-kld' in n.attrs else one))
    for a, b, t in sorted(reps, key=lambda x: -x[0]):
        s = s[:a] + t + s[b:]
    # nav links on the CZ page: UA first (already ../), second link → EN
    s = s.replace('data-k="nav.t7">CZ</a>', 'data-k="nav.t7">EN</a>').replace('<a href="../cz/" data-ext data-k="nav.t7">', '<a href="../en/" data-ext data-k="nav.t7">')
    s = s.replace('<a href="../cz/" data-k="mnav.t6">Čeština</a>', '<a href="../en/" data-k="mnav.t6">English</a>')
    for d, attr in ((ALT, 'alt'), (ARIA, 'aria-label'), (CHAP, 'data-chap')):
        for en, cz in d.items():
            s = s.replace(f'{attr}="{en}"', f'{attr}="{cz}"')
    for a, b in MISC:
        assert a in s, a
        s = s.replace(a, b)
    s = s.replace('<span>Open</span>', '<span>Otevřít</span>')
    os.makedirs('public/cz', exist_ok=True)
    open('public/cz/index.html', 'w', encoding='utf-8').write(s)
    print('cz built', len(s))

add_lang_links()
build()
