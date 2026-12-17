(function(){
 'use strict';
 const panel=document.getElementById('featuredWordPanel');
 const card=document.getElementById('featuredWordCard');
 const position=document.querySelector('[data-hero-word-position]');
 const previous=document.querySelector('[data-hero-word-prev]');
 const next=document.querySelector('[data-hero-word-next]');
 if(!panel||!card||!position||!previous||!next)return;
 let index=0,timer=null,pair=[];
 const reduced=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
 const wordSection=document.getElementById('wordSection');
 const homeView=document.getElementById('wordHomeView');
 const browsePanel=document.getElementById('wordBrowsePanel');
 function syncHomeVisibility(){
  const homeIsActive=!!(wordSection&&homeView&&browsePanel&&!wordSection.classList.contains('hidden')&&!homeView.classList.contains('hidden')&&browsePanel.classList.contains('hidden'));
  document.body.classList.toggle('boku-home-view',homeIsActive);
  if(!homeIsActive)stop();else start();
 }
 document.addEventListener('boku:word-home',syncHomeVisibility);
 document.addEventListener('boku:app-render',syncHomeVisibility);
 if(typeof MutationObserver!=='undefined'){
  const observer=new MutationObserver(syncHomeVisibility);
  [wordSection,homeView,browsePanel,document.getElementById('topicsSection'),document.getElementById('buildSection'),document.getElementById('partPracticeSection'),document.getElementById('transformSection'),document.getElementById('cheatSection'),document.getElementById('collectionsSection'),document.getElementById('readingSection')].filter(Boolean).forEach(node=>observer.observe(node,{attributes:true,attributeFilter:['class']}));
 }

 function recentWords(){
  const selected=typeof getSelectedWord==='function'?getSelectedWord():null;
  const history=typeof viewHistory!=='undefined'&&Array.isArray(viewHistory)?viewHistory:[];
  const values=[];
  history.forEach(spelling=>{
   if(values.length>=3)return;
   const word=typeof getOrCreateHistoryWord==='function'?getOrCreateHistoryWord(spelling):null;
   if(word&&!values.some(item=>String(item.word).toLowerCase()===String(word.word).toLowerCase()))values.push(word);
  });
  if(selected&&values.length<3&&!values.some(item=>String(item.word).toLowerCase()===String(selected.word).toLowerCase()))values.push(selected);
  return values;
 }
 function show(which){
  pair=recentWords();
  if(!pair.length){position.textContent='0 / 0';return;}
  index=((which%pair.length)+pair.length)%pair.length;
  const word=pair[index];
  card.innerHTML=typeof renderWordCard==='function'?renderWordCard(word):'';
  if(typeof bindWordCardActions==='function')bindWordCardActions(card);
  const groupNames={1:'Foundations',2:'Everyday',3:'Challenging',4:'Advanced',5:'Expert'};
  const group=word&&!word.custom&&Number.isInteger(Number(word.group))&&Number(word.group)>0?Number(word.group):null;
  const groupLabel=document.getElementById('featuredWordGroup');
  const categoryLabel=document.getElementById('featuredWordCategory');
  if(groupLabel)groupLabel.textContent=group?'Group '+group:'';
  if(categoryLabel)categoryLabel.textContent=group?(groupNames[group]||''):'';
  position.textContent=(index+1)+' / '+pair.length;
  previous.disabled=pair.length<2;
  next.disabled=pair.length<2;
 }
 function stop(){if(timer){clearInterval(timer);timer=null;}}
 function start(){
  stop();
  pair=recentWords();
  if(!reduced&&pair.length>1&&!document.hidden&&document.body.classList.contains('boku-home-view'))timer=setInterval(()=>show(index+1),6500);
 }
 previous.addEventListener('click',()=>{show(index-1);start();});
 next.addEventListener('click',()=>{show(index+1);start();});
 document.addEventListener('visibilitychange',()=>document.hidden?stop():start());
 const original=window.renderSelectedWord;
 if(typeof original==='function'){
  window.renderSelectedWord=function(){
   const result=original.apply(this,arguments);
   show(0);
   start();
   return result;
  };
 }
 show(0);
 syncHomeVisibility();
 start();
})();