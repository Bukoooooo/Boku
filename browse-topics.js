/* Alphabetical Browse and original subject-based vocabulary explorer. */
(function(){
 const alphabet='ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('');
 const topicData=[
  ['core-english','Grammar & Fundamentals','The essential words that hold English together: articles, pronouns, determiners, prepositions, conjunctions, auxiliary verbs, and everyday grammar words.','a an the i he she it we they you me him her us them my your his its our their hers ours yours theirs those these this that who whom whose which what where when why how of to in on at by for from with without about under between through during before after above below because although though if unless while until since and but or nor so yet as is am are was were be been being do does did have has had can could may might must shall should would will not too very just also here there again then now always often sometimes never ever already almost maybe perhaps together away up out off down back well yes no mine all any each every either neither both few many much more most some several none one two another other such same'],
  ['art','Art & Design','Words for visual art, creative work, and design.','abstract aesthetic anatomy canvas charcoal composition contour contrast creative design drawing exhibit gallery genre illustration landscape medium palette perspective portrait sculpture sketch texture visual watercolor'],
  ['law','Law & Justice','Language used in courts, legal systems, and public justice.','acquit appeal attorney authority case charge claim clause contract court crime criminal defendant evidence felony guilty judge jury justice lawful legislation legal liability liable litigation offense plaintiff prosecution regulation sentence statute verdict warrant witness'],
  ['sailing','Sailing & Navigation','Terms for boats, sailing, the sea, and finding a route.','aboard anchor anchorage astern bow cabin captain compass crew deck dock harbor helm knot mast nautical navigate navigation offshore port sail sailor sea starboard stern vessel voyage'],
  ['architecture','Architecture & Buildings','Words for structures, spaces, and the built environment.','arch architecture column construction corridor foundation framework facade interior landscape masonry monument pillar platform property renovation roof structure terrace tower vault'],
  ['music','Music & Performance','Words for sound, instruments, and performance.','acoustic album arrangement audience band chorus composer concert conductor harmony instrument melody musician orchestra percussion performance pitch rhythm score solo symphony tempo tune vocal'],
  ['science','Science & Research','Words for investigation, evidence, and scientific ideas.','analysis atom biology chemical chemistry climate data discover experiment formula hypothesis laboratory method molecule observe organism physics research sample species theory variable'],
  ['medicine','Medicine & Healthcare','Words for health, care, and medical settings.','acute allergy anatomy antibiotic appointment chronic clinical diagnose diagnosis disease dose emergency examination health infection injury medicine patient pharmacy physician prevention recovery symptom therapy treatment'],
  ['business','Business & Finance','Words for trade, companies, money, and the economy.','account asset audit balance bank budget capital commerce company consumer contract cost credit currency debt economy finance income industry invest investment market profit revenue salary tax trade transaction'],
  ['nature','Nature & Environment','Words for landscapes, living things, and the natural world.','adapt atmosphere biodiversity climate coast conservation ecosystem environment erosion forest habitat landscape mineral natural ocean organism pollution resource river soil species terrain vegetation wildlife'],
  ['literature','Literature & Language','Words for books, writing, and language.','alliteration author biography character clause composition dialogue edition editor fiction figurative grammar imagery metaphor narrative novel paragraph poetry plot prose rhetoric sentence style theme thesis vocabulary'],
  ['government','Government & Civics','Words for public institutions, policy, and civic life.','administration authority ballot campaign citizen civil constitution democracy election federal government legislature minister nation parliament policy political president public reform republic state vote'],
  ['geography','Geography & Places','Words for landforms, regions, and the study of places.','archipelago bay border canyon capital continent coast country desert elevation equator geography glacier gulf island latitude longitude mountain peninsula plateau region valley']
 ].map(([id,name,description,list])=>({id,name,description,words:list.split(' ')}));
 let activeTopic=null;
 function allWords(){const source=window.BokuBrowseBridge?.words;return Array.isArray(source)?source.filter(w=>w&&w.word):[]}
 function topicMatches(topic){const wanted=new Set(topic.words);return allWords().filter(w=>{const key=w.word.toLowerCase();if(wanted.has(key))return true;if(topic.id!=='core-english')return false;const pos=getWordMetadata(w.word).pos||[];return pos.some(p=>['article','determiner','pronoun','preposition','conjunction','auxiliary verb','interjection'].includes(String(p).toLowerCase()));}).sort((a,b)=>a.word.localeCompare(b.word,'en'))}
 function showTopics(){
  document.getElementById('wordSection').classList.add('hidden');
  document.getElementById('wordToolbar').classList.add('hidden');
  ['buildSection','partPracticeSection','transformSection','cheatSection'].forEach(id=>document.getElementById(id).classList.add('hidden'));
  document.getElementById('topicsSection').classList.remove('hidden');
  document.getElementById('tabTopics').classList.add('active');
  document.getElementById('tabWords').classList.remove('active');
  document.getElementById('tabBrowse').classList.remove('active');
  renderTopics();window.scrollTo({top:0,behavior:'smooth'});
 }
 function renderTopics(){
  const root=document.getElementById('topicContent');
  const query=document.getElementById('topicSearch').value.trim().toLowerCase();
  if(activeTopic){
   const topic=topicData.find(t=>t.id===activeTopic);
   const matches=topicMatches(topic).filter(w=>!query||w.word.toLowerCase().includes(query));
   root.innerHTML='<div class="topic-word-heading"><h3>'+window.BokuBrowseBridge.esc(topic.name)+'</h3><button type="button" id="topicBack">← All topics</button></div><p class="lesson-intro">'+window.BokuBrowseBridge.esc(topic.description)+'</p><p class="summary">'+matches.length+' matching words currently in Boku</p><div class="browse-word-grid">'+matches.map(w=>'<button type="button" class="browse-word-tile" data-topic-word="'+window.BokuBrowseBridge.esc(w.word)+'">'+window.BokuBrowseBridge.esc(displayWord(w.word))+'</button>').join('')+'</div>'+(matches.length?'':'<p class="topic-empty">No matching words are currently in the dictionary. More vocabulary can be added to this topic as Boku grows.</p>');
   document.getElementById('topicBack').onclick=()=>{activeTopic=null;document.getElementById('topicSearch').value='';renderTopics()};
   root.querySelectorAll('[data-topic-word]').forEach(button=>button.onclick=()=>{showMainTab('words');openWordCard(button.dataset.topicWord,true)});
   return;
  }
  const visible=topicData.filter(t=>(t.name+' '+t.description+' '+t.words.join(' ')).toLowerCase().includes(query));
  root.innerHTML='<div class="topic-grid">'+visible.map(t=>'<button type="button" class="topic-card" data-topic-id="'+t.id+'"><strong>'+window.BokuBrowseBridge.esc(t.name)+'</strong><span>'+window.BokuBrowseBridge.esc(t.description)+'</span><small>'+topicMatches(t).length+' words in dictionary · Explore →</small></button>').join('')+'</div>';
  root.querySelectorAll('[data-topic-id]').forEach(button=>button.onclick=()=>{activeTopic=button.dataset.topicId;document.getElementById('topicSearch').value='';renderTopics()});
 }
 let currentBrowsePage=0;
 let activeLetter='';
 const BROWSE_PAGE_SIZE=30;
 const alphabetNav=document.createElement('nav');
 alphabetNav.id='browseAlphabet';
 alphabetNav.className='browse-alphabet';
 alphabetNav.setAttribute('aria-label','Filter words by first letter');
 const browsePanel=document.getElementById('wordBrowsePanel');
 const searchField=document.getElementById('wordSearchField');
 // Keep the alphabet directly inside the search field, beneath its input.
 searchField.appendChild(alphabetNav);
 function browseBaseWords(){
  const query=document.getElementById('search').value.trim().toLocaleLowerCase();
  const filter=document.getElementById('filter').value;
  const favs=window.BokuBrowseBridge?.favorites||new Set();
  return allWords().filter(w=>
   (!query||w.word.toLocaleLowerCase().includes(query))&&
   (filter==='all'||(filter==='favorites'?favs.has(BokuWordCard.favoriteKey(w.word)):
    (filter==='custom'?w.custom:!w.custom&&w.group===Number(filter))))
  ).sort((a,b)=>a.word.localeCompare(b.word,'en',{sensitivity:'base'}));
 }
 function pageButtons(pageCount){
  const pages=new Set([0,pageCount-1]);
  for(let n=Math.max(0,currentBrowsePage-2);n<=Math.min(pageCount-1,currentBrowsePage+2);n++)pages.add(n);
  const ordered=[...pages].sort((a,b)=>a-b);
  let previous=-1;
  return ordered.map(n=>{
   const gap=n-previous>1?'<span class="page-ellipsis" aria-hidden="true">…</span>':'';
   previous=n;
   return gap+'<button type="button" class="page-number '+(n===currentBrowsePage?'active':'')+'" data-page="'+n+'" '+(n===currentBrowsePage?'aria-current="page"':'')+'>'+ (n+1)+'</button>';
  }).join('');
 }
 function renderAlphabeticalBrowse(){
  if(!browsePanel||browsePanel.classList.contains('hidden'))return;
  const base=browseBaseWords();
  const letterCounts=new Map();
  base.forEach(w=>{const letter=w.word.charAt(0).toLocaleUpperCase();letterCounts.set(letter,(letterCounts.get(letter)||0)+1)});
  if(activeLetter&&!letterCounts.has(activeLetter))activeLetter='';
  const list=activeLetter?base.filter(w=>w.word.toLocaleUpperCase().startsWith(activeLetter)):base;
  const pageCount=Math.max(1,Math.ceil(list.length/BROWSE_PAGE_SIZE));
  currentBrowsePage=Math.min(Math.max(0,currentBrowsePage),pageCount-1);
  const start=currentBrowsePage*BROWSE_PAGE_SIZE;
  const pageItems=list.slice(start,start+BROWSE_PAGE_SIZE);
  const query=document.getElementById('search').value.trim();
  const filter=document.getElementById('filter').value;
  const categoryNames={all:'All vocabulary',favorites:'Favorites',custom:'My added words',1:'Foundations',2:'Everyday',3:'Challenging',4:'Advanced',5:'Expert'};
  document.getElementById('browseTitle').textContent=query?'Search results':(filter==='all'?'Browse all words':'Browse · '+(categoryNames[filter]||'Words'));
  document.getElementById('wireframeCategory').value=filter;
  alphabetNav.innerHTML='<button type="button" class="alphabet-all '+(!activeLetter?'active':'')+'" data-letter="" aria-pressed="'+(!activeLetter)+'">All</button>'+
   alphabet.map(letter=>'<button type="button" data-letter="'+letter+'" class="'+(activeLetter===letter?'active':'')+'" '+(letterCounts.has(letter)?'':'disabled')+' aria-pressed="'+(activeLetter===letter)+'" aria-label="'+letter+', '+(letterCounts.get(letter)||0)+' words">'+letter+'</button>').join('');
  document.getElementById('summary').textContent=list.length
   ?'Showing '+(start+1)+'–'+Math.min(start+BROWSE_PAGE_SIZE,list.length)+' of '+list.length.toLocaleString()+' words'+(activeLetter?' beginning with '+activeLetter:'')+' · '+base.length.toLocaleString()+' match your search and filters'
   :'No matching words found. Try another search or letter.';
  const root=document.getElementById('wordList');
  root.innerHTML=pageItems.map(w=>{
   const key=normalizeWordKey(w.word);
   const checked=window.BokuBrowseBridge.collectionSelection.has(key);
   const safeKey=window.BokuBrowseBridge.esc(key);
   const safeWord=window.BokuBrowseBridge.esc(w.word);
   return '<article class="browse-selectable-word '+(checked?'is-selected':'')+'"><button type="button" class="browse-word-select-button '+(checked?'selected':'')+'" data-collection-select="'+safeKey+'" aria-pressed="'+checked+'" aria-label="'+(checked?'Deselect ':'Select ')+safeWord+'"><span class="select-mark" aria-hidden="true">'+(checked?'✓':'+')+'</span><span>'+(checked?'Selected':'Select')+'</span></button><button type="button" class="browse-word-tile" data-browse-word="'+safeWord+'">'+window.BokuBrowseBridge.esc(displayWord(w.word))+'</button></article>';
  }).join('')||'<p class="muted browse-empty">No words match this search or letter.</p>';
  root.querySelectorAll('[data-browse-word]').forEach(button=>button.onclick=()=>openWordCard(button.dataset.browseWord,true));

  const pagination=document.getElementById('wordPagination');
  pagination.style.display='flex';
  pagination.innerHTML='<button type="button" class="page-edge" data-page-action="first" '+(currentBrowsePage===0?'disabled':'')+' aria-label="First page">«</button>'+
   '<button type="button" class="page-edge" data-page-action="prev" '+(currentBrowsePage===0?'disabled':'')+' aria-label="Previous page">‹</button>'+
   '<div class="page-number-list">'+pageButtons(pageCount)+'</div>'+
   '<label class="page-jump">Go to <input id="pageNumberInput" type="number" min="1" max="'+pageCount+'" value="'+(currentBrowsePage+1)+'" inputmode="numeric" aria-label="Go to page number"><span>of '+pageCount+'</span></label>'+
   '<button type="button" class="page-edge" data-page-action="next" '+(currentBrowsePage>=pageCount-1?'disabled':'')+' aria-label="Next page">›</button>'+
   '<button type="button" class="page-edge" data-page-action="last" '+(currentBrowsePage>=pageCount-1?'disabled':'')+' aria-label="Last page">»</button>';
  updateCollectionSelection();
 }
 const originalUpdateCollectionSelection=updateCollectionSelection;
 updateCollectionSelection=function(){
  originalUpdateCollectionSelection();
  document.querySelectorAll('#wordList .browse-selectable-word').forEach(row=>{
   const button=row.querySelector('[data-collection-select]');
   if(!button)return;
   const selected=window.BokuBrowseBridge.collectionSelection.has(button.dataset.collectionSelect);
   button.classList.toggle('selected',selected);
   button.setAttribute('aria-pressed',String(selected));
   button.setAttribute('aria-label',(selected?'Deselect ':'Select ')+row.querySelector('[data-browse-word]')?.textContent.trim());
   button.innerHTML='<span class="select-mark" aria-hidden="true">'+(selected?'✓':'+')+'</span><span>'+(selected?'Selected':'Select')+'</span>';
   row.classList.toggle('is-selected',selected);
  });
 };
 document.getElementById('wordList').addEventListener('click',event=>{
  const button=event.target.closest('[data-collection-select]');
  if(!button)return;
  const key=button.dataset.collectionSelect;
  const selected=window.BokuBrowseBridge.collectionSelection;
  if(selected.has(key))selected.delete(key);else selected.add(key);
  updateCollectionSelection();
 });
 const originalRender=render;
 render=function(){
  originalRender();
  try{renderAlphabeticalBrowse()}
  catch(error){
   console.error("Boku compact Browse list failed to render.",error);
   const root=document.getElementById("wordList");
   if(root)root.innerHTML='<p class="muted browse-empty" role="status">The word list could not be displayed. Please try Browse again.</p>';
  }
 };
 alphabetNav.addEventListener('click',event=>{
  const button=event.target.closest('[data-letter]');
  if(!button||button.disabled)return;
  activeLetter=button.dataset.letter;
  currentBrowsePage=0;
  render();
 });
 document.getElementById('wordPagination').addEventListener('click',event=>{
  const page=event.target.closest('[data-page]');
  if(page){currentBrowsePage=Number(page.dataset.page);render();return}
  const action=event.target.closest('[data-page-action]')?.dataset.pageAction;
  const pageCount=Math.max(1,Math.ceil((activeLetter?browseBaseWords().filter(w=>w.word.toLocaleUpperCase().startsWith(activeLetter)):browseBaseWords()).length/BROWSE_PAGE_SIZE));
  if(action==='first')currentBrowsePage=0;
  if(action==='prev')currentBrowsePage=Math.max(0,currentBrowsePage-1);
  if(action==='next')currentBrowsePage=Math.min(pageCount-1,currentBrowsePage+1);
  if(action==='last')currentBrowsePage=pageCount-1;
  if(action)render();
 });
 document.getElementById('wordPagination').addEventListener('change',event=>{
  if(event.target.id!=='pageNumberInput')return;
  const value=Number.parseInt(event.target.value,10);
  const pageCount=Math.max(1,Math.ceil((activeLetter?browseBaseWords().filter(w=>w.word.toLocaleUpperCase().startsWith(activeLetter)):browseBaseWords()).length/BROWSE_PAGE_SIZE));
  currentBrowsePage=Math.min(pageCount-1,Math.max(0,(Number.isFinite(value)?value:1)-1));
  render();
 });
 document.getElementById('wordPagination').addEventListener('keydown',event=>{
  if(event.target.id==='pageNumberInput'&&event.key==='Enter'){event.preventDefault();event.target.dispatchEvent(new Event('change',{bubbles:true}))}
 });
 document.getElementById('wireframeCategory').addEventListener('change',event=>{
  document.getElementById('filter').value=event.target.value;
  activeLetter='';currentBrowsePage=0;render();
 });
 document.getElementById('search').addEventListener('input',()=>{currentBrowsePage=0;activeLetter=''},true);
 document.getElementById('filter').addEventListener('change',()=>{currentBrowsePage=0;activeLetter=''},true);
 document.getElementById('tabTopics').addEventListener('click',()=>document.body.classList.remove('mobile-browse-active'));
 document.getElementById('topicSearch').addEventListener('input',renderTopics);
 // The main tab handler only changes visibility; explicitly render the topic explorer.
 document.getElementById('tabTopics').addEventListener('click',showTopics);
 document.getElementById('tabBrowse').addEventListener('click',()=>{
  currentBrowsePage=0;activeLetter='';
  document.getElementById('search').value='';
  document.getElementById('wireframeCategory').value=document.getElementById('filter').value;
  document.body.classList.add('mobile-browse-active');
  // The Browse tab must open the actual Browse view, not merely call render().
  // render() deliberately skips a hidden Browse panel, which caused the blank list.
  setTimeout(()=>showWordBrowse(),0);
 });
 document.getElementById('tabBrowse').addEventListener('click',()=>document.getElementById('topicsSection').classList.add('hidden'));
 document.getElementById('tabWords').addEventListener('click',()=>{
  document.body.classList.remove('mobile-browse-active');
  document.getElementById('topicsSection').classList.add('hidden');
 });
 const originalShowMainTab=showMainTab;
 showMainTab=function(which){
  if(which!=='words')document.body.classList.remove('mobile-browse-active');
  return originalShowMainTab(which);
 };
 const originalShowWordHome=showWordHome;
 showWordHome=function(){
  document.body.classList.remove('mobile-browse-active');
  return originalShowWordHome();
 };
})();
