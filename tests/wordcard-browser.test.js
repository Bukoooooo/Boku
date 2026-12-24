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
  dom.window.document.querySelector('#tabWords').click();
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
  assert.ok(document.querySelector('#wordList .word-open[data-open-word]'));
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
  assert.ok([...document.querySelectorAll('#wordList .word-open[data-open-word]')].some(node => node.textContent.trim().toLowerCase().includes('just')), 'favourite filter did not show migrated word: ' + document.querySelector('#summary').textContent);
  assert.ok(JSON.parse(window.localStorage.getItem('simpleSpellingList.v1')).favorites.includes('just'));
  dom.window.close();
});

test('audio, Part of Speech, and verified morphology controls work on the selected card', async () => {
  const { dom, window, document, speech } = await createApp();
  const search = document.querySelector('#search');
  search.value = 'beautiful';
  search.dispatchEvent(new window.Event('input', { bubbles: true }));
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

test('desktop Browse uses the original controls with SecondaryWordCardViewer cards and opens the active WordCard', async () => {
  const { dom, document } = await createApp();
  document.querySelector('#tabBrowse').click();
  const panel = document.querySelector('#wordBrowsePanel');
  assert.ok(!panel.classList.contains('hidden'), 'Browse panel should be visible');
  assert.equal(document.querySelector('#desktopBrowseExperience'), null, 'the replacement Browse workspace should not be present');
  let tiles = [...document.querySelectorAll('#wordList .word-open[data-open-word]')];
  assert.ok(tiles.length > 0 && tiles.length <= 40, 'the original paginated word index should render up to 40 word tiles');
  assert.equal(document.querySelectorAll('#wordList .secondary-card-view .word-card').length, tiles.length, 'every desktop Browse result uses a SecondaryWordCardViewer');
  assert.ok(document.querySelector('#browseAlphabet'), 'the original alphabet control should remain');
  assert.equal(document.querySelectorAll('#browseAlphabet [data-browse-letter]').length, 27, 'Browse should show All and A–Z navigation');
  assert.match(document.querySelector('#pageInfo').textContent, /Page 1 of/);

  const letter = [...document.querySelectorAll('#browseAlphabet [data-browse-letter]')].find(button => button.dataset.browseLetter && !button.disabled);
  assert.ok(letter, 'at least one alphabet letter should be available');
  const selectedLetter = letter.dataset.browseLetter;
  letter.click();
  tiles = [...document.querySelectorAll('#wordList .word-open[data-open-word]')];
  const letterWords = tiles.map(node => node.dataset.openWord.trim().toLocaleUpperCase());
  assert.ok(letterWords.length > 0 && letterWords.every(word => word.startsWith(selectedLetter)), 'alphabet filtering should show only matching words');
  document.querySelector('#browseAlphabet [data-browse-letter=""]').click();

  const search = document.querySelector('#search');
  search.value = 'beautiful';
  search.dispatchEvent(new dom.window.Event('input', { bubbles: true }));
  tiles = [...document.querySelectorAll('#wordList .word-open[data-open-word]')];
  assert.ok(tiles.some(node => node.textContent.toLowerCase().includes('beautiful')), 'search should filter words by spelling');
  search.value = '';
  search.dispatchEvent(new dom.window.Event('input', { bubbles: true }));

  const category = document.querySelector('#filter');
  category.value = '1';
  category.dispatchEvent(new dom.window.Event('change', { bubbles: true }));
  assert.ok(document.querySelector('#wordList .word-open[data-open-word]'), 'category filters should continue rendering words');
  category.value = 'all';
  category.dispatchEvent(new dom.window.Event('change', { bubbles: true }));

  const checkbox = document.querySelector('#wordList [data-collection-select]');
  assert.ok(checkbox, 'each word should have a collection-selection checkbox');
  const key = checkbox.dataset.collectionSelect;
  checkbox.click();
  assert.ok(dom.window.BokuBrowseBridge.collectionSelection.has(key), 'selection should update the shared collection Set');

  const browseWord = document.querySelector('#wordList [data-open-word]');
  assert.ok(browseWord, 'each word should be an interactive control');
  const target = browseWord.dataset.openWord.toLowerCase();
  browseWord.click();
  assert.equal(document.querySelector('#featuredWordCard .word').textContent.trim().toLowerCase(), target, 'clicking a word should open its full WordCard separately');
  dom.window.close();
});

test('mobile Browse renders words and keeps the alphabet inside the search field', async () => {
  const { dom, window, document } = await createApp({}, { skipDesktopBrowse: true });
  Object.defineProperty(window, 'innerWidth', { configurable: true, value: 390 });
  window.matchMedia = query => ({ matches: query.includes('max-width:600px'), media: query, addListener() {}, removeListener() {} });
  const browseSource = fs.readFileSync(path.join(root, 'browse-topics.js'), 'utf8');
  window.eval(browseSource);
  for (const id of ['morphAnswer', 'changeAnswer', 'newWord']) {
    const input = document.getElementById(id);
    assert.ok(input, id + ' spelling input exists');
    assert.equal(input.getAttribute('autocorrect'), 'off', id + ' disables mobile autocorrect');
    assert.equal(input.getAttribute('autocapitalize'), 'off', id + ' disables mobile autocapitalization');
    assert.equal(input.getAttribute('autocomplete'), 'off', id + ' disables autocomplete');
    assert.equal(input.getAttribute('spellcheck'), 'false', id + ' disables spellcheck');
  }
  document.querySelector('#tabBrowse').click();
  assert.ok(!document.querySelector('#wordToolbar').classList.contains('hidden'), 'search toolbar should be visible');
  assert.ok(document.querySelector('#wordSearchField #browseAlphabet'), 'alphabet should be inside the search field');
  assert.ok(document.querySelector('#wordBrowsePanel').classList.contains('hidden') === false, 'Browse panel should be visible');
  assert.ok(document.querySelectorAll('#wordList .browse-word-entry .secondary-card-view .word-open[data-open-word]').length > 0, 'mobile Browse should render reusable SecondaryWordCards');
  assert.ok(document.querySelectorAll('#wordList .secondary-card-view .word-card').length > 0, 'mobile Browse results should use the same card template as Viewing History');
  const selector = document.querySelector('#wordList .browse-word-entry [data-collection-select]');
  assert.ok(selector, 'mobile Browse keeps collection selection controls');
  const selectedKey = selector.dataset.collectionSelect;
  selector.click();
  assert.ok(window.BokuBrowseBridge.collectionSelection.has(selectedKey), 'mobile selection updates the shared collection Set');
  assert.equal(document.querySelector('#collectionSelectionCount').textContent, '1', 'mobile selection updates its visible count');
  const wordButton = document.querySelector('#wordList .secondary-card-view .word-open[data-open-word]');
  const selectedWord = wordButton.dataset.openWord;
  wordButton.click();
  assert.equal(document.querySelector('#featuredWordCard .word-open')?.dataset.openWord?.toLowerCase(), selectedWord.toLowerCase(), 'tapping a mobile word opens its full active WordCard');
  dom.window.close();
});

test('Reading Library opens books and glossary WordCards, and Collections is reachable from the header', async () => {
  const { dom, window, document } = await createApp();
  window.eval(fs.readFileSync(path.join(root, 'novel-library.js'), 'utf8'));
  document.querySelector('#tabBrowse').click();
  assert.ok(!document.querySelector('#wordBrowsePanel').classList.contains('hidden'));
  document.querySelector('#tabReading').click();
  await new Promise(resolve => setTimeout(resolve, 30));
  assert.ok(document.querySelector('#readingBookGrid .reading-book-card'), 'the library should render clickable book cards');
  assert.equal(document.querySelector('#readingBookGrid .reading-book-card').parentElement.children.length, 14);
  assert.ok(document.querySelector('#wordBrowsePanel').classList.contains('hidden'), 'opening the library should close Browse');
  document.querySelector('#readingBookGrid .reading-book-card').click();
  assert.ok(!document.querySelector('#readingBookDetail').classList.contains('hidden'), 'clicking a book should open its glossary');
  assert.ok(document.querySelector('#readingGlossaryList .reading-term'), 'the book glossary should render entries');
  const glossaryWord = document.querySelector('#readingGlossaryList [data-reading-open]');
  const expected = glossaryWord.dataset.readingOpen.toLowerCase();
  glossaryWord.click();
  assert.equal(document.querySelector('#featuredWordCard .word').textContent.trim().toLowerCase(), expected, 'glossary entry should open its WordCard');
  assert.ok(document.querySelector('#tabCollectionsHeader'), 'Collections should have a visible desktop header destination');
  document.querySelector('#tabCollectionsHeader').click();
  assert.ok(!document.querySelector('#collectionsSection').classList.contains('hidden'), 'header Collections button should open collections');
  dom.window.close();
});


test('Main WordCard keeps all Light meanings visible when POS labels are clicked and history cards stay compact', async () => {
  const { dom, window, document } = await createApp();
  const search = document.querySelector('#search');
  search.value = 'light';
  search.dispatchEvent(new window.Event('input', { bubbles: true }));
  const result = document.querySelector('#wordList [data-desktop-word="light"]');
  assert.ok(result, 'the Browse results should contain Light');
  result.click();
  const card = document.querySelector('#featuredWordCard .word-card');
  assert.ok(card, 'the active Light WordCard should render');
  assert.equal(card.querySelector('.word').textContent.trim().toLowerCase(), 'light');
  assert.equal(card.querySelectorAll('.word-meaning').length, 15, 'all 15 Light meanings should be visible');
  const groups = [...card.querySelectorAll('[data-pos-group]')];
  assert.equal(groups.length, 4, 'noun, verb, adjective, and adverb groups should render');
  assert.ok(groups.every(group => !group.hidden), 'all POS groups should be visible before navigation');
  const verbTab = card.querySelector('[data-pos-select="verb"]');
  assert.ok(verbTab, 'the verb label should be clickable');
  verbTab.click();
  assert.ok(groups.every(group => !group.hidden), 'clicking a POS label must not hide other meaning groups');
  assert.equal(card.querySelectorAll('.word-meaning').length, 15, 'all meanings should remain visible after POS navigation');
  assert.equal(verbTab.getAttribute('aria-pressed'), 'true');
  const secondary = document.querySelector('#wordHistoryList .word-card');
  assert.ok(secondary, 'changing the active word should place the previous word in history');
  assert.equal(secondary.dataset.compactMeanings, 'true', 'secondary history cards should retain compact rendering');
  dom.window.close();
});

test('homepage history shows four recent WordCards with an expandable full list', async () => {
  const history = ['beautiful', 'beautifully', 'beauty', 'necessary', 'unnecessary', 'necessity'];
  const { dom, document } = await createApp({ 'simpleSpellingList.v1': { viewHistory: history } });
  const list = document.querySelector('#wordHistoryList');
  const toggle = document.querySelector('#toggleWordHistory');
  assert.equal(list.querySelectorAll('.word-card').length, 4, 'four recent history entries should appear initially');
  assert.ok(!toggle.classList.contains('hidden'), 'show-all control should appear when more than four entries exist');
  assert.equal(toggle.textContent, 'Show all history');
  toggle.click();
  assert.equal(list.querySelectorAll('.word-card').length, 5, 'show-all should reveal every previous word except the active WordCard');
  assert.equal(toggle.textContent, 'Show less');
  toggle.click();
  assert.equal(list.querySelectorAll('.word-card').length, 4, 'show-less should restore the four-card homepage history');
  dom.window.close();
});

test('homepage shows only the active WordCard and history until search or category browsing is requested', async () => {
  const { dom, window, document } = await createApp();
  const browse = document.querySelector('#wordBrowsePanel');
  assert.ok(browse.classList.contains('hidden'), 'browse results must be hidden on the homepage');
  assert.ok(browse.classList.contains('hidden'), 'any pre-rendered Browse results remain hidden on the homepage');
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
  const listedWord = document.querySelector('#wordList [data-open-word]');
  assert.ok(listedWord, 'category results must render clickable words');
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
