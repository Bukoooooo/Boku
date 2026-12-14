const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const { JSDOM } = require('jsdom');

const root = path.resolve(__dirname, '..');
const htmlSource = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const wordCardSource = fs.readFileSync(path.join(root, 'word-card.js'), 'utf8');

async function createApp(storage = {}, options = {}) {
  const html = htmlSource.replace('<script src="./word-card.js"></script>', '<script>' + wordCardSource + '</script>');
  const speech = { spoken: [], getVoices: () => [], cancel() {}, speak(item) { this.spoken.push(item.text); } };
  const dom = new JSDOM(html, {
    url: 'https://boku.test/',
    runScripts: 'outside-only',
    pretendToBeVisual: true,
    beforeParse(window) {
      Object.defineProperty(window, 'speechSynthesis', { configurable: true, value: speech });
      window.SpeechSynthesisUtterance = function (text) { this.text = text; };
      window.fetch = async (url) => {
        const name = String(url).replace(/^\.\//, '');
        const data = JSON.parse(fs.readFileSync(path.join(root, name), 'utf8'));
        return { ok: true, json: async () => data };
      };
      window.HTMLElement.prototype.scrollIntoView = function () {};
      window.scrollTo = function () {};
      window.prompt = () => null;
      window.alert = () => {};
    }
  });
  Object.entries(storage).forEach(([key, value]) => dom.window.localStorage.setItem(key, JSON.stringify(value)));
  [...dom.window.document.querySelectorAll('script')].forEach(script => {
    if (!script.src) dom.window.eval(script.textContent);
  });
  if (!options.skipDesktopBrowse) dom.window.eval(fs.readFileSync(path.join(root, 'desktop-browse.js'), 'utf8'));
  const search = dom.window.document.querySelector('#search');
  search.value = '__boku_test_load__';
  search.dispatchEvent(new dom.window.Event('input', { bubbles: true }));
  await new Promise(resolve => {
    const started = Date.now();
    const poll = () => {
      const total = dom.window.document.querySelector('#summary')?.textContent || '';
      const count = Number((total.match(/([\d,]+) total/) || [])[1]?.replace(/,/g, '') || 0);
      if (count >= 10000) return resolve();
      if (Date.now() - started > 5000) return resolve();
      setTimeout(poll, 20);
    };
    poll();
  });
  search.value = '';
  search.dispatchEvent(new dom.window.Event('input', { bubbles: true }));
  return { dom, window: dom.window, document: dom.window.document, speech };
}

test('favourites toggle in the selected card, persist by word, and filter correctly', async () => {
  const { dom, window, document } = await createApp();
  const search = document.querySelector('#search');
  search.value = 'beautiful';
  search.dispatchEvent(new window.Event('input', { bubbles: true }));
  const featuredCard = document.querySelector('#featuredWordCard .word-card');
  const word = featuredCard.querySelector('.word').textContent.trim().toLowerCase();
  featuredCard.querySelector('[data-fav]').click();
  let saved = JSON.parse(window.localStorage.getItem('simpleSpellingList.v1'));
  assert.ok(saved.favorites.includes(word));
  assert.equal(document.querySelector('#featuredWordCard [data-fav]').getAttribute('aria-pressed'), 'true');
  search.value = '';
  search.dispatchEvent(new window.Event('input', { bubbles: true }));
  const filter = document.querySelector('#filter');
  filter.value = 'favorites';
  filter.dispatchEvent(new window.Event('change', { bubbles: true }));
  assert.ok(document.querySelector('#wordList .word-card'));
  document.querySelector('#featuredWordCard [data-fav]').click();
  saved = JSON.parse(window.localStorage.getItem('simpleSpellingList.v1'));
  assert.ok(!saved.favorites.includes(word));
  assert.match(document.querySelector('#summary').textContent, /No matching words/);
  dom.window.close();
});

test('legacy vocabulary favourite IDs are migrated after asynchronous vocabulary loading', async () => {
  const vocab = JSON.parse(fs.readFileSync(path.join(root, 'vocabulary.json'), 'utf8'));
  const targetIndex = vocab.findIndex(row => row[0] && row[0].toLowerCase() === 'just');
  assert.notEqual(targetIndex, -1);
  const { dom, window, document } = await createApp({ 'simpleSpellingList.v1': { favorites: ['v' + targetIndex] } });
  const savedAfterLoad = JSON.parse(window.localStorage.getItem('simpleSpellingList.v1'));
  assert.ok(savedAfterLoad.favorites.includes('just'), 'migration did not persist: ' + JSON.stringify(savedAfterLoad.favorites) + ' | ' + document.querySelector('#summary').textContent);
  const filter = document.querySelector('#filter');
  filter.value = 'favorites';
  filter.dispatchEvent(new window.Event('change', { bubbles: true }));
  assert.ok([...document.querySelectorAll('#wordList .word-card .word')].some(node => node.textContent.trim().toLowerCase() === 'just'), 'favourite filter did not show migrated word: ' + document.querySelector('#summary').textContent);
  assert.ok(JSON.parse(window.localStorage.getItem('simpleSpellingList.v1')).favorites.includes('just'));
  dom.window.close();
});

test('spelling checker updates the card that was clicked, not its duplicate selected card', async () => {
  const { dom, window, document } = await createApp();
  const search = document.querySelector('#search');
  search.value = 'beautiful';
  search.dispatchEvent(new window.Event('input', { bubbles: true }));
  const browseCard = document.querySelector('#wordList .word-card');
  const featuredCard = document.querySelector('#featuredWordCard .word-card');
  const target = browseCard.querySelector('.word').textContent.trim();
  browseCard.querySelector('[data-answer]').value = 'I practised the word ' + target + ' today.';
  browseCard.querySelector('[data-check]').click();
  assert.match(browseCard.querySelector('[data-feedback]').textContent, /Correct/);
  assert.equal(featuredCard.querySelector('[data-feedback]').textContent, '');
  dom.window.close();
});

test('family navigation updates the permanent selected WordCard and keeps browsing intact', async () => {
  const { dom, window, document } = await createApp();
  const search = document.querySelector('#search');
  search.value = 'beautiful';
  search.dispatchEvent(new window.Event('input', { bubbles: true }));
  const browseCard = document.querySelector('#wordList .word-card');
  const familyLink = [...browseCard.querySelectorAll('[data-family-word]')].find(node => node.dataset.familyWord.toLowerCase() === 'beautifully');
  assert.ok(familyLink, 'Beautiful should expose Beautifully in its family');
  assert.equal(browseCard.querySelector('.word-family-label'), null, 'the unwanted Word family label should stay removed');
  assert.equal(browseCard.querySelector('.word-family').textContent.trim().startsWith('Word family:'), false);
  familyLink.click();
  assert.equal(document.querySelector('#featuredWordCard .word').textContent.trim().toLowerCase(), 'beautifully');
  assert.ok(document.querySelector('#wordList .word-card'), 'the browsing list remains present');
  dom.window.close();
});

test('audio, Part of Speech, and verified morphology controls work on the selected card', async () => {
  const { dom, window, document, speech } = await createApp();
  const search = document.querySelector('#search');
  search.value = 'beautiful';
  search.dispatchEvent(new window.Event('input', { bubbles: true }));
  const browseCard = document.querySelector('#wordList .word-card');
  const beautiful = browseCard.querySelector('.word').textContent.trim().toLowerCase() === 'beautiful'
    ? browseCard : [...document.querySelectorAll('#wordList .word-card')].find(card => card.querySelector('.word').textContent.trim().toLowerCase() === 'beautiful');
  assert.ok(beautiful);
  beautiful.querySelector('[data-family-word="Beautifully"],[data-family-word="beautifully"]')?.click();
  document.querySelector('#featuredWordCard [data-audio]').click();
  assert.ok(speech.spoken.some(value => value.toLowerCase() === 'beautifully' || value.toLowerCase() === 'beautiful'));
  assert.ok(document.querySelector('#featuredWordCard .pos'), 'Part of Speech is visible');
  const settings = document.querySelector('#highlightPartsDefault');
  settings.checked = true;
  settings.dispatchEvent(new window.Event('change', { bubbles: true }));
  assert.ok(document.querySelector('#featuredWordCard .word-part-suffix'), 'verified suffix appears when global setting is enabled');
  document.querySelector('#featuredWordCard [data-parts-toggle]').click();
  assert.equal(document.querySelector('#featuredWordCard .word-part-suffix'), null, 'per-card control overrides the global default');
  dom.window.close();
});

test('custom Add Word persists the new record', async () => {
  const { dom, window, document } = await createApp();
  document.querySelector('#addToggle').click();
  document.querySelector('#newWord').value = 'testword';
  document.querySelector('#newChunks').value = 'Test|Word';
  document.querySelector('#newDef').value = 'A test entry.';
  document.querySelector('#saveNew').click();
  const saved = JSON.parse(window.localStorage.getItem('simpleSpellingList.v1'));
  assert.ok(saved.custom.some(item => item.word === 'testword'));
  dom.window.close();
});

test('the small Prefix / Suffix letter toggles verified highlighting in both WordCard locations', async () => {
  const { dom, window, document } = await createApp();
  const search = document.querySelector('#search');
  search.value = 'beautiful';
  search.dispatchEvent(new window.Event('input', { bubbles: true }));
  const featured = document.querySelector('#featuredWordCard');
  const browse = document.querySelector('#wordList');
  const featuredToggle = featured.querySelector('[data-parts-toggle]');
  const browseToggle = browse.querySelector('[data-parts-toggle]');
  assert.ok(featuredToggle && browseToggle, 'both cards should render the compact toggle');
  assert.equal(featuredToggle.tagName, 'SPAN');
  assert.equal(browseToggle.tagName, 'SPAN');
  assert.equal(featuredToggle.className, 'part-toggle');
  assert.equal(browseToggle.className, 'part-toggle');
  assert.equal(featuredToggle.textContent.trim(), 'P/S');
  assert.equal(browseToggle.textContent.trim(), 'P/S');
  assert.equal(featuredToggle.hasAttribute('aria-disabled'), false);
  browseToggle.click();
  assert.ok(featured.querySelector('.word-part-suffix'), 'toggling the browsing card should update the selected card for the same word');
  assert.ok(browse.querySelector('.word-part-suffix'), 'toggling the browsing card should show the verified suffix there too');
  featured.querySelector('[data-parts-toggle]').click();
  assert.equal(featured.querySelector('.word-part-suffix'), null, 'the selected-card toggle should switch highlighting off');
  assert.equal(browse.querySelector('.word-part-suffix'), null, 'the same word state should be reflected in the browsing card');
  const listen = featured.querySelector('.word-listen svg.word-icon');
  assert.ok(listen, 'the sound SVG icon remains present');
  dom.window.close();
});

test('every listed WordCard word directly opens the active card and history stays newest first', async () => {
  const { dom, window, document } = await createApp();
  const search = document.querySelector('#search');
  search.value = 'beautiful';
  search.dispatchEvent(new window.Event('input', { bubbles: true }));
  const browseCards = [...document.querySelectorAll('#wordList .word-card')];
  const byName = name => browseCards.find(card => card.querySelector('.word').textContent.trim().toLowerCase() === name);
  const beautiful = byName('beautiful');
  const beautifully = byName('beautifully');
  assert.ok(beautiful, 'Beautiful should be available in the listed results');
  assert.ok(beautifully, 'Beautifully should be available in the listed results');

  const clickWord = card => {
    const wordButton = card.querySelector('.word-open[data-open-word]');
    assert.ok(wordButton, 'the actual displayed word must be a clickable control');
    wordButton.click();
  };
  clickWord(beautiful);
  assert.equal(document.querySelector('#featuredWordCard .word').textContent.trim().toLowerCase(), 'beautiful');
  clickWord(beautifully);
  assert.equal(document.querySelector('#featuredWordCard .word').textContent.trim().toLowerCase(), 'beautifully');
  assert.equal(document.querySelector('#wordHistoryList .word').textContent.trim().toLowerCase(), 'beautiful');

  const historyBeautiful = [...document.querySelectorAll('#wordHistoryList .word-open')]
    .find(node => node.dataset.openWord.toLowerCase() === 'beautiful');
  assert.ok(historyBeautiful, 'history entries should also use clickable word headings');
  historyBeautiful.click();
  assert.equal(document.querySelector('#featuredWordCard .word').textContent.trim().toLowerCase(), 'beautiful');
  const saved = JSON.parse(window.localStorage.getItem('simpleSpellingList.v1'));
  assert.equal(saved.viewHistory[0], 'beautifully', 'reopening a history item should move the previous active card to the top');
  assert.equal(document.querySelector('#wordHistoryList .word').textContent.trim().toLowerCase(), 'beautifully');

  const activeWord = document.querySelector('#featuredWordCard .word-open');
  assert.ok(activeWord, 'the active WordCard heading itself remains clickable');
  activeWord.click();
  assert.equal(document.querySelector('#featuredWordCard .word').textContent.trim().toLowerCase(), 'beautiful');

  dom.window.close();
  const reopened = await createApp({ 'simpleSpellingList.v1': saved });
  assert.equal(reopened.document.querySelector('#featuredWordCard .word').textContent.trim().toLowerCase(), 'beautiful');
  assert.equal(reopened.document.querySelector('#wordHistoryList .word').textContent.trim().toLowerCase(), 'beautifully', 'viewing history should persist after reopening Boku');
  reopened.dom.window.close();
});

test('desktop Browse is rebuilt as full WordCards with search, alphabet, filters, selection, and paging', async () => {
  const { dom, document } = await createApp();
  document.querySelector('#tabBrowse').click();
  const panel = document.querySelector('#wordBrowsePanel');
  assert.ok(!panel.classList.contains('hidden'), 'Browse panel should be visible');
  assert.ok(document.querySelector('#wordList .word-card'), 'desktop Browse should render full universal WordCards');
  assert.ok(document.querySelector('#prevPage') && document.querySelector('#nextPage'), 'Previous/Next controls should be present');
  assert.match(document.querySelector('#pageInfo').textContent, /^Page 1 of [1-9]/, 'page indicator should show a real page count');
  assert.ok(document.querySelector('#wordList .desktop-browse-result-select'), 'each full WordCard should have a separate collection selector');
  assert.equal(document.querySelector('#wordList .browse-word-tile'), null, 'desktop Browse must not use compact word tiles');
  const alphabet = document.querySelector('#browseAlphabet');
  assert.equal(alphabet.querySelectorAll('[data-browse-letter]').length, 27, 'desktop Browse should show All and A–Z navigation');
  const letter = [...alphabet.querySelectorAll('[data-browse-letter]')].find(button => button.dataset.browseLetter && !button.disabled);
  assert.ok(letter, 'at least one letter should be available');
  const selectedLetter = letter.dataset.browseLetter;
  letter.click();
  const visibleWords = [...document.querySelectorAll('#wordList .word-card .word')].map(node => node.textContent.trim().toLocaleUpperCase());
  assert.ok(visibleWords.length > 0 && visibleWords.every(word => word.startsWith(selectedLetter)), 'letter filter should only show matching WordCards');
  assert.ok(alphabet.querySelector('[data-browse-letter="'+selectedLetter+'"]').classList.contains('active'), 'selected letter should be visibly active');
  alphabet.querySelector('[data-browse-letter=""]').click();
  assert.ok([...document.querySelectorAll('#wordList .word-card')].length > 0, 'All should restore the unfiltered WordCards');

  const search = document.querySelector('#search');
  search.value = 'beautiful';
  search.dispatchEvent(new dom.window.Event('input', { bubbles: true }));
  const matches = [...document.querySelectorAll('#wordList .word-card .word')].map(node => node.textContent.trim().toLowerCase());
  assert.ok(matches.includes('beautiful') && matches.includes('beautifully'), 'search should filter full WordCards by spelling');
  search.value = '';
  search.dispatchEvent(new dom.window.Event('input', { bubbles: true }));

  const category = document.querySelector('#filter');
  category.value = '1';
  category.dispatchEvent(new dom.window.Event('change', { bubbles: true }));
  assert.ok(document.querySelector('#wordList .word-card'), 'category filters should continue rendering full WordCards');
  category.value = 'all';
  category.dispatchEvent(new dom.window.Event('change', { bubbles: true }));

  const before = document.querySelectorAll('#wordList [data-collection-select]').length;
  document.querySelector('#collectionSelectPage').click();
  assert.equal(Number(document.querySelector('#collectionSelectionCount').textContent), before, 'Select this page should add every visible result to collection selection');
  assert.equal(document.querySelector('#collectionAddSelected').disabled, false, 'Create collection should enable after selecting words');
  document.querySelector('#collectionClearSelection').click();
  assert.equal(Number(document.querySelector('#collectionSelectionCount').textContent), 0, 'Clear selection should clear the selection state');
  dom.window.close();
});

test('mobile Browse renders words and keeps the alphabet inside the search field', async () => {
  const { dom, window, document } = await createApp({}, { skipDesktopBrowse: true });
  Object.defineProperty(window, 'innerWidth', { configurable: true, value: 390 });
  window.matchMedia = query => ({ matches: query.includes('max-width:600px'), media: query, addListener() {}, removeListener() {} });
  const browseSource = fs.readFileSync(path.join(root, 'browse-topics.js'), 'utf8');
  window.eval(browseSource);
  document.querySelector('#tabBrowse').click();
  assert.ok(!document.querySelector('#wordToolbar').classList.contains('hidden'), 'search toolbar should be visible');
  assert.ok(document.querySelector('#wordSearchField #browseAlphabet'), 'alphabet should be inside the search field');
  assert.ok(document.querySelector('#wordBrowsePanel').classList.contains('hidden') === false, 'Browse panel should be visible');
  assert.ok(document.querySelectorAll('#wordList .browse-word-tile').length > 0, 'Browse should render actual dictionary words');
  dom.window.close();
});

test('homepage history shows three recent WordCards with an expandable full list', async () => {
  const history = ['beautiful', 'beautifully', 'beauty', 'necessary', 'unnecessary'];
  const { dom, document } = await createApp({ 'simpleSpellingList.v1': { viewHistory: history } });
  const list = document.querySelector('#wordHistoryList');
  const toggle = document.querySelector('#toggleWordHistory');
  assert.equal(list.querySelectorAll('.word-card').length, 3, 'only the three most recent history entries should appear initially');
  assert.ok(!toggle.classList.contains('hidden'), 'show-all control should appear when more than three entries exist');
  assert.equal(toggle.textContent, 'Show all history');
  toggle.click();
  assert.equal(list.querySelectorAll('.word-card').length, 4, 'show-all should reveal every previous word except the active WordCard');
  assert.equal(toggle.textContent, 'Show less');
  toggle.click();
  assert.equal(list.querySelectorAll('.word-card').length, 3, 'show-less should restore the compact homepage history');
  dom.window.close();
});

test('homepage shows only the active WordCard and history until search or category browsing is requested', async () => {
  const { dom, window, document } = await createApp();
  const browse = document.querySelector('#wordBrowsePanel');
  assert.ok(browse.classList.contains('hidden'), 'browse results must be hidden on the homepage');
  assert.equal(document.querySelectorAll('#wordList .word-card').length, 0, 'the homepage must not render a vocabulary listing');
  assert.ok(document.querySelector('#featuredWordCard .word-card'), 'the active WordCard remains on the homepage');
  assert.equal(document.querySelector('#featuredWordGroup').textContent, 'Group 1');
  assert.equal(document.querySelector('#featuredWordCategory').textContent, 'Foundations');
  assert.equal(document.querySelector('.featured-word-heading strong').textContent.includes('Your active WordCard'), false);
  assert.equal(document.querySelector('#featuredWordCard .word-card .tag'), null, 'group labels should not be repeated inside the WordCard');
  assert.ok(document.querySelector('#wordHistoryPanel'), 'viewing history remains directly below the active card');

  const filter = document.querySelector('#filter');
  filter.value = '1';
  filter.dispatchEvent(new window.Event('change', { bubbles: true }));
  assert.ok(!browse.classList.contains('hidden'), 'choosing a category should reveal the browse results');
  assert.ok(document.querySelector('#wordHomeView').classList.contains('hidden'), 'category browsing must replace the homepage rather than appear below it');
  assert.equal(document.querySelector('#browseTitle').textContent, 'Category: Foundations', 'the browse view must identify the selected category');
  const listedWord = document.querySelector('#wordList .word-open');
  assert.ok(listedWord, 'category results must render clickable word headings');
  const selectedBefore = document.querySelector('#featuredWordCard .word').textContent.trim().toLowerCase();
  const targetWord = listedWord.dataset.openWord.toLowerCase();
  listedWord.click();
  const selectedAfter = document.querySelector('#featuredWordCard .word').textContent.trim().toLowerCase();
  assert.equal(selectedAfter, targetWord, 'clicking a category word must replace the active WordCard');
  assert.equal(document.querySelector('#featuredWordGroup').textContent, 'Group 1');
  assert.equal(document.querySelector('#featuredWordCategory').textContent, 'Foundations');
  assert.ok(!document.querySelector('#wordHomeView').classList.contains('hidden'), 'opening a listed word should return to the homepage');
  assert.ok(browse.classList.contains('hidden'), 'the results view should close after opening a word');
  if (selectedBefore !== selectedAfter) {
    assert.equal(document.querySelector('#wordHistoryList .word').textContent.trim().toLowerCase(), selectedBefore);
  }
  dom.window.close();
});
