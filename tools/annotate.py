# Adds data-k* keys to the portfolio HTML without reformatting it.
import sys, re, json
from html.parser import HTMLParser

VOID = {'area','base','br','col','embed','hr','img','input','link','meta','source','track','wbr'}
FMT = {'b','strong','em','i','br','small','sup','sub'}
FMT_SPAN = {'serif','chrome','ln'}
TEXT_TAGS = {'legend','h1','h2','h3','h4','p','span','b','strong','em','small','dt','dd','li','figcaption','a','button','label'}
SKIP_CLS = {'trk','rot','roles','loader','lb','toast','cur','cur-ring','preview','progress','swatches-x'}
SKIP_ID = {'chap','menuBtn','lb','toast','pfForm-status'}

class N:
    def __init__(s, tag, attrs, start, tag_end, parent):
        s.tag, s.attrs, s.start, s.tag_end, s.parent = tag, dict(attrs), start, tag_end, parent
        s.children, s.text = [], ''
    @property
    def cls(s): return set((s.attrs.get('class') or '').split())

class P(HTMLParser):
    def __init__(s, src):
        super().__init__(convert_charrefs=True)
        s.src = src
        s.lines = [0]
        for m in re.finditer('\n', src): s.lines.append(m.end())
        s.root = N('root', [], 0, 0, None); s.cur = s.root
        s.raw = 0
    def off(s):
        l, c = s.getpos(); return s.lines[l-1] + c
    def handle_starttag(s, tag, attrs):
        o = s.off(); t = s.get_starttag_text()
        n = N(tag, attrs, o, o + len(t), s.cur)
        s.cur.children.append(n)
        if tag not in VOID and not t.endswith('/>'): s.cur = n
    def handle_startendtag(s, tag, attrs):
        o = s.off(); t = s.get_starttag_text()
        s.cur.children.append(N(tag, attrs, o, o + len(t), s.cur))
    def handle_endtag(s, tag):
        n = s.cur
        while n is not s.root and n.tag != tag: n = n.parent
        if n is not s.root: s.cur = n.parent
    def handle_data(s, d):
        s.cur.children.append(d)

def walk(n):
    for c in n.children:
        if isinstance(c, N):
            yield c; yield from walk(c)

def text_of(n):
    out = []
    for c in n.children:
        out.append(c if isinstance(c, str) else text_of(c))
    return ''.join(out)

def is_fmt(n):
    if n.tag in FMT: return True
    if n.tag == 'span' and n.cls & FMT_SPAN: return True
    return False

def all_fmt(n):
    return all(isinstance(c, str) or (is_fmt(c) and all_fmt(c)) for c in n.children)

def skipped(n):
    p = n
    while p is not None and p.tag != 'root':
        if p.cls & SKIP_CLS or p.attrs.get('id') in SKIP_ID or p.tag in ('svg','script','style','head','template'): return True
        if 'data-count' in p.attrs or 'data-num' in p.attrs: return True
        p = p.parent
    return False

def section_of(n):
    p = n
    while p is not None and p.tag != 'root':
        if p.tag == 'section': return p.attrs.get('id') or ('tools' if 'tools' in p.cls else 'sec')
        if p.tag == 'header': return 'nav'
        if p.tag == 'nav' and p.attrs.get('id') == 'mnav': return 'mnav'
        p = p.parent
    return 'page'

