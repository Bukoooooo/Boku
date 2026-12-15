/* Rebuilt desktop Browse. Mobile Browse remains independently implemented in browse-topics.js. */
(function(){
 'use strict';
 if(window.matchMedia&&window.matchMedia('(max-width:600px)').matches)return;
 const bridge=window.BokuBrowseBridge,panel=document.getElementById('wordBrowsePanel');
 if(!bridge||!panel)return;
 const $=id=>document.getElementById(id),search=$('search'),filter=$('filter');
 const pageSize=96,letters='ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('');
 let page=0,activeLetter='',root,grid,letterNav,status,pageInfo,previous,next,reset;
 const escape=bridge.esc,words=()=>Array.isArray(bridge.words)?bridge.words.filter(item=>item&&item.word):[];
 function filteredWords(){
  const query=search.value.trim().toLocaleLowerCase('en-US'),category=filter.value,favorites=bridge.favorites||new Set(),seen=new Set();
  return words().filter(item=>{
   const spelling=String(item.word),key=bridge.normalizeWordKey(spelling);
   const queryMatch=!query||spelling.toLocaleLowerCase('en-US').includes(query);
   const categoryMatch=category==='all'||(category==='favorites'?favorites.has(key):category==='custom'?Boolean(item.custom):!item.custom&&Number(item.group)===Number(category));
   if(!queryMatch||!categoryMatch||seen.has(key))return false;seen.add(key);return true;
  }).sort((a,b)=>String(a.word).localeCompare(String(b.word),'en',{sensitivity:'base'}));
 }
 function build(){
  root=document.createElement('section');root.id='desktopBrowseExperience';root.className='desktop-browse-experience';root.setAttribute('aria-label','Desktop dictionary browser');
  root.innerHTML=`<div class="desktop-browse-heading"><div><span class="desktop-browse-kicker">BOKU DICTIONARY</span><h2>Browse words</h2><p>Explore the dictionary alphabetically, with many words visible at once.</p></div><button type="button" id="desktopBrowseReset">Clear filters</button></div><nav id="desktopBrowseLetters" class="desktop-browse-letters" aria-label="Filter words by first letter"></nav><div class="desktop-browse-meta"><span id="desktopBrowseCount" aria-live="polite"></span><span id="desktopBrowsePageInfo"></span></div><div id="desktopBrowseGrid" class="desktop-browse-grid" aria-live="polite"></div><nav class="desktop-browse-paging" aria-label="Browse pages"><button type="button" id="desktopBrowsePrevious">← Previous</button><button type="button" id="desktopBrowseNext">Next →</button></nav>`;
  $('wordToolbar').insertAdjacentElement('afterend',root);
  ['browseAlphabet','summary','wordList','wordPagination','wireframeCategory'].forEach(id=>{const node=$(id);if(node)node.hidden=true;});
  panel.querySelectorAll('.browse-create-list-area,.desktop-browse-results-heading').forEach(node=>node.hidden=true);
  grid=$('desktopBrowseGrid');letterNav=$('desktopBrowseLetters');status=$('desktopBrowseCount');pageInfo=$('desktopBrowsePageInfo');previous=$('desktopBrowsePrevious');next=$('desktopBrowseNext');reset=$('desktopBrowseReset');
  reset.addEventListener('click',()=>{search.value='';filter.value='all';activeLetter='';page=0;render();});
  search.addEventListener('input',()=>{if(panel.classList.contains('hidden'))bridge.showBrowse();page=0;render();});
  filter.addEventListener('change',()=>{if(panel.classList.contains('hidden'))bridge.showBrowse();page=0;render();});
  letterNav.addEventListener('click',event=>{const button=event.target.closest('[data-desktop-letter]');if(!button||button.disabled)return;activeLetter=button.dataset.desktopLetter;page=0;render();});
  grid.addEventListener('click',event=>{const button=event.target.closest('[data-desktop-word]');if(button)bridge.openWord(button.dataset.desktopWord);});
  previous.addEventListener('click',()=>{if(page>0){page--;render();root.scrollIntoView({behavior:'smooth',block:'start'});}});
  next.addEventListener('click',()=>{page++;render();root.scrollIntoView({behavior:'smooth',block:'start'});});
 }
 function renderLetters(base){
  const totals=new Map();base.forEach(item=>{const letter=String(item.word).charAt(0).toLocaleUpperCase('en-US');if(/^[A-Z]$/.test(letter))totals.set(letter,(totals.get(letter)||0)+1);});
  if(activeLetter&&!totals.has(activeLetter))activeLetter='';
  letterNav.innerHTML='<button type="button" data-desktop-letter="" class="'+(!activeLetter?'active':'')+'" aria-pressed="'+(!activeLetter)+'">All</button>'+letters.map(letter=>'<button type="button" data-desktop-letter="'+letter+'" '+(totals.has(letter)?'':'disabled')+' class="'+(activeLetter===letter?'active':'')+'" aria-label="'+letter+', '+(totals.get(letter)||0)+' words" aria-pressed="'+(activeLetter===letter)+'">'+letter+'</button>').join('');
 }
 function render(){
  if(!root)build();if(panel.classList.contains('hidden'))return;root.hidden=false;
  const base=filteredWords();renderLetters(base);$('browseTitle').textContent=search.value.trim()?'Search results':filter.value==='all'?'Explore the words':'Category: '+(filter.options[filter.selectedIndex]?.text||'Selected');
  const matches=activeLetter?base.filter(item=>String(item.word).toLocaleUpperCase('en-US').startsWith(activeLetter)):base;
  const pages=Math.max(1,Math.ceil(matches.length/pageSize));page=Math.max(0,Math.min(page,pages-1));
  const start=page*pageSize,visible=matches.slice(start,start+pageSize);
  status.textContent=matches.length?'Showing '+(start+1)+'–'+Math.min(start+pageSize,matches.length)+' of '+matches.length.toLocaleString()+' words':'No words match these filters.';
  pageInfo.textContent='Page '+(page+1)+' of '+pages+' · '+pageSize+' words per page';
  grid.innerHTML=visible.map(item=>'<button type="button" class="desktop-browse-word-card" data-desktop-word="'+escape(String(item.word))+'" aria-label="Open '+escape(String(item.word))+' WordCard"><span>'+escape(String(item.word))+'</span><small>Open WordCard ↗</small></button>').join('')||'<p class="desktop-browse-empty">Try another search, category, or letter.</p>';
  previous.disabled=page===0;next.disabled=page>=pages-1;previous.hidden=pages<=1;next.hidden=pages<=1;
 }
 window.addEventListener('boku:desktop-browse-open',render);window.addEventListener('boku:app-render',render);
 window.addEventListener('boku:word-home',()=>{if(root)root.hidden=true;});
 $('tabBrowse')?.addEventListener('click',()=>{if(root)root.hidden=false;page=0;activeLetter='';requestAnimationFrame(render);});
 window.BokuDesktopBrowse={render,get pageSize(){return pageSize;}};
})();