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
  assert.ok(document.querySelector('#wordList .desktop-browse-word'));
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
  assert.ok([...document.querySelectorAll('#wordList .desktop-browse-word')].some(node => node.textContent.trim().toLowerCase() === 'just'), 'favourite filter did not show migrated word: ' + document.querySelector('#summary').textContent);
  assert.ok(JSON.parse(window.localStorage.getItem('simpleSpellingList.v1')).favorites.includes('just'));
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

test('desktop Browse is a word-only index with search, alphabet, filters, and paging', async () => {
  const { dom, document } = await createApp();
  document.querySelector('#tabBrowse').click();
  const panel = document.querySelector('#wordBrowsePanel');
  assert.ok(!panel.classList.contains('hidden'), 'Browse panel should be visible');
  assert.ok(document.querySelector('#wordList .desktop-browse-word'), 'desktop Browse should render word-only tiles');
  assert.equal(document.querySelector('#wordList .word-card'), null, 'desktop Browse must not render WordCards');
  assert.ok(document.querySelector('#prevPage') && document.querySelector('#nextPage'), 'Previous/Next controls should be present');
  assert.match(document.querySelector('#pageInfo').textContent, /^Page 1 of [1-9]/, 'page indicator should show a real page count');
  assert.equal(document.querySelector('#wordList .desktop-browse-result-select'), null, 'word-only Browse must not add per-word card controls');
  assert.ok(document.querySelector('#wordList .browse-word-tile'), 'desktop Browse should use simple word tiles');
  const alphabet = document.querySelector('#browseAlphabet');
  assert.equal(alphabet.querySelectorAll('[data-browse-letter]').length, 27, 'desktop Browse should show All and A–Z navigation');
  const letter = [...alphabet.querySelectorAll('[data-browse-letter]')].find(button => button.dataset.browseLetter && !button.disabled);
  assert.ok(letter, 'at least one letter should be available');
  const selectedLetter = letter.dataset.browseLetter;
  letter.click();
  const visibleWords = [...document.querySelectorAll('#wordList .desktop-browse-word')].map(node => node.textContent.trim().toLocaleUpperCase());
  assert.ok(visibleWords.length > 0 && visibleWords.every(word => word.startsWith(selectedLetter)), 'letter filter should only show matching words');
  assert.ok(alphabet.querySelector('[data-browse-letter="'+selectedLetter+'"]').classList.contains('active'), 'selected letter should be visibly active');
  alphabet.querySelector('[data-browse-letter=""]').click();
  assert.ok([...document.querySelectorAll('#wordList .desktop-browse-word')].length > 0, 'All should restore the unfiltered words');

  const search = document.querySelector('#search');
  search.value = 'beautiful';
  search.dispatchEvent(new dom.window.Event('input', { bubbles: true }));
  const matches = [...document.querySelectorAll('#wordList .desktop-browse-word')].map(node => node.textContent.trim().toLowerCase());
  assert.ok(matches.includes('beautiful') && matches.includes('beautifully'), 'search should filter words by spelling');
  search.value = '';
  search.dispatchEvent(new dom.window.Event('input', { bubbles: true }));

  const category = document.querySelector('#filter');
  category.value = '1';
  category.dispatchEvent(new dom.window.Event('change', { bubbles: true }));
  assert.ok(document.querySelector('#wordList .desktop-browse-word'), 'category filters should continue rendering words');
  category.value = 'all';
  category.dispatchEvent(new dom.window.Event('change', { bubbles: true }));

  const browseWord = document.querySelector('#wordList [data-browse-word]');
  assert.ok(browseWord, 'each word should be an interactive control');
  const target = browseWord.dataset.browseWord.toLowerCase();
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
  const listedWord = document.querySelector('#wordList [data-browse-word]');
  assert.ok(listedWord, 'category results must render clickable words');
  const selectedBefore = document.querySelector('#featuredWordCard .word').textContent.trim().toLowerCase();
  const targetWord = listedWord.dataset.browseWord.toLowerCase();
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
