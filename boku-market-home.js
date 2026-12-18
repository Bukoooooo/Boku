(function(){'use strict';
const carousel=document.querySelector('.boku-hero-carousel');
const slides=[...document.querySelectorAll('[data-hero-slide]')];
const dots=[...document.querySelectorAll('[data-hero-dot]')];
if(!carousel||!slides.length)return;
let active=0,timer=null,userPaused=false;
const autoplayToggle=carousel.querySelector('.boku-hero-autoplay-toggle');
const reducedMotion=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
function show(i){
 active=(i+slides.length)%slides.length;
 slides.forEach((slide,n)=>{
  const current=n===active;
  slide.classList.toggle('is-active',current);
  slide.setAttribute('aria-hidden',String(!current));
 });
 dots.forEach((dot,n)=>{
  const current=n===active;
  dot.classList.toggle('is-active',current);
  dot.setAttribute('aria-pressed',String(current));
 });
}
function pause(){if(timer){clearInterval(timer);timer=null;}}
function restart(explicitResume=false){
 pause();
 const interactionPaused=carousel.matches(':focus-within')||carousel.matches(':hover');
 if(!userPaused&&!reducedMotion&&!document.hidden&&(!interactionPaused||explicitResume)){
  timer=setInterval(()=>show(active+1),6500);
 }
}
if(autoplayToggle)autoplayToggle.addEventListener('click',()=>{
 userPaused=!userPaused;
 autoplayToggle.setAttribute('aria-pressed',String(userPaused));
 autoplayToggle.setAttribute('aria-label',userPaused?'Play automatic highlights':'Pause automatic highlights');
 autoplayToggle.title=userPaused?'Play automatic highlights':'Pause automatic highlights';
 autoplayToggle.textContent=userPaused?'▶':'Ⅱ';
 restart(!userPaused);
});
dots.forEach(dot=>dot.addEventListener('click',()=>{show(Number(dot.dataset.heroDot));restart();}));
carousel.querySelector('.hero-prev')?.addEventListener('click',()=>{show(active-1);restart();});
carousel.querySelector('.hero-next')?.addEventListener('click',()=>{show(active+1);restart();});
carousel.addEventListener('mouseenter',pause);
carousel.addEventListener('mouseleave',restart);
carousel.addEventListener('focusin',pause);
carousel.addEventListener('focusout',event=>{if(!carousel.contains(event.relatedTarget))restart();});
document.addEventListener('visibilitychange',restart);
show(0);restart();

document.querySelectorAll('[data-boku-target],[data-hero-action]').forEach(button=>button.addEventListener('click',()=>{
 const target=button.dataset.bokuTarget||button.dataset.heroAction;
 document.getElementById(target)?.click();
}));
const shelf=document.getElementById('bokuWordShelfGrid');
if(!shelf)return;
let tries=0;
function fill(){
 if(typeof words==='undefined'||!Array.isArray(words)||!words.length){
  if(++tries<80)setTimeout(fill,150);
  else shelf.textContent='Browse the dictionary to explore all words.';
  return;
 }
 // Shuffle a copy so the shelf shows a fresh, unbiased sample without changing dictionary order.
  const randomWords=[...words];
  for(let i=randomWords.length-1;i>0;i--){
   const j=Math.floor(Math.random()*(i+1));
   [randomWords[i],randomWords[j]]=[randomWords[j],randomWords[i]];
  }
  shelf.innerHTML=randomWords.slice(0,12).map(word=>{
  try{return '<div class="boku-shelf-card secondary-card-view" data-secondary-card-view="true">'+renderWordCard(word)+'</div>';}
  catch(error){return '';}
 }).join('');
 if(typeof bindWordCardActions==='function')bindWordCardActions(shelf);
}
fill();
})();