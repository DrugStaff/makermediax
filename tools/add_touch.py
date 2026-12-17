# Adds the "AI × Craft" hands section between About and Services in all three pages.
CSS = """/* touch: AI × craft hands */
.touch{position:relative;background:var(--sbg);color:var(--fg);overflow:clip;--W:64vw;--g:3vw;--ty:56%}
.touch .stage{position:relative;height:100vh;min-height:560px;overflow:hidden}
.touch.go{height:240vh}.touch.go .stage{position:sticky;top:0}
.touch .stage::before{content:'';position:absolute;inset:0;background:radial-gradient(60% 55% at 50% var(--ty),rgba(139,61,255,.10),transparent 70%);pointer-events:none}
.touch .hand{position:absolute;width:var(--W);height:auto;max-width:none;mix-blend-mode:screen;will-change:transform;user-select:none;-webkit-user-drag:none}
.touch .hand.l{left:calc(50% - var(--g)/2 - var(--W)*.7434);top:calc(var(--ty) - var(--W)*.5628*.3868);transform-origin:0% 40%}
.touch .hand.r{left:calc(50% + var(--g)/2 - var(--W)*.0838);top:calc(var(--ty) - var(--W)*.5628*.4038);transform-origin:100% 40%}
.touch .spark{position:absolute;left:50%;top:var(--ty);width:16vw;height:16vw;margin:-8vw 0 0 -8vw;border-radius:50%;pointer-events:none;mix-blend-mode:screen;
 background:radial-gradient(circle,#fff 0 2%,rgba(255,255,255,.75) 3%,rgba(139,61,255,.55) 14%,rgba(61,123,255,.28) 30%,rgba(255,59,48,.16) 46%,transparent 66%);animation:tspark 2.6s ease-in-out infinite}
@keyframes tspark{50%{filter:brightness(1.35) saturate(1.2)}}
.touch .ring{position:absolute;left:50%;top:var(--ty);width:min(46vw,640px);height:auto;transform:translate(-50%,-50%);overflow:visible;pointer-events:none}
.touch .ring circle{fill:none;stroke:rgba(241,238,232,.22);stroke-width:1;vector-effect:non-scaling-stroke}
.touch .xl{position:absolute;background:rgba(241,238,232,.10);pointer-events:none}
.touch .xl.h{left:0;right:0;top:var(--ty);height:1px}
.touch .xl.v{top:0;bottom:0;left:50%;width:1px}
.touch .th{position:absolute;left:var(--gut);right:var(--gut);top:clamp(84px,13vh,150px);text-align:center;z-index:2}
.touch .th .mono{display:inline-block;color:var(--mute);letter-spacing:.18em;text-transform:uppercase;font-size:12px}
.touch .th h2{margin:18px auto 0;max-width:16ch;font-family:var(--f-display);font-weight:500;font-size:clamp(28px,4.3vw,70px);line-height:1;letter-spacing:-.025em;text-transform:uppercase}
.touch .th h2 .serif{display:block;margin-top:.18em;font-family:var(--f-serif);font-style:italic;font-weight:400;text-transform:none;letter-spacing:0;font-size:1.08em;background:linear-gradient(90deg,#9db8ff,#c9a6ff 45%,#ff8f87);-webkit-background-clip:text;background-clip:text;color:transparent}
.touch .tfoot{position:absolute;left:var(--gut);right:var(--gut);bottom:clamp(24px,5vh,56px);display:flex;justify-content:space-between;align-items:flex-end;gap:20px;z-index:2}
.touch .tfoot p{margin:0;max-width:34ch;color:var(--mute);font-size:clamp(14px,1.1vw,17px);line-height:1.5}
.touch .tfoot .mono{color:var(--mute);font-size:11px;letter-spacing:.16em;text-transform:uppercase;white-space:nowrap}
@media (max-width:900px){.touch{--W:96vw;--g:5vw;--ty:58%}.touch.go{height:200vh}.touch .spark{width:30vw;height:30vw;margin:-15vw 0 0 -15vw}.touch .ring{width:74vw}.touch .tfoot{flex-direction:column;align-items:flex-start}}
"""
T = {
 'ua': dict(chap='01 / Про мене', aria='AI × Ремесло', cap='AI × Ремесло', h='Технології — інструмент.<span class="serif">Емоція — завжди справжня</span>',
            p='AI прискорює ідеї. Світло, людей і емоцію я знімаю сам.', tag='Візуал · AI', a1='Роботизована рука тягнеться до людської', a2='Людська рука з татуюваннями тягнеться назустріч', pre=''),
 'en': dict(chap='01 / About', aria='AI × Craft', cap='AI × Craft', h='Technology is the tool.<span class="serif">Emotion is always real</span>',
            p='AI speeds up ideas. Light, people and emotion I still shoot myself.', tag='Visual · AI', a1='A robotic hand reaching for a human hand', a2='A tattooed human hand reaching back', pre='../'),
 'cz': dict(chap='01 / O mně', aria='AI × Řemeslo', cap='AI × Řemeslo', h='Technologie je nástroj.<span class="serif">Emoce je vždy skutečná</span>',
            p='AI zrychluje nápady. Světlo, lidi a emoce si pořád fotím sám.', tag='Vizuál · AI', a1='Robotická ruka se natahuje k lidské', a2='Tetovaná lidská ruka se natahuje naproti', pre='../'),
}
JS = """<script>
/* touch: hands meet on scroll (sticky stage + scrubbed timeline) */
(function(){var s=document.getElementById('touch');if(!s||window.__EDIT)return;var g=window.gsap,ST=window.ScrollTrigger;
if(!g||!ST||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
s.classList.add('go');
var L=s.querySelector('.hand.l'),R=s.querySelector('.hand.r'),sp=s.querySelector('.spark'),c=s.querySelector('.ring circle'),
h=s.querySelectorAll('.th>*'),ln=s.querySelectorAll('.xl'),ft=s.querySelectorAll('.tfoot>*'),len=c.getTotalLength?c.getTotalLength():310;
c.style.strokeDasharray=len;
var tl=g.timeline({defaults:{ease:'none'},scrollTrigger:{trigger:s,start:'top top',end:'bottom bottom',scrub:1}});
tl.fromTo(L,{xPercent:-58,rotate:-8,opacity:.2},{xPercent:0,rotate:0,opacity:1,duration:.62,ease:'power2.out'},0)
 .fromTo(R,{xPercent:58,rotate:8,opacity:.2},{xPercent:0,rotate:0,opacity:1,duration:.62,ease:'power2.out'},0)
 .fromTo(h,{y:60,opacity:0},{y:0,opacity:1,stagger:.08,duration:.3,ease:'power2.out'},.04)
 .fromTo(ln,{scale:0},{scale:1,duration:.45,ease:'power2.inOut'},.18)
 .fromTo(c,{strokeDashoffset:len},{strokeDashoffset:0,duration:.35},.42)
 .fromTo(sp,{scale:0,opacity:0},{scale:1,opacity:1,duration:.18,ease:'back.out(2.2)'},.6)
 .fromTo(ft,{y:20,opacity:0},{y:0,opacity:1,stagger:.05,duration:.15},.68)
 .to({},{duration:.25});
ST.refresh();})();
</script>
"""
def section(t):
    pre = t['pre']
    return f'''<!-- TOUCH -->
<section class="touch dark" id="touch" data-bg="#050507" data-chap="{t['chap']}" style="--sbg:#050507" aria-label="{t['aria']}">
  <div class="stage">
    <span class="xl h" aria-hidden="true"></span><span class="xl v" aria-hidden="true"></span>
    <svg class="ring" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="49"/></svg>
    <img class="hand l" src="{pre}img/touch-ai.webp" alt="{t['a1']}" width="1672" height="941" loading="lazy" data-ki="touch.i1">
    <img class="hand r" src="{pre}img/touch-human.webp" alt="{t['a2']}" width="1671" height="941" loading="lazy" data-ki="touch.i2">
    <span class="spark" aria-hidden="true"></span>
    <div class="th"><span class="mono" data-k="touch.t1">{t['cap']}</span><h2 data-k="touch.t2">{t['h']}</h2></div>
    <div class="tfoot"><p data-k="touch.t3">{t['p']}</p><span class="mono" data-k="touch.t4">{t['tag']}</span></div>
  </div>
</section>

'''
for lang, path in (('ua', 'public/index.html'), ('en', 'public/en/index.html'), ('cz', 'public/cz/index.html')):
    s = open(path, encoding='utf-8').read()
    if 'id="touch"' in s: continue
    s = s.replace('/* contact */', CSS + '/* contact */', 1)
    i = s.index('<!-- SERVICES -->')
    s = s[:i] + section(T[lang]) + s[i:]
    j = s.rindex('</body>')
    s = s[:j] + JS + s[j:]
    assert s.count('id="touch"') == 1 and '/* touch: AI' in s
    open(path, 'w', encoding='utf-8').write(s)
    print(lang, 'ok')
