/* Fresh desktop Browse renderer. Mobile Browse remains owned by browse-topics.js. */
(function(){
 'use strict';
 const mobile=window.matchMedia?window.matchMedia('(max-width:600px)').matches:window.innerWidth<=600;
 if(mobile)return;
 const bridge=window.BokuBrowseBridge;
 const panel=document.getElementById('wordBrowsePanel');
 if(!bridge||!panel)return;
 const $=id=>document.getElementById(id);
 const search=$('search'),filter=$('filter'),alphabet=$('browseAlphabet');
 const list=$('wordList'),pagination=$('wordPagination');
 const previous=$('prevPage'),next=$('nextPage'),pageInfo=$('pageInfo');
 const summary=$('summary'),title=$('browseTitle');
 const selectPage=$('collectionSelectPage');
 const pageSize=25;
 const letters='ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('');
 let page=0,activeLetter='';
 let visibleWords=[];
 const esc=value=>bridge.esc(String(value??''));
 const keyFor=word=>bridge.normalizeWordKey(word);
 function filteredWords(){
  const query=search.value.trim().toLocaleLowerCase('en-US');
  const category=filter.value;
  const favorites=bridge.favorites||new Set();
  const seen=new Set();
  return bridge.words.filter(word=>{
   if(!word||!word.word)return false;
   const spelling=String(word.word);
   const matchesQuery=!query||spelling.toLocaleLowerCase('en-US').includes(query);
   const matchesCategory=category==='all'||
    (category==='favorites'?favorites.has(keyFor(spelling)):
     category==='custom'?Boolean(word.custom):!word.custom&&Number(word.group)===Number(category));
   const key=keyFor(spelling);
   if(!matchesQuery||!matchesCategory||seen.has(key))return false;
   seen.add(key);
   return true;
  }).sort((a,b)=>a.word.localeCompare(b.word,'en',{sensitivity:'base'}));
 }
 function renderAlphabet(words){
  const counts=new Map();
  words.forEach(word=>{
   const letter=String(word.word).charAt(0).toLocaleUpperCase('en-US');
   if(/^[A-Z]$/.test(letter))counts.set(letter,(counts.get(letter)||0)+1);
  });
  if(activeLetter&&!counts.has(activeLetter))activeLetter='';
  alphabet.innerHTML='<button type="button" data-browse-letter="" class="'+(!activeLetter?'active':'')+'" aria-pressed="'+(!activeLetter)+'">All</button>'+
   letters.map(letter=>'<button type="button" data-browse-letter="'+letter+'" '+(counts.has(letter)?'':'disabled')+' class="'+(activeLetter===letter?'active':'')+'" aria-label="'+letter+', '+(counts.get(letter)||0)+' words" aria-pressed="'+(activeLetter===letter)+'">'+letter+'</button>').join('');
 }
 function render(){
  if(panel.classList.contains('hidden'))return;
  const base=filteredWords();
  renderAlphabet(base);
  const matching=activeLetter?base.filter(word=>word.word.toLocaleUpperCase('en-US').startsWith(activeLetter)):base;
  const pageCount=Math.max(1,Math.ceil(matching.length/pageSize));
  page=Math.max(0,Math.min(page,pageCount-1));
  const start=page*pageSize;
  visibleWords=matching.slice(start,start+pageSize);
  const categoryLabel=filter.options[filter.selectedIndex]?.text||'All words';
  title.textContent=search.value.trim()?'Search results':filter.value==='all'?'Explore the words':'Category: '+categoryLabel;
  summary.textContent=matching.length
   ?'Showing '+(start+1)+'–'+Math.min(start+pageSize,matching.length)+' of '+matching.length.toLocaleString()+' words'+(activeLetter?' beginning with '+activeLetter:'')+' · '+base.length.toLocaleString()+' match your filters · '+bridge.words.length.toLocaleString()+' total dictionary words'
   :'No matching words. Try another search, category, or letter. · '+bridge.words.length.toLocaleString()+' total dictionary words';
  const selected=bridge.collectionSelection;
  list.innerHTML=visibleWords.map(word=>{
   const key=keyFor(word.word);
   const checked=selected.has(key);
   return '<article class="desktop-browse-result '+(checked?'is-selected':'')+'">'+
    '<label class="desktop-browse-result-select"><input type="checkbox" data-collection-select="'+esc(key)+'" '+(checked?'checked':'')+' aria-label="Select '+esc(word.word)+' for a collection"><span>Add to collection</span></label>'+
    bridge.renderCard(word)+'</article>';
  }).join('')||'<div class="desktop-browse-empty" role="status"><strong>No matching words</strong><p>Clear a filter or try a different spelling.</p></div>';
  bridge.updateSelection();
  bridge.bindCardActions(list);
  previous.disabled=page===0;
  next.disabled=page>=pageCount-1;
  pageInfo.textContent='Page '+(page+1)+' of '+pageCount;
  pagination.hidden=pageCount<=1;
  selectPage.disabled=visibleWords.length===0;
  selectPage.classList.toggle('hidden',visibleWords.length===0);
 }
 function reset(){page=0;activeLetter='';render();}
 search.addEventListener('input',()=>{if(panel.classList.contains('hidden')&&search.value.trim())bridge.showBrowse();else if(!panel.classList.contains('hidden')&&!search.value.trim()&&filter.value==='all'){bridge.showHome();return}reset()});
 filter.addEventListener('change',()=>{if(panel.classList.contains('hidden')&&filter.value!=='all')bridge.showBrowse();else if(!panel.classList.contains('hidden')&&filter.value==='all'&&!search.value.trim()){bridge.showHome();return}reset()});
 alphabet.addEventListener('click',event=>{
  const button=event.target.closest('[data-browse-letter]');
  if(!button||button.disabled)return;
  activeLetter=button.dataset.browseLetter||'';
  page=0;render();
 });
 previous.addEventListener('click',()=>{if(page>0){page--;render();panel.scrollIntoView({behavior:'smooth',block:'start'})}});
 next.addEventListener('click',()=>{page++;render();panel.scrollIntoView({behavior:'smooth',block:'start'})});
 list.addEventListener('change',event=>{
  const input=event.target.closest('[data-collection-select]');
  if(!input)return;
  const row=input.closest('.desktop-browse-result');
  if(row)row.classList.toggle('is-selected',input.checked);
 });
 selectPage.addEventListener('click',render);
 $('collectionClearSelection').addEventListener('click',event=>{event.stopImmediatePropagation();bridge.collectionSelection.clear();list.querySelectorAll('[data-collection-select]').forEach(input=>{input.checked=false;input.closest('.desktop-browse-result')?.classList.remove('is-selected')});bridge.updateSelection()},true);
 window.addEventListener('boku:desktop-browse-open',()=>{page=0;activeLetter='';render()});
 window.addEventListener('boku:app-render',render);
 window.addEventListener('boku:word-home',()=>{visibleWords=[]});
})();
