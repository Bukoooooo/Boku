(function(){
 'use strict';
 const panel=document.getElementById('featuredWordPanel');
 const deck=document.getElementById('featuredWordCard');
 if(!panel||!deck)return;
 let activeWordKey='';
 const wordSection=document.getElementById('wordSection');
 const homeView=document.getElementById('wordHomeView');
 const browsePanel=document.getElementById('wordBrowsePanel');
 function recentWords(){
  const selected=typeof getSelectedWord==='function'?getSelectedWord():null;
  const history=typeof viewHistory!=='undefined'&&Array.isArray(viewHistory)?viewHistory:[];
  const values=[];
  history.forEach(spelling=>{
   if(values.length>=3)return;
   const word=typeof getOrCreateHistoryWord==='function'?getOrCreateHistoryWord(spelling):null;
   if(word&&!values.some(item=>String(item.word).toLocaleLowerCase()===String(word.word).toLocaleLowerCase()))values.push(word);
  });
  if(selected&&!values.some(item=>String(item.word).toLocaleLowerCase()===String(selected.word).toLocaleLowerCase()))values.unshift(selected);
  return values.slice(0,3);
 }
 function keyOf(word){return String(word&&word.word||'').toLocaleLowerCase();}
 function show(){
  const words=recentWords();
  if(!words.length){deck.innerHTML='';return;}
  let active=words.findIndex(word=>keyOf(word)===activeWordKey);
  if(active<0)active=0;
  // Home has one Main WordCard only. History belongs in the history section,
  // not as extra stacked cards beneath the featured card.
  const ordered=[words[active]];
  deck.innerHTML='';
  ordered.forEach((word,stackIndex)=>{
   const layer=document.createElement('div');
   layer.className='boku-wordcard-stack-layer'+(stackIndex===0?' is-front':' is-behind stack-'+(stackIndex===1?'left':'right'));
   layer.style.setProperty('--stack-index',String(stackIndex));
   layer.style.setProperty('--stack-side',stackIndex===1?'-1':'1');
   layer.setAttribute('data-stack-word',keyOf(word));
   layer.setAttribute('aria-label',stackIndex===0?'Front WordCard: '+word.word:'Bring '+word.word+' to the front');
   layer.innerHTML=typeof renderWordCard==='function'?renderWordCard(word):'';
   // Bind Home Main WordCard audio directly, bypassing delegated clicks.
   const homeSpeaker=layer.querySelector('.word-listen[data-audio]');
   if(homeSpeaker){
    homeSpeaker.addEventListener('click',event=>{
     event.preventDefault();
     event.stopImmediatePropagation();
     if(typeof window.speak==='function')window.speak(word.word);
     else if(typeof speak==='function')speak(word.word);
    });
   }
   if(typeof bindWordCardActions==='function')bindWordCardActions(layer);
   if(stackIndex>0){
    layer.setAttribute('role','button');
    layer.setAttribute('tabindex','0');
    layer.addEventListener('click',()=>{activeWordKey=keyOf(word);show();});
    layer.addEventListener('keydown',event=>{if(event.key==='Enter'||event.key===' '){event.preventDefault();activeWordKey=keyOf(word);show();}});
   }
   deck.appendChild(layer);
  });
  const front=ordered[0];
  const groupNames={1:'Foundations',2:'Everyday',3:'Challenging',4:'Advanced',5:'Expert'};
  const group=front&&!front.custom&&Number.isInteger(Number(front.group))&&Number(front.group)>0?Number(front.group):null;
  const groupLabel=document.getElementById('featuredWordGroup');
  const categoryLabel=document.getElementById('featuredWordCategory');
  if(groupLabel)groupLabel.textContent=group?'Group '+group:'';
  if(categoryLabel)categoryLabel.textContent=group?(groupNames[group]||''):'';
 }
 function syncHomeVisibility(){
  const active=!!(wordSection&&homeView&&browsePanel&&!wordSection.classList.contains('hidden')&&!homeView.classList.contains('hidden')&&browsePanel.classList.contains('hidden'));
  document.body.classList.toggle('boku-home-view',active);
 }
 document.addEventListener('boku:word-home',syncHomeVisibility);
 document.addEventListener('boku:app-render',()=>{syncHomeVisibility();show();});
 if(typeof MutationObserver!=='undefined'){
  const observer=new MutationObserver(syncHomeVisibility);
  [wordSection,homeView,browsePanel,document.getElementById('topicsSection'),document.getElementById('buildSection'),document.getElementById('partPracticeSection'),document.getElementById('transformSection'),document.getElementById('cheatSection'),document.getElementById('collectionsSection'),document.getElementById('readingSection')].filter(Boolean).forEach(node=>observer.observe(node,{attributes:true,attributeFilter:['class']}));
 }
 const original=window.renderSelectedWord;
 if(typeof original==='function'){
  window.renderSelectedWord=function(){
   const result=original.apply(this,arguments);
   const selected=typeof getSelectedWord==='function'?getSelectedWord():null;
   if(selected)activeWordKey=keyOf(selected);
   show();
   return result;
  };
 }
 document.addEventListener('visibilitychange',()=>{if(!document.hidden)show();});
 show();
 syncHomeVisibility();
})();