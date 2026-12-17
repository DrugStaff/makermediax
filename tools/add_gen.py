# Adds the "GENERAZIONE" photo section (spray tag drawn on scroll) before the hands section.
import re
SVG = open('/home/claude/tag/tag.svg.html').read().replace('<svg class="tagsvg"', '<svg class="tagsvg" role="img"', 1)
TAGCSS = open('/home/claude/tag/tag.css').read()
TAGJS = open('/home/claude/tag/tag.js').read()
CSS = """/* gen: photo + spray tag */
.gen{position:relative;background:var(--sbg);color:#F1EEE8;overflow:clip}
.gen .frame{position:relative;height:100vh;min-height:620px;overflow:hidden}
.gen .ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:58% 50%;transform-origin:60% 45%}
.gen .shade{position:absolute;inset:0;background:linear-gradient(90deg,rgba(6,8,10,.82) 0%,rgba(6,8,10,.45) 38%,rgba(6,8,10,0) 62%),linear-gradient(0deg,rgba(6,8,10,.85) 0%,rgba(6,8,10,0) 45%),linear-gradient(180deg,rgba(6,8,10,.55) 0%,rgba(6,8,10,0) 22%);pointer-events:none}
.gen .tag{position:absolute;left:4%;right:-2%;top:9%;transform:rotate(-8deg);transform-origin:50% 50%;pointer-events:none;--tag:#E8FF2A;filter:drop-shadow(0 0 18px rgba(232,255,42,.18))}
.gen .gtxt{position:absolute;left:var(--gut);bottom:clamp(36px,8vh,90px);max-width:min(640px,86vw);z-index:2}
.gen .gtxt .mono{color:#E8FF2A;letter-spacing:.18em;text-transform:uppercase;font-size:12px}
.gen .gtxt h2{margin:14px 0 0;font-family:var(--f-display);font-weight:800;font-size:clamp(44px,7.4vw,124px);line-height:.88;letter-spacing:-.035em;text-transform:uppercase}
.gen .gtxt p{margin:18px 0 0;max-width:44ch;color:rgba(241,238,232,.78);font-size:clamp(15px,1.15vw,18px);line-height:1.55}
.gen .gcta{display:inline-block;margin-top:26px;color:#E8FF2A;font-family:var(--f-display);font-weight:500;font-size:clamp(18px,1.6vw,24px);letter-spacing:.02em;text-transform:uppercase;text-decoration:none;border-bottom:2px solid currentColor;padding-bottom:4px}
.gen .gcta:hover{opacity:.8}
.gen .gloc{position:absolute;right:var(--gut);bottom:clamp(36px,8vh,90px);font-family:var(--f-mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:rgba(241,238,232,.6);z-index:2}
@media (max-width:900px){.gen .frame{height:92vh}.gen .ph{object-position:56% 50%}.gen .tag{left:-14%;right:-14%;top:13%}.gen .gloc{top:84px;bottom:auto}.gen .shade{background:linear-gradient(0deg,rgba(6,8,10,.92) 0%,rgba(6,8,10,.55) 42%,rgba(6,8,10,0) 70%),linear-gradient(180deg,rgba(6,8,10,.55) 0%,rgba(6,8,10,0) 25%)}}
""" + TAGCSS
T = {
 'ua': dict(chap='01 / Про мене', lab='Нове покоління', h='Romko<br>Tsubera', p='Прага, ніч, мокрий камінь Карлового мосту. Я знімаю так, як відчуває моє покоління: чесно, гучно й по-кіношному.', cta='Дивитись роботи', loc='Praha · Karlův most', alt='Ромко Цубера вночі на Карловому мості в Празі', pre='', aria='Напис балончиком GENERAZIONE'),
 'en': dict(chap='01 / About', lab='New generation', h='Romko<br>Tsubera', p='Prague, night, the wet stone of Charles Bridge. I shoot the way my generation feels: honest, loud and cinematic.', cta='View work', loc='Praha · Karlův most', alt='Romko Tsubera at night on Charles Bridge in Prague', pre='../', aria='Spray-painted tag GENERAZIONE'),
 'cz': dict(chap='01 / O mně', lab='Nová generace', h='Romko<br>Tsubera', p='Praha, noc, mokrý kámen Karlova mostu. Fotím tak, jak cítí moje generace: upřímně, nahlas a filmově.', cta='Zobrazit práce', loc='Praha · Karlův most', alt='Romko Tsubera v noci na Karlově mostě v Praze', pre='../', aria='Sprejový nápis GENERAZIONE'),
}
JS = """<script>
/* gen: spray tag drawn when the section comes into view */
""" + TAGJS + """
(function(){var s=document.getElementById('gen');if(!s)return;var svg=s.querySelector('.tagsvg'),g=window.gsap,ST=window.ScrollTrigger;
if(window.__EDIT||!g||!ST||matchMedia('(prefers-reduced-motion: reduce)').matches){tagDone(svg);return}
var tl=drawTag(svg);
ST.create({trigger:s,start:'top 55%',once:true,onEnter:function(){tl.play()}});
g.fromTo(s.querySelector('.ph'),{scale:1.14},{scale:1,ease:'none',scrollTrigger:{trigger:s,start:'top bottom',end:'bottom top',scrub:true}});
g.fromTo(s.querySelectorAll('.gtxt>*'),{y:40,opacity:0},{y:0,opacity:1,stagger:.1,duration:1,ease:'power3.out',scrollTrigger:{trigger:s,start:'top 45%',once:true}});
})();
</script>
"""
def section(t):
    return f'''<!-- GENERAZIONE -->
<section class="gen dark" id="gen" data-bg="#06080A" data-chap="{t['chap']}" style="--sbg:#06080A">
  <div class="frame">
    <img class="ph" src="{t['pre']}img/romko-prague.webp" alt="{t['alt']}" width="1536" height="1024" loading="lazy" data-ki="gen.i1">
    <div class="shade" aria-hidden="true"></div>
    <div class="tag" aria-label="{t['aria']}">{SVG}</div>
    <span class="gloc" data-k="gen.t5">{t['loc']}</span>
    <div class="gtxt">
      <span class="mono" data-k="gen.t1">{t['lab']}</span>
      <h2 data-k="gen.t2">{t['h']}</h2>
      <p data-k="gen.t3">{t['p']}</p>
      <a class="gcta" href="#works" data-k="gen.t4">{t['cta']}</a>
    </div>
  </div>
</section>

'''
for lang, path in (('ua', 'public/index.html'), ('en', 'public/en/index.html'), ('cz', 'public/cz/index.html')):
    s = open(path, encoding='utf-8').read()
    if 'id="gen"' in s: continue
    s = s.replace('/* touch: AI', CSS + '/* touch: AI', 1)
    i = s.index('<!-- TOUCH -->')
    s = s[:i] + section(T[lang]) + s[i:]
    j = s.rindex('</body>')
    s = s[:j] + JS + s[j:]
    assert s.count('id="gen"') == 1
    open(path, 'w', encoding='utf-8').write(s)
    print(lang, 'ok', len(s) // 1024, 'KB')
