/* Desktop Browse: a word-only index. Mobile Browse remains in browse-topics.js. */
(function(){
 'use strict';
 if(window.matchMedia&&window.matchMedia('(max-width:600px)').matches)return;
 const bridge=window.BokuBrowseBridge,panel=document.getElementById('wordBrowsePanel');
 if(!bridge||!panel)return;
 const $=id=>document.getElementById(id);
 const search=$('search'),filter=$('filter'),alphabet=$('browseAlphabet');
 const list=$('wordList'),pagination=$('wordPagination');
 const previous=$('prevPage'),next=$('nextPage'),pageInfo=$('pageInfo');
 const summary=$('summary'),title=$('browseTitle');
 const pageSize=25,letters='ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('');
 let page=0,activeLetter='',visibleWords=[];
 const keyFor=word=>bridge.normalizeWordKey(word);
 function filteredWords(){
  const query=search.value.trim().toLocaleLowerCase('en-US'),category=filter.value;
  const favorites=bridge.favorites||new Set(),seen=new Set();
  return bridge.words.filter(word=>{
   if(!word||!word.word)return false;
   const spelling=String(word.word),key=keyFor(spelling);
   const matchesQuery=!query||spelling.toLocaleLowerCase('en-US').includes(query);
   const matchesCategory=category==='all'||(category==='favorites'?favorites.has(key):category==='custom'?Boolean(word.custom):!word.custom&&Number(word.group)===Number(category));
   if(!matchesQuery||!matchesCategory||seen.has(key))return false;
   seen.add(key);return true;
  }).sort((a,b)=>a.word.localeCompare(b.word,'en',{sensitivity:'base'}));
 }
 function renderAlphabet(words){
  const counts=new Map();
  words.forEach(({word})=>{const letter=String(word).charAt(0).toLocaleUpperCase('en-US');if(/^[A-Z]$/.test(letter))counts.set(letter,(counts.get(letter)||0)+1)});
  if(activeLetter&&!counts.has(activeLetter))activeLetter='';
  alphabet.innerHTML='<button type="button" data-browse-letter="" class="'+(!activeLetter?'active':'')+'" aria-pressed="'+(!activeLetter)+'">All</button>'+letters.map(letter=>'<button type="button" data-browse-letter="'+letter+'" '+(counts.has(letter)?'':'disabled')+' class="'+(activeLetter===letter?'active':'')+'" aria-label="'+letter+', '+(counts.get(letter)||0)+' words" aria-pressed="'+(activeLetter===letter)+'">'+letter+'</button>').join('');
 }
 function render(){
  if(panel.classList.contains('hidden'))return;
  const base=filteredWords();renderAlphabet(base);
  const matching=activeLetter?base.filter(item=>item.word.toLocaleUpperCase('en-US').startsWith(activeLetter)):base;
  const pageCount=Math.max(1,Math.ceil(matching.length/pageSize));page=Math.max(0,Math.min(page,pageCount-1));
  const start=page*pageSize;visibleWords=matching.slice(start,start+pageSize);
  const categoryLabel=filter.options[filter.selectedIndex]?.text||'All words';
  title.textContent=search.value.trim()?'Search results':filter.value==='all'?'Explore the words':'Category: '+categoryLabel;
  summary.textContent=matching.length?'Showing '+(start+1)+'–'+Math.min(start+pageSize,matching.length)+' of '+matching.length.toLocaleString()+' words'+(activeLetter?' beginning with '+activeLetter:'')+' · '+base.length.toLocaleString()+' match your filters · '+bridge.words.length.toLocaleString()+' total dictionary words':'No matching words. Try another search, category, or letter.';
  list.innerHTML=visibleWords.map(item=>'<button type="button" class="browse-word-tile desktop-browse-word" data-browse-word="'+bridge.esc(String(item.word))+'" aria-label="Open '+bridge.esc(String(item.word))+'">'+bridge.esc(String(item.word))+'</button>').join('')||'<div class="desktop-browse-empty" role="status"><strong>No matching words</strong><p>Clear a filter or try a different spelling.</p></div>';
  previous.disabled=page===0;next.disabled=page>=pageCount-1;
  pageInfo.textContent='Page '+(page+1)+' of '+pageCount;
  pagination.hidden=pageCount<=1;
 }
 function reset(){page=0;activeLetter='';render()}
 search.addEventListener('input',()=>{if(panel.classList.contains('hidden')&&search.value.trim())bridge.showBrowse();else if(!panel.classList.contains('hidden')&&!search.value.trim()&&filter.value==='all'){bridge.showHome();return}reset()});
 filter.addEventListener('change',()=>{if(panel.classList.contains('hidden')&&filter.value!=='all')bridge.showBrowse();else if(!panel.classList.contains('hidden')&&filter.value==='all'&&!search.value.trim()){bridge.showHome();return}reset()});
 alphabet.addEventListener('click',event=>{const button=event.target.closest('[data-browse-letter]');if(!button||button.disabled)return;activeLetter=button.dataset.browseLetter||'';page=0;render()});
 list.addEventListener('click',event=>{const wordButton=event.target.closest('[data-browse-word]');if(wordButton)bridge.openWord(wordButton.dataset.browseWord)});
 previous.addEventListener('click',()=>{if(page>0){page--;render();panel.scrollIntoView({behavior:'smooth',block:'start'})}});
 next.addEventListener('click',()=>{page++;render();panel.scrollIntoView({behavior:'smooth',block:'start'})});
 window.addEventListener('boku:desktop-browse-open',()=>{page=0;activeLetter='';render()});
 window.addEventListener('boku:app-render',render);
 window.addEventListener('boku:word-home',()=>{visibleWords=[]});
})();