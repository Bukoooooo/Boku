/* Desktop Browse renderer using the original Boku search, alphabet, and pagination layout.
   Desktop results remain a word-only index; selecting a word opens its full WordCard.
   Mobile Browse remains independently implemented in browse-topics.js. */
(function(){
 'use strict';
 const bridge=window.BokuBrowseBridge,panel=document.getElementById('wordBrowsePanel');
 if(!bridge||!panel)return;
 const $=id=>document.getElementById(id);
 const search=$('search'),filter=$('filter'),alphabet=$('browseAlphabet');
 const list=$('wordList'),pagination=$('wordPagination'),paginationTop=$('wordPaginationTop');
 const previous=$('prevPage'),next=$('nextPage'),pageInfo=$('pageInfo');
 const previousTop=$('prevPageTop'),nextTop=$('nextPageTop'),pageInfoTop=$('pageInfoTop');
 const pageSelect=$('pageSelect'),pageSelectTop=$('pageSelectTop');
 const summary=$('summary'),title=$('browseTitle'),selectPage=$('collectionSelectPage');
 const letters='ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('');
 let page=0,activeLetter='',selectionMode=false;
 const escape=bridge.esc;
 const words=()=>Array.isArray(bridge.words)?bridge.words.filter(item=>item&&item.word):[];
 function getPageSize(){
  const width=window.innerWidth||document.documentElement.clientWidth;
  const columns=width<=950?3:4;
  return columns*8;
 }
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
  const pageSize=getPageSize();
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
  list.classList.toggle('selection-mode',selectionMode);
  list.innerHTML=visible.map(item=>{
   const spelling=String(item.word),key=bridge.normalizeWordKey(spelling),checked=selected.has(key);
   return '<article class="browse-word-entry '+(checked?'is-selected':'')+'"><button type="button" class="browse-card-select" data-collection-select="'+escape(key)+'" aria-label="'+(checked?'Deselect ':'Select ')+escape(spelling)+'" aria-pressed="'+checked+'" tabindex="'+(selectionMode?'0':'-1')+'"><span aria-hidden="true">'+(checked?'✓':'')+'</span></button><div class="boku-shelf-card secondary-card-view" data-secondary-card-view="true">'+bridge.renderCard(item)+'</div></article>';
  }).join('')||'<p class="muted browse-empty">No words match this filter.</p>';
  list.querySelectorAll('.word-open[data-open-word]').forEach(button=>button.setAttribute('data-desktop-word',button.dataset.openWord));
  const modeButton=$('browseSelectionToggle');
  if(modeButton){modeButton.textContent=selectionMode?'Done':'Select';modeButton.setAttribute('aria-pressed',String(selectionMode));}
  const tools=$('browseSelectionTools');
  if(tools)tools.classList.toggle('selection-tools-active',selectionMode);
  const pageLabel='Page '+(page+1)+' of '+pages;
  pageInfo.textContent=pageLabel;pageInfoTop.textContent=pageLabel;
  const pageOptions=Array.from({length:pages},(_,index)=>'<option value="'+index+'">'+(index+1)+'</option>').join('');
  pageSelect.innerHTML=pageOptions;pageSelectTop.innerHTML=pageOptions;
  pageSelect.value=pageSelectTop.value=String(page);
  previous.disabled=previousTop.disabled=page===0;
  next.disabled=nextTop.disabled=page>=pages-1;
  pagination.classList.toggle('hidden',pages<=1);
  paginationTop.classList.toggle('hidden',pages<=1);
  selectPage.classList.toggle('hidden',visible.length===0);
  bridge.bindCardActions(list);
  bridge.updateSelection();
 }
 search.addEventListener('input',()=>{if(panel.classList.contains('hidden'))bridge.showBrowse();page=0;render();});
 filter.addEventListener('change',()=>{if(panel.classList.contains('hidden'))bridge.showBrowse();page=0;render();});
 alphabet.addEventListener('click',event=>{
  const button=event.target.closest('[data-browse-letter]');
  if(!button||button.disabled)return;
  activeLetter=button.dataset.browseLetter||'';page=0;render();
 });
 list.addEventListener('click',event=>{
  const selector=event.target.closest('[data-collection-select]');
  if(selector){
   event.preventDefault();event.stopPropagation();
   const key=selector.dataset.collectionSelect,selected=bridge.collectionSelection||new Set();
   if(selected.has(key))selected.delete(key);else selected.add(key);
   render();return;
  }
  const button=event.target.closest('[data-desktop-word]');
  if(button&&selectionMode){event.preventDefault();event.stopImmediatePropagation();const key=bridge.normalizeWordKey(button.dataset.desktopWord),selected=bridge.collectionSelection||new Set();if(selected.has(key))selected.delete(key);else selected.add(key);render();}
 },true);
 const goPrevious=()=>{if(page>0){page--;render();}};
 const goNext=()=>{page++;render();};
 previous.addEventListener('click',goPrevious);previousTop.addEventListener('click',goPrevious);
 next.addEventListener('click',goNext);nextTop.addEventListener('click',goNext);
 const jumpToPage=value=>{const target=Number(value);if(!Number.isInteger(target)||target<0)return;page=target;render();};
 pageSelect.addEventListener('change',()=>jumpToPage(pageSelect.value));
 pageSelectTop.addEventListener('change',()=>jumpToPage(pageSelectTop.value));
 const selectionToggle=$('browseSelectionToggle');
 if(selectionToggle)selectionToggle.addEventListener('click',()=>{selectionMode=!selectionMode;if(!selectionMode){/* Keep chosen words until explicitly cleared or added. */}render();});
 window.addEventListener('boku:desktop-browse-open',render);
 window.addEventListener('boku:app-render',render);
 window.addEventListener('resize',()=>{if(!window.matchMedia||!window.matchMedia('(max-width:600px)').matches)render();});
 window.BokuDesktopBrowse={render,get pageSize(){return getPageSize();}};
})();