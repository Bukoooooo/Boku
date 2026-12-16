(function(){
 'use strict';
 const stage=document.getElementById('featuredWordStage');
 const left=document.getElementById('featuredWordLeft');
 const center=document.getElementById('featuredWordCard');
 const right=document.getElementById('featuredWordRight');
 const positionLabel=document.getElementById('featuredWordPosition');
 if(!stage||!left||!center||!right)return;
 let slots={left:left,center:center,right:right};
 let entries=[],activeIndex=0,timer=null,motionTimer=null,moving=false;
 const reduced=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
 const wordSection=document.getElementById('wordSection');
 const homeView=document.getElementById('wordHomeView');
 const browsePanel=document.getElementById('wordBrowsePanel');
 function keyOf(word){return String(word&&(word.word||word.spelling)||'').trim().toLocaleLowerCase('en-US');}
 function normalizeWord(value){
  if(value&&typeof value==='object'&&(value.word||value.spelling))return value;
  return typeof getOrCreateHistoryWord==='function'?getOrCreateHistoryWord(String(value||'')):null;
 }
 function recentWords(){
  const values=[],seen=new Set();
  function add(value){
   const word=normalizeWord(value),key=keyOf(word);
   if(word&&key&&!seen.has(key)){seen.add(key);values.push(word);}
  }
  const selected=typeof getSelectedWord==='function'?getSelectedWord():null;
  add(selected);
  const history=typeof viewHistory!=='undefined'&&Array.isArray(viewHistory)?viewHistory:[];
  history.forEach(add);
  if(typeof words!=='undefined'&&Array.isArray(words)){
   words.forEach(function(word){if(values.length<Math.max(3,values.length))add(word);});
   if(values.length<3)words.forEach(add);
  }
  return values;
 }
 function wordAt(index){
  if(!entries.length)return null;
  return entries[((index%entries.length)+entries.length)%entries.length];
 }
 function renderSlot(slot,index){
  const word=wordAt(index);
  slot.dataset.word=keyOf(word);
  slot.innerHTML=word&&typeof renderWordCard==='function'?renderWordCard(word):'';
  if(typeof bindWordCardActions==='function')bindWordCardActions(slot);
  const label=slot.dataset.position==='center'?'Current WordCard':(slot.dataset.position==='left'?'Previous WordCard. Activate to bring it to the centre.':'Next WordCard. Activate to bring it to the centre.');
  slot.setAttribute('aria-label',label+(word?' '+(word.word||word.spelling):''));
 }
 function setPositions(){
  Object.keys(slots).forEach(function(name){
   const slot=slots[name];
   slot.dataset.position=name;
   slot.id=name==='center'?'featuredWordCard':(name==='left'?'featuredWordLeft':'featuredWordRight');
   slot.classList.toggle('is-current',name==='center');
   slot.tabIndex=name==='center'?-1:0;
   slot.setAttribute('aria-label',name==='center'?'Current WordCard':'Activate to bring this WordCard to the centre.');
  });
 }
 function renderAll(){
  setPositions();
  renderSlot(slots.left,activeIndex-1);
  renderSlot(slots.center,activeIndex);
  renderSlot(slots.right,activeIndex+1);
  if(positionLabel)positionLabel.textContent='Showing WordCard '+(activeIndex+1)+' of '+entries.length;
 }
 function move(direction){
  if(moving||entries.length<3)return;
  moving=true;
  const old=slots;
  if(direction>0){
   slots={left:old.center,center:old.right,right:old.left};
   activeIndex=(activeIndex+1)%entries.length;
  }else{
   slots={left:old.right,center:old.left,right:old.center};
   activeIndex=(activeIndex-1+entries.length)%entries.length;
  }
  setPositions();
  if(positionLabel)positionLabel.textContent='Showing WordCard '+(activeIndex+1)+' of '+entries.length;
  window.clearTimeout(motionTimer);
  motionTimer=window.setTimeout(function(){
   const far=direction>0?slots.right:slots.left;
   renderSlot(far,activeIndex+(direction>0?1:-1));
   moving=false;
  },720);
 }
 function stop(){if(timer){window.clearInterval(timer);timer=null;}}
 function start(){
  stop();
  if(!reduced&&!document.hidden&&document.body.classList.contains('boku-home-view')&&!stage.matches(':hover')&&!stage.matches(':focus-within')){
   timer=window.setInterval(function(){move(1);},7800);
  }
 }
 function syncHomeVisibility(){
  const homeIsActive=!!(wordSection&&homeView&&browsePanel&&!wordSection.classList.contains('hidden')&&!homeView.classList.contains('hidden')&&browsePanel.classList.contains('hidden'));
  document.body.classList.toggle('boku-home-view',homeIsActive);
  if(!homeIsActive)stop();else start();
 }
 function refresh(){
  entries=recentWords();
  if(entries.length<3&&typeof words!=='undefined'&&Array.isArray(words))words.forEach(function(word){if(entries.length<3){const normalized=normalizeWord(word);if(normalized&&!entries.some(item=>keyOf(item)===keyOf(normalized)))entries.push(normalized);}});
  activeIndex=0;
  renderAll();
  start();
 }
 [left,center,right].forEach(function(slot){
  slot.addEventListener('click',function(event){
   if(slot.dataset.position==='center'||event.target.closest('button,input,textarea,select,a,[role="button"],[data-word-action]'))return;
   move(slot.dataset.position==='left'?-1:1);
   stop();
   window.setTimeout(start,760);
  });
  slot.addEventListener('keydown',function(event){
   if((event.key==='Enter'||event.key===' ')&&slot.dataset.position!=='center'){event.preventDefault();move(slot.dataset.position==='left'?-1:1);stop();window.setTimeout(start,760);}
  });
 });
 stage.addEventListener('mouseenter',stop);
 stage.addEventListener('mouseleave',start);
 stage.addEventListener('focusin',stop);
 stage.addEventListener('focusout',function(event){if(!stage.contains(event.relatedTarget))start();});
 document.addEventListener('visibilitychange',function(){if(document.hidden)stop();else start();});
 document.addEventListener('boku:word-home',syncHomeVisibility);
 document.addEventListener('boku:app-render',syncHomeVisibility);
 if(typeof MutationObserver!=='undefined'){
  const observer=new MutationObserver(syncHomeVisibility);
  [wordSection,homeView,browsePanel,document.getElementById('topicsSection'),document.getElementById('buildSection'),document.getElementById('partPracticeSection'),document.getElementById('transformSection'),document.getElementById('cheatSection'),document.getElementById('collectionsSection'),document.getElementById('readingSection')].filter(Boolean).forEach(node=>observer.observe(node,{attributes:true,attributeFilter:['class']}));
 }
 const original=window.renderSelectedWord;
 if(typeof original==='function'){
  window.renderSelectedWord=function(){
   const result=original.apply(this,arguments);
   refresh();
   return result;
  };
 }
 refresh();
 syncHomeVisibility();
})();