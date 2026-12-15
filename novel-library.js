(function(){
 'use strict';
 const $=id=>document.getElementById(id);
 const palette=[['#315b76','#142b42'],['#78533f','#30201b'],['#526d4c','#203522'],['#69547e','#30243d'],['#8a6745','#38281c'],['#456c70','#1d353a'],['#76545b','#35252d']];
 let books=[],activeBook=null,studyHidden=false;
 let learned={};
 try{learned=JSON.parse(localStorage.getItem('boku-reading-learned')||'{}')||{}}catch(_){learned={}}
 const esc=value=>String(value==null?'':value).replace(/[&<>"']/g,ch=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
 const key=value=>String(value||'').toLocaleLowerCase('en-US').trim();
 function saveLearned(){try{localStorage.setItem('boku-reading-learned',JSON.stringify(learned))}catch(_){}}
 function isLearned(bookId,word){return Array.isArray(learned[bookId])&&learned[bookId].includes(key(word))}
 function learnedCount(book){return book.entries.filter(entry=>isLearned(book.id,entry.word)).length}
 function showReading(){
  ['wordSection','wordToolbar','wordBrowsePanel','topicsSection','buildSection','partPracticeSection','transformSection','cheatSection','cryptoDashboardHome','collectionsSection','collectionStudyPage'].forEach(id=>{const el=$(id);if(el)el.classList.add('hidden')});
  $('readingSection').classList.remove('hidden');
  ['tabWords','tabTopics','tabBrowse','tabBuild','tabPartPractice','tabTransform','tabCheat','tabCollections'].forEach(id=>$(id)?.classList.remove('active'));
  $('tabReading').classList.add('active');$('tabCollectionsHeader')?.classList.remove('active');
  window.scrollTo({top:0,behavior:'smooth'});
 }
 function hideReading(){$('readingSection').classList.add('hidden');$('tabReading').classList.remove('active')}
 function matchingBooks(){
  const q=key($('readingSearch').value),scope=$('readingScope').value;
  return books.filter(book=>{
   if(scope!=='all'&&book.rights!==scope)return false;
   if(!q)return true;
   return [book.title,book.author,book.description,...book.entries.map(e=>e.word+' '+e.definition)].join(' ').toLocaleLowerCase('en-US').includes(q);
  });
 }
 function renderBookGrid(){
  const visible=matchingBooks();
  $('readingLibrarySummary').textContent=visible.length+' books · '+visible.reduce((n,b)=>n+b.entries.length,0)+' glossary entries in this view';
  $('readingBookGrid').innerHTML=visible.length?visible.map((book,index)=>{
   const color=palette[(books.indexOf(book))%palette.length];
   const count=book.entries.length;
   const learnedN=learnedCount(book);
   const type=book.rights==='public-domain-us'?'Public-domain edition':'Curated study selection';
   return '<button type="button" class="reading-book-card" data-reading-book="'+esc(book.id)+'" style="--cover-a:'+color[0]+';--cover-b:'+color[1]+'"><span class="reading-book-cover">'+esc(book.title)+'</span><span class="reading-book-info"><strong>'+esc(book.title)+'</strong><small>'+esc(book.author)+' · '+book.year+'</small><span class="reading-book-type">'+type+'</span><span class="reading-book-count">'+count+' words · '+learnedN+' learned →</span></span></button>';
  }).join(''):'<p class="reading-empty">No books or glossary words match this search.</p>';
 }
 function showBook(bookId){
  activeBook=books.find(book=>book.id===bookId);
  if(!activeBook)return;
  $('readingBookGrid').classList.add('hidden');
  $('readingLibraryTools').classList.add('hidden');
  $('readingLibrarySummary').classList.add('hidden');
  $('readingBookDetail').classList.remove('hidden');
  $('readingBookTitle').textContent=activeBook.title;
  $('readingBookAuthor').textContent=activeBook.author+' · '+activeBook.year;
  $('readingBookDescription').textContent=activeBook.description;
  $('readingRightsBadge').textContent=activeBook.rights==='public-domain-us'?'PUBLIC-DOMAIN EDITION · US':'CURATED READER STUDY LIST';
  const source=$('readingSourceLink');
  if(activeBook.sourceUrl){source.href=activeBook.sourceUrl;source.textContent=activeBook.sourceLabel+' ↗';source.classList.remove('hidden')}
  else{source.removeAttribute('href');source.textContent=activeBook.sourceLabel;source.classList.add('hidden')}
  $('readingRightsNote').textContent=activeBook.rights==='public-domain-us'?'Source edition: Project Gutenberg. Its public-domain statement is specific to the United States; check local copyright rules and the exact edition when reusing a text. Glossary definitions and notes here are original learner explanations.':'This is a limited, original study selection for readers. It does not reproduce passages, a publisher glossary, or an exhaustive word list from the copyrighted novel.';
  $('readingGlossarySearch').value='';
  studyHidden=false;
  $('readingStudyToggle').textContent='Hide meanings';
  renderGlossary();
 }
 function renderGlossary(){
  if(!activeBook)return;
  const q=key($('readingGlossarySearch').value);
  const list=activeBook.entries.filter(entry=>!q||[entry.word,entry.definition,entry.context].join(' ').toLocaleLowerCase('en-US').includes(q));
  const learnedN=learnedCount(activeBook);
  $('readingProgressCount').textContent=learnedN+' / '+activeBook.entries.length;
  $('readingProgressBar').style.width=(activeBook.entries.length?learnedN/activeBook.entries.length*100:0)+'%';
  $('readingGlossaryList').classList.toggle('reading-study-hidden',studyHidden);
  $('readingGlossaryList').innerHTML=list.length?list.map(entry=>{
   const done=isLearned(activeBook.id,entry.word);
   const pos=String(entry.pos||'').split(' / ').join(' · ');
   return '<article class="reading-term '+(done?'is-learned':'')+'"><div class="reading-term-head"><div><strong>'+esc(entry.word)+'</strong><span class="reading-term-pos">'+esc(pos)+' · '+entry.syllables+' syllable'+(entry.syllables===1?'':'s')+'</span></div></div><p class="reading-term-definition">'+esc(entry.definition)+'</p><p class="reading-term-context">In this book: '+esc(entry.context)+'</p><div class="reading-term-actions"><button type="button" data-reading-open="'+esc(entry.word)+'">Open WordCard</button><button type="button" data-reading-learn="'+esc(entry.word)+'" class="'+(done?'is-learned':'')+'" aria-pressed="'+done+'">'+(done?'✓ Learned':'Mark learned')+'</button></div></article>';
  }).join(''):'<p class="reading-empty">No glossary words match this search.</p>';
 }
 function backToBooks(){
  activeBook=null;
  $('readingBookDetail').classList.add('hidden');
  $('readingBookGrid').classList.remove('hidden');
  $('readingLibraryTools').classList.remove('hidden');
  $('readingLibrarySummary').classList.remove('hidden');
  renderBookGrid();
 }
 $('tabReading').addEventListener('click',showReading);
 ['tabWords','tabTopics','tabBrowse','tabBuild','tabPartPractice','tabTransform','tabCheat','addToggle'].forEach(id=>$(id)?.addEventListener('click',hideReading));
 $('readingBookGrid').addEventListener('click',event=>{const button=event.target.closest('[data-reading-book]');if(button)showBook(button.dataset.readingBook)});
 $('readingBack').addEventListener('click',backToBooks);
 $('readingSearch').addEventListener('input',renderBookGrid);
 $('readingScope').addEventListener('change',renderBookGrid);
 $('readingGlossarySearch').addEventListener('input',renderGlossary);
 $('readingStudyToggle').addEventListener('click',()=>{studyHidden=!studyHidden;$('readingStudyToggle').textContent=studyHidden?'Show meanings':'Hide meanings';$('readingGlossaryList').classList.toggle('reading-study-hidden',studyHidden)});
 $('readingGlossaryList').addEventListener('click',event=>{
  const learn=event.target.closest('[data-reading-learn]');
  if(learn&&activeBook){
   const word=key(learn.dataset.readingLearn);
   const set=new Set(learned[activeBook.id]||[]);
   if(set.has(word))set.delete(word);else set.add(word);
   learned[activeBook.id]=Array.from(set);saveLearned();renderGlossary();renderBookGrid();return;
  }
  const open=event.target.closest('[data-reading-open]');
  if(open){
   const word=open.dataset.readingOpen;
   hideReading();
   if(typeof showMainTab==='function')showMainTab('words');
   if(typeof openWordCard==='function')openWordCard(word,true);
  }
 });
 async function init(){
  try{
   const response=await fetch('./novel-glossaries.json');
   if(!response.ok)throw new Error('Glossary data could not be loaded');
   const data=await response.json();
   books=Array.isArray(data.books)?data.books:[];
   const count=books.reduce((n,b)=>n+b.entries.length,0);
   $('readingBookCount').textContent=books.length;
   $('readingWordCount').textContent=count;
   renderBookGrid();
  }catch(error){
   $('readingLibrarySummary').textContent='The Reading Library could not load. Refresh Boku to try again.';
   console.warn('Boku Reading Library:',error);
  }
 }
 init();
})();