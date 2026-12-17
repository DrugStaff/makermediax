
function drawTag(svg,o){o=o||{};var g=window.gsap,q=function(s){return [].slice.call(svg.querySelectorAll(s))};
var strokes=q('.ink > g'),mist=q('.mist path'),spray=q('.spray > g'),drips=q('.drips path'),drops=q('.drop'),noz=svg.querySelector('.nozzle');
var tl=g.timeline({paused:true}),speed=o.speed||4600,t=0;
tl.set(noz,{opacity:.35},0);
strokes.forEach(function(gr,i){var ps=[].slice.call(gr.querySelectorAll('path')).concat([mist[i]]),main=ps[0],L=main.getTotalLength()+8;
 ps.forEach(function(p){p.style.strokeDasharray=L+' '+(L+40);p.style.strokeDashoffset=L});
 var d=Math.max(.07,L/speed),st={v:0},dots=spray[i]?[].slice.call(spray[i].children):[];
 tl.to(st,{v:1,duration:d,ease:'power1.inOut',onUpdate:function(){var s=L*(1-st.v);for(var k=0;k<ps.length;k++)ps[k].style.strokeDashoffset=s;
   var pt=main.getPointAtLength(Math.min(L-8,L*st.v));noz.setAttribute('cx',pt.x);noz.setAttribute('cy',pt.y)}},t);
 if(dots.length)tl.to(dots,{opacity:function(){return .35+Math.random()*.55},duration:.08,stagger:{each:d/dots.length}},t);
 t+=d+.04;});
tl.to(noz,{opacity:0,duration:.25},t);
drips.forEach(function(p){var L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L});
g.set(drops,{scale:0,transformOrigin:'50% 50%'});
tl.to(drips,{strokeDashoffset:0,duration:1.6,ease:'power1.in',stagger:.14},t-.1).to(drops,{scale:1,duration:.3,stagger:.14},t+1.2);
return tl;}
function tagDone(svg){[].forEach.call(svg.querySelectorAll('.spray circle'),function(c){c.style.opacity=.6})}
