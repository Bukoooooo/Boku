/* Alphabetical Browse and original subject-based vocabulary explorer. */
(function(){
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
  ['geography','Geography & Places','Words for landforms, regions, and the study of places.','archipelago bay border canyon capital continent coast country desert elevation equator geography glacier gulf island latitude longitude mountain peninsula plateau region valley'],
  ['expressive-power','Power, Authority & Control','Expressive vocabulary for dominance, leadership, oppression, authority, and control.','authoritarian tyrannical despotic autocratic dictatorial hegemonic subjugate usurp sovereignty supremacy subordinate subservient emancipate oppressive dominance'],
  ['expressive-conflict','Conflict, Hostility & Confrontation','Precise words for disputes, hostility, aggression, retaliation, and reconciliation.','belligerent combative bellicose enmity animus acrimonious contentious feud rancorous incendiary conciliatory pacify escalate retaliate capitulate'],
  ['expressive-senses','Sensory Experiences & Physical Qualities','Words for describing texture, smell, taste, light, and sound with precision.','pungent acrid fragrant musty rancid tactile velvety coarse translucent opaque iridescent luminescent sonorous mellifluous cacophonous'],
  ['expressive-aesthetics','Appearance, Beauty & Aesthetics','Vocabulary for visual qualities, elegance, decoration, and appearance.','resplendent gaudy austere pristine weathered grotesque ethereal exquisite hideous unsightly ornate minimalist flamboyant drab picturesque'],
  ['expressive-movement','Movement, Actions & Mannerisms','More exact verbs for movement, observation, thought, disclosure, and action.','saunter trudge stride meander dart lurch recoil scrutinise contemplate divulge conceal thwart exacerbate alleviate amble'],
  ['expressive-change','Time, Change & Transformation','Words for duration, beginnings, decline, continuity, and unpredictable change.','transient perennial obsolete nascent burgeoning dormant imminent impending sporadic intermittent perpetual inexorable gradual abrupt volatile'],
  ['expressive-status','Wealth, Status & Social Class','Vocabulary for social position, economic circumstances, privilege, and inequality.','aristocratic bourgeois proletarian marginalised disenfranchised affluent destitute indigent opulent hierarchical incumbent nepotism patronage privileged disparity'],
  ['expressive-reasoning','Reasoning, Evidence & Argument','Precise language for evaluating claims, evidence, logic, and conclusions.','corroborate refute substantiate infer conjecture premise fallacy fallacious tenable untenable plausible implausible inconclusive unequivocal refutable'],
  ['expressive-situations','Difficult Situations & Consequences','Words for dilemmas, setbacks, crises, obstacles, and their consequences.','predicament quandary dilemma conundrum impasse ordeal upheaval turmoil fiasco debacle calamity contingency repercussion aftermath adversity'],
  ['expressive-environment','Nature, Weather & Environment','Descriptive vocabulary for weather, landscapes, climate, and natural conditions.','tempestuous torrential arid verdant barren balmy frigid humid parched overcast tumultuous rugged lush desiccated inundated']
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
 document.getElementById('topicSearch').addEventListener('input',renderTopics);
 document.getElementById('tabTopics').addEventListener('click',showTopics);
 document.getElementById('tabTopics').addEventListener('click',()=>document.body.classList.remove('browse-view-active','mobile-browse-active'));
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
 document.getElementById('topicSearch').addEventListener('input',renderTopics);
 document.getElementById('tabTopics').addEventListener('click',showTopics);
})();