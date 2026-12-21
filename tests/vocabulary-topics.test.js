const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.resolve(__dirname, '..');
const topicsSource = fs.readFileSync(path.join(root, 'vocabulary-topics.js'), 'utf8');
const browseSource = fs.readFileSync(path.join(root, 'browse-topics.js'), 'utf8');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const sw = fs.readFileSync(path.join(root, 'sw.js'), 'utf8');
const vocabulary = JSON.parse(fs.readFileSync(path.join(root, 'vocabulary.json'), 'utf8'));
const wordSet = new Set(vocabulary.map(entry => String(entry[0]).toLowerCase()));

const expected = [
  'expressive-power', 'expressive-conflict', 'expressive-senses',
  'expressive-aesthetics', 'expressive-movement', 'expressive-change',
  'expressive-status', 'expressive-reasoning', 'expressive-situations',
  'expressive-environment'
];
const categoryRows = topicsSource.split('\n').filter(line => /^\s*\['expressive-/.test(line));
const categories = categoryRows.map(line => {
  const match = line.match(/^\s*\['([^']+)','([^']+)','([^']+)','([^']+)'\]/);
  assert.ok(match, 'Each expressive topic must use the existing four-field topic structure.');
  return { id: match[1], name: match[2], words: match[4].split(' ') };
});

test('all ten expressive categories are registered in the dedicated Vocabulary Topics module', () => {
  assert.deepEqual(categories.map(category => category.id), expected);
  assert.equal(categories.length, 10);
  for (const category of categories) {
    assert.ok(category.name);
    assert.equal(category.words.length, 15, category.id + ' should contain 15 words');
  }
});

test('all 150 category words exist in vocabulary.json without duplicates', () => {
  const words = categories.flatMap(category => category.words.map(word => word.toLowerCase()));
  assert.equal(words.length, 150);
  assert.equal(new Set(words).size, 150, 'Expressive topic words must be unique across the ten categories.');
  for (const word of words) assert.ok(wordSet.has(word), 'Missing dictionary entry: ' + word);
});

test('topic words open through the existing WordCard system', () => {
  assert.match(topicsSource, /openWordCard\(button\.dataset\.topicWord,true\)/);
  assert.match(topicsSource, /showMainTab\('words'\)/);
  assert.match(topicsSource, /data-topic-word=/);
});

test('Vocabulary Topics are loaded independently from Browse and retain their existing navigation hooks', () => {
  assert.match(html, /src="\.\/browse-topics\.js"/);
  assert.match(html, /src="\.\/vocabulary-topics\.js"/);
  assert.match(html, /id="topicsSection"/);
  assert.match(html, /id="topicContent"/);
  assert.match(topicsSource, /window\.BokuVocabularyTopicsShow=showTopics/);
  assert.match(browseSource, /getElementById\('tabTopics'\)\.addEventListener\('click',showTopics\)/);
  assert.match(topicsSource, /getElementById\('topicSearch'\)\.addEventListener\('input',renderTopics\)/);
  assert.doesNotMatch(browseSource, /expressive-(power|conflict|senses|aesthetics|movement|change|status|reasoning|situations|environment)/);
  assert.doesNotMatch(browseSource, /const topicData=/);
});

test('Browse retains its own search, alphabetical filter, paging, and selection behavior', () => {
  for (const marker of ['function baseWords()', 'function renderLetterNav(', 'function renderPageNavigation(', 'function renderBrowse()', 'data-collection-select', 'BokuMobileBrowseRender']) {
    assert.ok(browseSource.includes(marker), 'Missing Browse behavior: ' + marker);
  }
});

test('the dedicated topic module is included in the service-worker cache with a new version', () => {
  assert.match(sw, /boku-dictionary-v208/);
  assert.match(sw, /\.\/vocabulary-topics\.js/);
});
