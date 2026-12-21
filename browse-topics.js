/* Alphabetical Browse renderer. Vocabulary Topics live in vocabulary-topics.js. */
(function(){


 const mobileBrowseQuery=window.matchMedia?window.matchMedia('(max-width:600px)'):{matches:window.innerWidth<=600};
 function disableMobileSpellingCorrections(){
  if(!mobileBrowseQuery.matches)return;
  document.querySelectorAll('#morphAnswer,#changeAnswer,#newWord,[data-answer],[data-practice-answer]').forEach(input=>{
   input.setAttribute('autocorrect','off');
   input.setAttribute('autocapitalize','off');
   input.setAttribute('autocomplete','off');
   input.setAttribute('spellcheck','false');
  });
 }
 function showTopics(){if(window.BokuVocabularyTopicsShow)window.BokuVocabularyTopicsShow();}
 function renderTopics(){if(window.BokuVocabularyTopicsRender)window.BokuVocabularyTopicsRender();}
 document.getElementById('tabTopics').addEventListener('click',showTopics);
 function initializeMobileBrowse(){
 if(!mobileBrowseQuery.matches)return;
 disableMobileSpellingCorrections();
 if(window.__bokuMobileBrowseInitialized){
  const browsePanel=document.getElementById('wordBrowsePanel');
  if(browsePanel&&!browsePanel.classList.contains('hidden')){
   document.body.classList.add('browse-view-active','mobile-browse-active');
   if(window.BokuMobileBrowseRender)window.BokuMobileBrowseRender();
  }
  return;
 }
 window.__bokuMobileBrowseInitialized=true;
 // Independent Browse renderer. It consumes the app's shared vocabulary and
 // collection state, but owns its own DOM, filtering, paging, and compact rows.
 let browsePage=0;
 let activeLetter='';
 const pageSize=16;
 function allWords(){const source=window.BokuBrowseBridge?.words;return Array.isArray(source)?source.filter(w=>w&&w.word):[];}
 const alphabet='ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('');
 const panel=document.getElementById('wordBrowsePanel');
 const search=document.getElementById('search');
 const category=document.getElementById('filter');
 const letterNav=document.getElementById('browseAlphabet');
 const listRoot=document.getElementById('wordList');
 const pageNav=document.getElementById('wordPagination');
 const esc=value=>window.BokuBrowseBridge.esc(String(value??''));
 function baseWords(){
  const query=search.value.trim().toLocaleLowerCase();
  const selectedCategory=category.value;
  const favorites=window.BokuBrowseBridge.favorites||new Set();
  return allWords().filter(word=>{
   const spelling=String(word.word||'');
   const matchesQuery=!query||spelling.toLocaleLowerCase().includes(query);
   const matchesCategory=selectedCategory==='all'||
    (selectedCategory==='favorites'?favorites.has(BokuWordCard.favoriteKey(spelling)):
     selectedCategory==='custom'?Boolean(word.custom):!word.custom&&Number(word.group)===Number(selectedCategory));
   return matchesQuery&&matchesCategory;
  }).sort((a,b)=>a.word.localeCompare(b.word,'en',{sensitivity:'base'}));
 }
 function renderLetterNav(words){
  const counts=new Map();
  words.forEach(word=>{const letter=word.word.charAt(0).toLocaleUpperCase();counts.set(letter,(counts.get(letter)||0)+1)});
  if(activeLetter&&!counts.has(activeLetter))activeLetter='';
  letterNav.innerHTML='<button type="button" data-letter="" class="'+(!activeLetter?'active':'')+'" aria-pressed="'+(!activeLetter)+'">All</button>'+
   alphabet.map(letter=>'<button type="button" data-letter="'+letter+'" '+(counts.has(letter)?'':'disabled')+' class="'+(activeLetter===letter?'active':'')+'" aria-label="'+letter+', '+(counts.get(letter)||0)+' words" aria-pressed="'+(activeLetter===letter)+'">'+letter+'</button>').join('');
 }
 function renderPageNavigation(pageCount){
  const buttons=[];
  const start=Math.max(0,Math.min(pageCount-1,browsePage)-2);
  const end=Math.min(pageCount-1,start+4);
  if(browsePage>0)buttons.push('<button type="button" data-browse-page="'+(browsePage-1)+'" aria-label="Previous page">‹</button>');
  for(let page=start;page<=end;page++)buttons.push('<button type="button" data-browse-page="'+page+'" class="'+(page===browsePage?'active':'')+'" '+(page===browsePage?'aria-current="page"':'')+'>'+(page+1)+'</button>');
  if(browsePage<pageCount-1)buttons.push('<button type="button" data-browse-page="'+(browsePage+1)+'" aria-label="Next page">›</button>');
  pageNav.innerHTML=buttons.join('');
  pageNav.style.display='flex';
 }
 function renderBrowse(){
  if(!mobileBrowseQuery.matches||!panel||panel.classList.contains('hidden'))return;
  const base=baseWords();
  renderLetterNav(base);
  const filtered=activeLetter?base.filter(word=>word.word.toLocaleUpperCase().startsWith(activeLetter)):base;
  const pageCount=Math.max(1,Math.ceil(filtered.length/pageSize));
  browsePage=Math.max(0,Math.min(browsePage,pageCount-1));
  const start=browsePage*pageSize;
  const visible=filtered.slice(start,start+pageSize);
  const title=search.value.trim()?'Search results':(category.value==='all'?'Browse all words':'Browse '+category.options[category.selectedIndex].text);
  document.getElementById('browseTitle').textContent=title;
  document.getElementById('summary').textContent=filtered.length
   ?'Showing '+(start+1)+'–'+Math.min(start+pageSize,filtered.length)+' of '+filtered.length.toLocaleString()+' words'+(activeLetter?' beginning with '+activeLetter:'')+' · '+base.length.toLocaleString()+' match your filters'
   :'No words match this search or filter.';
  const selected=window.BokuBrowseBridge.collectionSelection;
  listRoot.innerHTML=visible.map(word=>{
   const key=normalizeWordKey(word.word);
   const checked=selected.has(key);
   return '<article class="browse-word-entry '+(checked?'is-selected':'')+'">'+
    '<input type="checkbox" data-collection-select="'+esc(key)+'" '+(checked?'checked':'')+' aria-label="Select '+esc(word.word)+'">'+
    '<button type="button" class="browse-word-tile" data-open-word="'+esc(word.word)+'">'+esc(word.word)+'</button></article>';
  }).join('')||'<p class="browse-empty" role="status">No words found. Try another search, category, or letter.</p>';
  document.getElementById('wireframeCategory').value=category.value;
  updateCollectionSelection();
  renderPageNavigation(pageCount);
 }
 window.BokuMobileBrowseRender=renderBrowse;
 listRoot.addEventListener('click',event=>{
  const button=event.target.closest('[data-open-word]');
  if(!button||!listRoot.contains(button))return;
  window.BokuBrowseBridge.openWord(button.dataset.openWord);
 });
 const originalRender=render;
 render=function(){
  originalRender();
  try{renderBrowse()}catch(error){console.error('Browse rendering error:',error);listRoot.innerHTML='<p class="browse-empty" role="status">Browse could not load the word list. Please reload Boku.</p>';}
 };
 letterNav.addEventListener('click',event=>{
  const button=event.target.closest('[data-letter]');
  if(!button||button.disabled)return;
  activeLetter=button.dataset.letter;
  browsePage=0;
  renderBrowse();
 });
 search.addEventListener('input',()=>{browsePage=0;activeLetter='';renderBrowse()});
 category.addEventListener('change',()=>{browsePage=0;activeLetter='';renderBrowse()});
 pageNav.addEventListener('click',event=>{
  const button=event.target.closest('[data-browse-page]');
  if(!button)return;
  browsePage=Number(button.dataset.browsePage)||0;
  renderBrowse();
 });
 listRoot.addEventListener('change',event=>{
  const checkbox=event.target.closest('[data-collection-select]');
  if(!checkbox)return;
  const row=checkbox.closest('.browse-word-entry');
  if(row)row.classList.toggle('is-selected',checkbox.checked);
  const count=window.BokuBrowseBridge.collectionSelection.size;
  document.getElementById('collectionSelectionCount').textContent=count;
  document.getElementById('collectionAddSelected').disabled=!count;
 });
 document.getElementById('tabBrowse').addEventListener('click',()=>{
  document.body.classList.add('browse-view-active','mobile-browse-active');
  document.getElementById('topicsSection').classList.add('hidden');
  browsePage=0;activeLetter='';
  requestAnimationFrame(()=>renderBrowse());
 });
 document.getElementById('tabWords').addEventListener('click',()=>{
  document.body.classList.remove('browse-view-active','mobile-browse-active');
  document.getElementById('topicsSection').classList.add('hidden');
 });
 const originalShowWordHome=showWordHome;
 showWordHome=function(){
  document.body.classList.remove('browse-view-active','mobile-browse-active');
  return originalShowWordHome();
 };
 document.getElementById('tabReading').addEventListener('click',()=>document.body.classList.remove('browse-view-active','mobile-browse-active'));
 if(!panel.classList.contains('hidden'))renderBrowse();

 }
 if(typeof mobileBrowseQuery.addEventListener==='function')mobileBrowseQuery.addEventListener('change',()=>{
  if(mobileBrowseQuery.matches)initializeMobileBrowse();
  else{
   document.body.classList.remove('browse-view-active','mobile-browse-active');
   if(window.BokuDesktopBrowse)window.BokuDesktopBrowse.render();
  }
 });
 initializeMobileBrowse();
})();