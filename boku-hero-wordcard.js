(function(){
 'use strict';
 const stage=document.querySelector('[data-wordcard-stack]');
 const sink=document.getElementById('featuredWordCard');
 if(!stage||!sink)return;

 const reduced=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
 const motionMs=reduced?0:620;
 const wordKey=value=>String(value||'').trim().toLocaleLowerCase('en-US');
 let deck=[];
 let activeIndex=0;
 let slots={left:null,center:null,right:null};
 let navigating=false;
 let rebuilding=false;
 let homeActive=false;

 const wordSection=document.getElementById('wordSection');
 const homeView=document.getElementById('wordHomeView');
 const browsePanel=document.getElementById('wordBrowsePanel');

 function getActiveWord(){
  return typeof getSelectedWord==='function'?getSelectedWord():null;
 }
 function getHistoryWords(){
  const history=typeof viewHistory!=='undefined'&&Array.isArray(viewHistory)?viewHistory:[];
  return history.map(spelling=>typeof getOrCreateHistoryWord==='function'?getOrCreateHistoryWord(spelling):null).filter(Boolean);
 }
 function addUnique(list,word,seen){
  if(!word||!word.word)return;
  const key=wordKey(word.word);
  if(!key||seen.has(key))return;
  seen.add(key);
  list.push(word);
 }
 function buildDeck(){
  const active=getActiveWord();
  const next=[],seen=new Set();
  addUnique(next,active,seen);
  getHistoryWords().forEach(word=>addUnique(next,word,seen));
  const source=typeof words!=='undefined'&&Array.isArray(words)?words:[];
  source.forEach(word=>addUnique(next,word,seen));
  if(next.length<3)return;
  deck=next;
  activeIndex=0;
 }
 function renderCard(slot,word){
  if(!slot||!word)return;
  slot.dataset.word=word.word;
  const content=slot.querySelector('.boku-stack-card-content');
  content.innerHTML=typeof renderWordCard==='function'?renderWordCard(word):'';
  updateSlotState(slot,slot.dataset.position);
  if(typeof bindWordCardActions==='function')bindWordCardActions(stage);
 }
 function updateSlotState(slot,position){
  if(!slot)return;
  slot.dataset.position=position;
  slot.classList.remove('is-left','is-center','is-right');
  slot.classList.add('is-'+position);
  const center=position==='center';
  slot.setAttribute('role',center?'group':'button');
  slot.setAttribute('tabindex',center?'-1':'0');
  slot.setAttribute('aria-label',center?'Featured WordCard: '+(slot.dataset.word||''):'Bring '+(slot.dataset.word||'')+' to the centre');
  slot.setAttribute('aria-hidden','false');
  const content=slot.querySelector('.boku-stack-card-content');
  if(content){
   content.inert=!center;
   content.setAttribute('aria-hidden',String(!center));
  }
 }
 function assignSlots(){
  const leftIndex=(activeIndex+deck.length-1)%deck.length;
  const rightIndex=(activeIndex+1)%deck.length;
  renderCard(slots.left,deck[leftIndex]);
  renderCard(slots.center,deck[activeIndex]);
  renderCard(slots.right,deck[rightIndex]);
  updateSlotState(slots.left,'left');
  updateSlotState(slots.center,'center');
  updateSlotState(slots.right,'right');
 }
 function createSlots(){
  stage.innerHTML='';
  ['left','center','right'].forEach(position=>{
   const slot=document.createElement('div');
   slot.className='boku-stack-card is-'+position;
   slot.dataset.position=position;
   const content=document.createElement('div');
   content.className='boku-stack-card-content';
   slot.appendChild(content);
   slot.addEventListener('keydown',event=>{
    if(slot.dataset.position==='center')return;
    if(event.key==='Enter'||event.key===' '){event.preventDefault();event.stopPropagation();navigate(slot.dataset.position==='left'?-1:1);}
   });
   stage.appendChild(slot);
   slots[position]=slot;
  });
 }
 function rebuild(){
  if(rebuilding)return;
  rebuilding=true;
  buildDeck();
  if(deck.length===3){
   createSlots();
   assignSlots();
   if(typeof bindWordCardActions==='function')bindWordCardActions(stage);
  }
  rebuilding=false;
 }
 function updatePositions(){
  updateSlotState(slots.left,'left');
  updateSlotState(slots.center,'center');
  updateSlotState(slots.right,'right');
 }
 function navigate(direction){
  if(navigating||deck.length<3||!homeActive)return;
  navigating=true;
  activeIndex=(activeIndex+direction+deck.length)%deck.length;
  const previous=slots;
  if(direction<0){
   slots={left:previous.right,center:previous.left,right:previous.center};
  }else{
   slots={left:previous.center,center:previous.right,right:previous.left};
  }
  updatePositions();
  const selected=deck[activeIndex];
  if(selected&&typeof openWordCard==='function'){
   rebuilding=true;
   openWordCard(selected.word,false);
   rebuilding=false;
  }
  const farSlot=direction<0?slots.left:slots.right;
  const farIndex=(activeIndex+(direction<0?-1:1)+deck.length)%deck.length;
  window.setTimeout(()=>{
   renderCard(farSlot,deck[farIndex]);
   navigating=false;
  },motionMs+30);
 }
 function syncHomeVisibility(){
  homeActive=!!(wordSection&&homeView&&browsePanel&&!wordSection.classList.contains('hidden')&&!homeView.classList.contains('hidden')&&browsePanel.classList.contains('hidden'));
  document.body.classList.toggle('boku-home-view',homeActive);
 }
 document.addEventListener('boku:word-home',syncHomeVisibility);
 document.addEventListener('boku:app-render',syncHomeVisibility);
 if(typeof MutationObserver!=='undefined'){
  const observer=new MutationObserver(syncHomeVisibility);
  [wordSection,homeView,browsePanel,document.getElementById('topicsSection'),document.getElementById('buildSection'),document.getElementById('partPracticeSection'),document.getElementById('transformSection'),document.getElementById('cheatSection'),document.getElementById('collectionsSection'),document.getElementById('readingSection')].filter(Boolean).forEach(node=>observer.observe(node,{attributes:true,attributeFilter:['class']}));
 }

 stage.addEventListener('click',event=>{
  const slot=event.target.closest('.boku-stack-card');
  if(!slot||!stage.contains(slot)||slot.dataset.position==='center')return;
  navigate(slot.dataset.position==='left'?-1:1);
 });
 stage.addEventListener('keydown',event=>{
  const slot=event.target.closest('.boku-stack-card');
  if(!slot||slot.dataset.position==='center')return;
  if(event.key==='Enter'||event.key===' '){
   event.preventDefault();
   navigate(slot.dataset.position==='left'?-1:1);
  }
 });
 let pointerStart=null;
 stage.addEventListener('pointerdown',event=>{pointerStart=event.clientX;},{passive:true});
 stage.addEventListener('pointerup',event=>{
  if(pointerStart===null)return;
  const distance=event.clientX-pointerStart;
  pointerStart=null;
  if(Math.abs(distance)>55)navigate(distance>0?-1:1);
 });
 stage.addEventListener('pointercancel',()=>{pointerStart=null;});

 const original=window.renderSelectedWord;
 if(typeof original==='function'){
  window.renderSelectedWord=function(){
   const result=original.apply(this,arguments);
   if(!rebuilding){rebuild();syncHomeVisibility();}
   return result;
  };
 }
 rebuild();
 syncHomeVisibility();
})();