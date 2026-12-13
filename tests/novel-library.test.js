const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.resolve(__dirname, '..');
const glossary = JSON.parse(fs.readFileSync(path.join(root, 'novel-glossaries.json'), 'utf8'));
const vocabulary = JSON.parse(fs.readFileSync(path.join(root, 'vocabulary.json'), 'utf8'));
const metadata = JSON.parse(fs.readFileSync(path.join(root, 'word-metadata.json'), 'utf8'));
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const wordSet = new Set(vocabulary.map(entry => String(entry[0]).toLowerCase()));

test('Reading Library contains a substantial collection of distinct novels', () => {
  assert.ok(glossary.books.length >= 14);
  assert.equal(new Set(glossary.books.map(book => book.id)).size, glossary.books.length);
  for (const book of glossary.books) {
    assert.ok(book.title && book.author && book.description);
    assert.ok(book.entries.length >= 8, book.title + ' should have at least eight glossary entries');
    assert.equal(new Set(book.entries.map(entry => entry.word.toLowerCase())).size, book.entries.length);
  }
});

test('every novel glossary word opens a complete dictionary WordCard', () => {
  for (const book of glossary.books) {
    for (const entry of book.entries) {
      const word = entry.word.toLowerCase();
      assert.ok(wordSet.has(word), book.title + ': missing dictionary entry for ' + word);
      assert.ok(metadata[word], book.title + ': missing metadata for ' + word);
      assert.ok(Array.isArray(metadata[word].pos) && metadata[word].pos.length, book.title + ': missing part of speech for ' + word);
      assert.ok(Number(metadata[word].syllables) > 0, book.title + ': missing syllable count for ' + word);
      assert.ok(entry.definition && entry.context, book.title + ': missing learner definition or reading note for ' + word);
    }
  }
});

test('copyrighted novels are clearly marked as curated selections, not complete glossaries', () => {
  const copyrighted = glossary.books.filter(book => book.rights === 'curated-copyrighted');
  assert.ok(copyrighted.length >= 2);
  for (const book of copyrighted) {
    assert.match(book.sourceUrl, /^https:\/\//);
    assert.ok(book.sourceLabel.toLowerCase().includes('publisher'));
  }
  assert.match(glossary.methodology, /limited, curated study selection/i);
});

test('Reading Library is connected to desktop and mobile navigation and offline assets', () => {
  assert.match(html, /id="tabReading"/);
  assert.match(html, /id="readingSection"/);
  assert.match(html, /class="navtabs header-nav"/);
  assert.match(html, /src="\.\/novel-library\.js"/);
  const sw = fs.readFileSync(path.join(root, 'sw.js'), 'utf8');
  assert.match(sw, /novel-library\.js/);
  assert.match(sw, /novel-glossaries\.json/);
});
