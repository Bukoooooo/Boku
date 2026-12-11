/* Alphabetical Browse and original subject-based vocabulary explorer. */
(function(){
 const alphabet='ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('');
 const topicData=[
  ['core-english','Core English & Grammar','The essential words that hold English together: articles, pronouns, determiners, prepositions, conjunctions, auxiliary verbs, and everyday grammar words.','a an the i he she it we they you me him her us them my your his its our their hers ours yours theirs those these this that who whom whose which what where when why how of to in on at by for from with without about under between through during before after above below because although though if unless while until since and but or nor so yet as is am are was were be been being do does did have has had can could may might must shall should would will not too very just also here there again then now always often sometimes never ever already almost maybe perhaps together away up out off down back well yes no mine all any each every either neither both few many much more most some several none one two another other such same'],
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
 function allWords(){return Array.isArray(words)?words.filter(w=>w&&w.word):[]}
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
   root.innerHTML='<div class="topic-word-heading"><h3>'+esc(topic.name)+'</h3><button type="button" id="topicBack">← All topics</button></div><p class="lesson-intro">'+esc(topic.description)+'</p><p class="summary">'+matches.length+' matching words currently in Boku</p><div class="browse-word-grid">'+matches.map(w=>'<button type="button" class="browse-word-tile" data-topic-word="'+esc(w.word)+'">'+esc(displayWord(w.word))+'</button>').join('')+'</div>'+(matches.length?'':'<p class="topic-empty">No matching words are currently in the dictionary. More vocabulary can be added to this topic as Boku grows.</p>');
   document.getElementById('topicBack').onclick=()=>{activeTopic=null;document.getElementById('topicSearch').value='';renderTopics()};
   root.querySelectorAll('[data-topic-word]').forEach(button=>button.onclick=()=>{showMainTab('words');openWordCard(button.dataset.topicWord,true)});
   return;
  }
  const visible=topicData.filter(t=>(t.name+' '+t.description+' '+t.words.join(' ')).toLowerCase().includes(query));
  root.innerHTML='<div class="topic-grid">'+visible.map(t=>'<button type="button" class="topic-card" data-topic-id="'+t.id+'"><strong>'+esc(t.name)+'</strong><span>'+esc(t.description)+'</span><small>'+topicMatches(t).length+' words in dictionary · Explore →</small></button>').join('')+'</div>';
  root.querySelectorAll('[data-topic-id]').forEach(button=>button.onclick=()=>{activeTopic=button.dataset.topicId;document.getElementById('topicSearch').value='';renderTopics()});
 }
 let activeLetter='A';
 const BROWSE_PAGE_SIZE=50;
 function renderAlphabeticalBrowse(){
  if(typeof wordView==='undefined'||wordView!=='browse')return;
  const query=document.getElementById('search').value.trim().toLowerCase();
  const filter=document.getElementById('filter').value;
  const favs=typeof favorites!=='undefined'?favorites:new Set();
  const list=allWords().filter(w=>(!query||w.word.toLowerCase().includes(query))&&(filter==='all'||(filter==='favorites'?favs.has(BokuWordCard.favoriteKey(w.word)):(filter==='custom'?w.custom:!w.custom&&w.group===Number(filter)))));
  list.sort((a,b)=>a.word.localeCompare(b.word,'en',{sensitivity:'base'}));
  const lettersPresent=new Set(list.map(w=>w.word.charAt(0).toUpperCase()));
  if(!query&&!lettersPresent.has(activeLetter))activeLetter=alphabet.find(letter=>lettersPresent.has(letter))||'A';
  const shown=query?list:list.filter(w=>w.word.charAt(0).toUpperCase()===activeLetter);
  const pageCount=Math.max(1,Math.ceil(shown.length/BROWSE_PAGE_SIZE));
  let page=Number(document.getElementById('wordPagination').dataset.page||0);
  page=Math.min(Math.max(0,page),pageCount-1);
  document.getElementById('wordPagination').dataset.page=String(page);
  const start=page*BROWSE_PAGE_SIZE,end=Math.min(start+BROWSE_PAGE_SIZE,shown.length);
  const pageItems=shown.slice(start,end);
  document.getElementById('browseTitle').textContent=query?'Search results':(filter==='all'?'Browse words':'Browse · '+({favorites:'Favorites',custom:'My added words',1:'Foundations',2:'Everyday',3:'Challenging',4:'Advanced',5:'Expert'}[filter]||'Words'));
  document.getElementById('summary').textContent=query
   ? shown.length.toLocaleString()+' matching words · Search across the dictionary'
   : shown.length.toLocaleString()+' words beginning with '+activeLetter+' · '+list.length.toLocaleString()+' words in this selection';
  const jump='<nav class="browse-alphabet" aria-label="Choose starting letter">'+alphabet.map(letter=>'<button type="button" data-letter="'+letter+'" class="'+(letter===activeLetter&&!query?'active':'')+'" '+(lettersPresent.has(letter)?'':'disabled')+'>'+letter+'</button>').join('')+'</nav>';
  const root=document.getElementById('wordList');
  root.innerHTML=jump+(pageItems.length?pageItems.map(w=>'<button type="button" class="browse-word-tile" data-browse-word="'+esc(w.word)+'">'+esc(displayWord(w.word))+'</button>').join(''):'<p class="muted">No words match this letter or filter.</p>');
  root.querySelectorAll('[data-browse-word]').forEach(button=>button.onclick=()=>openWordCard(button.dataset.browseWord,true));
  root.querySelectorAll('[data-letter]').forEach(button=>button.onclick=()=>{activeLetter=button.dataset.letter;document.getElementById('search').value='';document.getElementById('wordPagination').dataset.page='0';render()});
  const pagination=document.getElementById('wordPagination');
  pagination.classList.toggle('hidden',shown.length<=BROWSE_PAGE_SIZE);
  document.getElementById('pageInfo').textContent='Page '+(page+1)+' of '+pageCount;
  document.getElementById('prevPage').disabled=page===0;
  document.getElementById('nextPage').disabled=page>=pageCount-1;
  document.getElementById('prevPage').onclick=()=>{pagination.dataset.page=String(Math.max(0,page-1));render()};
  document.getElementById('nextPage').onclick=()=>{pagination.dataset.page=String(Math.min(pageCount-1,page+1));render()};
 }
 const originalRender=render;
 render=function(){originalRender();renderAlphabeticalBrowse()};
 document.getElementById('tabTopics').addEventListener('click',showTopics);
 document.getElementById('topicSearch').addEventListener('input',renderTopics);
 document.getElementById('search').addEventListener('input',()=>{document.getElementById('wordPagination').dataset.page='0';render()});
 document.getElementById('filter').addEventListener('change',()=>{activeLetter='A';document.getElementById('wordPagination').dataset.page='0';render()});
 document.getElementById('tabBrowse').addEventListener('click',()=>{activeLetter='A';document.getElementById('search').value='';document.getElementById('wordPagination').dataset.page='0';setTimeout(render,0)});
 document.getElementById('tabBrowse').addEventListener('click',()=>document.getElementById('topicsSection').classList.add('hidden'));
 document.getElementById('tabWords').addEventListener('click',()=>document.getElementById('topicsSection').classList.add('hidden'));
})();