def annotate(src):
    if 'data-k=' in src: sys.exit('already annotated')
    p = P(src); p.feed(src)
    ins = []  # (offset, text)
    fields = []
    cnt = {}
    def key(sec, t):
        cnt[(sec, t)] = cnt.get((sec, t), 0) + 1
        return f'{sec}.{t}{cnt[(sec, t)]}'
    def add(n, attr, sec, typ, extra=None):
        k = key(sec, typ)
        ins.append((n.tag_end - 1 - (1 if src[n.tag_end-2] == '/' else 0), f' {attr}="{k}"'))
        f = {'k': k, 'type': typ, 'sec': sec}
        if extra: f.update(extra)
        fields.append(f); return k
    marked = set()
    marq_i = 0
    for n in walk(p.root):
        sec = section_of(n)
        # case number span (auto-numbered)
        if n.tag == 'span' and n.parent and 'num' in n.parent.cls and n.parent.children and [c for c in n.parent.children if isinstance(c, N)][0] is n and sec.startswith('c-'):
            ins.append((n.tag_end - 1, ' data-num')); n.attrs['data-num'] = ''
            continue
        if n.tag == 'span' and 'n' in n.cls and n.parent and n.parent.tag == 'a' and (n.parent.attrs.get('href') or '').startswith('#c-'):
            ins.append((n.tag_end - 1, ' data-idxn')); n.attrs['data-num'] = ''
            continue
        if 'data-count' in n.attrs and not skipped(n.parent):
            add(n, 'data-kn', sec, 'n', {'v': n.attrs['data-count']}); continue
        if skipped(n) and not (n.cls & {'trk','rot'}):
            continue
        if n.cls & {'trk','rot'}:
            items = [c for c in n.children if isinstance(c, N)]
            half = items[:len(items)//2] if 'trk' in n.cls else items
            vals = [text_of(c).strip() for c in half]
            cls = [' '.join(sorted(c.cls - {'on'})) for c in half]
            psec = section_of(n)
            if psec in ('page','sec'):
                marq_i += 1; psec = f'marq{marq_i}'
            k = add(n, 'data-kl', psec, 'l', {'v': vals, 'tag': half[0].tag, 'dbl': 'trk' in n.cls})
            ins.append((n.tag_end - 1, f' data-klc="{"|".join(cls)}" data-klt="{half[0].tag}"' + (' data-kld' if 'trk' in n.cls else '')))
            continue
        a = n.attrs
        if n.tag == 'img' and a.get('src') and not skipped(n):
            add(n, 'data-ki', sec, 'i', {'v': a['src'], 'alt': a.get('alt', '')})
        if n.tag == 'video' and a.get('src'):
            add(n, 'data-ki', sec, 'v', {'v': a['src']})
            if a.get('poster'): add(n, 'data-kp', sec, 'i', {'v': a['poster'], 'poster': True})
        if a.get('data-img'):
            add(n, 'data-kh', sec, 'i', {'v': a['data-img'], 'hover': True})
        if a.get('data-copy'):
            add(n, 'data-kc', sec, 'c', {'v': a['data-copy']})
        if n.tag == 'a' and re.match(r'https?://', a.get('href') or '') and sec == 'contact':
            add(n, 'data-ka', sec, 'a', {'v': a['href']})
        # text blocks
        if n.tag in TEXT_TAGS and id(n) not in marked:
            anc = n.parent; inside = False
            while anc is not None:
                if id(anc) in marked: inside = True; break
                anc = anc.parent
            if inside: continue
            if all_fmt(n) and text_of(n).strip() and not ('data-copy' in a):
                if n.tag in ('a','button') and any(isinstance(c, N) and c.tag not in FMT and not is_fmt(c) for c in n.children): continue
                body = src[n.tag_end:]
                add(n, 'data-k', sec, 't', {'v': inner_html(src, n), 'tag': n.tag})
                marked.add(id(n))
    out = src
    for o, t in sorted(ins, key=lambda x: -x[0]):
        out = out[:o] + t + out[o:]
    return out, fields

def inner_html(src, n):
    # find matching close tag by depth counting from tag_end
    tag = n.tag; depth = 1; i = n.tag_end
    rx = re.compile(r'<(/?)' + tag + r'\b[^>]*>', re.I)
    while True:
        m = rx.search(src, i)
        if not m: return ''
        depth += -1 if m.group(1) else 1
        if depth == 0: return src[n.tag_end:m.start()].strip()
        i = m.end()

def wrap_cases(src):
    # <!--case:id--> around case sections, <!--idx:id--> around index rows
    out = re.sub(r'(<section [^>]*id="(c-[a-z0-9-]+)"[^>]*>.*?</section>)', lambda m: f'<!--case:{m.group(2)}-->' + m.group(1).replace('<section ', f'<section data-case="{m.group(2)}" ', 1) + f'<!--/case:{m.group(2)}-->', src, flags=re.S)
    out = re.sub(r'(<li[^>]*>\s*<a href="#(c-[a-z0-9-]+)">.*?</li>)', lambda m: f'<!--idx:{m.group(2)}-->{m.group(1)}<!--/idx:{m.group(2)}-->', out, flags=re.S)
    return out

if __name__ == '__main__':
    src = open(sys.argv[1], encoding='utf-8').read()
    out, fields = annotate(src)
    out = wrap_cases(out)
    open(sys.argv[2], 'w', encoding='utf-8').write(out)
    json.dump(fields, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(len(fields), 'fields')
