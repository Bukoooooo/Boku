/* Desktop Browse renderer using the shared SecondaryWordCardViewer presentation.
   Search, alphabet, pagination, and collection selection remain independent controls.
   Mobile Browse remains independently implemented in browse-topics.js. */
(function(){
 'use strict';
 const bridge=window.BokuBrowseBridge,panel=document.getElementById('wordBrowsePanel');
 if(!bridge||!panel)return;
 const $=id=>document.getElementById(id);
 const search=$('search'),filter=$('filter'),alphabet=$('browseAlphabet');
 const list=$('wordList'),pagination=$('wordPagination');
 const previous=$('prevPage'),next=$('nextPage'),pageInfo=$('pageInfo');
 const summary=$('summary'),title=$('browseTitle'),selectPage=$('collectionSelectPage');
 const pageSize=24,letters='ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('');
 let page=0,activeLetter='';
 const escape=bridge.esc;
 const words=()=>Array.isArray(bridge.words)?bridge.words.filter(item=>item&&item.word):[];
 function filteredWords(){
  const query=search.value.trim().toLocaleLowerCase('en-US');
  const category=filter.value;
  const favorites=bridge.favorites||new Set();
  const seen=new Set();
  return words().filter(item=>{
   const spelling=String(item.word),key=bridge.normalizeWordKey(spelling);
   const queryMatch=!query||spelling.toLocaleLowerCase('en-US').includes(query);
   const categoryMatch=category==='all'||(category==='favorites'?favorites.has(key):category==='custom'?Boolean(item.custom):!item.custom&&Number(item.group)===Number(category));
   if(!queryMatch||!categoryMatch||seen.has(key))return false;
   seen.add(key);return true;
  }).sort((a,b)=>String(a.word).localeCompare(String(b.word),'en',{sensitivity:'base'}));
 }
 function renderLetters(base){
  const totals=new Map();
  base.forEach(item=>{
   const letter=String(item.word).charAt(0).toLocaleUpperCase('en-US');
   if(/^[A-Z]$/.test(letter))totals.set(letter,(totals.get(letter)||0)+1);
  });
  if(activeLetter&&!totals.has(activeLetter))activeLetter='';
  alphabet.innerHTML='<button type="button" data-browse-letter="" class="alphabet-all '+(!activeLetter?'active':'')+'" aria-pressed="'+(!activeLetter)+'">All</button>'+
   letters.map(letter=>'<button type="button" data-browse-letter="'+letter+'" '+(totals.has(letter)?'':'disabled')+' class="'+(activeLetter===letter?'active':'')+'" aria-label="'+letter+', '+(totals.get(letter)||0)+' words" aria-pressed="'+(activeLetter===letter)+'">'+letter+'</button>').join('');
 }
 function render(){
  if((window.matchMedia&&window.matchMedia('(max-width:600px)').matches)||panel.classList.contains('hidden'))return;
  const base=filteredWords();
  renderLetters(base);
  const matches=activeLetter?base.filter(item=>String(item.word).toLocaleUpperCase('en-US').startsWith(activeLetter)):base;
  const pages=Math.max(1,Math.ceil(matches.length/pageSize));
  page=Math.max(0,Math.min(page,pages-1));
  const start=page*pageSize,visible=matches.slice(start,start+pageSize);
  const end=Math.min(start+pageSize,matches.length);
  const category=filter.value;
  title.textContent=search.value.trim()?'Search results for "'+search.value.trim()+'"':category==='all'?'Browse all words':'Category: '+(filter.options[filter.selectedIndex]?.text||'Selected');
  summary.textContent=matches.length?'Showing '+(start+1)+'–'+end+' of '+matches.length.toLocaleString()+' matching words'+(activeLetter?' · '+activeLetter+' words':'')+' · '+base.length.toLocaleString()+' match your filters · '+words().length.toLocaleString()+' total':'No matching words'+(activeLetter?' beginning with '+activeLetter:'')+' · '+base.length.toLocaleString()+' match your filters · '+words().length.toLocaleString()+' total';
  const selected=bridge.collectionSelection||new Set();
  list.innerHTML=visible.map(item=>{
   const key=bridge.normalizeWordKey(String(item.word)),checked=selected.has(key);
   return '<article class="browse-word-entry '+(checked?'is-selected':'')+'"><input class="browse-card-select" type="checkbox" data-collection-select="'+escape(key)+'" '+(checked?'checked':'')+' aria-label="Select '+escape(item.word)+'"><div class="secondary-card-view" data-secondary-card-view="true">'+bridge.renderCard(item)+'</div></article>';
  }).join('')||'<p class="muted browse-empty">No words match this filter.</p>';
  bridge.bindCardActions(list);
  pageInfo.textContent='Page '+(page+1)+' of '+pages;
  previous.disabled=page===0;next.disabled=page>=pages-1;
  pagination.classList.toggle('hidden',pages<=1);
  selectPage.classList.toggle('hidden',visible.length===0);
  bridge.updateSelection();
 }
 search.addEventListener('input',()=>{if(panel.classList.contains('hidden'))bridge.showBrowse();page=0;render();});
 filter.addEventListener('change',()=>{if(panel.classList.contains('hidden'))bridge.showBrowse();page=0;render();});
 alphabet.addEventListener('click',event=>{
  const button=event.target.closest('[data-browse-letter]');
  if(!button||button.disabled)return;
  activeLetter=button.dataset.browseLetter||'';page=0;render();
 });
 list.addEventListener('change',event=>{
  const checkbox=event.target.closest('[data-collection-select]');
  if(!checkbox)return;
  const entry=checkbox.closest('.browse-word-entry');
  if(entry)entry.classList.toggle('is-selected',checkbox.checked);
 });
 previous.addEventListener('click',()=>{if(page>0){page--;render();}});
 next.addEventListener('click',()=>{page++;render();});
 window.addEventListener('boku:desktop-browse-open',render);
 window.addEventListener('boku:app-render',render);
 window.addEventListener('resize',()=>{if(!window.matchMedia||!window.matchMedia('(max-width:600px)').matches)render();});
 window.BokuDesktopBrowse={render,get pageSize(){return pageSize;}};
})();