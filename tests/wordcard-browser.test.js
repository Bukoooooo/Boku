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
  assert.ok(document.querySelector('#desktopBrowseGrid .desktop-browse-word-card'));
  document.querySelector('#featuredWordCard [data-fav]').click();
  saved = JSON.parse(window.localStorage.getItem('simpleSpellingList.v1'));
  assert.ok(!saved.favorites.includes(word));
  assert.match(document.querySelector('#desktopBrowseCount').textContent, /No words match/);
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
  assert.ok([...document.querySelectorAll('#desktopBrowseGrid .desktop-browse-word-card')].some(node => node.textContent.trim().toLowerCase().includes('just')), 'favourite filter did not show migrated word: ' + document.querySelector('#desktopBrowseCount').textContent);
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

test('rebuilt desktop Browse shows many words, has its own alphabet and paging, and opens WordCards', async () => {
  const { dom, document } = await createApp();
  document.querySelector('#tabBrowse').click();
  const panel = document.querySelector('#wordBrowsePanel');
  assert.ok(!panel.classList.contains('hidden'), 'Browse panel should be visible');
  const experience = document.querySelector('#desktopBrowseExperience');
  assert.ok(experience, 'the rebuilt desktop Browse workspace should exist');
  const cards = [...document.querySelectorAll('#desktopBrowseGrid .desktop-browse-word-card')];
  assert.ok(cards.length > 25, 'desktop Browse should show many words at once, not the mobile compact list');
  assert.ok(cards.length <= 96, 'desktop Browse should page a bounded set of words');
  assert.equal(document.querySelector('#wordList .word-card'), null, 'Browse must not embed WordCards');
  assert.equal(document.querySelector('#wordList .desktop-browse-word'), null, 'the retired desktop renderer must not be active');
  assert.equal(document.querySelector('#desktopBrowsePageInfo').textContent.includes('96 words per page'), true);
  const alphabet = document.querySelector('#desktopBrowseLetters');
  assert.equal(alphabet.querySelectorAll('[data-desktop-letter]').length, 27, 'desktop Browse should show All and A–Z navigation');
  const letter = [...alphabet.querySelectorAll('[data-desktop-letter]')].find(button => button.dataset.desktopLetter && !button.disabled);
  assert.ok(letter, 'at least one letter should be available');
  const selectedLetter = letter.dataset.desktopLetter;
  letter.click();
  const visibleWords = [...document.querySelectorAll('#desktopBrowseGrid .desktop-browse-word-card')].map(node => node.querySelector('span').textContent.trim().toLocaleUpperCase());
  assert.ok(visibleWords.length > 0 && visibleWords.every(word => word.startsWith(selectedLetter)), 'letter filter should only show matching words');
  alphabet.querySelector('[data-desktop-letter=""]').click();
  const search = document.querySelector('#search');
  search.value = 'beautiful';
  search.dispatchEvent(new dom.window.Event('input', { bubbles: true }));
  const matches = [...document.querySelectorAll('#desktopBrowseGrid .desktop-browse-word-card')].map(node => node.textContent.trim().toLowerCase());
  assert.ok(matches.some(word => word.includes('beautiful')), 'search should filter words by spelling');
  search.value = '';
  search.dispatchEvent(new dom.window.Event('input', { bubbles: true }));
  const category = document.querySelector('#filter');
  category.value = '1';
  category.dispatchEvent(new dom.window.Event('change', { bubbles: true }));
  assert.ok(document.querySelector('#desktopBrowseGrid .desktop-browse-word-card'), 'category filters should continue rendering words');
  category.value = 'all';
  category.dispatchEvent(new dom.window.Event('change', { bubbles: true }));
  const browseWord = document.querySelector('#desktopBrowseGrid [data-desktop-word]');
  assert.ok(browseWord, 'each word should be an interactive control');
  const target = browseWord.dataset.desktopWord.toLowerCase();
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
  const listedWord = document.querySelector('#desktopBrowseGrid [data-desktop-word]');
  assert.ok(listedWord, 'category results must render clickable words');
  const selectedBefore = document.querySelector('#featuredWordCard .word').textContent.trim().toLowerCase();
  const targetWord = listedWord.dataset.desktopWord.toLowerCase();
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
