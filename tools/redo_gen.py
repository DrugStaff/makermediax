# Rebuilds the GENERAZIONE section: new photo with a painted blue tag, revealed stroke by stroke over a clean plate.
import re
PATHS = open('/home/claude/tag/gen_paths.svg').read()
CSS = """/* gen: photo with a painted tag revealed like a spray can */
.gen{position:relative;background:var(--sbg);color:#F1EEE8;overflow:clip}
.gen .frame{position:relative;height:100vh;min-height:620px;overflow:hidden}
.gen .gsvg{position:absolute;inset:0;width:100%;height:100%;display:block;transform-origin:52% 40%}
.gen .noz{fill:#4a5cff;opacity:0}
.gen .shade{position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(5,5,7,.78) 0%,rgba(5,5,7,.35) 34%,rgba(5,5,7,0) 58%),linear-gradient(0deg,#050507 0%,rgba(5,5,7,.6) 22%,rgba(5,5,7,0) 48%),linear-gradient(180deg,rgba(5,5,7,.5) 0%,rgba(5,5,7,0) 20%)}
.gen .gtxt{position:absolute;left:var(--gut);bottom:clamp(40px,9vh,100px);max-width:min(640px,86vw);z-index:2}
.gen .gtxt .mono{color:#8C9BFF;letter-spacing:.18em;text-transform:uppercase;font-size:12px}
.gen .gtxt h2{margin:14px 0 0;font-family:var(--f-display);font-weight:800;font-size:clamp(44px,7.4vw,124px);line-height:.88;letter-spacing:-.035em;text-transform:uppercase}
.gen .gtxt p{margin:18px 0 0;max-width:44ch;color:rgba(241,238,232,.78);font-size:clamp(15px,1.15vw,18px);line-height:1.55}
.gen .gcta{display:inline-block;margin-top:26px;color:#F1EEE8;font-family:var(--f-display);font-weight:500;font-size:clamp(18px,1.6vw,24px);letter-spacing:.02em;text-transform:uppercase;text-decoration:none;border-bottom:2px solid #4a5cff;padding-bottom:4px;transition:color .3s}
.gen .gcta:hover{color:#8C9BFF}
.gen .gloc{position:absolute;right:var(--gut);bottom:clamp(40px,9vh,100px);font-family:var(--f-mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:rgba(241,238,232,.6);z-index:2}
.gen .bridge{position:absolute;left:50%;bottom:0;width:1px;height:clamp(60px,12vh,140px);background:linear-gradient(180deg,rgba(140,155,255,0),rgba(140,155,255,.7));z-index:2;transform-origin:50% 0}
@media (max-width:900px){.gen .frame{height:auto;min-height:0}.gen .gsvg{position:relative;height:64vh;min-height:420px}.gen .shade{height:64vh;min-height:420px;background:linear-gradient(0deg,#050507 0%,rgba(5,5,7,0) 35%),linear-gradient(180deg,rgba(5,5,7,.55) 0%,rgba(5,5,7,0) 25%)}
.gen .gtxt{position:relative;left:auto;bottom:auto;padding:10px var(--gut) 90px;max-width:none}.gen .gloc{top:84px;bottom:auto}}
"""
T = {
 'ua': dict(chap='01 / Про мене', lab='Нове покоління', h='Romko<br>Tsubera', p='Прага, ніч, мокрий камінь Карлового мосту. Я знімаю так, як відчуває моє покоління: чесно, гучно й по-кіношному.', cta='Дивитись роботи', loc='Praha · Karlův most', alt='Ромко Цубера вночі на Карловому мості в Празі, над ним синій напис GENERAZIONE', pre=''),
 'en': dict(chap='01 / About', lab='New generation', h='Romko<br>Tsubera', p='Prague, night, the wet stone of Charles Bridge. I shoot the way my generation feels: honest, loud and cinematic.', cta='View work', loc='Praha · Karlův most', alt='Romko Tsubera at night on Charles Bridge in Prague under a blue GENERAZIONE tag', pre='../'),
 'cz': dict(chap='01 / O mně', lab='Nová generace', h='Romko<br>Tsubera', p='Praha, noc, mokrý kámen Karlova mostu. Fotím tak, jak cítí moje generace: upřímně, nahlas a filmově.', cta='Zobrazit práce', loc='Praha · Karlův most', alt='Romko Tsubera v noci na Karlově mostě v Praze pod modrým nápisem GENERAZIONE', pre='../'),
}
JS = """<script>
/* gen: reveal the painted tag stroke by stroke, then hand over to the hands section */
(function(){var s=document.getElementById('gen');if(!s)return;var svg=s.querySelector('.gsvg'),all=svg.querySelector('.mall'),g=window.gsap,ST=window.ScrollTrigger;
if(window.__EDIT||!g||!ST||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var ps=[].slice.call(svg.querySelectorAll('.mstrokes path')),noz=svg.querySelector('.noz');all.setAttribute('opacity','0');
var tl=g.timeline({paused:true}),t=0,speed=1150;tl.set(noz,{opacity:.55},0);
ps.forEach(function(p){var L=p.getTotalLength()+2;p.style.strokeDasharray=L+' '+(L+60);p.style.strokeDashoffset=L;
 var dr=p.classList.contains('dr'),d=Math.max(dr?.35:.05,L/(dr?260:speed)),o={v:0};
 if(dr&&!tl._drip){tl._drip=1;tl.to(noz,{opacity:0,duration:.2},t);}
 tl.to(o,{v:1,duration:d,ease:dr?'power1.in':'none',onUpdate:function(){p.style.strokeDashoffset=L*(1-o.v);if(!dr){var pt=p.getPointAtLength(L*o.v);noz.setAttribute('cx',pt.x);noz.setAttribute('cy',pt.y)}}},t);
 t+=dr?.09:d*.8;});
tl.to(noz,{opacity:0,duration:.2},t).to(all,{attr:{opacity:1},duration:.9,ease:'power1.inOut'},t+.15);
ST.create({trigger:s,start:'top 55%',once:true,onEnter:function(){tl.play()}});
g.fromTo(svg,{scale:1.12},{scale:1,ease:'none',scrollTrigger:{trigger:s,start:'top bottom',end:'bottom bottom',scrub:true}});
g.fromTo(s.querySelectorAll('.gtxt>*'),{y:40,opacity:0},{y:0,opacity:1,stagger:.1,duration:1,ease:'power3.out',scrollTrigger:{trigger:s,start:'top 45%',once:true}});
/* hand-over: photo sinks into the dark as the hands section arrives */
var out=g.timeline({scrollTrigger:{trigger:s,start:'bottom bottom',end:'bottom top',scrub:true}});
out.to(svg,{scale:1.1,opacity:.12,ease:'none'},0).to(s.querySelectorAll('.gtxt,.gloc'),{y:-90,opacity:0,ease:'none'},0)
 .fromTo(s.querySelector('.bridge'),{scaleY:0},{scaleY:1,ease:'none'},0);
})();
</script>
"""
def section(t):
    pre = t['pre']
    return f'''<!-- GENERAZIONE -->
<section class="gen dark" id="gen" data-bg="#050507" data-chap="{t['chap']}" style="--sbg:#050507">
  <div class="frame">
    <svg class="gsvg" viewBox="0 0 1672 941" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{t['alt']}">
      <defs><mask id="genMask" maskUnits="userSpaceOnUse" x="0" y="0" width="1672" height="941">
        <rect width="1672" height="941" fill="#000"/>
        <g class="mstrokes" fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round">{PATHS}</g>
        <rect class="mall" width="1672" height="941" fill="#fff" opacity="1"/>
      </mask></defs>
      <image href="{pre}img/romko-prague-clean.webp" width="1672" height="941"/>
      <image href="{pre}img/romko-prague.webp" width="1672" height="941" mask="url(#genMask)"/>
      <circle class="noz" r="26" cx="-99" cy="-99"/>
    </svg>
    <div class="shade" aria-hidden="true"></div>
    <span class="gloc" data-k="gen.t5">{t['loc']}</span>
    <div class="gtxt">
      <span class="mono" data-k="gen.t1">{t['lab']}</span>
      <h2 data-k="gen.t2">{t['h']}</h2>
      <p data-k="gen.t3">{t['p']}</p>
      <a class="gcta" href="#works" data-k="gen.t4">{t['cta']}</a>
    </div>
    <span class="bridge" aria-hidden="true"></span>
  </div>
</section>

'''
for lang, path in (('ua', 'public/index.html'), ('en', 'public/en/index.html'), ('cz', 'public/cz/index.html')):
    s = open(path, encoding='utf-8').read()
    a = s.index('/* gen: photo + spray tag */'); b = s.index('/* touch: AI', a)
    s = s[:a] + CSS + s[b:]
    a = s.index('<!-- GENERAZIONE -->'); b = s.index('<!-- TOUCH -->', a)
    s = s[:a] + section(T[lang]) + s[b:]
    a = s.index('<script>\n/* gen: spray tag'); b = s.index('</script>\n', a) + len('</script>\n')
    s = s[:a] + JS + s[b:]
    assert 'drawTag' not in s and s.count('id="gen"') == 1 and 'tagsvg' not in s.split('</style>')[1]
    open(path, 'w', encoding='utf-8').write(s)
    print(lang, len(s) // 1024, 'KB')
